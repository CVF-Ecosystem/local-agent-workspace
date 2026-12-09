# LAW · Kiểm văn bản hành chính tiếng Việt

**R1 · 09/12/2026 · Giao Claude phản biện thiết kế.** Đích chính là mốc 4.4 về chất lượng đầu ra, liên quan mốc 4.3 về căn cứ. Bản này lập riêng để phản biện trước khi tổng hợp với OPC. Codex Main tổng hợp bằng chứng, Claude phản biện, operator quyết định hướng sau phản biện. Các bước thi công dưới đây là đề xuất.

## 1. Người dùng nhận được gì?

Khi giao “rà tờ trình này theo mẫu công ty”, người dùng nhận được danh sách ngắn những chỗ cần sửa, vị trí để tìm, lý do và phần chưa kiểm được. Khi giao “soạn công văn”, họ nhận được DOCX sửa được, có nhãn nháp nếu còn thiếu dữ kiện. Cả hai luồng đều phải xác định loại văn bản, bộ quy tắc được yêu cầu, ngày áp dụng và bản nguồn. Chỉ viện dẫn một quy tắc bắt buộc khi có căn cứ cho đúng đối tượng và thời điểm.

Ví dụ nhận xét hữu ích: “Section 1, lề trái ghi 5 mm. Mẫu đã duyệt của ca thử yêu cầu 30 mm. Section 2 khớp mẫu.” Với một bảng tràn sang lề, người dùng cần số trang và vị trí bảng trên bản render. Với một câu trích đúng chữ nhưng dùng sai đối tượng, người dùng cần biết kết luận nào phải sửa. Ba loại nhận xét đòi hỏi ba bằng chứng khác nhau.

## 2. Căn cứ và trạng thái xuất phát

| Phát hiện | Bằng chứng hiện có | Điều cần xác minh trước khi sửa |
|---|---|---|
| Lề sai ở section đầu bị bỏ qua | Trên máy local, đã đổi cùng lỗi lề trái 5 mm giữa hai section của DOCX thử. Checker báo lỗi lề ở section cuối, bỏ sót lỗi lề ở section đầu. Hai bản đều có cảnh báo/lỗi về font và cỡ chữ. Bộ test Word hiện có đạt 15/15. | Tạo cặp mẫu sạch về font/cỡ chữ, khóa đáp án theo từng section, kèm một bản đối chứng sạch. Lượt trước chỉ chứng minh bỏ sót lỗi lề. |
| Quốc hiệu trong phần trích có thể kích hoạt nhầm | Đọc mã thấy chế độ auto tìm chuỗi Quốc hiệu trong văn bản được quét. | Tái hiện trên báo cáo nội bộ và công văn có cùng chuỗi. Kiểm cả lựa chọn profile chủ động và việc giữ các kiểm tra chung cần thiết cho mẫu nội bộ. |
| Dữ liệu OOXML và hình nhìn thấy khác nhau | Checker công bố giới hạn về section, vị trí và hiển thị thực. Hiện có kiểm style kế thừa, font chủ đạo và dấu hiệu trường số trang. | Thử bảng ở section hai và trang có đầu/chân trang khác nhau. Ghi app, phiên bản, phông và bản render thực tế. |
| Trích đúng chữ chưa đủ căn cứ kết luận | check_quotes.py kiểm chuỗi trong vùng dòng gắn với SHA. | Dùng hai phát biểu cùng trích một đoạn nhưng khác đối tượng. Kiểm riêng danh tính nguồn, revision, thời điểm và phạm vi áp dụng. |

Nguồn tra cứu: [handoff webagent, gồm danh mục 30 ca ở §7](../LAW_Consolidated_Capability_Review_2026-12-09/LAW_Vietnamese_Administrative_Document_Assurance_Audit_Handoff_2026-12-08.md), [checker](../tools/check_output.py), [test Word](../tests/test_word_output.py), [kiểm trích dẫn](../tools/check_quotes.py), [roadmap sản phẩm](ROADMAP_VAN_PHONG_NGHIEP_VU.md). Handoff ghi một số blob SHA upstream. Các nhận xét về validator, benchmark, dữ liệu OCR và nhãn do AI tạo vẫn là kết quả do webagent báo cáo.

## 3. Các bước và điều kiện chuyển bước

| Bước | Người/phần chịu trách nhiệm | Sản phẩm bàn giao và quyết định |
|---|---|---|
| 0 · Phản biện | Claude đọc §6 | Cho kết luận theo từng nhánh và nêu sửa đổi cần thiết. Main xử lý phát hiện chặn trước khi mở nhánh tương ứng. |
| 1 · Khóa đầu bài | Main + người giữ đáp án độc lập với bên sửa checker | Chọn dữ liệu giả, mẫu đã duyệt, bộ quy tắc, trường bắt buộc và căn cứ cho từng expected. Ghi hash đầu vào, commit LAW cùng diff liên quan, phiên bản checker, host và thứ tự thao tác. Lưu đáp án trước khi xem kết quả bản thử. |
| 2 · Đo hiện trạng A | Dev QA chạy bản LAW đang dùng | Chạy bốn ca ưu tiên ở §4 và bản sạch đi kèm. Lưu dòng lệnh, mã thoát, phát hiện theo vị trí và bản render nếu có. Nếu A đã đạt một tiêu chí, giữ bằng chứng đó. |
| 3 · Thử thay đổi B | Owner được giao đúng lỗi | Sửa hẹp phần đã tái hiện: vn-admin-documents phụ trách chọn mẫu, check_output.py phụ trách bố cục cơ học, source-library và chuyên môn pháp lý phụ trách căn cứ. Giữ cùng dữ liệu, quyền và host như A. Chỉ xét thay renderer khi đã chứng minh lỗi sinh file ở luồng thực. |
| 4 · Nghiệm thu | Reviewer độc lập và Main | Chấm A/B từng tiêu chí, thử ca sạch, ca biến thể và hồi quy qua lệnh người dùng thực sự chạy. Với Word giao thử, chạy check_output.py trên đúng file, mở/sửa được, render và xem từng trang thuộc phạm vi claim. Kết luận nhận, sửa hoặc giữ cách hiện hành cho từng phần. |
| 5 · Tích hợp có giới hạn | Main và owner skill/tool | Ghi thay đổi và bằng chứng theo [chuẩn tiếp nhận LAW](../skills/README.md). Kiểm tương thích kết quả/mã thoát, giữ file gốc, thử quay về bản trước và mở lại hồ sơ. Chỉ mở rộng theo nhóm ca còn thiếu bên dưới. |

## 4. Bộ ca thử và tiêu chí đạt

| Ưu tiên | Cặp thử và đối chứng | Bằng chứng đạt |
|---|---|---|
| F07 · Nhiều section | Hai section có lề đúng; lần lượt đổi lề trái section đầu rồi section cuối. | Cả hai biến thể phải báo đúng section, thuộc tính và giá trị. Bản sạch không bị báo nhầm. UNKNOWN ở ca này tính là bỏ sót. |
| F13 · Chọn profile | Hai tài liệu chứa Quốc hiệu. Một công văn dùng profile ND30 đã xác nhận; một báo cáo dùng mẫu công ty có trích công văn. Thêm biến thể thiếu khai báo mẫu. | Chỉ quy tắc của profile phù hợp được dùng để kết luận. Phân biệt chữ được trích với thành phần thể thức. Khi thiếu căn cứ chọn mẫu, báo giới hạn và vẫn thực hiện kiểm chung. |
| F12 · Bảng tràn | Hai tài liệu có cùng nội dung nhưng một bảng vượt vùng in ở section hai; có bản render đã đánh dấu trang làm đáp án. | Khi có host render, xác định đúng bảng và trang, đối chứng sạch đạt. Khi thiếu host, ghi chưa kiểm hiển thị; lượt đó không được tính vào số ca phát hiện thành công. |
| S07 · Sai ngữ cảnh | Hai câu dùng cùng đoạn trích đã ghim revision, chỉ một câu phù hợp đối tượng. | Phép kiểm chuỗi cho cùng kết quả trên cả hai. Bước kiểm nội dung chỉ ra đúng phát biểu sai, giải thích bằng đoạn nguồn và dữ kiện của ca. |

**Mở rộng theo rủi ro.** Giữ ID của handoff để Claude có thể đối chiếu đủ 30 ca. F01–F06 kiểm công văn, tờ trình, báo cáo sạch theo hai profile. F08–F11, F14 kiểm trang ngang, font trực tiếp/kế thừa, đầu trang, bảng và trường số trang. F15–F16 kiểm file hỏng và nháp thiếu dữ kiện. S01–S06, S08–S10 kiểm danh tính nguồn, ngày, hiệu lực, câu trích, tên lịch sử, mâu thuẫn và OCR. E01–E03 kiểm rà file có sẵn, soạn file đủ dữ kiện và soạn nháp thiếu dữ kiện. E04 dành cho host/provider thứ hai có quyền và sẵn có. Chọn mở nhóm theo lỗi quan sát; việc chưa chạy giữ trạng thái NOT_RUN.

**Cách chấm.** Mỗi finding nêu file/revision, profile, vị trí, quan sát, kỳ vọng, căn cứ và hành động. Báo riêng số lỗi cài có chủ đích đã phát hiện/tổng số lỗi trong phạm vi cam kết, số báo sai trên ca sạch và số tiêu chí còn UNKNOWN/ERROR trên tổng tiêu chí. Công cụ lỗi, không đọc được file, thiếu bản gốc hoặc thiếu host render đều có lý do riêng. B chỉ được nhận khi sửa được thiếu sót đã đo ở A, không làm hỏng ca sạch hoặc hợp đồng CLI và không cho qua lỗi nghiêm trọng. Chặn kết luận sẵn sàng trình ký khi còn dữ kiện bắt buộc thiếu, căn cứ quyết định chưa xác minh hoặc phần hiển thị bắt buộc chưa kiểm. Quyết định ký thuộc người có thẩm quyền.

## 5. Phạm vi mốc và cách ghép với OPC sau phản biện

- **4.4** nhận thêm bằng chứng về chọn profile, phát hiện lỗi theo section và kiểm bản hiển thị theo host. Phần actor/quyền, các định dạng khác và ứng xử khi host thiếu năng lực vẫn theo điều kiện toàn mốc. **4.3** nhận thêm bằng chứng cho nguồn và ngữ cảnh. Các điều kiện bảo toàn nguồn, phục hồi và đồng thời vẫn theo roadmap gốc.
- Luồng soạn/rà chỉ đóng góp ca mẫu cho **4.1b**. Tiếp phiên **4.2**, vòng đời gói **4.5** và phản hồi dùng thật **4.6** cần bằng chứng riêng. Bộ thử sử dụng mock và bản sao. Script upstream, tự điền căn cứ theo khớp gần đúng, ký/gửi văn bản và dịch vụ ngoài đều nằm ngoài phạm vi thử này.
- Khi tổng hợp với [OPC R1](ROADMAP_TIEP_THU_OPC_VAO_LAW_2026-12-09.md), ghép **VBHC S07 ↔ OPC S1** ở hồ sơ nguồn, ngày và đáp án về ngữ cảnh. Giữ hai sản phẩm để chấm: câu trả lời nghiệp vụ của OPC và finding gắn vị trí trong DOCX của VBHC. **OPC Q1** có thể kiểm ID và revision của cả hai phiếu. Các ca F07/F12/F13 vẫn do owner văn bản phụ trách. Một lần chạy dùng chung phải ghi một lần, dẫn lại đúng phạm vi.
- [Phản biện Claude về OPC R1](PHAN_BIEN_CLAUDE_ROADMAP_TIEP_THU_OPC_R1_2026-12-09.md) đã có trong workspace. Khi ghép, giữ các quyết định còn chờ ở hồ sơ đó. Bản này chỉ đề xuất thử nghiệm trong LAW; quyền gọi vai, API hoặc host kiểm theo lượt thực tế.

## 6. Brief giao Claude

**Nhiệm vụ:** phản biện thiết kế R1 trước khi gộp hai roadmap. Dùng handoff để lần nguồn, kiểm phát biểu quan trọng trên code/test LAW. Trả một bảng gồm mục, phát hiện, bằng chứng, tác động, sửa tối thiểu và verdict **đủ để thử / sửa trước khi thử / hoãn**. Đánh dấu riêng quyết định thật sự cần operator.

1. Phép thử 5 mm hiện chứng minh gì? Cặp đối chứng nào có thể bác bỏ phương án sửa F07 hoặc làm lộ lỗi mới ở section có bố cục khác?
2. F13 có đang trộn chọn profile với xác nhận vị trí Quốc hiệu không? Kiểm các lựa chọn auto/nd30/none hiện tại, đề xuất cách giữ kiểm chung khi dùng mẫu nội bộ.
3. Chỉ ra một ca checker trả UNKNOWN hợp lý và một ca dùng UNKNOWN sẽ làm che lỗi. Đối chiếu cách đếm ở §4. Xét cả tình huống bảng tràn khác kết quả giữa hai host.
4. Ai có thể khóa đáp án về thể thức và ai đủ căn cứ đánh giá nội dung? Chỉ rõ nơi cần bản nguồn chính thức, mẫu doanh nghiệp hoặc người có chuyên môn. Thử đưa một câu đúng nguyên văn nhưng dùng sai kỳ qua quy trình.
5. Xếp lại bốn ca theo giá trị và chi phí. Trả ánh xạ đề xuất khi gộp OPC: phần dùng chung, phần cần giữ riêng, owner và bằng chứng còn thiếu. Chốt liệu có thể mở riêng F07 trong khi S07 còn chờ đáp án hay không.
