# Brief Codex: chuẩn bị K3 lô thật và gỡ lỗi test adopt

**10/12/2026 · Claude điều phối · BRIEF r1.** Owner tích hợp: Codex.

Claude đang chạy K2 lô thật theo `working/k2-attach-20261209/APPROVAL_PACKET.md`. Thứ tự: K2-A2 (13 file), rồi K2-B (11), rồi K2-NQ253 (1). Mỗi lô công bố xong, Claude ghi một dòng "ĐÃ CÔNG BỐ" vào mục "Chạy lô thật" của `working/k2-attach-20261209/RESULT.md`.

## 1. Đối chiếu mốc (quy tắc 10)

| Mốc | Đã đạt có bằng chứng | Lần giao này đóng | Còn lại sau lần giao |
|---|---|---|---|
| 4.3, K3 trên sổ thật | K3 trong cây chính (169 test thư viện OK); skill `source-library` 1.3 mô tả `kho://`, `repository-link`, `open` | Phân loại 35 file; kế hoạch trỏ sổ cho từng lô K2; xem trước `repository-link` trên bản sao sổ khi lô đã công bố; đo M2; hồ sơ duyệt | Áp `--apply` vào sổ thật (operator duyệt từng lô); cách ly và xóa bản trùng (operator duyệt từng lô); 5 file khác byte (operator chọn sau khi xem khác biệt); 101/110/74 (lô HOLD giữ lại) |
| 4.4, hồi quy V2 | 48 test `test_word_output.py`; 52 passed trong lượt hồi quy bị dừng | Xác định 4 lỗi `test_workflows.py::test_adopt_*` do V1/V2 hay do máy | Chạy lại đủ bộ hồi quy khi máy rảnh |

## 2. Việc A: chuẩn bị K3 lô thật

**Ranh giới:**
- Không ghi vào `D:\UNG DUNG AI\Dung_SATESCO` (project đó có phiên khác đang làm), kho `G:\` hay DB làm việc ttport.
- Mọi thử nghiệm chạy trên bản sao trong `working/codex-k3-lo-that/`.

1. **Phân loại.** Dùng `working/kho-absorb-20261209/35_files.csv` và các manifest `working/k2-attach-20261209/manifests/K2-A2.json`, `K2-B.json`, `K2-NQ253.json`.
   - Tính lại SHA-256 file local ở Dung_SATESCO (chỉ đọc), đối chiếu với `sha256` trong manifest.
   - Xếp từng file vào một nhóm:
     - trỏ được sau lô A2 (13);
     - trỏ được sau lô B (11);
     - trỏ được sau lô NQ253 (1);
     - lô HOLD không gắn: 101 và 110/VBHN-BXD, 74/VBHN-VPQH;
     - lớp A (5 file kho có `pdf` nhưng khác byte): "hai bản liên quan", không vào luồng dọn;
     - `.rtf`;
     - README.
   - Lệch với manifest thì DỪNG ở file đó và báo.
2. **Nối với sổ Dung_SATESCO.** Mở bản sao của `D:\UNG DUNG AI\Dung_SATESCO\references\_INDEX.xlsx` (chỉ đọc bản gốc) và tìm `ID` và revision của dòng ứng với từng file. Lập danh sách ánh xạ `"<ID>=kho://ttport-legal/<doc_id>/<kind>/<sha256>"` cho từng lô. Ghi rõ file không có dòng sổ, hoặc có nhiều dòng.
3. **Bản xem trước có ghi gì không.** Đọc mã `repository-link` (`tools/library_repository_link.py`, `tools/transaction.py`). Thử trên project giả để biết lệnh xem trước, không `--apply`, có tạo file nào không (khóa, journal, bản sao lưu, `.pyc`). Có tạo thì mọi lượt xem trước trên sổ thật phải chạy trên bản sao project.
4. **Xem trước theo lô.** Chỉ chạy sau khi `RESULT.md` của K2 có dòng "ĐÃ CÔNG BỐ" cho lô đó.
   - Chạy `python tools/library.py repository-link ... ` (không `--apply`) trên bản sao project Dung_SATESCO, có dòng khai báo kho trỏ `G:\My Drive\ttport-legal`.
   - Ghi `plan_token` và từng dòng kết quả.
   - Ghi riêng ba con số theo R2 §3 K3:
     - byte nhận diện được;
     - byte sẽ cách ly (chưa cách ly);
     - byte thu hồi thật (để trống, chưa xóa).
5. **M2.** Đo thời gian `check` và `find` trên bản sao project sau khi đã trỏ thử (trên bản sao) đủ lô A2. Nếu chậm (hơn khoảng 60 s mỗi lệnh, hoặc vượt giới hạn 600 s của bảng điều khiển) thì đề xuất cách sửa: chỉ băm khi mở, trích dẫn hoặc kiểm nội dung. Không sửa code trong lượt này.
6. **Hồ sơ duyệt.** Soạn `working/codex-k3-lo-that/APPROVAL_PACKET.md`. Với từng lô:
   - danh sách dòng sổ sẽ trỏ;
   - cách sao lưu sổ;
   - lệnh `--apply --expect-plan`;
   - kiểm sau khi áp;
   - kế hoạch cách ly (chuyển vào thư mục cách ly trong Dung_SATESCO, không xóa) và cách hoàn nguyên.

   Xóa hẳn là bước riêng, operator duyệt sau.

## 3. Việc B: 4 test `adopt` lỗi trong hồi quy V2

Bối cảnh: `working/v2-profile-20261209/RESULT.md`, mục Hồi quy.
- `test_workflows.py::test_adopt_*` có 4 lỗi; một test chạy riêng lỗi vì `adopt_project.py` quá 60 s.
- Lúc đó máy bận (việc dựng biểu mẫu của Dung_SATESCO, K3 test).

1. Chạy riêng từng test `test_adopt_*` trên cây chính, tiền cảnh. Ghi thời gian thực của `adopt_project.py` nếu đo được.
2. Chạy đúng các test đó trên checkout `working/codex-r2-k3/source`, là bản `b0db5ea` có K3 nhưng chưa có V1/V2. Chỉ chạy test, không sửa checkout.
3. Kết luận:
   - cả hai cùng lỗi hoặc cùng chậm: do môi trường, ghi thời gian;
   - chỉ cây chính lỗi: tìm nguyên nhân trong thay đổi chưa commit (`tools/check_output.py`, `tools/init_project.py`, `tools/task_checkpoint.py`, `tools/transaction.py`…) và báo file, dòng, ca lỗi.

   Không sửa `tools/check_output.py`, `tests/test_word_output.py` (Claude). Sửa ở file khác thì báo trước, không tự áp.

## 4. Chung

- Không commit. Không gọi API trả phí. Không đụng `MANIFEST.sha256`.
- Tiến độ: ghi từng bước vào `working/codex-k3-lo-that/RESULT.md`.
- Báo cáo: `roadmap/KET_QUA_CODEX_K3_CHUAN_BI_VA_ADOPT_2026-12-10.md`, có phần chưa kiểm và khối "Khai báo thực hiện".
- Nếu K2 chưa công bố lô nào khi Codex xong bước 1–3 và việc B: nộp báo cáo tạm, ghi rõ bước 4–6 đang chờ lô nào.
