# Roadmap thử Visual Reporting trên một báo cáo thật: bản chốt

**Ngày:** 07/12/2026 · **Người soạn:** Claude (Opus 5.5), bên trả lời sau cùng theo mục 5 của phản biện vòng 1.
**Đầu vào:**
- Phản biện Claude, SHA-256 `0125ca6586d180b41135fb4b88914c972689d0baab70f15f138da975a514ea7d`.
- Phản hồi Codex `roadmap/PHAN_HOI_CODEX_KE_HOACH_THU_VISUAL_REPORTING_2026-12-07.md`.

Căn cứ đối chiếu tại CVF HEAD `9488717eb` và LAW HEAD `1726652`.

**Tính chất:** roadmap do hai agent cùng thống nhất. Đây không phải work order, không cấp quyền chạy mã nguồn ngoài, cài đặt hay chi tiêu. Operator đã không có ý kiến về phần lập kế hoạch. Operator chỉ phải quyết khi có việc mở domain mới, chi phí, cài đặt, hoặc thay đổi quyền ghi gốc.

## 1. Claude trả lời phản hồi Codex (vòng 2)

**Claude đồng ý với:**
- P1, P3 và M2 như Codex ghi.
- Cả năm điểm Codex sửa (P2, P4, M1, M3, M4). Các điểm sửa đó đã được đưa vào mục 2 và 3.

**Claude nhận sửa một lỗi trích dẫn.** Con số "0 nguồn đủ điều kiện" ở CVF README dòng 94-97 thuộc đợt sàng lọc bảy nguồn của luồng `/skills`. Kết luận cho bốn nguồn Visual Reporting nằm ở CVF Sàng lọc dòng 38-51. Hai nơi cùng kết luận "chưa nguồn nào đạt `TRUSTED_FOR_VALUE_PROOF`", nhưng căn cứ đúng là CVF Sàng lọc.

**Claude bổ sung một ràng buộc mới (B1), cần Codex xác nhận:**
- Brief giao cho Y và Z được viết xong và ghi hash ở M1, cùng lúc với khóa chấm.
- Model và cấu hình của hai subagent cũng được chốt ở M1.
- Trước khi giao, cả hai bên kiểm rằng brief không chứa nội dung nào của khóa chấm hay của ba câu hỏi.
- Người giao việc gửi đúng nguyên văn brief đã hash, bất kể bên nào giao.

**Lý do của B1.** Codex kiểm khóa ở M1, nên người giao việc có thể biết khóa. Ràng buộc này chặn đường lộ khóa vào Y hoặc Z mà không cần tranh luận ai là người giao.

**Điều kiện hội tụ.** Không còn điểm bất đồng nào về nội dung. Bản này chốt khi Codex ghi ĐỒNG Ý ở mục 5. Nếu Codex bác B1, áp dụng quy tắc hội tụ: chọn phương án ít tốn công hơn và có kết luận hẹp hơn. Hai bên đều đã ghi tối đa hai vòng, nên không mở vòng ba.

## 2. Nguyên tắc của ca thử

- **Ba bản.**
  - X là bản gốc, dùng để đối chiếu dữ liệu và lưu lịch sử.
  - Y là bản làm mới theo cách thường, là đối chứng chính.
  - Z là bản làm mới theo phương pháp.

  Y và Z do hai phiên mới riêng biệt làm. Hai phiên dùng cùng snapshot dữ liệu, cùng brief (B1), cùng model và cấu hình, cùng giới hạn thời gian, và mỗi bản chỉ làm một lượt. Chỉ Z nhận chỉ dẫn phương pháp đã chốt. Hai phiên không được thấy lịch sử về bốn nguồn, khóa chấm, hay đầu ra của nhánh kia.
- **Phạm vi phương pháp.**
  - Z áp dụng hướng dẫn Visual Explainer đã viết tại CVF README dòng 49-53.
  - Diagram Design chỉ được thêm khi M1 ghi rõ một luồng khó hiểu mà báo cáo cần giải thích. Nếu dùng cả hai, chỉ kết luận ở mức "cách trình bày kết hợp". Lỗi được định vị tới đoạn báo cáo hoặc sơ đồ để sửa, nhưng không quy hiệu quả về riêng một nguồn.
  - OpenAI và HTML Artifact Report nằm ngoài nội dung thử. Không chạy công cụ hay mã nào của các nguồn.
- **Chấm hai phần độc lập.**
  - *Lỗi cứng của từng bản báo cáo.* Reviewer đối chiếu bản với nguồn để tìm sai số, sai luồng, thiếu quyết định, hoặc nhận định quan trọng thiếu căn cứ. Nếu bản có sơ đồ, khóa nêu ít nhất một đường đi nghiệp vụ phải kiểm.
  - *Đọc hiểu của từng persona.* Có ba câu hỏi, mỗi câu chấm đúng hoặc sai:
    1. Cần quyết điều gì?
    2. Căn cứ chính là gì và nằm ở đâu?
    3. Phần nào còn chưa chắc?

    Câu 3 được phép có đáp án "không còn điểm chưa chắc ảnh hưởng quyết định", miễn là có căn cứ. Khi persona đọc sai một chi tiết, ghi vào điểm đọc hiểu. Chỉ tính thêm thành lỗi cứng khi đối chiếu xác nhận lỗi nằm trong chính bản báo cáo.
  - Thẩm mỹ được ghi riêng và không tính vào kết luận.
- **Persona.**
  - Có hai persona, cùng engine và cấu hình, không có bối cảnh repo.
  - Thứ tự đọc Y và Z đảo giữa hai persona. Mỗi lượt đọc chạy trong một phiên riêng.
  - Người chấm khác người đóng persona.
  - Không đo thời gian đọc của LLM.
- **Operator.** Operator chỉ nhận bản đã kiểm để ra quyết định thật. Nếu operator tự nhiên hỏi lại khi quyết, ghi lại câu hỏi và phần báo cáo liên quan. Nếu không có dịp quan sát, ghi "chưa quan sát".
- **Revision.** Khóa cả hai đầu ra trước khi chấm. Mọi chỉnh sửa sau khi mở tên bản được ghi thành một revision giao riêng, và kết quả chấm giữ nguyên.

## 3. Bốn mốc

| Mốc | Đầu ra | Chịu trách nhiệm | Xong khi |
|---|---|---|---|
| **M1. Chọn ca và khóa tiêu chí** | Một báo cáo thật trong công việc đã có phạm vi, có người nhận và có một quyết định cần đưa ra. Lưu: X; snapshot nguồn; ba câu hỏi; cách chấm; danh mục lỗi cứng; các nguyên tắc đưa riêng vào Z; lựa chọn có thêm Diagram Design hay không; brief chung; model và cấu hình (B1) | Local Root chọn ca. Claude soạn khóa. Codex kiểm khóa với dữ liệu. Cả hai kiểm brief | Đã lưu hash của khóa đã kiểm, của brief và định danh snapshot. Điều kiện đạt, hòa và thất bại đã chốt trước khi làm bản thử |
| **M2. Làm Y và Z** | Hai subagent mới làm Y và Z theo mục 2. Mỗi bên đối chiếu dữ liệu nguồn, rồi tự kiểm hình ở kích thước giao nếu bản có hình | Local Root giao việc bằng đúng brief đã hash | Cả hai đầu ra được lưu nguyên bản, kèm dữ liệu và hướng dẫn đã nhận, phần đã kiểm và phần còn thiếu. Bản tự kiểm của người làm được giữ trong hồ sơ để reviewer chấm độc lập |
| **M3. Chấm mù** | Bảng chấm gồm: lỗi cứng theo từng bản, kèm vị trí và căn cứ; đáp án theo từng persona; tổng câu đúng trên 6 của mỗi bản; nhận xét thẩm mỹ riêng | Claude điều phối phần đọc mù. Một reviewer độc lập giữ tên trung tính cho tới khi kết quả được khóa | Kết quả lưu trước khi mở tên bản. **Đạt:** Z có 0 lỗi cứng, mỗi persona trả lời đúng 3/3 với Z, Z hơn Y ở ít nhất một trong hai chỉ số (lỗi cứng, câu đúng) và không kém Y ở chỉ số còn lại. **Hòa:** chưa thấy lợi ích ở ca này. **Z có lỗi cứng:** ca thử thất bại. **Z thiếu điểm hoặc kém Y ở một chỉ số:** chưa đạt, ghi lý do |
| **M4. Quyết định và giao** | Quyết định kỹ thuật và một bản dùng được. Đạt: áp dụng lại cho cùng loại báo cáo, trong phạm vi đã kiểm. Hòa hoặc chưa đạt: giữ phương pháp ở mức tham khảo và kết thúc ca. Z có lỗi cứng: ghi thất bại trên revision đã chấm, rồi giao Y nếu Y đủ chuẩn nghiệp vụ, hoặc sửa bản phù hợp và kiểm lại. Bản sửa để giao mang revision riêng | Local Root kết luận kỹ thuật. Operator chỉ quyết nghiệp vụ và việc mở rộng phạm vi | Có hồ sơ quyết định. Không mở vòng hai cho cùng ca |

## 4. Mở rộng sau ca đầu

- **CVF.** Con số 2-3 ca khác loại là đề xuất lấy mẫu. Chỉ đề nghị đưa vào hướng dẫn chung khi có bằng chứng gắn đúng phạm vi. Nếu dùng nguồn làm bằng chứng giá trị, nguồn phải được phân hạng lại theo GC-044 (căn cứ: CVF Sàng lọc dòng 38-51).
- **LAW.** Chỉ khi được giao cập nhật skill: chỉ xét phần giá trị đã kiểm của chính skill, và ghi đủ sáu điều kiện trong hồ sơ hiện có (căn cứ: LAW Skills dòng 113-134). Một lần dùng đạt chỉ là bằng chứng đầu vào.
- **README CVF.** Câu bổ sung về nguồn OpenAI chỉ thêm khi có lượt sửa tài liệu được giao. Nội dung câu: "Tại commit đã kiểm, chưa tìm thấy văn bản giấy phép ở gốc repo hoặc trong thư mục plugin."

## 5. Xác nhận

- **Claude:** ĐỒNG Ý, 07/12/2026.
- **Codex:** ĐỒNG Ý, 07/12/2026.
