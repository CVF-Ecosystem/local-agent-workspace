# Claude kiểm lại G5 Cargo 3D lần 2, sau khi sửa S4–S6

**Ngày:** 08/12/2026.
**Căn cứ:** lần kiểm lại trước của Claude, LAW `7d9bf45` (`roadmap/RECHECK_CLAUDE_G5_SCST_3D_2026-12-08.md`). Lần đó ghi HOLD, cần sửa S4–S6.
**Đối tượng:** nhánh Cargo `codex/g5-3d-view-controls`, commit bàn giao `e56e962`. Commit mã cuối cùng là `52b82c015630cee145a4fe61135f1dfad5f2f412`. Commit mở lượt sửa là `31a15e2`.

## Kết luận

**G5 ĐẠT. Có thể FREEZE.**

- S4, S5 và S6 đều đã sửa đúng.
- Không có lỗi chặn mới.
- Việc merge vào `main`, nghiệm thu nghiệp vụ và push lên remote PUBLIC vẫn chỉ làm khi chủ dự án quyết.

## Claude tự kiểm lại trên HEAD `e56e962`

| Kiểm | Kết quả |
|---|---|
| Backend `pytest -q` (dữ liệu tạm) | 909 đạt, 0 trượt. |
| Frontend `npm run build` | Đạt. Vẫn còn cảnh báo kích thước chunk như các lượt trước. |
| Playwright toàn bộ | 72/72 đạt trong 5,7 phút. Lần này ca `sup03` budget cũng đạt. |
| DB của chủ dự án | SHA-256 `7797da30…`, giống từng byte trước và sau lượt kiểm. |
| `OUTPUTS.sha256` | Khớp 10/10 file: 3 HTML và 7 ảnh. |
| Quét `g5-real-download.html`, `invalid-support.html`, `unrelated-warning.html` | URL duy nhất là hai namespace XHTML và SVG. Không có `localStorage`, `sessionStorage`, `indexedDB`, `cookie`, `fetch`, `XMLHttpRequest`, `WebSocket` hay `innerHTML`. |
| Phạm vi mã | Chỉ sửa `offline/viewer.ts`, `viewer-3d/inspection.ts` và `tests/browser/g5.spec.ts`. Không đụng backend, dependency hay lockfile. |

## Đối chiếu từng điểm sửa

Claude tự đọc diff `1cdbf2f..e56e962`. Lượt này mã sửa nhỏ nên không gọi reviewer phụ.

- **S4 ĐẠT.**
  - Trong file offline xem bằng WebGL, bó bị làm mờ mà có lỗi hoặc cảnh báo khối bao vẫn giữ màu cảnh báo (`offline/viewer.ts`, nhánh `highlight === "muted" && warning`).
  - Đã thêm nút "Bỏ chọn". Nút nằm chung hàng với các nút góc nhìn và chỉ bấm được khi đang có bó được chọn.
  - Ca trình duyệt mới chạy trên file HTML tải thật, có bó B10 vượt biên (`OUT_OF_BOUNDS`):
    - chọn B02 thì B01 màu xanh, B03 màu hồng, B06 màu xám, còn B10 vẫn màu đỏ `#b9503e`;
    - bấm "Bỏ chọn" thì màu của cả 15 bó trở về đúng như trước khi chọn, và phần thông tin lựa chọn được ẩn đi.
- **S5 ĐẠT.**
  - `highlightFor` trả `null` khi `!relations.known`. Chỉ bó đang chọn được tô màu, các bó khác giữ màu loại hàng hoặc màu cảnh báo.
  - Ca kiểm đối chiếu màu thật trên bốn nơi: 3D và mặt bằng của ứng dụng, WebGL và SVG của file tải về.
- **S6 ĐẠT.** Ca kiểm chờ mesh B02 có màu `#23212e` rồi mới kiểm vắng màu quan hệ.
- **Thay đổi phụ:**
  - Thuộc tính chẩn đoán `data-unit-colors` của file offline chỉ được ghi khi URL có `?viewerDiagnostics=1`.
  - Thuộc tính này chỉ đọc `location.search`, không mở thêm đường truy cập mạng hay bộ nhớ trình duyệt.

## Ghi chú, không chặn

- **G5-N9.** Trong WebGL offline, nếu chính bó đỡ trực tiếp, bó cần nhấc trước hoặc bó đang chọn có cảnh báo, màu quan hệ vẫn đè màu cảnh báo.
  - Hành vi này đã có từ trước khi sửa S1. Cảnh báo vẫn hiện bằng chữ trong danh sách lỗi.
  - Nếu sau này cần, có thể thêm viền cảnh báo cho WebGL offline.
- **G5-N4** vẫn giữ nguyên. Ca `sup03` budget chạy chậm dần khi máy tải nặng; lượt này đạt. Việc này thuộc làn bảo trì riêng.
- **N5–N7** của lần kiểm trước vẫn chỉ là gợi ý:
  - ca trình duyệt có bó được hai bó đỡ;
  - ca kiểm trục nhìn của app khi còn 0 bó hiện;
  - màu xám còn nhạt.

## Trần công

- Codex báo đã dùng khoảng 54/150 phút.
- Lượt kiểm này của Claude mất khoảng 20 phút, phần lớn là thời gian chạy hồi quy.

## Bước tiếp

1. Codex tiếp nhận review này vào Cargo và chuyển G5 sang FREEZE.
2. Chủ dự án quyết ba việc: nghiệm thu nghiệp vụ, merge `codex/g5-3d-view-controls` vào `main`, và push lên remote PUBLIC.
