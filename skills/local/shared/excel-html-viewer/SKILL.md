---
name: excel-html-viewer
description: >-
  Dựng một file HTML mở offline để đọc và trực quan hóa file Excel của người dùng (thẻ chỉ
  số, bộ lọc, biểu đồ, mục cần chú ý, tab kiểm tra dữ liệu). Dùng khi cần xem tương tác từ
  workbook; báo cáo dữ liệu cố định dùng html-reports, còn biểu đồ độc lập dùng
  data-charts. Kích hoạt khi người dùng nói: “dashboard đọc file Excel”, “xem số liệu trực
  quan từ Excel”, “công cụ HTML chạy offline”, “bảng điều hành đọc Excel”.
metadata:
  version: "1.5"
---

# Công cụ HTML đọc file Excel

Dùng khi người dùng muốn xem số liệu từ các file Excel mà không cài phần mềm và không đưa dữ liệu lên dịch vụ ngoài.
Kiến trúc thống nhất: **Excel là lớp nhập, HTML là lớp xem**; dữ liệu ở lại trình duyệt của người dùng. Dựng sổ nhập
thì xem `excel-workbooks`; biểu đồ xem `data-charts`; báo cáo từ dữ liệu có sẵn xem `html-reports`.

## Cách dựng

- Một file HTML duy nhất, CSS và JavaScript nhúng sẵn, không CDN. **Cấm** `<script src="http...">`, `<link href="http...">`, `fetch`, `XMLHttpRequest` và mọi tài nguyên mạng, kể cả phông chữ web (Google Fonts): người dùng mở file khi không có mạng. Bản "có CDN" và bản "offline" không được giao song song; chỉ giao bản offline. Giao xong tự kiểm: `grep -E 'src="https?:|href="https?:|fetch\(' file.html` phải trống (chuỗi `http://` trong tên miền XML của thư viện thì không tính). Đọc `.xlsx` cần thư viện đọc Excel (ví dụ bản mini của SheetJS)
  nhúng vào file; nhúng thì thay chuỗi `</script` trong thư viện bằng `<\/script`. Nhúng thẳng thành thẻ `<script>` thường (không cần mã hóa base64). Chỉ đọc CSV thì không cần thư viện.
- Không có thư viện và không có mạng để tải: nhúng `assets/xlsx-mini-reader.js` (đọc `.xlsx` không cần thư viện ngoài; cần trình duyệt có `DecompressionStream`,
  phạm vi hỗ trợ có giới hạn). Reader từ chối hệ ngày 1904 và cấu trúc sheet không hỗ trợ; không tuyên bố đọc được mọi .xlsx. Ngày hệ 1900 là serial cần đổi theo cột; công thức thiếu cache trả về trống. Cache không được tính lại hay xác minh bởi engine. Reader mới không tự cập nhật các HTML đã nhúng bản cũ. Nút xuất .xlsx vẫn cần thư viện ghi.
- Lời nhắc yêu cầu đọc `.xlsx` thì công cụ PHẢI đọc được `.xlsx`. Không để ô chọn file nhận `.xlsx` mà bên trong báo "chưa hỗ trợ"; không thể thì nói thẳng là chưa đáp ứng, đừng gọi là hoàn thành.
- Viết mã nguồn thành các file rời rồi dùng script build để ghép thư viện và dữ liệu mẫu; không sửa tay file lớn.
  Giữ mã nguồn dựng cạnh sản phẩm (hoặc nói người dùng sao lưu), vì thư mục làm việc tạm có thể mất.
- Không tin giá trị công thức lưu trong file (file tạo bằng openpyxl không có giá trị tính sẵn): tự tính lại từ dữ liệu gốc,
  bỏ qua ô công thức chưa có giá trị. Công cụ chỉ đọc, không ghi ngược vào file.

## Khi chia sẻ HTML có dữ liệu kèm theo

Khi giao công cụ tương tác, giao công cụ riêng và để người nhận tự nạp workbook được phép mở. Dùng `html-reports` cho báo cáo dữ liệu cố định. Nếu giao một bản trích,
xác nhận người nhận được phép xem từng trường, dòng, tiêu đề và siêu dữ liệu sẽ giao. Kiểm cả mã nguồn HTML đã tạo. Bản chia sẻ chỉ chứa dữ liệu
đã duyệt và không nhúng workbook nguồn, sheet ẩn, công thức, tên tệp nội bộ hoặc dữ liệu ngoài bản trích. Bản này không đọc, ghi hoặc khôi phục
dữ liệu từ bộ nhớ trình duyệt.

## Chịu được dữ liệu và tên gọi không chuẩn

Người dùng hay đổi tên sheet, gõ hoa thường lẫn lộn, có dấu hoặc không dấu, thừa khoảng trắng. Vì vậy:

1. Mọi so khớp chữ (tên sheet, tiêu đề cột, giá trị ô, mã) đi qua MỘT hàm chuẩn hóa: hạ chữ, bỏ dấu (NFD), đổi đ thành d,
   đổi các loại gạch ngang về một loại, gộp khoảng trắng kể cả NBSP, cắt hai đầu.
2. Không nhận sheet theo tên cố định: quét mọi sheet và chấm điểm theo số cột tiêu đề khớp; sheet nào đúng vai trò nào thì nhận
   vai trò đó, sheet thừa bỏ qua. Sau khi nạp hiển thị "Đã nhận sheet: vai trò → tên sheet" để người dùng kiểm tra.
3. Đọc cột theo tên tiêu đề: khớp chính xác trước, khớp đầu chuỗi sau; tự dò dòng tiêu đề trong khoảng 12 dòng đầu. Tên cột là điều kiện
   cố định duy nhất, nên dặn người dùng giữ tên cột.
4. Chuẩn hóa cả giá trị gõ tay trước khi so hoặc tra: mã ("gw 01" và "gw-01" cùng thành "GW01"), loại và trạng thái, cờ Có/Không, mã liên kết
   giữa hai sheet. Giá trị vẫn lạ sau chuẩn hóa thì báo cảnh báo, không bỏ qua lặng lẽ.
5. Ngày và số đọc được nhiều dạng (số serial Excel, `dd/mm/yyyy`, ISO, "1.234,5", "hh:mm"). Ghi số dòng Excel vào mỗi bản ghi để lỗi chỉ đúng dòng cần sửa.
6. **Ngày serial (hệ 1900 đã xác định)**: ô ngày thật của Excel đến dạng số (ví dụ `46296`). Đổi `serial → ngày` (mốc 1899-12-30; chỉ coi là ngày khi nằm trong khoảng hợp lý như 1990–2100 và cột là cột ngày) rồi hiển thị `dd/mm/yyyy`; không để số trần ra bảng. Kiểm ngày phải chạy cả cho serial lẫn chuỗi: chuỗi không có dấu `/` hoặc `-` vẫn phải thử đọc.
7. **Số âm và giá trị vô lý**: cột lượng, số lượng, tiền, giờ không được âm (trừ khi sổ quy định); số âm báo lỗi từng dòng kèm số dòng, không chỉ bắt chữ trong ô số. Báo thêm ô số chứa chữ, ô trống ở cột bắt buộc, trùng mã phiếu.
8. **Nhiều sheet**: quét mọi sheet, mỗi sheet dò dòng tiêu đề riêng (không chỉ sheet đầu, không giả định sheet đầu là bảng chính), đọc được nhiều bảng cùng lúc (ví dụ nhật ký cấp phát và danh mục phương tiện) và hiện "Đã nhận sheet: vai trò → tên sheet". Sheet hướng dẫn, sheet chỉ có công thức và sheet mẫu/mock không được tính vào số liệu. Số liệu của KPI lấy từ chính các bảng đã đọc: không để thẻ chỉ số luôn bằng 0 vì mã không đọc loại dữ liệu đó. Nếu tên đầu cột trong file thật khác cụm đã định (ví dụ "Lượng cấp (lít)" thay "Số lít"), chấp nhận cả hai; sau khi dựng, thử với sổ thật của người dùng và báo số dòng đọc được trên từng sheet, đọc ra 0 dòng thì chưa xong.

## Dữ liệu thiếu, lỗi, ngưỡng

- Cảnh báo ba cấp, hiển thị ở tab kiểm tra và khối "Việc cần chú ý": cả file (không tìm thấy bảng nào, nêu cần cột gì); từng bảng (thiếu cột nào,
  hậu quả gì); từng dòng (kèm số dòng). Chỉ cảnh báo từng dòng thì người dùng không đoán được nguyên nhân gốc.
- Ngưỡng lấy từ ô tham số trong sổ, cho nhập thử trên thanh lọc (không ghi ngược). Ô trống là "chưa quy định", hiện thông báo và không gắn cờ;
  ngưỡng đề xuất ghi rõ "chờ phê duyệt".
- Chống treo: không lặp theo khoảng thời gian vô hạn khi file rỗng hoặc chưa chọn kỳ.
- Dữ liệu mẫu nhúng sẵn (nếu sinh ngẫu nhiên thì dùng hạt giống cố định, có vài lỗi cố ý để minh họa kiểm tra), huy hiệu "Dữ liệu mẫu / File: tên-file"
  luôn hiện, và nút xuất file Excel mẫu đúng bố cục để thử vòng nhập rồi xem lại.

## Giao diện

Thẻ chỉ số bấm được, khối "Việc cần chú ý" ở đầu trang; bấm số hoặc cột mở bảng chi tiết có lọc, sắp xếp, xuất CSV (thêm BOM để Excel đọc đúng tiếng Việt);
chuyển biểu đồ và bảng số; giao diện sáng và tối; in hoặc lưu PDF; dùng được trên màn hình hẹp. Biểu đồ theo `data-charts`: màu trạng thái luôn kèm
biểu tượng và chữ, một trục, có chú giải và bảng số.

## Nhiều file, nhiều kỳ, nhớ lần nạp

- Mỗi kỳ một file Excel (`YYYY-MM_…xlsx` trong thư mục năm); tổng hợp nhiều kỳ ở công cụ HTML, không gộp bằng công thức liên file.
- Nạp: nút "Mở thư mục" (`<input type="file" webkitdirectory>`), "Mở file" (`multiple`) và kéo thả. Bỏ file tạm `~$…` của Excel.
  Đọc từng file, gắn tên file vào mỗi bản ghi, gộp lại rồi mới kiểm tra (trùng khóa GIỮA các file là lỗi, báo kèm tên hai file).
- Chọn kỳ nhanh Tháng / Quý / Năm và Từ ngày – Đến ngày; kỳ dài hơn một tháng thì thêm bảng tổng hợp theo tháng. Biểu đồ có
  giới hạn (ví dụ dòng thời gian ≤ 25 mục, xếp hạng 20 mục đầu) phải ghi chú khi bị cắt.
- Công cụ tương tác riêng mặc định giữ dữ liệu trong phiên đang mở. Chỉ bật nhớ và khôi phục lần nạp khi người dùng cho phép lưu rõ phạm vi dữ liệu,
  máy và thời hạn lưu. Chỉ lưu dữ liệu đã cắt gọn trong phạm vi đó. Nếu lưu hoặc đọc lại thất bại, báo rõ và vẫn cho nạp file. Hiện thời điểm dữ liệu
  được nạp trước đó và cho người dùng xóa dữ liệu công cụ đã lưu. Khi tắt chế độ nhớ hoặc hết quyền lưu, không đọc lại dữ liệu cũ và xóa bản lưu của công cụ.
  Công cụ không tự đọc lại Excel khi file đổi.
- Chống trùng bản ghi theo mã hoặc số hiệu: chuẩn hóa trước khi so (bỏ khoảng trắng, thống nhất hoa thường, NFC, thống nhất
  dấu gạch "-" và "–"), ví dụ "12/2024/nđ-cp" và "12/2024/NĐ-CP " là một.
- Khi người dùng đã dùng dữ liệu thật thì bỏ nút dữ liệu mẫu. Nếu chưa có dữ liệu được phép khôi phục, màn đầu là "Chưa có dữ liệu" kèm hướng dẫn nạp.
- Thông báo nạp chỉ ghi số file và số lỗi; không liệt kê tên từng file (rối khi nhiều file).

## Đối soát chéo giữa các bảng

Ô "để trống = như dòng trên" (mã chuyến, mã vụ việc…) là nguồn gán nhầm hay gặp. Khi bản ghi con có thời điểm và bản ghi cha có
khoảng thời gian: kiểm thời điểm con nằm trong [bắt đầu cha − dung sai; kết thúc cha + dung sai]; lệch thì báo lỗi kèm số dòng và
**gợi ý** bản ghi cha đang diễn ra lúc đó (chữ nhạt "gợi ý: …"). Thuộc tính lẽ ra khớp (ví dụ thiết bị không có trong danh sách của
bản ghi cha) thì báo cảnh báo, có ngoại lệ ghi rõ. Dùng cùng quy tắc với cột "Kiểm tra" trong sổ Excel; không tự sửa dữ liệu.

## Kiểm thử và giới hạn khi giao

Áp dụng `references/test-checklist.md` theo chức năng cần giao. Các mục về nạp workbook chỉ áp dụng cho công cụ đọc file. Mục 11 về khôi phục lần nạp
chỉ áp dụng khi đã cho phép và bật chế độ nhớ. Sau khi dùng dữ liệu thật, tải lại công cụ tương tác ở chế độ mặc định phải về màn "Chưa có dữ liệu".

Kiểm tĩnh mã nguồn, sau đó chạy file khi ngắt mạng trên trình duyệt đích. Đối chiếu dữ liệu, kiểm các chức năng cần giao và kiểm không có yêu cầu tài nguyên mạng.
Thiếu môi trường để chạy thì ghi "chưa chạy kiểm offline". Nếu chạy mà gặp lỗi, không hiển thị đúng dữ liệu hoặc thấy yêu cầu tài nguyên mạng thì ghi
"kiểm offline không đạt" kèm lỗi, rồi sửa và kiểm lại trước khi giao. Kiểm tĩnh không thay được lần chạy này.

Khi giao, nêu công cụ chỉ xem, cách nạp lại khi Excel thay đổi, công cụ có nhớ lần nạp gần nhất hay không và phần chưa thử, gồm trình duyệt hoặc Excel thật.
Kiểm kê và chuẩn hóa dữ liệu nhập trước khi dùng số liệu.
