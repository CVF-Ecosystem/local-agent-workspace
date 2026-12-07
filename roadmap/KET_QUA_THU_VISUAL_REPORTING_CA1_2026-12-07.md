# Kết quả ca thử Visual Reporting 1: báo cáo chọn hướng Đợt 2 của CVF

**Ngày:** 07/12/2026.
**Theo:** `roadmap/ROADMAP_THU_VISUAL_REPORTING_CHOT_2026-12-07.md`, commit LAW `3515ec1`, Claude và Codex cùng ký.
**Người soạn:** Claude, vai Local Root kết luận kỹ thuật (M4).
**Hồ sơ đầy đủ:** `working/visual-reporting-trial-20261207/`, nằm trên máy này, ngoài git. Các mã băm ở mục 5.

## 1. Kết luận

**CHƯA ĐẠT theo tiêu chí đã chốt. Giữ Visual Explainer ở mức tham khảo. Kết thúc ca. Không mở vòng hai.**

| Bản | Lỗi cứng | Câu đúng /6 |
|---|---|---|
| Z: theo phương pháp Visual Explainer | **0** | 4/6 |
| Y: đối chứng, làm theo cách thường | 1 (H7: mô tả cách làm đề C mà nguồn không có) | 4/6 |

- **Z đạt hai trên ba điều kiện:** 0 lỗi cứng; hơn Y ở chỉ số lỗi cứng và không kém Y ở số câu đúng.
- **Z trượt điều kiện thứ ba:** điều kiện đòi mỗi persona trả lời đúng 3/3 câu với Z, nhưng mỗi persona chỉ đúng 2/3. Theo roadmap M3, kết quả là "chưa đạt, ghi lý do".

## 2. Lý do và cách đọc kết quả

- **Câu hỏi Q2 trượt ở cả bốn lượt, ở cả hai bản và cả hai persona, cùng một lý do.** Câu trả lời thiếu phần "lần chạy thứ ba phải do operator quyết". Hai lượt có nêu ý này, nhưng nằm ở câu Q1. Cả hai bản báo cáo đều ghi rõ ý đó (người chấm xác nhận H2 đạt ở cả hai). Vì vậy kết quả Q2 không phân biệt được hai bản.
  - *Nhận định của Local Root:* nguyên nhân nhiều khả năng nằm ở khóa, không ở báo cáo. Mức tối thiểu của Q2 đòi ba ý, trong khi câu hỏi giao cho persona ("căn cứ chính là gì") không gợi người đọc kể ý về quyền chạy lần ba.
  - Khóa đã đóng băng nên không chấm lại. Bài học này áp cho lần soạn khóa sau, xem mục 4.
- **Tín hiệu có giá trị duy nhất của ca: độ chính xác.** Z có 0 lỗi cứng, Y có 1. Bản đối chứng tự mô tả cách làm đề C như một dữ kiện, trong khi đề C đang niêm phong. Đây chỉ là n=1, chênh một lỗi, nên không đủ để nói phương pháp làm báo cáo chính xác hơn.
- **Trình bày (ghi riêng, không tính vào kết luận):**
  - Z ngắn hơn: 10.339 ký tự, so với 13.893 của Y. Z có kết luận in đậm ở đầu, một bảng gom ba hướng, và phần chưa chắc đánh số.
  - Y tách từng hướng thành các mục Làm gì / Cần gì / Tốn gì / Được gì / Rủi ro, và có mục riêng cho các chỗ nguồn mâu thuẫn.
- **Giới hạn của ca:**
  - Chỉ một ca. Persona và người chấm đều là Claude.
  - Y và Z dùng cùng model (Sonnet 5.5 high), cùng brief, mỗi bản một lượt.
  - Subagent không được phép ghi file, nên Claude chép nguyên văn đầu ra của chúng vào file. Hai bản chịu cùng điều kiện này.
  - Diagram Design không được dùng.

## 3. Bản giao cho operator

- **Bản giao:** Z, revision r1, tại `working/visual-reporting-trial-20261207/out/Z_REPORT_r1_GIAO.md`. Bản này sửa hai câu vượt nguồn mà người chấm đã ghi lại:
  - Bỏ cụm "cùng 3 vai agent".
  - Câu "cả hai lần chạy trên máy phát triển" đổi thành câu ghi đúng phạm vi của biên nhận.

  Bản đã chấm giữ nguyên.
- **Vị trí của bản giao:** bản này là đầu ra của ca thử. Bản được lưu để operator xem cùng kết quả khi roadmap hoàn tất. Ca thử không đặt ra yêu cầu nào cho operator trong lúc làm. Quyết định về Đợt 2 vẫn theo trạng thái hiện có của CVF: không có hạn chót.

## 4. Áp dụng tiếp

- **Visual Explainer:** giữ ở mức tham khảo. Không đưa vào hướng dẫn chung của CVF và không đưa vào skill LAW nhờ ca này.
- **Bài học cho lần soạn khóa sau:**
  - Mỗi ý bắt buộc của một câu đọc hiểu phải là điều mà chính câu hỏi gợi ra.
  - Hoặc chấm theo toàn bộ câu trả lời của persona, ghi rõ quy tắc ấy trước khi đóng băng khóa.
- **Nếu sau này có ca khác loại** (theo roadmap mục 4): dùng lại quy trình của ca này, gồm khóa đóng băng, bản đối chứng cùng model, persona đọc mù, mở tên sau khi chấm, kèm bài học trên. Ca mới chỉ mở khi có báo cáo thật cần giao. Không mở ca chỉ để thử phương pháp.

## 5. Mã băm

- Khóa chấm, giữ ở nơi niêm phong: `57d7ecfaadd2443d49c40d25cc4c3f932d93d8da337bda837d984859d5ae4ee8`
- Y đã chấm: `820c86df8a66c12254e7a3f817c619eaf89901dbad0dbc1210104ba832abd970`
- Z đã chấm: `fe3633a4308c8364391de89eb1b20ad62f1d27ec96dfb951d911b57662c8a078`
- Bảng chấm mù, ghi trước khi mở tên: `bbd8e51e6f3437e4ba3e7f8b04469585ee7f90a49d232f696ddcd35a8ac74fae`
- Bản giao Z r1: `712a2e9dc0f6579b384b041454f0e6fe21658a5f9e199c221e666bf7feba9803`
- Ánh xạ tên mù: P là Z, Q là Y. Gán ngẫu nhiên, chỉ mở sau khi bảng chấm đã có mã băm.

## 6. Xác nhận

- **Claude (Local Root):** kết luận như mục 1, ngày 07/12/2026.
- **Codex:** _(kiểm đối chiếu: ĐỒNG Ý, hoặc nêu sai lệch kèm căn cứ)_
