# PROJECT STATE
<!-- local-agent-workspace: maintainer-state -->
## Goal

Hoàn thiện LAW thành văn phòng ảo trung tâm: Main nhận việc, đánh giá, giao cho agent chuyên trách, kiểm và nghiệm thu rồi mới trả báo cáo hoặc kết quả. CVF giúp giữ chuẩn; người dùng chọn provider và model; gói bổ sung chỉ lấp phần native còn thiếu.

## Current phase

27/11/2026: roadmap lên bản r8, tách mốc 4.1 thành hai phần. 4.1a là luồng ba ca text thử nghiệm (báo cáo, số liệu, nháp thư trên dữ liệu mẫu): 10/12 hàng đã kiểm trong đúng phạm vi đó; hai hàng "chọn chuyên môn" và "Main biết năng lực của phiên" hạ về chưa chứng minh theo quyết định operator, nên 4.1a chưa đóng. Đây là nghiệm thu nội bộ của đội phát triển, chưa phải bản dùng được cho người dùng. 4.1b là phần mở rộng còn lại. Toàn mốc 4.1 vẫn chưa đạt; sản phẩm vẫn ở trạng thái chưa sẵn sàng phát hành (PRERELEASE_NOT_READY). Bản r8 và việc tiếp nhận form CVF v1.4 đã qua hai lượt review độc lập (có sửa nhỏ) và đã commit, push lên main (99fc3cd). Lượt đầu 4.1b (41B-T1, chỉ trên giấy) đã xong: có bảng đối chiếu sáu phương pháp với các ca đã có; chấm độc lập hai hàng 4.1a còn mở cho kết quả chưa đạt (thiếu lý do chọn ghi trước, thư không có thư đến, chưa khai công cụ thực của actor), nên vẫn giữ "chưa chứng minh".

## Completed

- Luồng ba ca text OFFICE41 (06/11): Main giao việc tính số, viết báo cáo và nháp thư; reviewer chấm 13/13 khẳng định đạt; Main nhận đúng 6 file. Hai lần thử lỗi trước đó vẫn giữ trong hồ sơ.
- Roadmap Local đã chốt kế hoạch, điều kiện tiếp nhận và người phụ trách từng phần (r3 đến r7); r8 thêm mốc con 4.1a/4.1b.
- Sửa bộ đọc và bộ kiểm bảng tính (A2–A5): phân biệt đúng lỗi, thiếu và bảng trống; đã kiểm hẹp, chưa kiểm toàn bộ trình đọc.
- Gói ứng viên bản sạch (W40) không lỗi; các phép kiểm W41–W46 về tiếp phiên, cài mới, nâng cấp và hướng dẫn đã nhận có giới hạn.
- Word mẫu A: xuất PDF 2 trang, nội dung khớp đủ. Bảng tính Excel173: bản sửa đã qua kiểm định dạng và tính toán trong bộ xem; chưa kiểm bằng Excel thật.

## Current artifact

- Roadmap chính: roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md (r8, coverage 4.1 ở §3.1). Tóm tắt tiến độ: roadmap/CATALOG_CAU_TRUC_VA_TIEN_DO.md.
- Hồ sơ ba ca OFFICE41: working/office-flow-quality-20261106/ (RUN.json, REVIEW.md, reports/, letters/).
- Hồ sơ Excel173: working/excel-workflow-quality-20261029/ (bản sửa ở repair-20261105/).
- Word mẫu A: working/v4-office/acceptance-20261104/format-qa/ (output/bao-cao-va-thu-nhap-A.docx; PDF trong native-word-final/).
- ZIP rc5 cũ: working/release-closure-20261031/attempt2/artifacts/; chưa có ZIP mới chứa các sửa sau này.
- Hash, lệnh và bằng chứng chi tiết của từng mục nằm ở .agent/HANDOFF.md, không lặp ở đây.

## Open items

- 4.1b: Main tự làm việc nhỏ; báo trước khi thiếu công cụ; ô N/A thật; bất đồng giữa hai chuyên viên thật; chất lượng ngoài bộ mẫu theo từng nghề; vòng sửa sau review; route sản phẩm trên host công bố.
- 4.2: sửa yêu cầu và tiếp phiên đúng việc; nguồn đổi giữa chừng, kết quả về muộn, dừng việc. Phần gọi vai bị chặn vì profile chưa cấp quyền.
- 4.3: nguồn đúng phạm vi, bảo toàn dữ liệu khi lưu, gián đoạn, khôi phục.
- 4.4: kiểm Word, Excel, HTML theo host thật. Nếu giao Excel173 thì còn phải tính, lưu, mở lại, in bằng Excel thật.
- 4.5: kiểm bản sạch, CI, ZIP mới, cài đặt và nâng cấp, quyền phát hành. Nhánh artifact54 bị chặn vì chưa rõ nguyên nhân; không chạy lại mù.
- 4.6 và §5: phản hồi người dùng chưa chạy; năm gói lĩnh vực và gói academic đang hoãn.
- Lỗi đã biết: bộ kiểm vị trí script báo lỗi do một bản chụp trong hồ sơ Word; một số tiến trình Office cũ không rõ đã thoát, không đụng vào.

## Waiting on user

- Quyết định có cấp quyền gọi vai (Scout, Worker, Reviewer) trong profile hay không. Đây là điều kiện để làm route sản phẩm ở 4.1b và 4.2.

## Decisions

- Bám roadmap và form CVF 1.4 (tiếp nhận 27/11/2026); đổi phạm vi cần operator quyết, không tự đóng mốc từ số test.
- Giao việc bảo trì: Main điều phối; subagent Haiku 5.5 High, Sonnet 5.5 High cho việc khó; reviewer độc lập Fable 5.2 Medium (operator 27/11/2026). Phân vai cũ Terra/Sol/Astra áp cho việc đã giao trước đó; chi tiết ở HANDOFF.
- Ưu tiên 4.1 rồi 4.2; chuẩn 4.3–4.4 áp xuyên suốt. Dùng native khi đủ; gói chỉ bổ sung phần thiếu đã tiếp nhận.
- Khóa Alibaba dùng chung ở .agent/private/model_gateway/alibaba/, không đưa vào Git, không đọc khi không cần.
- Không chạy lại artifact54 hay Excel COM khi chưa có bằng chứng mới; không tự cộng hay đặt lại chi phí đã ghi.
- Nguồn pháp lý do project khác làm sạch; LAW dùng dữ liệu mẫu hoặc nguồn công khai trong quyền.

## Next milestone

Lập brief lượt chạy đầu 4.1b: một ca gộp ưu tiên (1) data-analyst gặp thiếu công cụ thật, Main khai công cụ thực của actor trước khi giao, và (2) yêu cầu lời thường, Main ghi lý do chọn trước khi giao, kèm một việc nhỏ Main tự làm. Lượt chạy cần operator duyệt trần và chi phí. Thứ tự ưu tiên đầy đủ ở HANDOFF 41B-T1.
