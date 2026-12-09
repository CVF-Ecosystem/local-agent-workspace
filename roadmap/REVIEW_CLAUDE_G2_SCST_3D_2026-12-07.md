# Review của Claude cho G2 của Cargo 3D: phát lại trình tự minh họa

**Ngày:** 07/12/2026.
**Theo:** `roadmap/ROADMAP_3D_VA_CAPABILITY_CHOT_2026-12-07.md` mục 2.
**Đối tượng review:** nhánh Cargo `codex/g2-sequence-playback` tại HEAD `7c8ccf5d69a4cc2c0096ed9eb49d134f3bd452fd`, gồm ba commit `fbfd98f`, `073e9a2` và `7c8ccf5`.

## Kết luận

**G2 ĐẠT.** G3 được mở theo WO. Các ghi chú N1–N4 bên dưới không chặn việc mở G3.

## Phần Claude đã tự kiểm lại

Claude không dựa vào báo cáo của Codex mà chạy lại trên đúng HEAD `7c8ccf5`:
- **Backend:** `pytest -q` cho 909 bài đạt.
- **Frontend:** `npm run build` đạt. Chỉ có cảnh báo kích thước chunk của three, đã có từ trước.
- **Trình duyệt:** `npm run test:e2e` cho 65/65 bài đạt, gồm 59 bài cũ và 6 bài G2.
- **Trạng thái kho sau khi chạy:** sạch, chỉ còn hai mục untracked vốn đã có từ trước.

Ngoài ba lệnh trên, Claude kiểm thêm:
- Diff không chạm `package.json`, lockfile hay `.cvf/`. Mã sản phẩm chỉ nằm trong `apps/frontend/src/`; bài kiểm nằm ở `tests/browser/g2.spec.ts`.
- Đánh giá trên dữ liệu thật của app: phương án demo (12 bó) và hai ca VINAFCO268 VR-SI và VR-SII (mỗi ca 12 bó) đều có 0 cảnh báo hình học, nên phần phát lại chạy được.
- Đã xem hai ảnh: bước 3/3 trong cảnh 3D trên desktop, và ca `SUPPORT_MISSING` ở 390 px đang dùng mặt bằng SVG kèm nút "Định vị TOP".

## Mã

- **`sequence.ts`.** Bó được sắp theo `layer, z, y, x, unit_id`, sau đó kiểm từng quan hệ đỡ. Gặp một trong các trường hợp sau thì dừng phát và nói rõ lý do:
  - bó đỡ chưa đặt;
  - đỡ trùng;
  - có vòng đỡ, hoặc thứ tự tầng sai;
  - cảnh báo bị cắt bớt;
  - có cảnh báo hình học.

  Đây là thứ tự xác định được và an toàn, đúng với D1.
- **`SequencePlayback.tsx`.**
  - Có đủ các nút: phát/tạm dừng, về đầu, bước trước, bước sau, xem toàn bộ, tốc độ 0.5×/1×/2×.
  - Giảm chuyển động lấy từ cài đặt hệ thống và cho người dùng ghi đè; khi bật thì tắt tự phát nhưng vẫn bước tay được.
  - Có `aria-live`. Timer được dọn đúng cách.
  - Danh sách cảnh báo giữ nguyên mã Cargo, có nút định vị hoặc chọn từng bó.
- **`Viewer.tsx`.** Trong cả 3D lẫn 2D, viewer chỉ vẽ các bó đã đến lượt. Khi định vị một bó vượt biên, khung SVG nới ra để bó đó vẫn hiện trong hình.

## Ghi chú (không chặn)

- **N1.** Hễ có cảnh báo hình học là cả phương án không phát lại được. Cách này thận trọng và hợp với D1. Tuy nhiên, khi chủ dự án sửa phương án và sinh cảnh báo, họ sẽ không xem được trình tự của phần hợp lệ. Có thể cải tiến sau, nếu chủ dự án thấy cần: phát phần hợp lệ và đánh dấu vùng bị chặn. Không thuộc G2.
- **N2.** Phát lại chỉ có cho bản đã lưu rồi mở lại, không có cho bản nháp đang sửa. Điều này đúng SPEC. Cần ghi vào hướng dẫn ở G4 để chủ dự án biết cách vào.
- **N3.** Trong ảnh desktop, panel bên phải đang chọn BASE trong khi bước hiện tại là TOP. Hai phần này không đồng bộ, nhưng chỉ là chuyện hiển thị.
- **N4.** Remote là `CVF-Ecosystem/Cargo_Stowage_Tool`. Ghi nhớ ngày 04/11 nói kho đã được chuyển sang private, còn WO nói đây là kho công khai. WO đã cấm push, nên trước lần push đầu tiên của đợt này cần kiểm lại chế độ hiển thị của kho.

## Trần công

Codex báo G2 dùng khoảng 18 phút trên trần 70. Phần còn lại cho G3 và G4 vẫn theo bản chốt.
