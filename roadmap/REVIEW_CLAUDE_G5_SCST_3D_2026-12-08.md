# Review của Claude cho G5, Cargo 3D: lọc tầng, quan hệ đỡ và góc nhìn chuẩn

**Ngày:** 08/12/2026.
**Căn cứ:** yêu cầu của chủ dự án ngày 07/12/2026 ("thêm 3 đề xuất đầu"), cùng prompt G5 mà Claude soạn và Codex nhận.
**Đối tượng:** nhánh Cargo `codex/g5-3d-view-controls`, HEAD `6dc49f7be5c6bf94500b49eb9c09280ce0099064`. Hai commit mã là `6f3a25d` và `e1b9228`.

## Kết luận

**G5 ĐẠT, kèm ba sửa nên làm (S1–S3) trước khi FREEZE.**
- Không có lỗi chặn.
- Chức năng đúng như yêu cầu.
- Ba sửa đều nhằm giúp người không kỹ thuật đọc đúng ngay lần đầu.

## Claude tự kiểm lại trên HEAD `6dc49f7`

| Kiểm | Kết quả |
|---|---|
| Backend `pytest -q` | 909 đạt, 0 trượt. |
| Frontend `npm run build` | Đạt. Chỉ có cảnh báo kích thước chunk như các lượt trước. |
| Playwright toàn bộ | 70/70 đạt trong 7,3 phút. Gồm 67 bài cũ và 3 bài mới của G5. |
| DB của chủ dự án | SHA-256 `7797da30…`. Giống nhau từng byte trước và sau lượt chạy. |
| `OUTPUTS.sha256` | Khớp 8/8 file. |
| Quét `g5-real-download.html` (583.827 byte) | URL chỉ có hai namespace XHTML và SVG. 0 `localStorage`, `sessionStorage`, `indexedDB`, `cookie`, `fetch`, `XMLHttpRequest`, `WebSocket`. 0 `innerHTML`. CSP ghim đúng hash của script duy nhất (`wJiShYaJ…`). |
| Phạm vi | Hai commit mã chỉ đụng `apps/frontend/src` và `tests/browser`. Không sửa backend, phụ thuộc hay lockfile. |

## Review mã độc lập (Opus 5.5, effort medium, chỉ đọc)

Kết luận: **ĐẠT, kèm ghi chú**.

- **Tập "bó phía trên cần nhấc trước" đúng.**
  - Đó là bao đóng bắc cầu theo `supported_by`. Có tập đã thăm, nên luôn dừng.
  - Mỗi cạnh phải đi lên tầng cao hơn hẳn, nên vòng lặp bị chặn từ đầu (`inspection.ts:43-89`).
  - Bó có nhiều bó đỡ được xử lý đúng.
  - Gặp một trong các trường hợp dưới đây thì kết quả ghi "Chưa xác định được" và không tô màu đoán:
    - một mã cảnh báo `SUPPORT_*` hoặc `LAYER_*`;
    - danh sách cảnh báo bị cắt;
    - ID trùng;
    - bó đỡ bị thiếu.
- **Lọc tầng đúng.**
  - Mẫu số là số bó đã đặt.
  - Những bó hiện ra là phần giao giữa bộ lọc tầng và các bước phát lại đã qua. Bài test kiểm cả hai chiều.
  - Mặt bằng SVG vẽ bó cao nhất còn thấy ở mỗi cột.
- **Camera đúng trục.**
  - "Nhìn đầu hầm" nhìn dọc trục X (chiều dài hầm). "Nhìn mạn" nhìn ngang.
  - Mọi góc nhìn canh theo phần hàng đang hiện. Khi không còn bó nào hiện thì canh theo hầm.
- **File offline vẫn an toàn.**
  - Plugin đóng gói và `vite.config.ts` không đổi.
  - Mọi chữ đều được gán bằng `textContent`.
- **Tiêu chí của prompt đều được kiểm** trên ba nơi: ứng dụng, file offline chạy WebGL và file offline chạy SVG. Các tiêu chí gồm: 8/15 bó ở tầng sàn; chọn P04 thì P05 là bó cần nhấc trước; chọn B03 thì B02 là bó đỡ; ba góc nhìn đúng trục; SVG theo đúng bộ lọc.

## Sửa nên làm trước FREEZE

- **S1. Màu tô dễ nhầm.** Xem ảnh `offline-webgl-desktop.png` và `app-desktop.png`.
  - Màu nâu của "bó phía trên cần nhấc trước" gần trùng màu mặc định của bó thép ống.
  - Màu "đang chọn" và màu "bó đỡ trực tiếp" là hai sắc xanh. Hai bó này lại nằm sát nhau trong cùng cột.
  - **Cần làm:** khi có bó đang chọn, làm mờ các bó không liên quan, ví dụ đổi sang xám hoặc tăng độ trong. Dùng ba màu tương phản rõ, không trùng màu theo loại bó, cho ba nhóm: đang chọn, đỡ trực tiếp, cần nhấc trước. Chú giải phải khớp màu. Áp dụng cho cả ứng dụng lẫn file offline, ở cả 3D và SVG.
- **S2. Cách đánh số tầng.**
  - Bộ lọc đếm từ 0, trong khi bảng báo cáo của Cargo đếm từ 1. Nhãn hiện phải giải thích "0 là sàn, tương ứng tầng 1 trong bảng".
  - **Cần làm:** hiện cho người dùng theo cùng cách đếm với bảng, ví dụ "Tầng 1 (sàn)", "Đến tầng 2", "Tất cả". Bên trong vẫn giữ `layer` đếm từ 0.
  - Sửa bài kiểm cho khớp. Ví dụ "Tầng 1 (sàn)" phải hiện 8/15 bó.
- **S3. Bài kiểm trên giao diện cho trường hợp "Chưa xác định được".**
  - Hiện trường hợp này chỉ có unit test kiểm.
  - **Cần làm:** thêm một ca trình duyệt có `SUPPORT_MISSING`, chạy trên cả ứng dụng lẫn file offline. Ca này kiểm hai điều: chữ "Chưa xác định được" hiện ra, và không bó nào bị tô màu quan hệ.

## Ghi chú, không chặn

- **G5-N1.** `sequence.ts:25-27` giờ dùng `supportGraph`. Vì vậy một bó đỡ nằm cùng tầng với bó nó đỡ sẽ bị từ chối, trong khi trước đây trường hợp này được chấp nhận nếu bó đỡ được sắp trước. Cách mới chặt hơn và đúng với chú thích trong mã. Codex cần ghi rõ trong WO rằng đây là chủ ý, kèm căn cứ là backend đã chặn trường hợp này ở phần kiểm cao độ đỡ. Nếu backend không chặn, cần chứng minh các snapshot đã lưu vẫn phát lại được.
- **G5-N2.** Một số trường hợp chưa có bài kiểm:
  - bó có hai bó đỡ;
  - bấm nút góc nhìn khi bộ lọc không còn bó nào hiện;
  - màu quan hệ trong SVG của file offline.
  Ngoài ra, `ids()` ở `g5.spec.ts:81, 83` chỉ đọc một lần chứ không chờ lặp, nên test có thể lúc đạt lúc không.
- **G5-N3.** Trong ứng dụng, ô "Lọc tầng" nằm ngoài khung điều khiển và có nhãn chữ nhỏ. Nên đặt chung hàng với các nút góc nhìn.

## Trần công

- Codex báo đã dùng khoảng 29/150 phút đến lúc bàn giao.
- Lượt review này mất khoảng 20 phút.
- Phần còn lại đủ cho S1–S3.

## Bước tiếp

1. Codex sửa S1–S3 và trả lời G5-N1.
2. Codex chạy lại toàn bộ hồi quy và bàn giao.
3. Claude kiểm lại.
4. Codex tiếp nhận review vào Cargo và chuyển sang FREEZE.

Việc merge vào `main` và push lên remote PUBLIC chỉ làm khi chủ dự án quyết.
