# Brief Codex: sửa K3 sau review Opus

**09/12/2026 · Claude điều phối · BRIEF r1.** Nối tiếp [kết quả Codex R2 tiếp](KET_QUA_CODEX_R2_TIEP_2026-12-09.md) §4. Review độc lập: `working/codex-r2-tiep/REVIEW_OPUS_K3.md` (Opus, ACCEPT_WITH_FIXES). Đọc review trước khi sửa; số dòng dưới đây theo review, có thể lệch vài dòng.

## 1. Đối chiếu mốc (quy tắc 10)

| Mốc 4.3, luồng K3 | Trạng thái |
|---|---|
| Định danh (kho, doc_id, kind, sha256); lệch hash cùng (doc_id, kind) thì dừng | Đạt, có review |
| Kho chỉ đọc; tham chiếu không thoát gốc kho | Đạt, có review |
| Thông báo lệch hiện hash kỳ vọng và hash thực | **Chưa đạt**: thiếu ở `repository_revision_changed` và `repository_catalog_binding_mismatch` (M1). Lần giao này đóng. |
| Hỏng nhỏ L1–L5 | Lần giao này đóng |
| Hiệu năng băm trên Drive thật (M2) | **Hoãn**: đo trên lô K2 thật, không sửa bây giờ |
| K3 trên sổ thật, tích hợp vào cây chính, dọn bản trùng | Còn lại, chờ K2 thật và operator duyệt |

## 2. Việc sửa (chỉ trong checkout `working/codex-r2-k3/source`)

1. **M1.**
   - `tools/library_repository.py` khoảng dòng 134–135 và 158–159: trả `Reason('repository_revision_changed', ...)` mang cả hash kỳ vọng (theo sổ/locator) và hash kho đang ghi.
   - `tools/library.py` khoảng 669–670 (`repository_catalog_binding_mismatch`): làm tương tự.
   - `explain()` in đủ hai hash.
   - Thêm assertion trên chữ thông báo (gần `tests/test_library_repository.py:187`).
2. **L1.**
   - `tools/app_ui.html` khoảng 1351–1353: hiện `detail` (hai hash) mà API đã trả.
   - Chữ VI/EN đưa vào từ điển `D`, không viết cứng.
3. **L2.** Sai kích thước nhưng byte khớp (`library_repository.py` khoảng 161–163): đừng báo `repository_hash_mismatch` với hai hash giống nhau. Đặt mã riêng hoặc nêu rõ "kích thước ghi sổ lệch".
4. **L3.** Đọc dòng khai báo "Kho nguồn dùng chung" (`library_repository.py` khoảng 14, 86):
   - bỏ khoảng trắng đầu giá trị (`strip()`), để dạng `**Kho nguồn dùng chung:** ttport-legal tại …` vẫn nhận;
   - ghi chú đuôi như "(chỉ đọc)" không được biến thành `repository_offline`: tách ghi chú hoặc báo `repository_bad_declaration` cho đúng nghĩa.
5. **L4.** So hash không phân biệt hoa thường, cả ở `repository_revision_changed` và ở `open --sha256`.
6. **L5.** `library_audit.py:164` dùng `is_reference()` thay `startswith('kho://')`.
7. **Test thêm:** chữ thông báo của M1; gốc kho không tồn tại; DB hỏng hoặc sai schema; khai báo sai; lệch binding. Có thể dùng lại kịch bản thử của reviewer: `C:\Users\DELL\AppData\Local\Temp\claude\s\628553913230\scratchpad\k3_probe.py` (chỉ đọc để tham khảo).
8. **Dọn:** không đưa `debug.log` (log Chromium) vào bản vá.

**Không làm trong lần này:**
- M2 (đổi chỗ băm).
- L6 (khoảng hở giữa kiểm và mở file, có sẵn).
- L7 (import mới; ghi vào ghi chú tích hợp).

## 3. Ghi chú cho lúc tích hợp (chưa làm bây giờ)

Skill `source-library` (vi/en) trong cây chính, Claude sửa ở K1, mô tả tham chiếu dạng `ttport-legal / id <ID> / pdf / sha256 <hash>` và chỉ nói tới `intake`. Khi tích hợp K3, cần:

- thêm dạng `kho://` trong sổ và lệnh `repository-link`;
- đổi ví dụ `kind` theo thỏa thuận `pdf_<mã nguồn>` / `ocr_<mã nguồn>`.

Claude làm phần skill khi tích hợp. Codex chỉ cần liệt kê ở báo cáo câu chữ mà skill phải khớp.

## 4. Kiểm và giới hạn

- Chạy `python -X utf8 -B -m unittest tests.test_library_repository -v` và các file test thư viện bị đụng. Không bắt buộc chạy lại đủ 166 test nếu chỉ sửa trong phạm vi trên; nếu chạy thì chạy ngoài giờ máy bận.
- Không đụng kho G:\, Dung_SATESCO, cây chính hay git (không commit).
- Không gọi API trả phí.

## 5. Nộp

- Báo cáo: `roadmap/KET_QUA_CODEX_K3_SUA_SAU_REVIEW_2026-12-09.md`. Gồm từng mục M1, L1–L5 (sửa ở đâu, test nào), kết quả test, phần chưa kiểm, và khối "Khai báo thực hiện".
- Tiến độ: ghi từng bước vào `working/codex-r2-tiep/RESULT.md` dưới tiêu đề "K3 sửa sau review".
