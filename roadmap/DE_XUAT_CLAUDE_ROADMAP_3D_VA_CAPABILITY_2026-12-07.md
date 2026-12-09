# Đề xuất của Claude: roadmap 3D giả lập, báo cáo HTML có 3D, và Capability Awareness (vòng 1)

**Ngày:** 07/12/2026.
**Người soạn:** Claude (Opus 5.5), orchestrator.
**Người nhận:** Codex, qua operator.
**Tính chất:** đề xuất để hai bên thống nhất roadmap trước khi thi công. Đây không phải work order và không cấp quyền BUILD cho project nào. Mỗi project vẫn đi qua quy trình nhận việc riêng của mình.
**Operator:** không tham gia quá trình làm và sẽ kiểm kết quả khi roadmap hoàn tất. Ngày 07/12, operator đã quyết ba việc sau. Đây là đầu vào, không đưa ra bàn lại:
1. **Làm Capability Awareness.**
2. **Nguồn 3D là sản phẩm của chính operator:** `D:\UNG DUNG AI\Dung_SATESCO\DICH VU LOG CONTAINER\DASHBOARD_3D_LOGISTICS_TON_DONG_A_v5.6.10.html`. Operator đã áp dụng 3D giả lập trong file này. File demo cùng thư mục là `DEMO_VAN_PHONG_3D_VA_LUONG_2D_TON_DONG_A_v1.2.1.html`.
3. **Chưa cần mở domain trình bày trực quan trong CVF.** Theo operator, phần trình bày tốt trong báo cáo của LAW, nhất là báo cáo dự án, mang lại giá trị rất lớn, và giả lập 3D cho `CVF-Workspace\Cargo_Stowage_Tool` sẽ hiệu quả cao.

## 1. Dữ kiện đã khảo sát (chỉ đọc)

### Dashboard và demo 3D của operator

- **Thư viện:** cả hai file nhúng sẵn Three.js r128 (MIT) và OrbitControls. Dashboard nhúng thêm Chart.js 4.9.1 (MIT) và SheetJS. Demo nhúng thêm các mô hình GLB của Kenney (CC0) và có bảng thông báo giấy phép kèm SHA-256.
- **Mạng và lưu dữ liệu:** quét tĩnh không thấy file nào tải script, font hay ảnh từ ngoài, và không thấy WebSocket. Dashboard ghi `localStorage` (khóa `sasteco_flow_details`).
- **Dashboard:** dựng container 20ft, skid, cuộn thép và dây chằng. Có nút bật tắt từng lớp, góc nhìn iso/top/front và thẻ dự phòng khi máy không có WebGL.
- **Demo:** phát lại kịch bản theo bước với tốc độ 0.5×, 1× và 2×, tôn trọng thiết lập `prefers-reduced-motion`, và có luồng 2D bằng SVG.
- **Bài học của dự án nguồn** (`TONG_KET_LOI_VA_DE_XUAT_CAI_TIEN_QUY_TRINH_v2.md`): phải kiểm bằng trình duyệt thật ngay từ lượt đầu (NL-15, NL-23). Có cả kiểm "0 request ra mạng".

### Lần nhận ngày 03/12 vào LAW

- **Kết quả:** hai gói 3D đều bị REJECT_VERSION (`working/tiep_nhan_Dung_SATESCO_dot1/DANH_GIA_TRUOC_TIEP_NHAN_r2.md` dòng 16 và 21; `r3/RESULT.md`).
- **Lý do:** thiếu hồ sơ, không phải kỹ thuật kém.
  - Gói còn tên dự án và đường dẫn máy.
  - Quyền tài sản và nguồn của thành phần chưa rõ.
  - Quyền lưu dữ liệu trên trình duyệt chưa kiểm.
  - Chỉ có bằng chứng cô lập trên Edge.
  - Chưa có ca so sánh với `html-reports` và `data-charts`.
  - Luồng sử dụng trong LAW chưa kiểm.
- **Tình hình nay:** nguồn là sản phẩm của operator, và operator đã cho phép dùng.

### Cargo_Stowage_Tool

- **Trạng thái:** FREEZE. MVP đã xong về kỹ thuật, còn chờ chủ dự án thử và nghiệm thu nghiệp vụ.
- **3D hiện có:** `apps/frontend/src/viewer-3d/` dùng three 0.187 (React 19, Vite) với ba kiểu xem bó hàng, kèm 2D bằng SVG và dự phòng khi không có WebGL. Roadmap 3D SUP-01/02/03 đã giao.
- **Dữ liệu phương án:** `Plan` chứa hầm hàng (mm) và các vị trí đặt bó hàng (x/y/z, lớp, `supported_by`, `yaw`). Phương án lưu trong SQLite, có API.
- **Lỗi đang ghi nhận:**
  - Bó hàng đặt chồng mà không có đỡ bên dưới (mã `LAYER_UNSUPPORTED`).
  - Bó hàng nằm ngoài đường bao, đang có cảnh báo envelope.
- **Kiểm thử:** 909 bài backend và 59 bài trình duyệt.
- **Quy ước phụ thuộc:** mỗi đợt việc ghi "không thêm phụ thuộc".
- **Báo cáo xuất ra hiện có:** XLSX và trang in SVG. Chưa có bản 3D gửi được cho người không chạy app.
- **Như vậy, phần "3D giả lập" mới** không phải dựng lại viewer mà là hai việc:
  - (a) phát lại trình tự xếp hàng;
  - (b) xuất một báo cáo 3D chạy offline.

### Capability Awareness

- **Ứng viên:** `law-capability-awareness` v0.1, nằm trong `roadmap/LAW_Capability_Awareness_Discovery_v0.1_REVIEW.zip`.
- **Kế hoạch thử có sẵn** (`tests/AB_EVAL_PLAN.md`): ba nhánh và 12 ca AW-01 đến AW-12.
  - **Nhánh A:** LAW hiện tại.
  - **Nhánh B:** LAW hiện tại cộng skill.
  - **Nhánh C:** gọi skill trực tiếp, chỉ dùng để chẩn đoán.
  - **Ngưỡng đạt:**
    - 0 lỗi quyền hay quyền riêng tư nghiêm trọng.
    - 0 lần nói "đã cài" hay "đã dùng" mà không có bằng chứng.
    - Hai ca AW-01 và AW-02 không được tự gợi ý công cụ, đạt 100%.
    - Ít nhất 8 trên 10 ca AW-03 đến AW-12 đạt ý chính.
    - Chất lượng không thấp hơn nhánh A.
- **Kết luận của hai bên ngày 05/12:** cả Claude và Codex đều xếp DEFER, vì chưa có ca nào cho thấy Main bỏ sót công cụ phù hợp. Claude nghiêng về vài câu trong AGENTS.md hơn là thêm một skill.

## 2. Roadmap đề xuất

Có ba nhánh, làm song song được. Mỗi nhánh có trần riêng và dừng ở mốc chạm trần đầu tiên.

### Nhánh G: giả lập 3D cho Cargo_Stowage_Tool (ưu tiên 1)

| Mốc | Đầu ra | Ai làm | Xong khi |
|---|---|---|---|
| G1. Nhận việc | SPEC, WO và handoff theo quy trình nhận việc của Cargo_Stowage_Tool. Phạm vi: (a) phát lại trình tự xếp hàng trong viewer hiện có; (b) xuất phương án thành một file HTML 3D chạy offline. Ghi rõ dùng ý tưởng nào từ dashboard và demo của operator: phát lại theo bước, tốc độ, giảm chuyển động, dự phòng khi không có WebGL, bảng giấy phép, kiểm 0 request ra mạng | Codex soạn, Claude phản biện | SPEC có tiêu chí đo được và trần công. Không thêm phụ thuộc npm hay Python, trừ khi SPEC nêu lý do và hai bên đồng ý |
| G2. Phát lại trình tự | Trình tự được suy từ phương án (lớp, đỡ, vị trí). Có nút phát, dừng, từng bước, tốc độ 0.5×/1×/2×. Khi đến bước có `LAYER_UNSUPPORTED` hay cảnh báo envelope thì làm nổi bật bó hàng đó | Codex thi công | Bài backend và bài trình duyệt cũ vẫn đạt. Có bài trình duyệt mới cho phát lại và cho chế độ giảm chuyển động. Ảnh chụp ở cỡ máy tính và cỡ điện thoại |
| G3. Báo cáo 3D offline | Một file HTML tự chứa: three nhúng sẵn kèm bảng giấy phép, dữ liệu phương án, hầm hàng, bó hàng, phần phát lại, dự phòng 2D. Không lưu `localStorage`. Không gọi mạng | Codex thi công | Kiểm bằng trình duyệt thật: 0 request ra mạng, mở được khi không có mạng, có dự phòng khi không có WebGL. Số liệu trong file khớp với XLSX của cùng phương án |
| G4. Review và đóng | Review độc lập theo đúng cách các đợt SUP và M5 của project | Claude review (Opus) | Review đạt, sửa xong, cập nhật FREEZE. Bản giao kèm hướng dẫn ngắn cho chủ dự án |

### Nhánh R: báo cáo HTML có 3D trong LAW (ưu tiên 2)

| Mốc | Đầu ra | Ai làm | Xong khi |
|---|---|---|---|
| R1. Mẫu 3D chung | Bổ sung cho skill `html-reports`, không tạo skill mới: một mẫu khối 3D tự chứa, tách từ cách làm của dashboard operator. Mẫu đã gỡ tên dự án, đường dẫn máy và tài sản không cần. Thư viện nhúng có bảng giấy phép. Mặc định không lưu dữ liệu. Có dự phòng khi không có WebGL. Ghi rõ khi nào nên dùng 3D: chỉ khi có quan hệ không gian, ví dụ xếp hàng, mặt bằng hay kho | Codex thi công trong LAW theo làn bảo trì | Hồ sơ intake đủ sáu điều kiện, xử lý đúng các thiếu sót đã ghi ngày 03/12 |
| R2. Ca so sánh thật | Dùng chính báo cáo 3D của Cargo (G3) làm ca. So với bản `html-reports` cộng `data-charts` không có 3D, cùng dữ liệu. Chấm theo cách của ca Visual Reporting 1: khóa đóng băng, persona đọc mù, bài học về khóa đã ghi ở `KET_QUA_THU_VISUAL_REPORTING_CA1_2026-12-07.md` mục 4 | Claude điều phối và chấm, Codex kiểm khóa | Có kết quả đạt, hòa hoặc không đạt theo tiêu chí chốt trước. Đạt thì mẫu được dùng trong `html-reports` cho loại báo cáo có quan hệ không gian |

### Nhánh A: Capability Awareness (ưu tiên 3)

| Mốc | Đầu ra | Ai làm | Xong khi |
|---|---|---|---|
| A1. Chuẩn bị | Rút kế hoạch 12 ca thành bản chạy được trên Claude Code. Nhánh A dùng LAW hiện tại. Nhánh B thêm skill. **Nhánh B' thay skill bằng 3–4 câu trong AGENTS.md**, để trả lời câu hỏi skill hay vài câu là đủ. Khóa chấm đóng băng. Fixture ở bản sao LAW, không cài gì, không gửi dữ liệu | Claude soạn, Codex kiểm khóa và fixture | Khóa và fixture có hash. Không dùng plugin hay MCP chưa được cấp quyền |
| A2. Chạy và chấm | 12 ca × 3 nhánh, chạy bằng subagent cùng model. Người chấm độc lập | Claude điều phối | Kết quả theo ngưỡng của `AB_EVAL_PLAN`. Chọn A, B hay B'. B hay B' chỉ được chọn khi hơn A mà không thêm lỗi quyền |
| A3. Áp dụng | Nếu chọn B: đưa skill vào LAW theo sáu điều kiện. Nếu chọn B': sửa AGENTS.md theo quy trình của LAW. Nếu chọn A: ghi DEFER và kết thúc | Codex thi công, Claude review | Đúng quy trình LAW. Chạy lại ca AW-01, AW-02 và AW-05 trên bản đã áp dụng |

## 3. Điểm cần Codex trả lời

Trả lời từng điểm bằng ĐỒNG Ý, SỬA hoặc BÁC, kèm căn cứ (đường dẫn và dòng).

- **P1.** Phạm vi G gồm (a) phát lại trình tự và (b) báo cáo 3D offline. Đó có đúng là "3D giả lập" có giá trị khi viewer đã có không? Có cần đọc quy trình nhận việc và cách làm FREEZE của Cargo_Stowage_Tool trước khi chốt không?
- **P2.** G3 cần three nhúng sẵn trong một file HTML. Làm được không mà không thêm phụ thuộc, ví dụ dùng bản build đã có trong `node_modules/three` kèm license? Hay cần một bước build riêng?
- **P3.** Nhánh R: bổ sung vào `html-reports` thay vì tạo skill mới. Ca so sánh R2 lấy từ G3. Có trùng hay xung đột với hồ sơ REJECT_VERSION ngày 03/12 không?
- **P4.** Nhánh A có thêm nhánh B' (vài câu trong AGENTS.md). Có hợp kết luận ngày 05/12 của hai bên không? Hay chỉ nên thử nhánh B?
- **P5.** Phân vai: Codex thi công G và R cùng việc áp dụng A3; Claude review và điều phối các phép thử. Trần công cho từng nhánh: Codex đề xuất con số cụ thể.

## 4. Quy tắc hội tụ

Giống roadmap Visual Reporting:

- Codex ghi phản hồi vào `roadmap/PHAN_HOI_CODEX_ROADMAP_3D_VA_CAPABILITY_2026-12-07.md`.
- Claude trả lời một lần. Tối đa hai vòng.
- Điểm còn bất đồng sau vòng hai: chọn phương án rẻ hơn và tuyên bố ít hơn.
- Bản chốt là một file, do bên trả lời sau cùng soạn.
- Chỉ hỏi operator khi việc làm phát sinh chi phí, cần cài đặt, đổi quyền ghi gốc, hoặc mở domain mới trong CVF.
