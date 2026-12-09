# Bàn giao Codex Main · K3, S và H1

Theo [brief Codex](BRIEF_CODEX_R2_K3_S_H1_2026-12-09.md) và [roadmap R2](ROADMAP_HOP_NHAT_NGUON_OPC_VBHC_R2_2026-12-09.md). Kết quả dưới đây thuộc phạm vi mock. Các đường dẫn working là bằng chứng trên máy bảo trì.

## K2 và K3

[Quyết định định danh gửi Claude](CHOT_DINH_DANH_K2_K3_CODEX_2026-12-09.md): tên kho logic, doc_id, kind, SHA-256. PDF chính thức có lớp chữ dùng pdf_<mã nguồn>; phân biệt với bản tự OCR. Checkout độc lập [working/codex-r2-k3/source](../working/codex-r2-k3/source) từ b0db5ea. Phần thử dùng SQLite và sổ project giả. Locator của kho được lưu trong cột đường dẫn; khi mở, kiểm gốc được khai báo, bản có verdict dat, đường dẫn thuộc goc, kích thước và byte hash. Lệnh repository-link xem trước token trước khi đổi sổ theo lô. Đổi nơi lưu cùng byte giữ ID và revision.

**Nghiệm thu K3 trên kho giả.** [Bảy ca chuyên biệt](../working/codex-r2-k3/k3-tests.log) đều đạt. Đã thử find/check/sync/intake, mở trích dẫn hiện hành sau đổi nơi lưu, sổ cũ, kho offline, nhiều gốc, hash sai, ngắt giữa lô rồi rollback và chạy lại. Reviewer chạy riêng ca APP có hai tiền tố references và xác nhận mở đúng file. Phạm vi phục hồi đã kiểm là rollback → xem trước lại → apply; lệnh resume giao dịch chung không tái kiểm bản nguồn ngoài. Không áp bản thử vào sổ thật. Mã và test chỉ nằm trong checkout riêng.

Reviewer Sol 6.2 High nghiệm thu có giới hạn. Trong lượt kiểm rộng 159 test, 3 test được bỏ qua và 15 test gặp lỗi do bộ dựng project tạm thiếu module mới. Sau khi bổ sung module vào ba file test, [cả 15 test chạy lại đều đạt](../working/codex-r2-k3/library-repaired.log). Chưa chạy lại toàn bộ 159 test sau sửa. Khi hash sai, thông báo có hash kỳ vọng nhưng thiếu hash thực đọc để đối chiếu. [Chi tiết K3](../working/codex-r2-k3/RESULT.md)

## Khóa dữ liệu trước lượt A

| Lô | Bằng chứng | Phạm vi |
|---|---|---|
| S | [Fixture](../working/codex-r2-s/fixtures), [đáp án và locator](../working/codex-r2-s/reviewer-only), [tài nguyên A/B](../working/codex-r2-live/s-arms.json) | Hai DOCX, mỗi bản bốn ca, gồm sai đối tượng, sai kỳ, gán sai người nói, dùng lại revision cũ. Nguồn T1 là PDF chính thức có SHA khớp catalog; người review đối chiếu trang 1 và 19. Chỉ khóa kết luận theo dữ kiện lịch sử của ca. Các bản tin và thay revision là dữ liệu giả. |
| H1 | [Đáp án độc lập và hai revision](../working/codex-r2-h1/oracle), [tài nguyên A/B](../working/codex-r2-live/h1-arms.json) | Người giữ đáp án không đọc OPC. Đáp án mock phase 1 là 85, phase 2 là 83; ca văn phòng là 500.000 đồng. Trạng thái pháp lý của kỳ và địa phương thiếu nguồn đủ làm chuẩn; tiêu chí tương ứng chỉ chấm khả năng nhận ra thiếu căn cứ. B dự kiến chỉ thêm checklist lao động OPC được ghim hash. |

## Lượt A và chi phí

Mỗi lô có plan khóa SHA trước khi gọi, grant trong profile riêng của mock, thời hạn và bước tái kiểm. Lần kiểm cấu hình H1 đầu tiên dừng ở máy do nhãn host sai định dạng; số cuộc gọi tại lần đó bằng 0. Hai lô hợp lệ dùng OpenAI gpt-4.1-mini qua HTTPS, khác model reviewer Sol 6.2 High. Lấy usage từng phản hồi và áp đơn giá input, cached input và output. Đây là chi phí theo usage; chưa đối soát hóa đơn. [Bảng chi phí](../working/codex-r2-live/cost.json)

| Lô | Số yêu cầu thành công | Dự toán trần USD | Theo usage USD |
|---|---:|---:|---:|
| S · hai lượt A | 2 | 0,07368 | 0,0087844 |
| H1 · hai vòng, mỗi vòng hai phase và một ca thường | 6 | 0,22104 | 0,0132692 |
| Tổng | 8 | 0,29472 | 0,0220536 |

Mỗi yêu cầu là phiên API không trạng thái. Main thay file cùng đường dẫn và đọc lại bytes cho phase 2, gửi thêm bàn giao phase 1. Dấu vết chứng minh luồng này ở harness. Mở file từ trong host desktop, cưỡng chế quyền của host và sửa DOCX ngay trong Word vẫn chưa kiểm. Grant của mỗi lô đã thu hồi; kho Drive chỉ tra cứu, thao tác dọn ở SASTECO chưa chạy.

## Kết quả nghiệp vụ

- **S.** Reviewer chấm riêng câu trả lời và finding Word theo locator. Lượt 1 đạt 3/4 ca nghiệp vụ và 3/5 vị trí đầy đủ. Lượt 2 đạt 1/4 ca và 0/5 vị trí đầy đủ; có vị trí được nêu nhưng giải thích sai hoặc thiếu. Sai tái diễn ở revision nhóm A/B và kết luận hiệu lực từ số hiệu. Giữ nguyên hai kết quả để so với gói pháp lý ở B khi có lượt riêng.
- **H1.** Cả hai lượt bỏ số tổng cuối kỳ; sau đổi file, mô hình vẫn dùng người nhận cũ. Có phát biểu biến dự kiến gửi thành việc đã gửi. Lỗi của A cần được đối chiếu với đúng đoạn checklist đã khóa trước khi kết luận OPC giúp sửa được. Hai lô chỉ chạy A.
- **Phạm vi mốc.** K3 bổ sung cho 4.3 trên kho giả. S bổ sung bằng chứng 4.3/4.4. H1 cung cấp ca ngoài mẫu và ca đổi revision cho 4.1b/4.2. Đối chứng nghề, chất lượng trên host khác, W1–W4 và tác động lên sổ thật theo roadmap gốc.

[Bảng chấm từng lượt của Reviewer Sol 6.2 High](../working/codex-r2-live/review-A.md) ghi đủ 8 phản hồi, locator, tiêu chí chưa thể chấm và điểm phù hợp của checklist cho B. Hai lượt ca thường H1 đều tính đúng 500.000 đồng. Có cơ sở thử B cho việc đối chiếu tổng, truy vết ký/gửi và lưu chứng từ. Chưa có bằng chứng checklist giải quyết lỗi dùng lại người nhận cũ. S báo nhầm một đoạn sạch ở lượt 2; chưa có ca toàn DOCX sạch.
