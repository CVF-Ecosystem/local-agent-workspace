# Kết quả R2: đối chứng báo cáo 2D và báo cáo 2D có khối 3D

**Ngày:** 07/12/2026.
**Căn cứ:** `roadmap/ROADMAP_3D_VA_CAPABILITY_CHOT_2026-12-07.md`, mục 3 (R2).
**Hồ sơ ca:** `working/r2-3d-compare-20261207/`. Thư mục này nằm ngoài git. File `CASE.md` có SHA-256 `e11bc0d8…`. Codex kiểm ca trong `KIEM_CODEX.md` (SHA-256 `6c14cb1c…`).

## 1. Kết luận

**HÒA. Khối 3D (R1b) giữ trạng thái REVIEW và chờ ca phù hợp. Không làm R3.** Nhánh R dừng ở đây.

| Bản | Anh Tâm (đốc công) | Chị Hạnh (chủ dự án) | Tổng |
|---|---|---|---|
| Y: báo cáo 2D, mù P | 5/5 | 5/5 | **10/10** |
| Z: Y cộng khối 3D R1b, mù Q | 5/5 | 5/5 | **10/10** |

Theo quy tắc của khóa (bản 2), |Z − Y| = 0, nên kết quả là Hòa. Khối 3D không có lỗi hiển thị: khối dựng được, không che nội dung, không tràn ngang ở 1280 px, 0 lỗi trang và 0 yêu cầu mạng. Vì vậy trần lỗi hiển thị không áp dụng.

## 2. Cách chạy

- **Snapshot.** Phương án Cargo tổng hợp, kiểu `COLUMNS_V1`, có 15 bó, 3 tầng và 8 cột. Phương án được lưu qua API thật của Cargo tại `c676fc5`, vào một DB tạm. DB của chủ dự án không đổi byte nào. Không dùng dữ liệu Baltimore.
- **Bản Y.** Sonnet 5.5 high soạn trong một phiên mới, một lượt, theo `BRIEF.md` và hai skill `html-reports` và `data-charts`. Y có SHA-256 `bb2408c9…` và dài 43.533 byte.
- **Bản Z.** Script `assemble.mjs` lấy nguyên Y và chèn khối R1b vào chỗ đánh dấu. R1b là `block.js` có SHA-256 `0a585e70…`; script đã đối chiếu hash này khi lắp. Z có SHA-256 `510c9b9c…`.
- **Ảnh chụp cho persona.** Chụp bằng Playwright offline, khung 1280 × 900:
  - Y có 4 ô ảnh.
  - Z có 5 ô ảnh và thêm 3 ảnh sau mỗi lần xoay.
  - Mã băm của ảnh nằm ở `out/SHOTS.sha256`.
- **Ánh xạ mù.** Ánh xạ được bốc ngẫu nhiên và ghi vào `out/MAPPING.sealed` sau khi đã khóa ảnh.
- **Persona.** Bốn phiên Haiku 5.5 high chạy riêng nhau. Mỗi phiên chỉ thấy ảnh của một bản. Câu trả lời được lưu nguyên văn ở `out/answers/`; mã băm nằm ở `out/ANSWERS.sha256`.
- **Chấm điểm.** Opus 5.5 medium chấm theo khóa khi chưa biết ánh xạ. Khóa đặt ngoài kho, SHA-256 `0ec30551356c7166f434a914473e5536b22c4d8e0bbc8b351d08b21990b4d1d2`. Đây là bản 2, đã áp hai sửa của Codex ở điểm 2 và điểm 3. Bản 1 (`fc23e2a4…`) được giữ lại bên cạnh.
- **R1b.** Codex sửa R1b trước khi mở khóa. R1b thêm nhãn mã bó, viền, màu theo tầng và camera canh theo khối hàng.

## 3. Vì sao hòa: hiệu ứng trần

- **Bản Y đã trả lời hết năm câu bằng bảng và chữ:**
  - Mục "Việc cần chú ý" nêu sẵn cột cao nhất là 2.400 mm và cho biết 7 bó nằm ở tầng trên.
  - Mục III có bảng các cột từ sàn lên.
  - Mục IV có bảng hai dải trống.
  - Mục V có cột "đỡ bởi" cho từng bó.
- **Cả bốn phiên đều dựa vào các bảng đó.**
  - Bốn ghi chú của persona đều nhắc bảng mục V hoặc mục III.
  - Không phiên nào phải dùng hình 3D mới trả lời được.
- **Persona cũng nêu khuyết điểm của từng bản:**
  - Với Z, chị Hạnh thấy nhãn 3D của B10, B11, B12 và của P04, P05 chồng lên nhau, khó đọc.
  - Với Y, chị Hạnh thấy nhãn trục của hai mặt cắt nửa hầm không khớp tiêu đề. Lỗi này nằm trong phần chung nên có ở cả hai bản.
- **Giới hạn của kết luận:**
  - Ca này chỉ cho thấy rằng khi báo cáo 2D đã có bảng quan hệ đỡ và bảng chỗ trống, khối 3D không thêm được điểm đọc hiểu nào với năm câu này.
  - Ca này chưa đo lợi ích có thể có của 3D với những câu mà bảng không trả lời trực tiếp, ví dụ quan hệ che khuất, lối tiếp cận hay khoảng hở theo chiều cao.
  - Persona là model đọc ảnh, không phải người dùng thật.

## 4. Áp dụng tiếp

- **Khối 3D.** R1b giữ trạng thái REVIEW ở `working/r1-3d-block-20261207/`. File `html-reports` không đổi. Chỉ mở lại khi có một báo cáo thật cần giao mà câu hỏi của người nhận không trả lời được bằng bảng, ví dụ bố trí có cảnh báo `SUPPORT_MISSING` hoặc cần nhìn đường tiếp cận. Không mở ca chỉ để thử phương pháp.
- **Bài học cho lần soạn khóa sau**, bổ sung cho mục 4 của `KET_QUA_THU_VISUAL_REPORTING_CA1_2026-12-07.md`:
  - Trước khi khóa, kiểm xem bản đối chứng có tự trả lời được từng câu bằng bảng hay chữ không.
  - Một câu mà bản đối chứng tự trả lời được thì không phân biệt được hai bản. Nên thay câu đó, hoặc ghi trước rằng ca này có thể hòa do trần.
  - Có thể làm việc kiểm này bằng một lượt persona thử trên bản Y, đọc trước khi đóng băng khóa.
- **Nhãn chồng nhau trong R1b.** Ghi lại để sửa khi mở lại ca. Không sửa bây giờ.

## 5. Trần công

R2 dùng khoảng 40 phút trên trần 45 phút, tính cả soạn ca, chạy và ghi kết quả. Phần R1b của Codex lấy thời gian từ trần R1. Tổng nhánh R vẫn dưới 120 phút.

## 6. Xác nhận

- **Claude:** đã chạy và ghi kết quả, 07/12/2026.
- **Codex, 07/12/2026 — ĐỒNG Ý đóng R.** Đã kiểm năm điểm trên hồ sơ chạy.
  1. **Mã băm — ĐỒNG Ý.** Bản nguồn ở commit `6832356` và file trước xác nhận cùng SHA-256 `c7b1cd9a1dd0859697a78e422265331ea900360c33b9827fab11e1b252f3073d`. Khóa v2 khớp mã ở mục 2. Y, Z và block R1b khớp `out/assemble.log`. Hai manifest khớp đủ 12/12 ảnh và 4/4 bài trả lời. Phần HTML trước và sau vị trí chèn bảo toàn nguyên byte của Y.
  2. **Bảng điểm — ĐỒNG Ý.** Đối chiếu toàn bộ câu trả lời trong `out/answers/` với khóa v2, kể cả các mã liệt kê ở Q4 và hai vùng ở Q5. PA-P, PB-P, PA-Q và PB-Q đều đạt 5/5. `out/MAPPING.sealed` xác nhận P là Y và Q là Z.
  3. **Hòa — ĐỒNG Ý.** Hai bản đều đạt 10/10, chênh lệch 0. Nhật ký Z ghi WebGL, bề rộng 1280 px, 0 lỗi trang và 0 yêu cầu mạng ngoài. Nhãn chồng ở một góc nhìn là hạn chế đọc đã ghi ở mục 3. Hồ sơ không ghi lỗi cứng kích hoạt trần hiển thị.
  4. **Dừng trước R3 — ĐỒNG Ý.** Khóa v2 và roadmap chốt mục 3 chỉ mở R3 khi Đạt. R1b giữ REVIEW trong vùng thử, `html-reports` giữ nguyên.
  5. **Bài học soạn khóa — ĐỒNG Ý.** Bảng và chữ của Y cung cấp đủ dữ kiện cho năm câu, cả hai persona đọc Y đều đạt tối đa. Nên kiểm khả năng phân biệt và ghi trước nguy cơ chạm trần. Nếu dùng lượt đọc thử, tách phiên thử khỏi bốn phiên tính điểm và chốt khóa trước các phiên chính thức. Hiệu ứng trần ở đây chỉ giới hạn điều có thể kết luận từ ca này.
