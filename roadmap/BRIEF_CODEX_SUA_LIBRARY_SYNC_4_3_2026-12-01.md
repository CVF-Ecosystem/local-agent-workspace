# Brief cho Codex: sửa `library.py sync` theo ca 41B-R26 (P1–P4, Q3, O1) — 01/12/2026

**Người giao:** Claude (Main, orchestrator). Operator 01/12/2026: "cho phép bạn toàn quyền", trả lời đề xuất "gọi Reviewer xác nhận trước, rồi giao Codex sửa P1–P3". Reviewer xác nhận cả P4 nên đưa P4 vào; thêm Q3, O1 vì nhỏ và cùng file.

**Owner:** khi được giao, Codex là owner tích hợp duy nhất.

**Trạng thái:** BRIEF r1 / READY_TO_ASSIGN.

**Ngoài phạm vi:** gói/plugin kế toán; OpenAI API; `.agent/EXECUTION_PROFILE.json` và grant (Claude đang làm riêng); importer/`content`/`source-event`/`intake` ngoài phần cần để dùng chung cơ chế token; đổi schema sổ `_INDEX.xlsx` (nếu bắt buộc phải đổi thì dừng và báo).

## 1. Mốc và đối chiếu (AGENTS quy tắc 10)

- **Mốc:** 4.3 (roadmap `ROADMAP_VAN_PHONG_NGHIEP_VU.md` §4.3). Điều kiện đóng: hash/nội dung/cấu trúc và quyền trước–sau đúng contract; một writer, từ chối trước ghi khi cần; nhập lặp không nhân bản; conflict/recovery không nhận bản stale; ID/revision/locator đúng; lỗi quyền/blocked/không đọc được không thành rỗng hoặc "đã xác minh"; review độc lập cho dữ liệu/source boundary trước nhận.
- **Đã có bằng chứng (ca 41B-R26, dữ liệu giả):** `working/office41b-run26-20261201/REPORT.md` (Worker Sonnet) và `REVIEW.md` (Reviewer Opus, REVIEWED_PASS_LIMITED, 0 chặn / 0 cần sửa / 4 nên sửa / 5 quan sát). Đạt: nhập lặp không nhân bản; trùng hash không gộp; revision + LAW history; công cụ không sửa nguồn; lỗi không thành "đã xác minh". Project tái hiện của Reviewer: `C:\Users\DELL\AppData\Local\Temp\r26-review\REV26`; script `...\scratchpad\r26_repro.py` (đường dẫn đủ trong REVIEW.md).
- **Lần giao này đóng:**
  - **P1:** `sync --apply` không buộc vào preview (`tools/library.py:886` gọi `library_sync.apply` không có `expected_preview`; API đã có `PreviewMismatch`). Sửa: preview CLI in token từ `preview_binding`; thêm `sync --apply --expect-plan TOKEN` truyền `expected_preview` như `content`/`intake`; next_actions trỏ lệnh có token. Quyết định và ghi rõ: `--apply` không token còn được không (giữ tương thích có cảnh báo, hay bắt buộc token) — chọn cách ít phá người dùng hiện có, nêu lý do.
  - **P2:** file nguồn không đọc được (khóa) làm `sync` thoát traceback (`tools/library_sync.py:190` → `:53`; `cmd_sync` chỉ bắt `SyncError`). Sửa: bắt `OSError` của `digest` trong `sources()` → `SyncError` nêu file và "chưa ghi gì"; không coi là MISSING; không ghi.
  - **P3:** file 0 byte ghi "Có toàn văn" = Có (`tools/library_sync.py:413`). Sửa: dòng mới 0 byte để trống "Có toàn văn" như importer, có notice ở preview; `check --content-audit` cảnh báo nguồn 0 byte.
  - **P4:** apply thường trước rename làm ID cũ mồ côi; output sau apply in lại lệnh `--rename` đã vô hiệu (`library_sync.py:373-376`, `library.py:930-934`). Sửa: preview có ứng viên rename thì nêu `--rename` trước và cảnh báo apply thường sẽ cấp ID mới; sau apply không in lại lệnh đã vô hiệu; README ghi đường khôi phục (Reviewer xác nhận: chuyển file sang tên thứ ba rồi `--rename` ID cũ).
  - **Q3:** `stats` đếm "có toàn văn" theo ô (`library.py:862`), dòng MISSING bị đếm là có; dùng cùng điều kiện với `find`.
  - **O1:** `sync --help` thoát 1 vì `--help` bị coi là query (`library.py:883-885`); in trợ giúp, exit 0.
- **Còn lại sau lần giao, kể cả khi đạt:** review độc lập (Claude Main gọi Opus 5.5 Medium); chạy lại ca R26 rút gọn trên bản sửa; Q1, Q2, Q4 (quan sát); kill giữa lúc ghi, hai process đồng thời, Excel mở sổ, x14, symlink, ACL từ chối đọc, `--lang en`, UI bảng điều khiển; `content`/`source-event`/`intake`; nguồn ngoài local; mọi điều kiện 4.3 khác; 4.1b, 4.2, 4.4–4.6.

Xong brief này chưa có nghĩa là đạt mốc 4.3.

## 2. Trạng thái phải kiểm trước khi làm

- `git fetch`; HEAD trùng `origin/main` (từ commit chứa brief này trở lên). `git status --short` sạch, trừ `.agent/HANDOFF.md`/`.agent/STATE.md` khi Claude đang ghi mục grant hoặc ca mới (không commit thay phần của Claude). Không sửa `working/office-route-grant-20261201/` hay `.agent/EXECUTION_PROFILE.json`.
- Đọc lại brief này và mục SUA_LIBRARY_SYNC_4_3 trong HANDOFF ngay trước khi ghi.
- `git ls-files -v .agent/SKILL_INDEX.md` in `S`; giữ nguyên. Giữ LF/EOL từng file. Python: `python -X utf8 -B` (không `-I`).

## 3. Việc

1. Đọc `REPORT.md`, `REVIEW.md` của R26; `tools/library.py`, `tools/library_sync.py`, phần library trong `tools/README.md`, test liên quan (`tests/` tìm `library_sync`, `library`).
2. Sửa theo mục 1, mỗi điểm một test hẹp (P2 có thể giả lập `OSError` thay cho khóa thật; vẫn nên thử khóa thật trên Windows nếu làm được an toàn).
3. Cập nhật `tools/README.md` (VI/EN nếu có cặp) và skill `skills/local/shared/source-library/SKILL.md` nếu hướng dẫn lệnh đổi; `build_guides_html.py --check` nếu đổi hướng dẫn có HTML.
4. Chạy test library liên quan, `check_package.py --release`. Không chạy `build_release.py --rc`.
5. Chạy lại bước 5–8 của R26 trên project thử mới (ngoài kho) với bản sửa; ghi kết quả.

## 4. Kết quả trả về

- Commit và push lên `main` (không tag, không release).
- Mục HANDOFF `SUA_LIBRARY_SYNC_4_3 / BRIEF r1 / DONE_PENDING_REVIEW`: diff tóm tắt, quyết định ở P1 kèm lý do, lệnh kèm exit, kết quả chạy lại R26, đã kiểm/chưa kiểm, phần còn lại theo mục 1.
- Thay đổi chạm xử lý dữ liệu nguồn nên cần review độc lập (Claude Main gọi Opus 5.5 Medium) trước khi gọi là xong. Ghi đúng model/effort Codex dùng, không suy đoán.
