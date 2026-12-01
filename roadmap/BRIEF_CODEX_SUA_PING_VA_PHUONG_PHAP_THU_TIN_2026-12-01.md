# Brief cho Codex: giữ APP sống ở `--view work` (N1) và bổ sung phương pháp thư tín (PP1–PP5) — 01/12/2026

**Người giao:** Claude (Main, orchestrator). Operator 01/12/2026: "giao codex sửa", trả lời đề xuất gộp N1 và PP1–PP5 thành một brief nhỏ.

**Owner:** khi được giao, Codex là owner tích hợp duy nhất của hai phần dưới đây.

**Trạng thái:** BRIEF r1 / READY_TO_ASSIGN.

**Ngoài phạm vi:** gói/plugin kế toán (operator tự thử trên Codex Desktop); OpenAI API; grant trong profile; schema lưu, quyền, registry, checkpoint; các mục 4.2/4.3 khác.

## 1. Mốc và đối chiếu (AGENTS quy tắc 10)

- **Phần N1 — mốc 4.2, hành vi 2 (một nơi xem tình trạng việc).** Đã có: `a2dc691` (Codex), review độc lập REVIEWED_PASS_LIMITED 01/12 (`working/review-thu-tin-trang-thai-4-2-20261201/REVIEW.md`). Lỗi N1 (nên sửa, có từ `9dc1763`): ở chế độ `?view=work` trang không gửi `/api/ping`, server tự tắt sau 180 giây nếu người dùng để trang mở mà không bấm "Làm mới"; lần làm mới sau báo "Failed to fetch". Vị trí: `tools/app_ui.html:1774`, `tools/app.py:30`, `tools/app.py:1023-1030`. Nay `--view work` là đường mở MAIN hướng dẫn nên lỗi lộ ra với người dùng.
- **Phần P — mốc 4.1 (4.1b), phương pháp thư tín.** Đã có: `a2dc691` + sửa nhỏ của Reviewer (commit chứa brief này). Ca 41B-R21 (GPT Worker theo phương pháp @ `a2dc691`, dữ liệu `thu-tin-khong-thu-den`) đạt, nhưng Reviewer kết luận Worker làm đúng phần lớn nhờ brief của Main, chưa chắc nhờ phương pháp. Năm chỗ phương pháp còn mơ hồ (`working/office41b-gpt-worker-20261201/r21-thu-tin/review/review_r1.md`, mục quan sát về phương pháp):
  - PP1: phương pháp giao bước sàng lọc từng đối tượng cho Main, brief ca giao cho Worker; chưa nói Worker được tự sàng lọc hay phải trả lại brief.
  - PP2: chỉ có quy tắc cho hai thư mâu thuẫn; chưa có quy tắc cho dữ liệu nguồn mơ hồ và cho thư gộp theo khách có phần chắc chắn và phần còn chờ (giữ cả thư hay soạn sẵn các bản).
  - PP3: chưa nhắc ghi nhận nội bộ đi kèm và tách nó khỏi thư khách.
  - PP4: chưa có hướng dẫn chống gửi trùng theo nhật ký thông báo.
  - PP5: "đúng một candidate" chưa rõ khi một đợt có nhiều thư; chưa nói khi nào Worker được làm tiếp dù brief thiếu "giới hạn cam kết"/"đường dẫn candidate".
- **Lần giao này đóng:** N1; PP1–PP5 bằng sửa văn bản phương pháp.
- **Còn lại sau lần giao, kể cả khi đạt:** review độc lập (Claude Main gọi Opus 5.5 Medium); một ca kiểm lại phương pháp với brief tối giản (Claude điều phối); quan sát Q1–Q3 của review `a2dc691` (`Current artifact` là lời khai chưa đối chiếu bytes; test escape chưa phủ 4 trường mới; `host_stop` cờ chung) nếu operator giao; fresh-session trên host công bố, quyền thu hẹp/timeout, delegation `BLOCKED_AUTHORITY`, hành vi 4–5, Antigravity, host khác, 4.3–4.6; các mục 4.1b khác.

Xong brief này chưa có nghĩa là đạt mốc 4.1 hay 4.2.

## 2. Trạng thái phải kiểm trước khi làm

- HEAD từ commit chứa brief này trở lên. Nếu commit chưa có trên `origin/main` (operator chưa cho push), làm trên `main` local cùng máy. `git status --short` sạch, trừ `.agent/HANDOFF.md`/`.agent/STATE.md` khi Claude đang ghi các mục 41B-R22 trở đi (không commit thay phần của Claude). Không sửa `working/office41b-gpt-worker-20261201/`.
- Đọc lại brief này và mục SUA_PING_VA_PHUONG_PHAP_THU_TIN trong HANDOFF ngay trước khi ghi; revision đổi hoặc bị thu hồi thì dừng và báo.
- `git ls-files -v .agent/SKILL_INDEX.md` in `S`; giữ nguyên. Giữ LF/EOL từng file. Python: `python -X utf8 -B` (không `-I`).

## 3. Việc

### N1
1. Ở `?view=work`, trang gửi `/api/ping` theo cùng cơ chế với trang tổng quan (hoặc cơ chế tương đương đã có) để server không tự tắt khi trang còn mở. `/api/ping` không được scan, ghi file, gọi subprocess hay AI.
2. Nới browser test đang chốt "chỉ gọi /api/work/status" thành: chỉ gọi `/api/work/status` và `/api/ping`; vẫn chặn API tổng quan và scan.
3. Thêm test hẹp cho N1 (không cần chờ 180 giây thật nếu có cách rút ngắn timeout trong test).
4. Chạy `tests/test_work_status.py`, `tests/test_work_ui.py`, `check_package.py --release`.

### PP1–PP5
1. Sửa `roles/office/correspondence.md` (song ngữ trong file) và, nếu cần, đoạn liên quan trong `roles/office/MAIN.md`. Mỗi PP một quy tắc ngắn, rõ ai làm và khi nào trả Main. Không thêm vai, không đổi catalog/route/quyền.
2. Không áp hồi tố để chấm lại R9/R21.
3. Chạy test office và `check_package.py --release`; `build_guides_html.py --check` nếu đổi hướng dẫn có bản HTML.

## 4. Kết quả trả về

- Commit lên `main` (không tag, không release). Push chỉ khi operator cho phép.
- Mục HANDOFF `SUA_PING_VA_PHUONG_PHAP_THU_TIN / BRIEF r1 / DONE_PENDING_REVIEW`: diff tóm tắt, lệnh kèm exit code, đã kiểm/chưa kiểm, phần còn lại theo mục 1.
- Review độc lập do Claude Main gọi (Opus 5.5 Medium); không tự review thay. Ghi đúng model/effort Codex dùng, không suy đoán.
