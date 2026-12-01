# Brief cho Codex: writer an toàn cho TASK.json (tăng revision, vô hiệu slot) — 01/12/2026

**Người giao:** Claude (Main, orchestrator). Operator 01/12/2026 đã xác nhận hướng A cho vòng sửa trên route sản phẩm ("xác nhận"; bản ghi `working/office-route-grant-20261201/OPERATOR_CONFIRMATION_R28.md`): Main được ghi đè hẹp đúng `TASK.json` của task đang chạy, chỉ để tăng `task_revision`/đổi slot, qua writer có `expected_before` và backup. Kiểm tra của Worker (01/12) cho thấy writer đó chưa có: `void_assignment` trong recipe `roles/README.md` (dòng 283–329) ghi thẳng `TASK.json.new` → `os.replace`, không `expected_before`, không backup, không journal, không có tool name trong schema. Operator đã cho Main toàn quyền điều phối các bước của hướng này (01/12).

**Owner:** khi được giao, Codex là owner tích hợp duy nhất.

**Trạng thái:** BRIEF r1 / READY_TO_ASSIGN.

**Ngoài phạm vi:** gói kế toán; OpenAI API; `.agent/EXECUTION_PROFILE.json` và grant (Claude làm sau, có review); `working/office-route-grant-20261201/`, `working/office41b-run27-20261201/`; `publish_new`; đổi schema sổ thư viện; brief SUA_LIBRARY_SYNC_4_3 (riêng).

## 1. Mốc và đối chiếu (AGENTS quy tắc 10)

- **Mốc:** 4.2 (roadmap §4.2: revision cũ không ghi thay hiện hành; stop chưa quan sát hiện chưa xác nhận; đường có delegation phải kiểm công cụ thật của từng vai và grant) và 4.1b C41-12 (route sản phẩm TASK/RESULT trên host công bố).
- **Đã có:** ca 41B-R27 (01/12, HANDOFF): route TASK/RESULT hai pha chạy được với agent sống trên Claude Code, grant thật, checkpoint sạch, cổng tích hợp HOLD đúng khi review PASSED_WITH_LIMITS. Dừng vì vòng sửa cần ghi đè TASK.json mà grant/writer chưa có.
- **Lần giao này đóng:** một writer sản phẩm cho TASK.json, đủ để cấp grant hẹp và chạy vòng sửa R28.
- **Còn lại sau lần giao, kể cả khi đạt:** review độc lập (Claude Main gọi Opus 5.5 Medium); grant R28 + review; chạy R28 (rev 1→2, slot a2, chứng minh RESULT a1 không còn khớp); thu hồi grant; checker v3 cổng GRANT_SCOPE/DELEGATE_SCOPE thật; host cưỡng chế grant; host khác; mọi mục 4.2/4.1b khác.

## 2. Trạng thái phải kiểm trước khi làm

- `git fetch`; HEAD trùng `origin/main` (từ commit chứa brief này trở lên). `git status --short` sạch, trừ `.agent/HANDOFF.md`/`.agent/STATE.md` khi Claude đang ghi (không commit thay phần của Claude).
- Nếu SUA_LIBRARY_SYNC_4_3 đang làm dở, không trộn hai tranche trong một commit.
- `git ls-files -v .agent/SKILL_INDEX.md` in `S`; giữ nguyên. Giữ LF/EOL. Python `python -X utf8 -B` (không `-I`).

## 3. Việc

1. Thiết kế writer (ưu tiên mở rộng owner hiện có, ví dụ thêm target hoặc một hàm trong `tools/task_checkpoint.py`, dùng `tools/transaction.py` như `tools/context_update.py`): đầu vào là đường dẫn TASK, `expected_before` (SHA-256 bytes hiện tại), revision mới = revision cũ + 1, và thay đổi cho phép (chỉ slot/assignment, ghi chú lý do void/giao lại; không đổi inputs/requirements/scope trừ khi có tham số rõ cho vòng sửa yêu cầu — nêu quyết định). Kiểm bằng loader v3 trước và sau; đọc lại xác nhận revision mới; trả `host_stop: UNCONFIRMED` như `void_assignment`.
2. An toàn: `expected_before` lệch → từ chối, không ghi; backup bytes cũ; journal transaction; recovery theo `transaction.py status|resume|rollback`; không theo symlink/junction; không ghi ngoài đúng file TASK.
3. Khai tool name/envelope trong contract v3 (theo cách `context_update` được khai, kể cả `delete_scope: OWN_STAGE_BACKUP_ONLY` nếu transaction cần) để grant tham chiếu được; ghi rõ quyền tối thiểu một grant phải có để dùng writer này.
4. Cập nhật recipe `roles/README.md` (A-11, B-03): `void_assignment` và giao lại dùng writer mới; giữ tương thích; song ngữ nếu đoạn có EN.
5. Test hẹp: tăng revision đạt; `expected_before` lệch bị từ chối; RESULT cũ không còn `MATCH` sau khi tăng revision; backup/journal đúng; recovery sau lỗi giả lập; không ghi file khác. Chạy test task/result liên quan, `check_package.py --release`, `build_guides_html.py --check` nếu đổi hướng dẫn.

## 4. Kết quả trả về

- Commit và push lên `main` (không tag, không release).
- Mục HANDOFF `WRITER_TASK_REVISION / BRIEF r1 / DONE_PENDING_REVIEW`: thiết kế, tool name, quyền tối thiểu cho grant, diff tóm tắt, lệnh + exit, đã kiểm/chưa kiểm, phần còn lại theo mục 1.
- Đổi writer, contract và quyền nên cần review độc lập (Claude Main gọi Opus 5.5 Medium) trước khi dùng cho grant. Ghi đúng model/effort Codex dùng.
