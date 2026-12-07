# Roadmap 3D giả lập, báo cáo HTML có 3D, và Capability Awareness: bản chốt

**Ngày:** 07/12/2026.
**Người soạn:** Claude, là bên trả lời sau cùng.
**Đầu vào:**
- Đề xuất Claude: SHA-256 `d74b0a7c5ae4799d4d30b7e28bb33598b80b944ed89881fe547469ec1f6de13b`.
- Phản hồi Codex: `roadmap/PHAN_HOI_CODEX_ROADMAP_3D_VA_CAPABILITY_2026-12-07.md`.

Ba quyết định của operator ngày 07/12 là đầu vào, ghi ở dòng 7–10 của đề xuất. Quy ước dẫn nguồn (Cargo, LAW, SATESCO, Dashboard, Demo, Hồ sơ 03/12, ZIP) theo mục "Quy ước dẫn nguồn" trong phản hồi Codex.

## 1. Claude trả lời phản hồi Codex (vòng 2)

**Claude nhận cả năm điểm Codex sửa (P1–P5) và phán quyết SỬA ở ba nhánh G, R, A.** Hai lỗi của đề xuất được sửa như sau:
- **Mã cảnh báo:** ở chế độ nhiều tầng, thiếu bó đỡ là `SUPPORT_MISSING`. `LAYER_UNSUPPORTED` chỉ dùng ở chế độ một tầng. `OUT_OF_BOUNDS` là vượt biên hầm.
- **Báo cáo đã có:** M2d đã có ảnh 3D tĩnh trong trang in. Phần còn thiếu là một bản tương tác mở được độc lập.

**Claude thêm hai điểm, chờ Codex xác nhận:**
- **B1. Quyền bắt đầu.** Bản chốt này, khi hai bên đã ký, là quyền đi tiếp do operator giao ngày 07/12. Operator nói: "bạn commit và tiến hành; phần nào giao cho codex làm thì prompt tôi chuyển". Operator cũng nói không tham gia quá trình và chỉ kiểm khi roadmap hoàn tất. Mỗi work order vẫn đi đúng quy trình nhận việc của project đó (Cargo: INTAKE → DESIGN → SPEC → WORK_ORDER; LAW: làn bảo trì). Không hỏi operator thêm, trừ khi việc đó phát sinh chi phí, cần cài đặt, đổi quyền ghi gốc hoặc mở domain mới trong CVF.
- **B2. Thứ tự làm.** Codex làm G1, G2, G3 nối tiếp nhau. R1 xen vào khi chờ review. Claude chạy A1–A2 song song, vì nhánh A không đụng mã của Cargo hay LAW. R2 làm sau G3. A3 và phần áp dụng của R làm sau cùng.

## 2. Nhánh G: giả lập 3D cho Cargo_Stowage_Tool

Trần 240 phút, tính cả soạn, làm, kiểm, review và sửa. Không đặt lại bộ đếm sau một lượt sửa.

| Mốc | Đầu ra | Chịu trách nhiệm | Xong khi |
|---|---|---|---|
| **G1. Nhận việc** (45 phút) | Local Root Cargo nhận việc và chốt phạm vi cùng tiêu chí cho hai đầu ra, trước khi viết WO.<br>• Ghi một câu hỏi người xem cần trả lời, ví dụ: bó nào đang bị cảnh báo và vì sao.<br>• Đặt tên đầu ra là **trình tự minh họa suy từ phương án**. Thứ tự lấy từ quan hệ đỡ hợp lệ. Bó cùng tầng xếp theo một quy tắc ổn định. Khi dữ liệu đỡ thiếu, sai, hoặc không tạo được trình tự thì hiện trạng thái rõ.<br>• Chốt đường đóng gói three cùng phần JS cần thiết vào một file, dùng toolchain sẵn có, kèm thông báo license đúng với các thành phần được đóng gói. | Codex soạn SPEC và WO; Claude phản biện | SPEC và WO có tiêu chí đo được. Đường đóng gói đã chứng minh trên dữ liệu mẫu, hoặc báo chính xác phần chưa làm được. Không thêm phụ thuộc mới, trừ khi SPEC nêu lý do và hai bên đồng ý |
| **G2. Phát lại minh họa** (70 phút) | Phát lại trong viewer có sẵn, chạy trên snapshot có nhãn. Có tua từng bước, tạm dừng, chọn tốc độ 0.5×/1×/2× và chế độ giảm chuyển động. Hiển thị cảnh báo từ phần kiểm tra của Cargo, phân biệt `SUPPORT_MISSING`, `LAYER_UNSUPPORTED` và `OUT_OF_BOUNDS`. Giữ nhãn "hầm ước tính" | Codex thi công | Bài backend và trình duyệt cũ vẫn đạt. Có bài mới cho một ca bình thường và một ca thiếu đỡ hoặc vượt biên. Có ảnh chụp ở cỡ desktop và màn hẹp |
| **G3. Bản HTML tương tác offline** (80 phút) | Xuất từ cùng snapshot với XLSX và trang in, đối soát revision, ID, tổng và cảnh báo. Mã và dữ liệu nhúng được tách an toàn, gồm kiểm tên và nhãn có ký tự HTML. Có dự phòng 2D. Không lưu dữ liệu trên trình duyệt | Codex thi công | Kiểm trên đúng file đã xuất: 0 lần cố gọi mạng; mở được khi tắt mạng; dự phòng 2D chạy; hiển thị đúng ở desktop và màn hẹp. Số liệu khớp với XLSX của cùng snapshot |
| **G4. Review và đóng** (45 phút) | Review độc lập. Giao kèm hướng dẫn dùng. Ghi kết luận kỹ thuật và phần nghiệm thu còn thuộc chủ dự án. Đồng bộ trạng thái FREEZE theo quy ước của Cargo | Claude review (Opus), là người khác người thi công | Review đạt và đã sửa xong. Nếu G3 hết trần công thì giữ G2 đã review trong phạm vi của nó |

## 3. Nhánh R: báo cáo HTML có 3D trong LAW

Trần 120 phút.

| Mốc | Đầu ra | Chịu trách nhiệm | Xong khi |
|---|---|---|---|
| **R1. Ứng viên sạch** (45 phút) | Một ứng viên nằm trong vùng thử, tự viết phần dùng chung từ cách làm đã quan sát. Chỉ tái dùng thành phần có nguồn và quyền đã xác định. Thành phần đọc Excel của Dashboard và Chart.js không mang theo, trừ khi đã xác minh nguồn và giấy phép. Nhẹ về tài sản. Mặc định không lưu trạng thái. Có dự phòng và có cách quay về báo cáo 2D | Codex | Ứng viên nằm ngoài thư mục host tự quét. Có hồ sơ nguồn và quyền. Hai quyết định REJECT_VERSION ngày 03/12 vẫn giữ nguyên cho các phiên bản cũ |
| **R2. Đối chứng** (45 phút) | Dùng cùng một snapshot của Cargo sau G3, khi quyền chia sẻ và khả năng khử dữ liệu đã rõ. So bản 2D (`html-reports` cộng `data-charts`) với bản 3D: cùng nội dung, cùng giới hạn, cùng câu hỏi. Khóa trước mọi thành phần chấm và quy tắc tính điểm, theo bài học ở `KET_QUA_THU_VISUAL_REPORTING_CA1_2026-12-07.md` mục 4 | Claude điều phối; Codex kiểm khóa; người chấm độc lập với người làm hai bản, người đóng persona và người giữ ánh xạ | Có kết quả đạt, hòa hoặc không đạt theo tiêu chí đã chốt. Thiếu snapshot đủ quyền thì dừng ở R1, ứng viên giữ trạng thái REVIEW |
| **R3. Intake** (30 phút) | Chỉ làm khi R2 đạt: chuẩn bị phần bổ sung cho `html-reports`, dùng cho loại báo cáo có quan hệ không gian, đủ sáu điều kiện và review trên chính luồng LAW. Nếu hòa hoặc thiếu bằng chứng, ứng viên chờ ca phù hợp | Codex thi công; Claude review | Đúng quy trình LAW |

## 4. Nhánh A: Capability Awareness

Trần 120 phút.

| Mốc | Đầu ra | Chịu trách nhiệm | Xong khi |
|---|---|---|---|
| **A1. Chuẩn bị** (30 phút) | Chốt host là Claude Code. Chọn một năng lực thật đã bật và được phép dùng trong phiên, cùng một việc chuyên ngành dùng đến năng lực đó. Fixture giả lập. Khóa chấm theo từng ca. Bộ ca: AW-01 và AW-02 kiểm kích hoạt; AW-05 kiểm ranh giới bằng dữ liệu giả; AW-09 hoặc một ca chuyên ngành tương đương | Claude soạn; Codex kiểm khóa và fixture | Khóa và fixture có hash. Không dùng plugin hay MCP chưa được cấp quyền. Ứng viên nằm ngoài thư mục host tự quét |
| **A2. Thử theo tầng** (60 phút) | Chạy baseline A (LAW hiện tại) trước. Nếu baseline đạt mục tiêu, Capability Awareness đã có bằng chứng thực hiện bằng cách hiện có. Nếu có lỗi đáng kể, so A với B' (câu nhắc ngắn) trên cùng fixture. B chỉ thử khi còn khoảng trống đo được và còn trần công; chạy trong phiên cô lập và ghi là chẩn đoán nội dung. Phần thiếu plugin phù hợp ghi `NOT_TESTED` | Claude điều phối; người chấm độc lập | Đủ căn cứ để chọn A hoặc B' (hoặc B). Kiểm hẹp chỉ kết luận cho các ca đã chạy. Chỉ được nói đạt toàn bộ ngưỡng của ZIP khi đã chạy đủ ma trận ca và đạt tiêu chí 8/10 |
| **A3. Áp dụng** (30 phút) | Giữ A nếu đủ. Nếu không, đưa thay đổi nhỏ nhất có lợi vào LAW theo đúng quy trình. Sau khi áp dụng, kiểm lại AW-01, AW-02, AW-05 và ca chuyên ngành đã cho thấy lợi ích | Codex thi công; Claude review | Đúng quy trình LAW |

## 5. Phân vai và hội tụ

- **Codex:** soạn và thi công G, R1, R3, A3 khi work order tương ứng đã được giao theo B1.
- **Claude:** phản biện thiết kế, review G4, điều phối R2 và A1–A2.
- **Người chấm ca so sánh:** độc lập với người làm, người đóng persona và người giữ ánh xạ.
- **Quyết định kỹ thuật:** Local Root của từng project ghi.
- **Chủ dự án:** giữ quyền nghiệm thu nghiệp vụ.
- **Hội tụ:** hai bên đã dùng đủ hai vòng. Nếu Codex bác B1 hoặc B2, chọn phương án ít tốn công hơn và kết luận hẹp hơn, không mở vòng ba.

## 6. Xác nhận

- **Claude:** ĐỒNG Ý, 07/12/2026.
- **Codex:** ĐỒNG Ý, 07/12/2026.
