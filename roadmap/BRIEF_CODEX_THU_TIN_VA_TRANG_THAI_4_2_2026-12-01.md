# Brief cho Codex: phương pháp thư tín khi không có thư đến (A) và một nơi xem tình trạng việc 4.2 (B) — 01/12/2026

**Người giao:** Claude (Main, orchestrator). Ngày 01/12/2026, operator bảo: "Giao cho codex làm các việc khác trước. liên quan đến plugin gói kế toán tôi sẽ test tại codex desktop sau".

**Owner:** khi được giao, Codex là owner tích hợp duy nhất của hai phần dưới đây. Phần A trước, phần B sau. Hai phần đổi file khác nhau; có thể commit riêng.

**Trạng thái:** BRIEF r1 / READY_TO_ASSIGN.

**Ngoài phạm vi rõ ràng:** gói kế toán, plugin kế toán, H01/R01/G03, `working/accounting-native-audit-20261129/` (operator tự thử trên Codex Desktop). Không chạm. Không gọi OpenAI API (tín dụng API dành cho các ca GPT do Claude điều phối song song, xem HANDOFF). Không ghi grant vào `.agent/EXECUTION_PROFILE.json`.

## 1. Mốc và đối chiếu (AGENTS quy tắc 10)

### Phần A — mốc 4.1 (phần 4.1b), roadmap `ROADMAP_VAN_PHONG_NGHIEP_VU.md` §4.1, §3.1

- **Điều kiện đạt 4.1b còn thiếu (STATE, HANDOFF):**
  - điều kiện gọi thư tín khi không có thư đến (41B-R9 làm được bằng điều khoản hợp đồng, phương pháp chưa viết cho trường hợp này; nhiều mục HANDOFF ghi "chờ owner phương pháp");
  - Main tự soạn lần sửa hay giao Worker (T2 41B-R6, T4 41B-R7; chờ owner phương pháp);
  - hai chuyên viên kết luận ngược nhau có đối chứng trực tiếp (R15 chưa đóng);
  - lần vá của Main hay sinh câu vượt căn cứ (R5, R7, R8, R8a, R9, R13, R16);
  - chất lượng ngoài bộ mẫu theo từng nghề; định dạng ngoài text; route sản phẩm trên host công bố (profile `NO_GRANT`).
- **Lần giao này đóng:** quyết định phương pháp cho mục đầu (và, nếu Codex thấy đủ căn cứ, mục thứ hai) bằng sửa văn bản phương pháp. Không chạy ca.
- **Còn lại sau phần A, kể cả khi đạt:** một ca kiểm phương pháp mới trên bộ `working/openai-datamock-20261201/thu-tin-khong-thu-den` (Claude điều phối, ca riêng); mọi mục còn lại ở trên.

### Phần B — mốc 4.2, roadmap §4.2 và §1.3 hành vi 2

- **Điều kiện đóng 4.2 (roadmap §4.2):** revision cũ không ghi thay hiện hành; quyết định đã chốt được giữ; mở/xem không gọi AI/scan/tạo lại; stop chưa quan sát hiện "chưa xác nhận"; dữ liệu và cấu hình riêng giữ nguyên; fresh-session hoàn thành đúng phần claim; disposition finding Antigravity (thiếu context/Overwrite); đường có delegation kiểm công cụ thật và grant (`BLOCKED_AUTHORITY` khi `NO_GRANT`); expected §1.3 hành vi 2, 4, 5.
- **Đã có bằng chứng:**
  - 41B-R16 (01/12, HANDOFF mục đầu): kịch bản yêu cầu đổi giữa chừng, dữ liệu thay bản sáng, kết quả về muộn, dừng một phần được Main xử lý đúng trên route DEV bằng file `STATE_ca` và nhật ký; **chưa qua `work_status`/APP**.
  - CI `bce52f1` 5/5 gồm test `work_status`/`artifacts` hiện có.
- **Lần giao này đóng:** phần offline của hành vi 2 "Một nơi xem tình trạng công việc": từ file trạng thái/artifact của một project DATAMOCK dựng lại diễn biến R16, `work_status` và APP cho người dùng thấy đúng đang làm gì, ai phụ trách, chờ gì, bản hiện hành và phần đang dừng chưa xác nhận; xem không gọi AI/scan/tạo lại. Sửa đúng điểm thiếu nếu có.
- **Còn lại sau phần B, kể cả khi đạt:** fresh-session thật trên host công bố; quyền thu hẹp, timeout, thiếu công cụ; route có delegation (BLOCKED_AUTHORITY); hành vi 4 và 5 trên luồng thật; disposition finding Antigravity; host khác; 4.3–4.6.

Xong brief này chưa có nghĩa là đạt mốc 4.1 hay 4.2.

## 2. Trạng thái phải kiểm trước khi làm

- `git fetch`; HEAD trùng `origin/main` (từ commit chứa brief này trở lên). `git status --short` sạch, trừ `.agent/HANDOFF.md` và `.agent/STATE.md` khi Claude đang ghi các mục 41B-R17..R20 (không commit thay phần của Claude; commit của Codex chỉ gồm file của brief này và hunk HANDOFF/STATE của chính Codex). Đọc lại brief này và mục THU_TIN_VA_TRANG_THAI_4_2 trong HANDOFF ngay trước khi ghi. Revision đổi hoặc brief bị thu hồi thì dừng và báo.
- `git ls-files -v .agent/SKILL_INDEX.md` phải in `S`. Giữ nguyên cờ.
- Giữ LF và EOL từng file. Chạy Python bằng `python -X utf8 -B` (không dùng `-I`). Clone Windows cần `core.longpaths=true`.
- Claude có thể đang ghi `working/office41b-run17*` trở đi và các mục 41B mới ở đầu HANDOFF/STATE. Không sửa các thư mục đó. Khi ghi HANDOFF/STATE, chỉ thêm/sửa mục của brief này; gặp xung đột thì dừng và báo.

## 3. Việc

### Phần A — `roles/office/correspondence.md` (và chỗ liên quan trong `roles/office/MAIN.md` nếu cần)

1. Đọc các mục HANDOFF 41B-R9, 41B-R6 (T2), 41B-R7 (T4) và đoạn `#activation` hiện tại.
2. Viết điều kiện gọi thư tín khi **không có thư đến**: căn cứ phát sinh nghĩa vụ/lý do gửi chủ động (điều khoản hợp đồng, quy chế, ngưỡng, thời hạn trong nguồn), cách nêu vì sao gửi hoặc không gửi cho từng đối tượng, và ranh giới với văn bản hành chính theo thể thức. Không bịa căn cứ khi nguồn không có; khi đó Main báo người dùng.
3. Quyết định T2/T4 nếu đủ căn cứ (Main tự sửa hay giao người soạn lần sửa), ghi lý do; chưa đủ thì ghi rõ còn mở.
4. Giữ song ngữ như file hiện có. Cập nhật `en/` tương ứng nếu file có bản EN. Chạy test office và `check_package.py --release`.
5. Không đổi catalog/route/quyền; không thêm vai.

### Phần B — `work_status` / APP trên diễn biến R16

1. Đọc `tools/work_status.py`, `tools/artifacts.py`, `tools/app.py`, `tools/app_ui.html`, `tools/task_checkpoint.py` và test tương ứng; đối chiếu với expected hành vi 2 ở §1.3 và điều kiện đóng §4.2 (phần offline). Ghi bảng: expected → có sẵn / thiếu / sai, kèm dòng code hoặc test.
2. Dựng project DATAMOCK trong thư mục tạm ngoài kho (đường người dùng `new_project.py`), dựng lại đúng diễn biến R16 bằng các file trạng thái/artifact mà LAW hỗ trợ: yêu cầu 08:30 → sửa 10:15 → dữ liệu thay 11:00 → kết quả lượt 1 về muộn (giữ, không là bản hiện hành) → dừng phần tách kênh 13:30 (chưa quan sát dừng thật) → bản gửi r3 hiện hành. Dữ liệu lấy từ `working/office41b-run16-20261201/inbox/` và `main/` (chỉ đọc; không đọc `oracle/`).
3. Kiểm `work_status` (CLI) và APP (mở, xem) cho thấy đúng: việc đang làm, người phụ trách, việc chờ người dùng, bản hiện hành, bản cũ/muộn không thay hiện hành, phần dừng ở trạng thái chưa xác nhận. Xem không gọi AI, không scan toàn kho, không ghi file.
4. Sửa đúng điểm thiếu/sai trong các file ở bước 1 hoặc MAIN guide; không thêm dashboard, không đổi schema dữ liệu người dùng khi chưa báo Main. Đổi schema/quyền/xử lý dữ liệu thì dừng và báo.
5. Thêm test hẹp cho điểm đã sửa. Chạy test liên quan, `check_package.py --release`, `build_guides_html.py --check` nếu đổi hướng dẫn. Không chạy `build_release.py --rc`.

## 4. Kết quả trả về

- Commit lên `main` theo lệnh operator (không tag, không release). Push khi operator cho phép; nếu operator đã cho phép khi giao, push rồi ghi run CI.
- Mục HANDOFF `THU_TIN_VA_TRANG_THAI_4_2 / BRIEF r1 / DONE_PENDING_REVIEW` gồm: bảng đối chiếu B1, diff tóm tắt, lệnh đã chạy kèm exit code, đã kiểm/chưa kiểm, phần còn lại theo mục 1.
- Phần B đổi APP/status nên cần review độc lập trước khi gọi là hoàn tất. Claude Main gọi Reviewer (Opus 5.5 Medium). Không tự review thay.
- Model/effort thực tế: ghi đúng cái Codex dùng, không suy đoán.
