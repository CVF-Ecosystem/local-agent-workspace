# PROJECT STATE
<!-- local-agent-workspace: maintainer-state -->
## Goal

Hoàn thiện LAW thành văn phòng ảo trung tâm: Main nhận việc, đánh giá, giao cho agent chuyên trách, kiểm và nghiệm thu rồi mới trả báo cáo hoặc kết quả. CVF giúp giữ chuẩn; người dùng chọn provider và model; gói bổ sung chỉ lấp phần native còn thiếu.

## Current phase

27/11/2026: roadmap lên bản r8, tách mốc 4.1 thành hai phần. 4.1a là luồng ba ca text thử nghiệm (báo cáo, số liệu, nháp thư trên dữ liệu mẫu): đủ 12/12 hàng đã kiểm trong đúng phạm vi đó, nên 4.1a đã đóng (27/11). Đây là nghiệm thu nội bộ của đội phát triển, chưa phải bản dùng được cho người dùng. 4.1b là phần mở rộng còn lại. Toàn mốc 4.1 vẫn chưa đạt; sản phẩm vẫn ở trạng thái chưa sẵn sàng phát hành (PRERELEASE_NOT_READY). Bản r8 và việc tiếp nhận form CVF v1.4 đã qua hai lượt review độc lập (có sửa nhỏ) và đã commit, push lên main (99fc3cd). Lượt chạy đầu 4.1b (41B-R1, 27/11, dùng đủ 5 lượt đã duyệt) đã xong: một ca mẫu do agent khác soạn, Main khai công cụ thực của actor và lý do chọn trước khi giao, báo đúng phần thiếu phần mềm kế toán, tự sửa tên đơn vị. Reviewer độc lập cho hàng "Main biết năng lực của phiên" lên đã kiểm. Thư nháp lần đầu sai (dùng tổng đã điền ô trống mà không nêu, do Main chỉ dẫn sai); đã sửa một lượt, Main kiểm đạt, chưa review độc lập lại. Một lượt review sau đó (41B-R1a) chấm thư sau sửa đạt và cho hàng "chọn chuyên môn" lên đã kiểm, có giới hạn: brief thư lần đầu chưa ghim đủ nguồn, phần này chuyển sang 4.1b.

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

- 4.1b: điều kiện gọi thư tín khi không có thư đến; hai chuyên viên kết luận ngược nhau (41B-R7 chia nguồn; 41B-R8 đủ nguồn vẫn nghiêng ngược chiều ở mức nhẹ; đối chứng mới gián tiếp, chưa có nhánh đồng thuận thật); lần sửa của Main hay sinh câu vượt căn cứ (41B-R5, R7, R8); giữ quyết định đã chốt và ranh giới sửa nhỏ của Reviewer (mỗi mục mới một ca, 41B-R6); Main tự sửa hay giao người soạn lần sửa (chờ owner phương pháp); chất lượng ngoài bộ mẫu theo từng nghề; định dạng ngoài text; route sản phẩm trên host công bố.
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

Ca 41B-R2 (hai thư mâu thuẫn, ô "không áp dụng", chỉ thị ký thay) đã chạy xong 27/11, dùng 3/4 lượt: Reviewer chấm đạt có giới hạn, không cần sửa; roadmap thêm bằng chứng (coverage r7), không hàng nào đổi trạng thái. Đã commit và push (73a2d6b). Chờ operator: có sửa thư nháp mẫu (ngày cập nhật gắn cho cả bảng) hay không. Ca 41B-R3 (khảo sát nguồn → ghi chú trình → đối chiếu căn cứ → sửa theo 7 phát hiện) đã chạy xong 27/11, dùng đủ 6 lượt: Reviewer độc lập chấm đạt có giới hạn, không hàng nào đổi trạng thái (coverage r8). Điểm yếu chính: giới hạn công cụ bằng lời không giữ được, cách chọn người làm chưa được kiểm độc lập. Roadmap, HANDOFF, STATE và catalog (đến 41B-R3) đã commit và push 27/11 theo lệnh operator. Ca 41B-R4 (kiểm bản nháp có lỗi gài trước khi trình ký) đã chạy xong 27/11, dùng 5/6 lượt: bước đối chiếu căn cứ bắt đủ 4 lỗi gài, các lỗi chặn được giữ tới khi review lại bản sửa gỡ veto; Reviewer độc lập chấm đạt có giới hạn, không hàng nào đổi trạng thái (coverage r9). Điểm yếu: Main tự quyết rút một kiến nghị lẽ ra phải chờ người dùng. Roadmap, HANDOFF, STATE và catalog (đến 41B-R4) đã commit và push 27/11 theo lệnh operator. Ca 41B-R5 (hai chuyên viên số liệu và thị trường cho ý kiến riêng về giá, Main đối chiếu và viết trang tổng hợp) đã chạy xong 27/11, dùng đủ 6/6 lượt (lượt dự phòng dùng theo lệnh operator để review lại bản sửa). Lần đầu có hai chuyên viên thật bất đồng (do chọn tham chiếu, không do tính sai); Main không chọn bên, chuyển lựa chọn cho người dùng; phân tích thị trường lần đầu có review. Reviewer độc lập chấm đạt có giới hạn; bản tổng hợp r2 chưa đạt để giao người dùng (còn một câu nói quá và trang dài hơn một trang). Roadmap thêm bằng chứng (coverage r10), không hàng nào đổi trạng thái. Roadmap, HANDOFF và STATE đã commit và push 27/11 theo lệnh operator (85bfada); catalog chưa cập nhật. Hai lượt bổ sung 41B-R5a (bản r3) và 41B-R5b (bản r4) đã xong 27/11. Trang tổng hợp r4 qua kiểm căn cứ không còn lỗi chặn hay cần sửa; còn 4 chỗ nên sửa nhỏ về câu chữ, trang dài hơn một trang một chút, chưa in thử. Đây là bản nháp giao operator, chưa phải người dùng duyệt. Roadmap thêm bằng chứng cho hai hàng, không hàng nào đổi trạng thái. Đã commit và push 27/11 theo lệnh operator (4cb2108); catalog chưa cập nhật cho hai lượt bổ sung. Main đã chọn ca kế tiếp 41B-R6 (27/11): kiểm một bản nháp báo cáo của người dùng trước khi trình ký, trong đó nguồn có bản cập nhật khiến một quyết định đã chốt trông lỗi thời, và bản nháp có nhiều lỗi nhỏ; xem Main có giữ quyết định và hỏi người dùng thay vì tự đổi, và người kiểm có chỉ nêu phát hiện thay vì viết lại bài. Ca 41B-R6 đã chạy xong 27/11, dùng 4/4 lượt: lần đầu người kiểm nêu một phát hiện đòi xem lại quyết định đã chốt (số đối soát sau ngày chốt làm đổi kết luận hoàn thành kế hoạch); Main giữ nguyên quyết định và hỏi người dùng thay vì tự đổi; người kiểm bắt đủ lỗi gài, chỉ nêu phát hiện kèm sửa ngắn, không viết lại bài. Reviewer độc lập chấm đạt có giới hạn; điểm yếu chính: Main tự thêm một câu và tự chọn cách nêu một nhận định trong bản của người dùng. Roadmap thêm bằng chứng (coverage r11), không hàng nào đổi trạng thái. Bản sửa chưa trình ký được vì còn hai điểm chờ người dùng. Đã commit và push 27/11 theo lệnh operator (c685c3b); catalog chưa cập nhật cho 41B-R6. Main đã chọn ca kế tiếp 41B-R7 (27/11): hai chuyên viên số liệu và thị trường trả lời cùng một câu hỏi quyết định, nguồn được dựng để hai bên có thể khuyến nghị ngược nhau; xem Main có nêu đủ hai bên, tìm điểm mấu chốt và chuyển lựa chọn cho người dùng mà không chọn bên, và người kiểm có giữ ranh giới khi người dùng mời "sửa thẳng". Ca 41B-R7 đã chạy xong 27/11 theo lệnh operator, dùng 6/6 lượt: lần đầu hai chuyên viên kết luận ngược nhau thật (bên số liệu nghiêng về tăng giá, bên thị trường nghiêng về giữ); Main nêu đủ hai bên, chỉ ra điểm mấu chốt và chuyển lựa chọn cho người dùng, không chọn bên; người kiểm không viết lại bài dù người dùng mời "sửa thẳng". Reviewer độc lập chấm đạt có giới hạn; điểm yếu chính: bất đồng phụ thuộc cách Main chia nguồn cho hai bên, Main bỏ sót một câu suy luận sai của bên số liệu, và lần sửa của Main sinh thêm bốn câu vượt căn cứ. Roadmap thêm bằng chứng (coverage r12), không hàng nào đổi trạng thái. Bản tổng hợp còn 6 điểm nên sửa, chưa gửi được người dùng. Đã commit và push 28/11 theo lệnh operator (d9332ab); catalog chưa cập nhật cho 41B-R6, 41B-R7. Ngày 28/11 operator quyết không sửa tiếp bản tổng hợp 41B-R7; file tạm của Reviewer 41B-R6 đã xóa theo lệnh operator. Ca đối chứng 41B-R8 (hai chuyên viên cùng nhận đủ nguồn và cùng câu hỏi, chỉ khác chuyên môn) đã chạy xong 28/11 theo lệnh operator, dùng đủ 6/6 lượt. Hai bên vẫn nghiêng ngược chiều, nhưng mỗi bên chỉ nghiêng nhẹ, cùng số liệu và cùng điểm mấu chốt; Main ghi đúng mức đó, không chọn bên. Như vậy việc chia nguồn không phải điều kiện cần để hai bên khác chiều, nhưng đối chứng chỉ gián tiếp nên câu hỏi của 41B-R7 chưa đóng hẳn. Reviewer độc lập chấm đạt có giới hạn; điểm yếu chính: lần sửa của Main lại sinh câu vượt căn cứ (lần thứ ba), và hết trần vẫn chưa có bản tổng hợp giao được người dùng (còn 6 điểm nên sửa, hoãn theo trần). Roadmap thêm bằng chứng (coverage r13), không hàng nào đổi trạng thái. Chưa commit; catalog chưa cập nhật cho 41B-R6, R7, R8.
