# Bài học từ mảng 3D Cargo (G1–G6): danh sách ứng viên hấp thụ lên CVF

**Ngày:** 09/12/2026.
**Người viết:** Claude, orchestrator và reviewer.
**Căn cứ:** chủ dự án đồng ý ngày 09/12/2026. Mảng 3D Cargo park sau G6. Hiện mảng này chỉ dùng làm use case thử 3D visual cho LAW.
**Trạng thái:** đây là ghi chú LAW, **chưa phải chuẩn CVF**. Không trích file này làm nguồn chuẩn CVF.

## Vì sao chưa hấp thụ bây giờ

- Ngày 07/12/2026, chủ dự án quyết định chưa mở mảng visual trong CVF.
- Lần so sánh R2 cho điểm hòa: Y 10/10, Z 10/10. Chưa đo được giá trị của 3D trong báo cáo.
- Mới có một nơi dùng là Cargo_Stowage_Tool. Chuẩn hóa từ một trường hợp thì dễ thành luật riêng của dự án đó.

## Khi nào xét lại

Xét lại khi có **một trong hai** điều sau:

1. Một dự án thứ hai cũng cần xuất HTML offline, xuất 3D hoặc bộ ảnh báo cáo.
2. Cargo được dùng thật với phương án thật, và bộ ảnh báo cáo cho thấy giá trị rõ, ví dụ được đưa vào báo cáo dự án.

Khi xét lại, mỗi bài học phải được đối chiếu với chuẩn CVF đang có trước khi đề xuất. Mục nào CVF đã có thì bỏ, không thêm luật trùng.

## Danh sách ứng viên

| # | Bài học | Nguồn | Hướng hấp thụ khi đủ điều kiện |
|---|---|---|---|
| 1 | **File HTML tự chứa để gửi đi.** Một script thực thi duy nhất, ghim bằng hash trong CSP. Dữ liệu đặt trong khối `application/json` để không chạy. Đi kèm `img-src data:` và `connect-src 'none'`. Có 0 lời gọi mạng, 0 lần ghi bộ nhớ trình duyệt, 0 `innerHTML`. Giữ nguyên văn giấy phép của thư viện nhúng. Có trần dung lượng. Mỗi lần bàn giao đều có máy quét kiểm các điều trên. | G1–G6, các review G3, G4, G6 | Một checklist hoặc checker cho mọi sản phẩm xuất HTML để gửi cho người ngoài. |
| 2 | **Phép kiểm "không có X" phải có mốc dương trước.** Đọc trạng thái cảnh bằng cơ chế chờ (`expect.poll`), không đọc một lần. Nếu không, bài kiểm đạt ngay cả khi tính năng hỏng. | Recheck G5 (S6), review G6 | Thêm vào hướng dẫn viết bài kiểm giao diện. |
| 3 | **Màu cảnh báo phải được kiểm ở mọi chế độ và mọi renderer.** Lớp trình bày mới, như làm mờ, tô theo thuộc tính hay ảnh ghép, rất dễ che mất cảnh báo. Lỗi này lặp lại ở G5-S4, G6-S1 và G6-S5. Ma trận kiểm là: chế độ × renderer × có hoặc không có lựa chọn. | Recheck G5, review G6 | Một quy tắc review: tính năng trình bày nào đụng tới màu thì phải nộp ma trận đó. |
| 4 | **Ảnh báo cáo phải tự nói nó đang chụp gì.** Đầu ảnh phải ghi cách tô, bộ lọc và bước phát lại nếu chưa phải toàn bộ phương án. Chú giải chỉ liệt kê màu thật sự có trong ảnh. Reviewer phải **xem ảnh thật**, vì G6-S1 và G6-S2 chỉ lộ ra khi xem ảnh, mọi bài kiểm vẫn xanh. | Review G6 | Quy tắc: review sản phẩm hình ảnh phải gồm bước xem ảnh đầu ra, không chỉ đọc kết quả test. |
| 5 | **Bằng chứng trên remote công khai chỉ dùng dữ liệu tổng hợp.** Mỗi fixture có SHA-256. Fixture phải đủ đa dạng cho tính năng đang kiểm; ví dụ fixture 15 bó của G5 không đủ nhóm Excel và khối lượng cho G6. | Brief G6, G2–G6 | Bổ sung vào quy tắc bằng chứng khi repo công khai. |
| 6 | **Reviewer AI thường dẫn sai số dòng.** Họ hay lấy vị trí trong diff thay cho dòng thật trong file. Phải grep lại trước khi đưa số dòng vào biên bản, và ghi rõ trong prompt rằng phải dùng dòng thật. | Recheck G5, review G6 | Thêm vào mẫu prompt reviewer. |
| 7 | **Một quy tắc chung cho mọi nơi hiển thị.** Ứng dụng và file offline từng dùng hai quy tắc khung khác nhau (G6-S2), và hai thẻ thông tin ghi khác nhau (G6-S3). Thay đổi trình bày nào có từ hai nơi hiển thị trở lên thì phải có bài kiểm so sánh trực tiếp giữa các nơi. | Review G6 | Quy tắc kiểm cho sản phẩm có nhiều nơi hiển thị. |

## Không đưa vào danh sách

- **Bảng màu cụ thể, thang khối lượng và bố cục ảnh 2 × 2.** Đây là lựa chọn riêng của Cargo, không phải bài học chung.
- **Mã three.js, raycast và throttle hover.** Đây là chi tiết thực thi, nằm trong mã Cargo là đủ.

## Giới hạn của ghi chú

Ghi chú này không đổi CVF, không tạo quy tắc mới và không mở mảng visual. Nó chỉ giữ danh sách để lần xét lại không phải dò lại từng biên bản G1–G6.
