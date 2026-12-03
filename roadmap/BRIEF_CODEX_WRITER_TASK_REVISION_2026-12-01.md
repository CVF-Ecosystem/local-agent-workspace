# Brief cho Codex: writer an toàn cho TASK.json (tăng revision, vô hiệu slot) — 01/12/2026

**Người giao:** Claude (Main, orchestrator). Operator 01/12/2026 đã xác nhận hướng A cho vòng sửa trên route sản phẩm ("xác nhận"; bản ghi `working/office-route-grant-20261201/OPERATOR_CONFIRMATION_R28.md`): Main được ghi đè hẹp đúng `TASK.json` của task đang chạy, chỉ để tăng `task_revision`/đổi slot, qua writer có `expected_before` và backup. Kiểm tra của Worker (01/12) cho thấy writer đó chưa có: `void_assignment` trong recipe `roles/README.md` (dòng 283–329) ghi thẳng `TASK.json.new` → `os.replace`, không `expected_before`, không backup, không journal, không có tool name trong schema. Operator đã cho Main toàn quyền điều phối các bước của hướng này (01/12).

**Owner:** khi được giao, Codex là owner tích hợp duy nhất.

**Trạng thái:** BRIEF r3 / ASSIGNED 03/12/2026 (r2 thêm mục 5, r3 thêm mục 6; mục sau thắng mục trước khi khác nhau).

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

## 5. Bổ sung r2 (Claude Main, 03/12/2026, khi giao)

Operator 03/12: "Giao Codex brief WRITER_TASK_REVISION ngay". Main đối chiếu lại trước khi giao và bổ sung:

1. **Tệp máy bị ghim hash.** Khai tool "theo cách `context_update`" là sửa `.cvf/contracts/v3/control.schema.json`. File này là phần tử đầu của `CVF_MACHINE` (`tools/check_package.py:247–249`, 11 file). Bộ ghim nâng cấp theo thứ tự (HANDOFF GHIM_THEO_THU_TU) so raw SHA-256 của 11 file đó; đổi bytes một file là phải thêm bộ ghim mới qua đúng cơ chế đã review, ảnh hưởng đường nâng cấp project từ rc1/rc2/rc4/rc5.
   - **Pha A (thiết kế, chưa ghi file nào trong `.cvf/`):** xác định có cách cho grant tham chiếu writer mà **không** đổi bytes 11 file `CVF_MACHINE` không. Nếu có, làm theo cách đó.
   - **Nếu bắt buộc phải đổi file `CVF_MACHINE` (kể cả schema, routing policy, checker v3):** dừng sau pha A, ghi vào HANDOFF: file nào, diff tối thiểu dự kiến, hệ quả với bộ ghim và các đường nâng cấp đã cam kết, cách thêm bộ ghim. Báo operator; chỉ làm tiếp khi Main và operator xác nhận trong hội thoại. Không nới guard, không sửa pin để test đạt.
2. **Review:** thay đổi writer, contract và quyền thuộc nhóm G-00–G-04 ở §8.4 nên Reviewer dùng mức **High** (Opus 5.5 High hoặc GPT Sol High qua tín dụng OpenAI của operator, còn 99 USD, hạn 02/01/2027), không phải Medium như mục 4. Main chọn Reviewer khi Codex bàn giao.
3. **Trạng thái kho trước khi làm:** thay cho mục 2 dòng đầu: HEAD trùng `origin/main` và `git status --short` sạch. Nếu còn file của Claude chưa commit (ví dụ `.agent/HANDOFF.md`, `archive/maintainer/HANDOFF_ARCHIVE_2026-1*.md`), dừng và nhắc operator để Claude commit trước; không stage hay commit thay. Khi commit, chỉ `git add` đúng đường dẫn của lượt này.
4. **Mốc không đổi** so với mục 1. Bổ sung phần còn lại: nếu phải ghim bộ hash mới thì còn kiểm đường nâng cấp từ các ZIP đã công bố và candidate mới cho 4.5.

## 6. Bổ sung r3 (Claude Main, 03/12/2026, sau pha A)

Pha A của Codex (HANDOFF mục "WRITER_TASK_REVISION / BRIEF r2 / PHA A") kết luận: khai writer đúng chuẩn v3 phải đổi `.cvf/contracts/v3/control.schema.json` và `.cvf/rules/v3/ROUTING_POLICY.json`. Main đã kiểm: `$defs/owner_protocol` đóng (`additionalProperties: false`) và gắn P-CN1 (`operation` const `create_new`, vùng `working`/`output_new`, receipt `publish-v1`), nên đúng. Khai báo đó chỉ mô tả; checker v3 chưa kiểm thao tác ghi TASK.

**Operator quyết ngày 03/12: chưa sửa file ghim.** Thay đổi so với mục 3 và mục 5:

1. **Bỏ mục 3.3.** Không sửa file nào trong 11 file `CVF_MACHINE`, không thêm bộ ghim. Không thêm sidecar hay tài liệu nào tự xưng là khai báo v3.
2. **Grant tham chiếu tool bằng tên.** Tên tool đề xuất `task_revision_update` (grant v3 đã nhận trong `scope.tools`, theo probe pha A). Ghi trong `roles/README.md` (recipe) và README công cụ: quyền tối thiểu một grant phải có (đúng Main, đúng tool, đúng đường dẫn TASK, overwrite TASK, create_new journal/stage/backup của giao dịch, `delete_scope` OWN_STAGE_BACKUP_ONLY), và câu giới hạn: "writer này chưa được mô hình hóa trong policy v3; checker v3 không xác minh thao tác ghi TASK; an toàn dựa vào `expected_before`, transaction và backup của chính writer".
3. **Làm tiếp mục 3.1, 3.2, 3.4, 3.5** như thiết kế pha A: đúng TASK đã bind và SHA-256 bytes cũ; revision tăng đúng 1; chỉ đổi slot/assignment và lý do, giữ inputs/requirements/scope; transaction có backup, journal, recovery; từ chối link/junction và hash lệch; đọc lại sau ghi, đối chiếu RESULT cũ không còn MATCH; `host_stop` UNCONFIRMED. Ưu tiên mở rộng owner có sẵn (`tools/task_checkpoint.py` hoặc tương đương), không tạo tool trùng chức năng.
4. **Trạng thái kho cho lượt tiếp:** thay mục 5.3. Kho được phép có đúng hai thay đổi chưa commit: brief này (r3) và `.agent/HANDOFF.md` (mục pha A của Codex cùng dòng quyết định của Claude). Codex gộp hai thay đổi đó vào commit của mình, `git add` đúng đường dẫn; có thay đổi khác thì dừng và báo.
5. **Review:** giữ mức High (mục 5.2). **Còn lại sau lượt này** thêm: khai báo protocol trong policy v3 kèm checker kiểm thật thao tác ghi TASK (một lần đổi file ghim, khi giao riêng); bằng chứng R28 phải ghi giới hạn ở điểm 2.
