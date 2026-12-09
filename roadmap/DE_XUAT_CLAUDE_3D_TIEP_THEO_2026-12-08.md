# Đề xuất của Claude: các bước 3D tiếp theo cho Cargo

**Ngày:** 08/12/2026.
**Trạng thái:** đề xuất. Chủ dự án chọn mục nào thì mới làm mục đó.
**Nền:** G1–G5 đã gộp vào `main` của Cargo tại `12aeb34`. Hiện đã có:
- phát lại trình tự xếp hàng;
- file HTML offline;
- lọc tầng;
- quan hệ đỡ và danh sách bó cần nhấc trước;
- các góc nhìn trên, mạn, đầu hầm và vừa khung;
- ba cách nhìn hàng: khối bao, giản lược, chi tiết;
- một nút "Chụp ảnh 3D" trong trang báo cáo.

## Cách đánh giá

| Tiêu chí | Ý nghĩa |
|---|---|
| Giá trị | Mức giúp người dùng đọc phương án đúng và nhanh, và mức giúp trình bày báo cáo dự án. |
| Công | S: dưới khoảng 90 phút, M: 90–180 phút, L: trên 180 phút, tính cho Codex làm cả SPEC, BUILD và kiểm. |
| Rủi ro | Chỉ sửa giao diện thì rủi ro thấp. Đụng backend, dữ liệu hoặc dependency thì rủi ro cao hơn. |

Mọi mục đều phải áp dụng cho cả ứng dụng lẫn file HTML offline. File offline phải giữ các ràng buộc cũ: CSP có hash, không truy cập mạng, không ghi vào bộ nhớ trình duyệt, dung lượng tối đa 5 MB.

## Nhóm 1: nên làm trước (chỉ sửa giao diện, giá trị cao)

| # | Đề xuất | Người dùng được gì | Công | Rủi ro |
|---|---|---|---|---|
| 1 | **Tô màu theo thuộc tính.** Một ô chọn "Tô theo" với bốn cách: loại hàng (như hiện nay), khối lượng (thang màu nhạt đến đậm), thứ tự xếp (bước sớm đến muộn) và nhóm nguồn Excel. Chú giải đổi theo lựa chọn. | Nhìn một lần là biết bó nặng nằm ở đâu, nhóm nào xếp trước, và từng dòng Excel đã vào hầm ở chỗ nào. Ảnh đưa vào báo cáo dự án cũng có nhiều nội dung hơn. | M | Thấp. Phải giữ quy tắc màu của G5: màu lỗi và cảnh báo luôn thắng. |
| 2 | **Thẻ thông tin khi rê chuột hoặc chạm.** Thẻ hiện mã bó, tên, khối lượng, kích thước, tầng (đếm từ 1), bó đỡ và cảnh báo nếu có. | Không phải bấm chọn rồi mở bảng mới đọc được thông tin một bó. Trên điện thoại thì chạm để hiện thẻ. | S | Thấp. Chữ phải gán bằng `textContent`. |
| 3 | **Bộ ảnh chuẩn cho báo cáo.** Mở rộng nút "Chụp ảnh 3D" thành một lần bấm chụp đủ bốn ảnh: trên, mạn, đầu hầm và ảnh bó đang chọn. Mỗi ảnh có chú giải, tên phương án và thời điểm chụp. File offline cũng có nút tải ảnh PNG, tạo ngay trong máy, không gửi đi đâu. | Có ngay bộ ảnh đồng nhất để dán vào báo cáo LAW hoặc gửi khách. Đây đúng là phần "trình bày tốt cho báo cáo" mà chủ dự án coi là giá trị lớn. | M | Thấp đến vừa. Tải PNG trong file offline phải giữ CSP và không mở đường mạng. |

**Claude khuyên:** gom 1, 2 và 3 thành một đợt **G6** với trần khoảng 180 phút. Cả ba chỉ sửa giao diện, không cần dependency mới, và dùng lại khung kiểm của G5.

## Nhóm 2: làm sau nếu Nhóm 1 được dùng thật

| # | Đề xuất | Người dùng được gì | Công | Rủi ro |
|---|---|---|---|---|
| 4 | **Mặt cắt.** Kéo một mặt phẳng cắt dọc hoặc ngang hầm để thấy các bó ở giữa chồng hàng. Lọc tầng hiện chỉ cắt theo chiều cao. | Xem được cột giữa và chỗ tiếp giáp vách mà không cần xoay camera nhiều. | M | Vừa. Phải kiểm cả hai renderer; mặt bằng SVG dùng cách hiển thị tương đương. |
| 5 | **Kích thước và khoảng trống.** Hiện kích thước hầm, chiều cao chồng cao nhất, khoảng trống còn lại tới nóc hầm và tới từng vách. Có thể thêm thước đo giữa hai điểm. | Trả lời nhanh câu "còn chỗ không, còn bao nhiêu". | M | Vừa. Số liệu phải lấy từ hình học đã kiểm của backend, không tự tính lại theo cách khác. |
| 6 | **Bảng tổng theo tầng và theo vùng.** Hiện tổng khối lượng và số bó của mỗi tầng và mỗi nửa hầm (trước/sau, trái/phải) cạnh khung 3D. | Thấy hàng nặng có dồn về một phía hay không. | S–M | Vừa. Bảng phải ghi rõ "chỉ là tổng, chưa phải kiểm tải sàn hay cân bằng". Như vậy mới không trái với dòng miễn trừ hiện có. |

## Nhóm 3: cần quyết định riêng vì đụng dữ liệu hoặc tốn công lớn

| # | Đề xuất | Vì sao chưa nên làm ngay | Công |
|---|---|---|---|
| 7 | **So sánh 3D hai phương án.** Tô bó thêm, bớt, đổi chỗ giữa phương án A và B. Hiện so sánh chỉ có ở dạng bảng. | Cần ghép phần so sánh với viewer và có thêm chế độ hai cảnh. Chỉ nên làm khi chủ dự án hay phải so phương án. | L |
| 8 | **Tô theo cảng dỡ hoặc chủ hàng, và cảnh báo xếp đè.** Ví dụ hàng dỡ sau mà nằm đè lên hàng dỡ trước. | Dữ liệu Cargo hiện chưa có trường cảng dỡ hay chủ hàng. Phải sửa mô hình dữ liệu, backend, file nhập Excel và báo cáo, nên cần chủ dự án quyết như một tính năng nghiệp vụ mới. | L |
| 9 | **Xuất video hoặc GIF trình tự xếp.** | Có thể cần thư viện mới hoặc xử lý nặng. Giá trị trình bày có, nhưng ảnh chuẩn ở mục 3 đã đáp ứng phần lớn. | L |

## Không đề xuất

- **Kiểm tải sàn, cân bằng, chằng buộc hoặc ổn định trong 3D.** Đây là tính toán kỹ thuật cần dữ liệu và trách nhiệm riêng. 3D chỉ nên hiển thị kết quả đã có, không tự kết luận an toàn.

## Bước tiếp

1. Chủ dự án chọn mục, ví dụ "làm G6 gồm 1, 2, 3" hoặc chọn mục khác.
2. Claude soạn prompt G6 cho Codex.
3. Codex viết SPEC và WO rồi làm.
4. Claude review một lần ở cuối, như G5.
