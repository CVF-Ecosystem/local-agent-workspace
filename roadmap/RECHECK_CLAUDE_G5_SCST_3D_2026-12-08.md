# Claude kiểm lại G5 Cargo 3D sau sửa S1–S3

**Ngày:** 08/12/2026.
**Căn cứ:** review G5 của Claude, LAW `4b83a2b` (`roadmap/REVIEW_CLAUDE_G5_SCST_3D_2026-12-08.md`).
**Đối tượng:** nhánh Cargo `codex/g5-3d-view-controls`, HEAD `1cdbf2f7b1b433f0076bc4ff3ba69cdae89d8b71`. Các commit sửa nằm trong khoảng `6dc49f7..1cdbf2f`, gồm `6a8d306`, `95b8841`, `b22a36c` và `1cdbf2f`.

## Kết luận

**CHƯA FREEZE. Cần một lượt sửa nhỏ (S4–S6).**

- S1, S2, S3, N1 và N3 đã đạt. N2 đạt phần lớn.
- Bản sửa S1 lại gây ra một hồi quy trong file HTML offline khi xem bằng WebGL (S4). Sau khi người dùng chọn một bó, mọi bó khác chuyển sang xám, kể cả bó có lỗi Cargo hoặc cảnh báo. Trong file offline không có cách nào bỏ chọn.
- Kết quả là màu báo lỗi bị mất cho tới khi tải lại trang. Đây là thông tin an toàn, chủ dự án cần nhìn thấy.
- Lượt sửa này nhỏ và còn đủ trần công.

## Claude tự kiểm lại trên HEAD `1cdbf2f`

| Kiểm | Kết quả |
|---|---|
| Backend `pytest -q` (dữ liệu tạm) | 909 đạt, 0 trượt. |
| Frontend `npm run build` | Đạt. Vẫn có cảnh báo kích thước chunk như các lần trước. |
| Playwright toàn bộ | 70/71 đạt. Ca `sup03 S3-05 budget` quá giờ 180 giây, xem ghi chú N4. |
| Chạy lại `sup03` | Ca này đạt khi chạy riêng (43 giây). Chạy cả file theo đúng thứ tự thì 4/4 ca đạt, riêng ca budget mất 1,5 phút. Mã của ca này không đổi trong G5. |
| DB của chủ dự án | SHA-256 `7797da30…`, giống từng byte trước và sau lượt kiểm. |
| `OUTPUTS.sha256` | Khớp 8/8 file. |
| Quét `g5-real-download.html` (584.278 byte) | URL chỉ có hai namespace XHTML và SVG. Không có `localStorage`, `sessionStorage`, `indexedDB`, `cookie`, `fetch`, `XMLHttpRequest`, `WebSocket` hay `innerHTML`. |
| Ảnh bằng chứng | Bó đang chọn màu than, bó đỡ trực tiếp màu xanh lam, bó phía trên cần nhấc trước màu hồng, các bó khác màu xám. Đã thấy rõ trên app và file offline, ở cả WebGL và SVG. Bộ lọc hiện "Tầng 1 (sàn)" với 8/15 bó. |

## Review mã độc lập (Opus 5.5, effort medium, chỉ đọc)

Kết luận: **ĐẠT, kèm ghi chú**. Claude đã tự đọc lại mã để xác nhận các phát hiện S4, S5 và S6.

- **S2 đúng, không lệch số tầng.**
  - `layerLabel(0)` là "Tầng 1 (sàn)", còn layer k hiện "Đến tầng k+1".
  - Giá trị lưu bên trong vẫn đếm từ 0. "Tất cả" ứng với `null` ở cả hai viewer.
  - Phương án chỉ có một tầng thì không hiện bộ chọn.
- **Màu không trùng nhau.** Ba màu quan hệ và màu xám không trùng màu nào theo loại bó, lỗi hay cảnh báo.
- **N3 đã sửa.** Bộ lọc và số "Đang hiện" nằm trong `.viewer-controls`, cùng hàng với các nút góc nhìn.
- **N2 đã sửa phần chờ lặp.** `ids()` và `visible()` dùng `expect.poll`.
- **Phần còn đúng như trước:** tập bó cần nhấc trước, trục camera và cách SVG chỉ vẽ bó trên cùng của mỗi cột. Không có hồi quy.
- **File offline vẫn an toàn.** Mọi chữ gán bằng `textContent` hoặc `append(text)`.

## Sửa cần làm trước FREEZE

### S4. File offline WebGL mất màu lỗi và cảnh báo khi đang chọn một bó

Đây là hồi quy do S1 gây ra. Bản `6dc49f7` không có lỗi này.

- **Nguyên nhân:** `highlightFor` trả `"muted"` cho mọi bó không liên quan (`inspection.ts:106-110`). `draw()` của WebGL offline (`offline/viewer.ts:314-322`) dùng màu xám đó thay cho màu cảnh báo. WebGL offline không vẽ viền cảnh báo. Ba nơi hiển thị còn lại vẫn có viền, nên không bị ảnh hưởng:
  - SVG offline (`offline/viewer.ts:159`);
  - 3D trong app (`Scene.tsx:571-574`);
  - SVG trong app (`Viewer.tsx:275-277`).
- **Cách tái hiện:** mở file HTML tải về, chọn một bó bất kỳ. Các bó đỏ hoặc vàng chuyển sang xám. Chú giải vẫn ghi "Lỗi Cargo" và "Cảnh báo chỉ khối bao", nhưng không còn bó nào mang màu đó.
- **Cần làm:**
  1. Bó có lỗi hoặc cảnh báo vẫn giữ màu cảnh báo khi đang ở trạng thái làm mờ. Cũng có thể thêm viền cảnh báo cho WebGL offline. Chọn cách nào là quyền của Codex.
  2. Thêm cách bỏ chọn trong file offline, ví dụ nút "Bỏ chọn" hoặc phím Esc.
  3. Thêm một ca trình duyệt với phương án có bó lỗi hoặc cảnh báo. Chọn một bó khác, rồi kiểm rằng bó lỗi vẫn mang màu cảnh báo ở WebGL offline. Bỏ chọn xong thì mọi bó trở về màu gốc.

### S5. Không làm mờ khi quan hệ "Chưa xác định được"

- Khi `known` là false, tập bó đỡ và tập bó cần nhấc đều rỗng. Vì vậy mọi bó khác đều chuyển xám, dù màu quan hệ đã được bỏ đúng.
- Màu xám mang nghĩa "không liên quan". Khi chưa biết quan hệ đỡ, cách hiển thị này dễ khiến người đọc kết luận sai lúc cân nhắc nhấc bó nào.
- **Cần làm:** khi `!relations.known`, chỉ tô bó đang chọn, còn các bó khác giữ màu gốc. Ca S3 trên trình duyệt kiểm thêm điều này.

### S6. Ca S3 trên app 3D phải có mốc dương

- Phép kiểm "không có màu quan hệ" tại `g5.spec.ts:293` có thể đạt ngay lần đọc đầu, trước khi cảnh được tô lại. Khi đó phép kiểm không chứng minh được gì.
- **Cần làm:** trước phép kiểm âm, chờ mesh B02 có màu `#23212e`. Phép kiểm trên WebGL offline đã đúng, vì `draw()` chạy đồng bộ ngay khi bấm.

## Ghi chú, không chặn

- **G5-N4.** Ca `sup03 S3-05 budget` (60.000 instance) chạy chậm dần khi DB tạm tích thêm dữ liệu trong cùng lượt chạy. Khi máy tải nặng, ca này vượt trần 180 giây. Mã của ca này không đổi trong G5. Nên mở một hạng mục riêng để nới trần thời gian hoặc dùng DB riêng cho ca này. Không làm hạng mục đó trong G5.
- **G5-N5.** Trường hợp bó có hai bó đỡ mới chỉ được kiểm ở mức hàm. Nếu muốn có bằng chứng trực quan, có thể thêm ca trình duyệt cho thấy hai bó màu xanh.
- **G5-N6.** Trong app, ca bấm góc nhìn khi còn 0 bó hiện chỉ kiểm giá trị camera hữu hạn, chưa kiểm trục nhìn. File offline đã dùng `assertAxis`, đó là cách tốt hơn.
- **G5-N7.** Màu xám `#b9c1c5` trên nền `#eaf0ed` có độ tương phản khoảng 1,6:1. Nhìn ảnh vẫn phân biệt được, nhưng nhạt. Có thể chỉnh nếu chủ dự án thấy khó đọc.
- **G5-N8.** Phần bổ sung trong worker-return ghi "bản hiện hành" là `b22a36c`, còn commit bàn giao là `1cdbf2f`. Lệch này chấp nhận được, vì commit bằng chứng không thể tự ghi mã băm của chính nó. Lần bàn giao sau nên ghi commit mã cuối cùng cùng commit bàn giao.

## Trần công

- Codex báo đã dùng khoảng 46/150 phút, gồm 29 phút ban đầu và 17 phút sửa.
- Lượt kiểm lại này mất khoảng 30 phút, phần lớn là thời gian chạy hồi quy.
- Phần còn lại đủ cho S4–S6.

## Bước tiếp

1. Codex sửa S4–S6, chạy lại hồi quy đầy đủ, tạo lại file xuất và ảnh, rồi bàn giao.
2. Claude kiểm lại phần sửa S4–S6, gồm hồi quy, quét file offline và mã băm DB.
3. Nếu đạt, Codex tiếp nhận review vào Cargo và chuyển sang FREEZE.

Việc merge vào `main` và push lên remote PUBLIC chỉ làm khi chủ dự án quyết.
