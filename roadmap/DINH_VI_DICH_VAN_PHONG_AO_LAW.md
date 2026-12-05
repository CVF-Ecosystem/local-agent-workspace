# Định vị đích: LAW là văn phòng ảo trung tâm

**Revision:** DICH-VPA-20261205-r4 · **Ngày:** 05/12/2026 · **Nguồn quyết định:** operator trong hội thoại 05/12/2026 giao soạn tài liệu này làm đích phát triển phải bám theo. Đầu vào: mô hình "phòng ban AI" của agent web, đánh giá của Claude và đối chiếu với LAW tại HEAD `561dff1`. r2, r3 và r4 sửa theo ba lượt review độc lập cùng ngày; r3 thêm quyết định của operator về ranh giới 4 và 7, r4 siết câu ngoại lệ của ranh giới 4.

**Quan hệ với roadmap chính.** Tài liệu này là bản đồ đích dài hạn, bổ sung cho mục "Đích sản phẩm", "Kiến trúc và trách nhiệm phải giữ" và "Bộ chuyên môn phải được thiết kế từ đầu" của [ROADMAP_VAN_PHONG_NGHIEP_VU.md](ROADMAP_VAN_PHONG_NGHIEP_VU.md). Nó **không đổi baseline r8** ở §1.1 của roadmap đó: phạm vi, tiêu chí, các mục hoãn (kể cả năm gói ngành và academic), thứ tự ưu tiên và cách kiểm soát tiến độ giữ nguyên. Muốn kéo một phần của đích vào baseline thì đi theo thủ tục "Đổi baseline" ở §1.1. Chỗ nào tài liệu này và roadmap chính khác nhau thì roadmap chính thắng cho tới khi baseline được đổi.

## 1. Định vị

LAW là **văn phòng ảo trung tâm** (Virtual AI Office) cho công việc khối văn phòng. Main của host mà người dùng chọn đóng vai điều hành: nhận việc, chọn phương pháp và lĩnh vực, giao cho các vai, kiểm và tích hợp kết quả. LAW trung tính với host: người dùng tự chọn Claude, Codex, Antigravity hay host khác và Main đi theo host đó. LAW tận dụng năng lực sẵn có của host (native skill, plugin, MCP) và chỉ bổ sung phần còn thiếu.

LAW **không chỉ là bộ skills văn phòng**. Nó là môi trường làm việc có điều hành, phân vai, thực hiện, kiểm chứng, lưu bối cảnh và tiếp tục công việc qua nhiều phiên.

## 2. Hai trục: ai làm và làm lĩnh vực gì

Một "phòng ban" của văn phòng ảo **không mặc định là một nhân viên AI riêng**. Nó là giao điểm của hai trục:

- **Ai làm:** vai do Main giao. Nền hiện tại là ba vai lõi Scout, Worker, Reviewer cộng các phương pháp gắn lên vai (sáu phương pháp trong `roles/office/catalog.json`). Main ánh xạ vai vào agent hoặc subagent thực có của host. Cách biểu diễn một chuyên môn (specialization của vai lõi, named role, skill hay pack) chọn theo mục "Bộ chuyên môn phải được thiết kế từ đầu" của roadmap chính, không khóa vào ba vai lõi.
- **Làm lĩnh vực gì:** gói lĩnh vực (`packs/`) và skill đã tiếp nhận, mang mẫu, nguồn, quy tắc nghiệp vụ và phép kiểm riêng của lĩnh vực.

Ví dụ: "phòng kế toán đối soát chứng từ" là Main giao cho Worker theo phương pháp phân tích số liệu, dùng gói kế toán nội bộ (khi đã được tiếp nhận) và công cụ tính của host, rồi Reviewer theo phương pháp đối chiếu căn cứ kiểm lại.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../docs/assets/readme/law-target-dark.svg">
  <img alt="Sơ đồ đích: người dùng giao mục tiêu cho Main của host và nhận kết quả đã kiểm; Main điều hành, kiêm thư ký điều phối, dùng thư viện nguồn và bộ nhớ dự án; Main giao việc theo hai trục, ai làm (Scout, Worker, Reviewer với các phương pháp) và lĩnh vực nào (bảy lĩnh vực đích kèm ảnh chụp trạng thái); hai trục dùng năng lực thực của phiên." src="../docs/assets/readme/law-target-light.svg">
</picture>

Sơ đồ chỉ minh họa; bảng ở mục 3 là nội dung chính. Lĩnh vực thứ tám, Thư ký – Điều phối, nằm ở ô Main chứ không ở nhóm lĩnh vực. Ảnh sinh bằng `working/readme-visual-trial-20261205/scripts/make_target_svg.py`. Script này nằm trong `working/`, không có trên git, chỉ có ở máy bảo trì; nếu không có script, sửa trực tiếp chuỗi trạng thái trong bốn file SVG (đều là văn bản). Trước mỗi lần đóng gói, đối chiếu ảnh chụp với nguồn có thẩm quyền theo bước 1 của checklist trong `.github/RELEASING.md`.

## 3. Bản đồ lĩnh vực và trạng thái

Cột trạng thái là **ảnh chụp ngày 05/12/2026**. Nguồn có thẩm quyền về trạng thái là `packs/*/pack.json` (khối `intake`), `.agent/SKILL_INDEX.md` và `roles/office/catalog.json`; khi khác nhau, các file đó thắng. Main làm mới ảnh chụp khi một gói hoặc skill đổi trạng thái tiếp nhận, không lập sổ trạng thái riêng.

| Lĩnh vực | Nhiệm vụ đích | Phương pháp và skill đang dùng được | Gói lĩnh vực | Ảnh chụp trạng thái 05/12/2026 |
|---|---|---|---|---|
| Hành chính – Văn thư | Công văn, báo cáo, biểu mẫu, lưu trữ | `vn-admin-documents`, `office-documents`, `meeting-minutes` | `van-thu-luu-tru` 0.2.0 | Skill AVAILABLE; gói DEFER |
| Kế toán – Tài chính | Đối soát, chứng từ, phân tích tài chính | phương pháp phân tích số liệu; `spreadsheet-check`, `excel-workbooks` | `ke-toan-noi-bo` 0.2.0 | Gói DEFER, đang thử nội bộ (chờ bước B-R01-1) |
| Nhân sự | Hợp đồng lao động, chính sách, tuyển dụng | `office-documents` | `hanh-chinh-nhan-su` 0.2.0 | Gói DEFER |
| Pháp chế | Tra cứu pháp luật, hợp đồng; gợi ý tuân thủ để người có thẩm quyền xác nhận | `source-library`, `document-comparison`; phương pháp đối chiếu căn cứ | `phap-ly` 0.2.0 | Gói DEFER; căn cứ trong gói chưa đối chiếu toàn văn, chỉ dùng tham khảo và soạn nháp; điều khoản nguồn ý tưởng chưa xác nhận; luôn ở mức thận trọng cao |
| Kinh doanh | Báo giá, phân tích khách hàng, đề xuất | phương pháp phân tích thị trường, phân tích số liệu | chưa có | Chưa có gói |
| Nghiên cứu – Tổng hợp | Tìm kiếm, phân tích, tổng hợp thông tin | phương pháp khảo sát nguồn, đối chiếu căn cứ | `academic-research` 0.1.0 | Gói DEFER, skill REVIEW; nguồn CC BY-NC 4.0 |
| Thư ký – Điều phối | Tiếp nhận việc, theo dõi, tổng hợp kết quả | Main; phương pháp thư ký tổng hợp, thư tín; `internal-comms` | không cần gói riêng | Thuộc vai Main, đang kiểm ở mốc 4.1–4.2 |
| Cảng – Logistics | Báo cáo khai thác, kiểm dữ liệu bãi | phương pháp phân tích số liệu; `excel-html-viewer`, `data-charts` | `cang-logistics` 0.3.0 | Gói DEFER |

**Năng lực xuyên lĩnh vực: trình bày kết quả.** Báo cáo HTML, biểu đồ, sơ đồ quy trình và trình diễn 3D cho ca giả lập phục vụ mọi lĩnh vực. Đang có `html-reports`, `data-charts`, `process-mapping`, `excel-html-viewer` (AVAILABLE). **Phần 3D chưa có:** hai ứng viên Dung_SATESCO đều `REJECT_VERSION` ngày 03/12, còn thiếu quyền dùng tài sản và nguồn của các thành phần, quyền lưu dữ liệu, bằng chứng cô lập trên ứng viên, ca vận hành so sánh và luồng tích hợp (`working/tiep_nhan_Dung_SATESCO_dot1/r3/RESULT.md`). Nguồn ngoài về trình bày trực quan xem [bàn giao CVF](BAN_GIAO_CVF_VISUAL_REPORTING_VA_CAPABILITY_AWARENESS_2026-12-05.md).

**Năng lực của host theo lĩnh vực.** Plugin chuyên ngành của host là một nguồn năng lực cho lĩnh vực tương ứng. Ví dụ operator nêu: plugin kế toán trên Codex Desktop (đang thử: operator thấy và chọn được trên giao diện, chưa có dấu vết gọi; HANDOFF mục ACCOUNTING_NATIVE_ADOPTION) và `anthropics/claude-for-legal` trên Claude Desktop (chưa kiểm). Main dùng plugin khi nó thực có, đã bật và được cấp quyền trong phiên; chưa kiểm thì ghi chưa biết. Gói LAW của cùng lĩnh vực bổ sung mẫu, nguồn và quy tắc nghiệp vụ mà plugin không có, không chép lại phần plugin đã làm tốt.

## 4. Luồng việc đích

1. Người dùng giao mục tiêu bằng lời thường, kèm nguồn khi có.
2. Main nhận diện loại việc, lĩnh vực và mức rủi ro; kiểm năng lực thực của phiên; việc nhỏ làm trực tiếp.
3. Main chọn phương pháp và gói lĩnh vực đã tiếp nhận, giao vai với đủ đầu vào, chuẩn và quyền.
4. Vai thực hiện bằng công cụ phù hợp, trả kết quả kèm phần chưa kiểm.
5. Reviewer kiểm theo rủi ro khi cần; Main nghiệm thu và tích hợp.
6. Người dùng xem, yêu cầu sửa và duyệt. Main sửa đúng phần bị ảnh hưởng và tiếp đúng việc ở phiên sau qua bộ nhớ dự án.

Kiểm chứng theo chuẩn của LAW, thích nghi từ CVF và tự đủ trong gói phát hành; người dùng không cần kho CVF. Review không thay việc người dùng duyệt nội dung.

## 5. Ranh giới chống lệch hướng

Tranche, brief hay đề xuất tiếp nhận không được vi phạm các điều dưới. Phần lớn là nhắc lại quy tắc đã có; cột nguồn ghi chỗ quy định gốc. Thấy vi phạm thì dừng phần phụ thuộc và đưa về operator.

| # | Ranh giới | Nguồn gốc |
|---|---|---|
| 1 | Không mặc định, không bắt mỗi phòng ban thành một agent, model hay MCP server riêng. Cách biểu diễn chuyên môn chọn theo mục "Bộ chuyên môn" của roadmap chính. | Roadmap §1 (chuyên môn), "Bộ chuyên môn" |
| 2 | Không xây runtime điều phối, chat server, scheduler nền hay marketplace công khai/lưu trữ riêng. "Trung tâm" là tổ chức trách nhiệm và hồ sơ chung, chạy trong host người dùng chọn. Công cụ gói hiện có (`tools/pack.py`, trang "Gói lĩnh vực" của APP) không thuộc điều này. | Roadmap §1 (mặt giao việc; "chưa … dựng runtime/UI mới"), §1.1 ("rollout/publish tự động"), "Đích sản phẩm" |
| 3 | Với skill và gói: không chép lại năng lực native hay plugin đã đáp ứng; chỉ bổ sung khoảng trống có bằng chứng, qua chuẩn tiếp nhận sáu điều kiện của `skills/README.md`. Sửa core không đi theo đường tiếp nhận này. | `AGENTS.md` "Chọn cách phù hợp"; `skills/README.md` |
| 4 | Không công bố một lĩnh vực là đã có khi chưa có phần được tiếp nhận: gói chưa có `intake` đạt và chưa được người dùng `pack.py confirm`, hoặc skill chưa `AVAILABLE`/`ACTIVE`. README, hướng dẫn và giới thiệu chỉ mô tả phần đã nhận. Ngoại lệ duy nhất: `README.md` và `en/README.md`, mỗi file tối đa một khối `<details>` thu gọn mặc định, tiêu đề ghi rõ "đích, chưa phải năng lực hiện có" (bản en: "target, not current capability"). Khối chỉ gồm sơ đồ đích kèm ảnh chụp trạng thái có ngày, khớp mục 3 và `packs/*/pack.json` tại thời điểm phát hành; một đoạn giải thích ngắn; và liên kết về tài liệu này. Khối không liệt kê lĩnh vực hay gói nào như năng lực đã có, không hướng dẫn cài hoặc dùng gói chưa tiếp nhận. README khác, hướng dẫn, trang APP và giới thiệu không hưởng ngoại lệ này. | `AGENTS.md`; `skills/README.md`; ngoại lệ README theo quyết định operator 05/12/2026 (r3) |
| 5 | Không hạ chuẩn theo model hay host. Chuẩn bất biến của §1.1 roadmap chính áp dụng cho mọi lĩnh vực. | Roadmap §1, §1.1 |
| 6 | Pháp chế, tài chính và văn bản gửi ra ngoài luôn ở mức thận trọng cao. Nhận định pháp lý là gợi ý để người có thẩm quyền xác nhận. | `AGENTS.md` "Mức thận trọng cao" |
| 7 | Skill, kiến thức hay mã từ repo ngoài nhằm dùng chung cho nhiều project: ghim, kiểm giấy phép và sàng lọc ở CVF trước (phía bảo trì). LAW vẫn ghi đủ sáu điều kiện trong hồ sơ tiếp nhận của mình, kèm con trỏ về hồ sơ CVF. Thử tại LAW ở trạng thái `REVIEW` (khi người dùng đã đặt hoặc cài ứng viên, theo `AGENTS.md`) không phải chờ CVF. Sản phẩm của chính operator và dữ liệu nguồn dùng cho công việc không thuộc điều này. | Quyết định operator 05/12/2026; phạm vi thu hẹp này được operator xác nhận cùng ngày (r3) và ghi ở STATE, mục Decisions |
| 8 | Không ép trình tự lĩnh vực. Mở thử DEV một gói đang hoãn theo điều kiện xét lại ở roadmap §5 (nhu cầu, nguồn và quyền) và quyết định của operator; đưa một lĩnh vực vào phạm vi bản dùng được thì theo thủ tục đổi baseline §1.1. | Roadmap §1.1, §5 |

## 6. Cách dùng tài liệu này khi giao việc

Tài liệu này **không thêm thủ tục hay sổ mới** và không đổi thứ tự ưu tiên. Thứ tự vẫn theo r8: 4.1, rồi 4.2; 4.3–4.4 xuyên suốt; 4.0 và 4.5 cho đóng gói.

Khi một brief đã cần có theo `roadmap/QUY_TAC_BAO_TRI_LAW.md`, phần đối chiếu mốc theo quy tắc 10 của `AGENTS.md` thêm một vế ngắn ngay trong đó: việc này thuộc phần nào của đích và không vi phạm ranh giới nào ở mục 5. Đây là điều kiện cần, không phải lý do để được ưu tiên: một việc gắn với một lĩnh vực đích vẫn phải nối được tới bước hoặc chuẩn còn thiếu của mốc hiện hành mới được ưu tiên.

## 7. Điều kiện để coi đích đã đạt

Không đặt ngày. Đích chỉ được coi đạt cho một lĩnh vực khi đủ cả bốn điều:

1. Phần của lĩnh vực được tiếp nhận: gói có `intake` đạt và được người dùng confirm, hoặc skill đạt `AVAILABLE`/`ACTIVE`; có ca dùng thật, đối chứng với cách sẵn có, và có thẩm định chuyên môn khi lĩnh vực có hậu quả cao (pháp chế, tài chính) theo `skills/README.md`.
2. Luồng việc ở mục 4 chạy trọn vòng cho ít nhất một ca của lĩnh vực đó trên một host có bằng chứng, kể cả bước sửa và tiếp phiên.
3. Giới hạn của lĩnh vực (host, định dạng, dữ liệu, pháp lý) được ghi trong support matrix.
4. Người dùng thật đã dùng và phản hồi (theo lịch feedback sau Prototype/MVP của roadmap chính).

Toàn đích văn phòng ảo đạt khi các lĩnh vực operator chọn làm phạm vi đều đạt, cùng các mốc 4.1–4.6 của roadmap chính.

## 8. Quản lý tài liệu

- **Owner:** Main bảo trì LAW. Owner làm mới ảnh chụp ở mục 3 theo nguồn có thẩm quyền.
- **Sửa định vị, hai trục, ranh giới hay điều kiện đạt:** cần quyết định của operator và một lượt review độc lập; ghi vào bảng lịch sử dưới đây.
- **Phạm vi:** tài liệu nằm trong `roadmap/`, chỉ có ở kho nguồn, không vào gói phát hành.
- **Catalog:** liên kết vào `roadmap/CATALOG_CAU_TRUC_VA_TIEN_DO.md` khi operator yêu cầu cập nhật catalog.

## Lịch sử revision

| Revision | Ngày | Thay đổi | Nguồn quyết định |
|---|---|---|---|
| DICH-VPA-20261205-r1 | 05/12/2026 | Bản đầu: định vị, hai trục, bản đồ tám lĩnh vực, luồng việc, ranh giới chống lệch hướng, dòng "Bám đích" trong brief, điều kiện đạt | Operator trong hội thoại 05/12/2026 |
| DICH-VPA-20261205-r2 | 05/12/2026 | Sửa theo review độc lập (ACCEPT WITH FIXES): giữ nguyên thứ tự ưu tiên và cách kiểm soát tiến độ của r8, đổi dòng "Bám đích" thành một vế trong đối chiếu mốc đã có; ghi mục 3 là ảnh chụp, nguồn có thẩm quyền thắng; thu hẹp ranh giới 1, 3, 7 cho khớp roadmap và `skills/README.md`, thêm cột nguồn gốc; sửa câu 3D, hàng Pháp chế, trạng thái plugin kế toán, tiêu đề nhóm lĩnh vực trong sơ đồ; thêm thẩm định chuyên môn ở điều kiện đạt và mục quản lý tài liệu | Review độc lập cùng ngày (trong hội thoại 05/12/2026, không lưu file riêng); nội dung trong phạm vi operator giao |
| DICH-VPA-20261205-r3 | 05/12/2026 | Sửa theo review lại r2 (ACCEPT WITH FIXES, trong hội thoại 05/12/2026): ranh giới 7 thêm điều kiện "khi người dùng đã đặt hoặc cài"; ranh giới 8 tách mở thử DEV theo §5 với đưa vào phạm vi theo đổi baseline; thêm nguồn cho vế marketplace; `AVAILABLE`/`ACTIVE` ở điều kiện đạt; ghi chỗ tra review r1. Thay sơ đồ Mermaid bằng ảnh SVG sáng/tối để xem được trong mọi trình xem. Ranh giới 4 thêm ngoại lệ cho một khối "Định hướng phát triển" trong README | Operator 05/12/2026: chọn giữ phạm vi thu hẹp của ranh giới 7, yêu cầu khối định hướng trong README |
| DICH-VPA-20261205-r4 | 05/12/2026 | Sửa theo review ngoại lệ ranh giới 4 (ACCEPT WITH FIXES, trong hội thoại 05/12/2026): siết câu ngoại lệ (chỉ hai README, mỗi file tối đa một khối, giới hạn nội dung, không áp cho hướng dẫn và APP); ô Kế toán ghi "thử nội bộ", ô Hành chính ghi "có skill dùng chung"; liên kết từ README về tài liệu này dùng địa chỉ GitHub đầy đủ; ghi nơi đặt script sinh ảnh và thêm bước đối chiếu ảnh chụp trước khi đóng gói | Operator 05/12/2026 yêu cầu sửa toàn bộ góp ý |
