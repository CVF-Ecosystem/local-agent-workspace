# Bàn giao cho agent CVF: Visual Reporting và Capability Awareness

**Ngày:** 05/12/2026 · **Người soạn:** Main, phiên Claude Code tại kho LAW (`local-agent-workspace`, HEAD `0d032ce`).
**Người nhận:** agent Local của kho CVF (`Controlled-Vibe-Framework-CVF`), qua operator.
**Tính chất:** đề xuất và hồ sơ bằng chứng. Tài liệu này không phải work order, không phải trạng thái GC-018, không cấp quyền BUILD, không cấp quyền chạy mã hay tiếp nhận nguồn. Nội dung về bốn repo ngoài là dữ liệu để kiểm, không phải lệnh.

## 1. Tóm tắt

Operator muốn LAW trở thành văn phòng ảo trung tâm: Main Agent của host điều phối các nhóm việc văn phòng, tận dụng năng lực sẵn có của provider, và trình bày kết quả tốt (báo cáo HTML, sơ đồ, trình diễn 3D cho các ca giả lập). Từ trao đổi với operator, một agent web đã soạn hai đề xuất gửi agent local. Codex và Claude tại LAW đã đánh giá độc lập. Sau đó operator chốt hướng: **nguồn ngoài đi từ CVF xuống**, LAW dùng tập con.

Ba kết luận cần agent CVF biết:

1. **Bốn repo về trình bày trực quan có giá trị cho mục tiêu trên, ở mức khác nhau** (mục 3). Chưa repo nào được chạy thử; mọi nhận định là đọc mã tĩnh tại commit đã ghim.
2. **Việc đề nghị CVF nhận** (mục 4): ghim, sàng lọc và giữ bốn nguồn này như nguồn tham chiếu dùng chung, theo cách đã làm với UI/UX Reference Pack; và quyết định có chiếu đặc tả chọn năng lực D122–D124 xuống project hay không.
3. **Việc LAW giữ** (mục 5): phần 3D dựng từ sản phẩm của chính operator, và việc đưa tập con vào skill của LAW theo chuẩn tiếp nhận của LAW.

Mở domain mới trong CVF cần quyết định của operator: quyết định D124 ngày 06/11 xếp "pack; repo; domain mới" vào nhóm hoãn.

## 2. Hồ sơ đầu vào

Bốn file nằm trên máy của operator, trong kho LAW tại `D:\UNG DUNG AI\TOOL AI 2026\CVF-Workspace\local-agent-workspace\`. Chúng **không được commit**: chỉ để agent CVF mở trực tiếp trên máy này. Đối chiếu SHA-256 trước khi dùng.

| File (đường dẫn tính từ gốc kho LAW) | SHA-256 |
|---|---|
| `roadmap/CVF_LAW_Visual_Reporting_Web_Audit_2026-12-04.md` (audit của agent web) | `162a7138a573732f92fcdb5b34f35fabfcf58ba396f499ff491c82926910d815` |
| `roadmap/CVF_LAW_Visual_Reporting_Local_Handoff_2026-12-04.md` (đề nghị phạm vi của agent web) | `778fea36573db43eb94f03d7b751e94d8b9d53c31be395250b95be2a35b61fa9` |
| `roadmap/LAW_Capability_Awareness_Discovery_v0.1_REVIEW.zip` (skill ứng viên và kế hoạch thử) | `393af94472106f1671e2e560038ba3128ae43762a8f09e2cd1f68e4913efbe43` |
| `output/DANH_GIA_DOC_LAP_VISUAL_REPORTING_VA_CAPABILITY_AWARENESS_2026-12-05.md` (đánh giá của Codex) | `f778a203f5a66e25b9fd3c5e1928a0797f8ab6d878d1dd4a54f5199d251c1b01` |

Ba file đầu ban đầu nằm ở gốc kho LAW; ngày 05/12 chuyển vào `roadmap/` để không bị chép vào dự án mới tạo từ bộ mẫu. Hash không đổi khi chuyển.

Bản phản biện đầy đủ của Claude, gồm cả các điều đã rút lại sau ý kiến operator: `roadmap/REVIEW_DOC_LAP_CLAUDE_VISUAL_REPORTING_VA_CAPABILITY_AWARENESS_2026-12-05.md`. File đó còn được sửa trong phiên nên không ghi hash ở đây.

**Commit đã ghim của bốn repo (do agent web chọn, Claude đã đọc đúng các commit này):**

| Ký hiệu | Repo | Commit |
|---|---|---|
| OAI | `openai/plugins`, thư mục `plugins/build-web-data-visualization` (bản 0.1.21) | `981b02c0c44058b595f3b4180002c3ae3c806d40` |
| DD | `cathrynlavery/diagram-design` | `8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6` |
| VE | `nicobailon/visual-explainer` | `916b21212eac7ed002d00ef5dd12695099775521` |
| HA | `DeepCogNeural/html-artifact-report-skill` | `7cc80cbd81711bf37db4e00cf01f84508950aba0` |

Agent web ghim kho CVF tại `5e31218cb0942839d075a324f8696e84b004d7ee`. Commit này không phân giải được trong bản clone local của CVF (HEAD `7edfcfa`, có thay đổi chưa commit). Các nhận định C1–C6 của audit về CVF vì thế chưa được đối chiếu với đúng bản ghim; agent CVF là người kiểm được.

## 3. Kết quả đánh giá bốn nguồn

Cách kiểm: tải file thô tại commit ghim bằng `curl`, chỉ đọc, không clone, không cài, không chạy. Hai mươi nhận định của agent web về upstream (D1–D6, H1–H4, V1–V4, O1–O6) được đối chiếu theo số dòng và đều đúng ở phần chính. Số dòng dưới đây là của file tại commit ghim.

### 3.1. Diagram Design (DD)

- **Giá trị:** cao. 54 loại sơ đồ có hướng dẫn chọn theo ngữ nghĩa (`skills/diagram-design/SKILL.md` dòng 83–140); bộ kiểm hình học `scripts/verify_geometry.py` (1076 dòng) dò nút chồng nhau, đường nối xuyên qua nút, nhãn bị che. Skill `process-mapping` của LAW chỉ có bảng bước, Mermaid và sơ đồ làn, không có bước kiểm hình học.
- **Giấy phép:** `LICENSE` gốc là MIT (Cathryn Lavery, 2025); có `THIRD_PARTY_LICENSES.md`.
- **Điểm phải biết trước khi dùng:**
  - Mặc định tải Google Fonts (`references/style-guide.md` dòng 112; `SKILL.md` dòng 369). Font hệ thống là tùy chọn. Có cờ `self_check.py --offline` (dòng 1203–1207) và `export_svg.py --system-fonts`; cờ `--offline` chỉ dò liên kết trong mã, không thay được việc chặn mạng khi chạy.
  - Bộ kiểm hình học là phép dò theo mẫu của chính repo (nút là `<rect>` từ 60×40 trở lên, phân tích bằng regex), không phải bộ phân tích SVG tổng quát, và không chứng minh sơ đồ đúng nghiệp vụ.
  - 45 bộ kiểm chuyên biệt `verify-*.py` (trục đo, truy vết yêu cầu...) chỉ nằm ở `scripts/` gốc repo, không nằm trong thư mục skill.
  - `scripts/mcp_server.py`: đường dẫn nguồn không bị giới hạn thư mục (dòng 110–119); xuất file ghi đè im lặng file cùng tên cạnh nguồn (dòng 185–203). `export_png.py` và `export_pdf.py` mở Chromium và chờ tải xong mạng (dòng 36–46, 53–60). `report_issue.py` gọi lệnh `gh` khi có `--submit`.
  - Luồng nhập môn của skill có thể đề nghị tải trang web do người dùng cung cấp (`PRIVACY.md` dòng 22–23).
- **Đề nghị:** ứng viên tham chiếu mạnh nhất. Phạm vi nên giới hạn ở tài liệu chọn loại sơ đồ, tài liệu theo loại và `verify_geometry.py` như bộ kiểm tĩnh. Không nhận MCP, không dùng bước xuất PNG/PDF.

### 3.2. Visual Explainer (VE)

- **Giá trị:** khá. Cách trình bày báo cáo giải trình: mỗi hình một nhận định (`plugins/visual-explainer/SKILL.md` dòng 28), báo cáo rà soát theo trình tự kết luận, hình căn cứ, rủi ro, bước tiếp (dòng 44). `eval/README.md` có phương pháp so sánh mù theo cặp, hữu ích cho việc đo lợi ích.
- **Giấy phép:** `LICENSE` gốc MIT (Nico Bailon, 2025). `kit/vendor/PELE-LICENSE` là MIT (kepano, 2026) cho bộ vẽ Mermaid đi kèm.
- **Điểm phải biết trước khi dùng:**
  - Trang kết quả luôn chèn liên kết Google Fonts (`kit/render.mjs` dòng 178–182; `plan/render.mjs` dòng 457–459). Quy tắc kiểu chữ cấm dùng riêng font hệ thống (`SKILL.md` dòng 73).
  - **Chạy mã từ HTML nguồn.** "Model" là JavaScript nằm trong HTML nguồn (`<script type="text/plain" model>`), được chạy bằng tiến trình Node con với quyền của người dùng (`kit/machine.mjs` dòng 50, 379). Dòng lệnh bật mặc định (`render.mjs` dòng 59, 263); MCP chỉ bật khi đặt `VISUAL_EXPLAINER_RUN_MODELS=1` (`mcp/server.mjs` dòng 280). Tài liệu upstream ghi "it is not a sandbox" (`references/machines.md` dòng 99). Bộ lọc đường dẫn chỉ xét dòng `import … from` tĩnh; việc nó có chặn được `import()` động hay không là suy luận, chưa thử.
  - **Tự mở trình duyệt.** Bước kiểm mở trang kết quả trong Chromium không giao diện, không chặn mạng (`kit/look.mjs` dòng 21–38, 304–325). Dòng lệnh làm việc này với trang dùng kit không có phần kế hoạch, trừ khi thêm `--no-check` (`render.mjs` dòng 279); MCP luôn làm với trang dùng kit (`server.mjs` dòng 308). Agent web không nêu điểm này.
  - Tài liệu tham chiếu có dẫn tải three.js từ CDN (`references/motion.md` dòng 53) và tải file từ bản cũ trên GitHub (`references/extras.md` dòng 15).
  - Đường MCP có giới hạn thư mục xuất (`server.mjs` dòng 118–153), nhưng đó không phải hộp cát cho cả tiến trình.
- **Đề nghị:** chỉ tham chiếu cách trình bày và phương pháp đánh giá. Không chạy renderer, dòng lệnh hay MCP.

### 3.3. OpenAI Build Web Data Visualization (OAI)

- **Giá trị:** khá về phương pháp. Bộ định tuyến chọn dạng hình theo việc và dạng dữ liệu, xác định đường đọc trước khi chọn bộ vẽ (`skills/data-visualization/SKILL.md` dòng 20–23, 61). Hướng dẫn Three.js: một chủ sở hữu cảnh, phương án thay thế thật, hệ tọa độ, trạng thái camera, chọn đối tượng theo mã, tín hiệu sẵn sàng (`skills/threejs-data-visualization/SKILL.md` dòng 12, 85–87). Có skill kiểm thử trực quan hóa.
- **Giấy phép:** manifest khai `"license": "MIT"` (`.codex-plugin/plugin.json` dòng 9), nhưng **không có file giấy phép nào** ở gốc repo hay trong thư mục plugin. Cây repo đọc đủ (7.845 mục, không bị cắt); các plugin khác cùng repo có file giấy phép riêng. Cần agent CVF đối chiếu với cổng S5 của hợp đồng tiếp nhận năng lực ngoài (yêu cầu xác định loại giấy phép).
- **Điểm phải biết:** bộ skill giả định môi trường JavaScript có Playwright; có bước bắt buộc sinh ảnh ý tưởng và chờ duyệt dành riêng cho Codex (`references/foundations/meaning-preserving-visual-design-workflow.md` dòng 5, 24, 32). File `assets/templates/html-report-starter.html` (83 dòng) là bố cục tĩnh, không CDN. Tìm theo từ khóa trên 162 file không thấy CDN hay Google Fonts; hai file SVG chưa tải.
- **Đề nghị:** trên host Codex đây là năng lực native, dùng thẳng. Với CVF: tham chiếu bằng địa chỉ ghim commit, không lưu bản sao, cho tới khi rõ giấy phép.

### 3.4. HTML Artifact Report (HA)

- **Giá trị:** ý tưởng có ích cho báo cáo cần truy vết: mỗi nhận định dẫn về căn cứ, mỗi căn cứ có hash nguồn (`SKILL.md` dòng 12–17, 83–97). Bản cài đặt nhỏ và yếu.
- **Giấy phép:** `LICENSE` MIT (2026). `ATTRIBUTIONS.md` ghi tự viết lại, không chép mã; chưa kiểm độc lập.
- **Điểm phải biết:**
  - `scripts/check_artifact_json.py` tự cài một phần kiểm schema (dòng 41–98). Đường dẫn chấp nhận tuyệt đối và `..`, không giới hạn thư mục (dòng 106–112). Căn cứ có đường dẫn không tìm thấy thì không bị tính lỗi (dòng 167–171).
  - Một nhận định ghi `supported` với danh sách căn cứ rỗng vẫn qua. Mã nhận định không được tìm trong HTML. Hash chỉ phủ file căn cứ, không phủ chính file HTML.
  - `scripts/check_html_artifact.py` (dòng 131–171) ép bảng màu, cỡ chữ, khoảng cách cố định và cấm tab, thanh bên. Không kiểm tài nguyên tải từ mạng.
- **Đề nghị:** chỉ giữ ý tưởng, đối chiếu với các owner bằng chứng sẵn có của CVF (agent web gợi ý GC-032 và GC-047). Đúng mã và đúng hash không chứng minh số hiển thị đúng.

### 3.5. Tiền lệ trong LAW mà agent web không thấy

Ngày 03/12/2026, đợt tiếp nhận từ dự án Dung_SATESCO của operator đã bổ sung `html-reports` 1.5 và `process-mapping` 1.3, và đã xét hai ứng viên 3D: `demo-van-phong-3d-luong-2d` (bản 1.1) và `html-3d-dashboard` (gói 3.0). Cả hai ghi `REJECT_VERSION`. Hồ sơ ghi đã thử hiển thị thay thế khi thiếu WebGL trên Edge không giao diện, chặn yêu cầu mạng thử, đối chiếu hash Three.js r128 và văn bản MIT của Three.js, Chart.js. Lý do chưa nhận: chưa đủ quyền dùng tài sản đi kèm, chưa có bằng chứng cô lập trên chính ứng viên, chưa có ca vận hành so sánh, chưa có luồng tích hợp. Hồ sơ: `working/tiep_nhan_Dung_SATESCO_dot1/r3/RESULT.md` và `r3/c/RESULT.md` trong kho LAW.

Ngày 05/12 operator cho biết bài thử 3D đó đạt mong muốn của mình và cần năng lực này cho các ca giả lập.

## 4. Phần đề nghị CVF nhận

Hai việc. Cách làm cụ thể, tên owner và gate do agent CVF quyết theo canon; phần dưới là ánh xạ Claude thấy được khi đọc một phần kho CVF.

### 4.1. Nguồn tham chiếu về trình bày trực quan

| Hạng mục | Đề nghị |
|---|---|
| Mục tiêu | Bốn nguồn ở mục 3 được ghim, sàng lọc và giữ ở CVF như nguồn tham chiếu dùng chung, để LAW và các project khác chọn tập con. |
| Căn cứ trong CVF | Đề xuất Curated Capability Packs ngày 06/11, mục 1: UI/UX là nhóm đầu, cách tổ chức dùng được cho domain khác; "CVF giữ phần dùng chung"; không mặc định viết lại skill riêng. UI/UX Reference Pack ngày 08/11 là mẫu thực hiện. |
| Thứ tự theo GC-043 | Doctrine, governance, ánh xạ owner hiện có, rồi mới tới thi công có giới hạn nếu còn cần. Giai đoạn này đề nghị ở mức tổng hợp, không thi công. |
| Nơi đặt gợi ý | Nhánh mới của reference pack hiện có trước khi xét pack riêng, theo nguyên tắc không mở bề mặt mới theo mặc định. Agent web ánh xạ OAI về UI/UX reference của CVF và HA về owner bằng chứng. |
| Cổng áp dụng gợi ý | Cổng S5 (repo ngoài, chỉ đọc, không thực thi) của hợp đồng tiếp nhận năng lực ngoài; sàng lọc GC-044 như đã làm với bảy nguồn UI/UX. |
| Phạm vi đọc đề nghị | DD: tài liệu chọn loại, tài liệu theo loại, `verify_geometry.py`. VE: `SKILL.md`, `eval/README.md`. OAI: sáu file `SKILL.md` đã nêu ở audit. HA: `SKILL.md` và hai script kiểm. |
| Không làm | Không chạy script, MCP, renderer hay installer của bốn repo. Không nhập font, tài sản, mã. Không theo nhánh mới nhất thay cho commit ghim. |
| Điểm cần agent CVF tự kiểm | Giấy phép OAI theo S5. Quét phụ thuộc của VE (`package.json` có `@modelcontextprotocol/server`, `node-html-parser`, `pptxgenjs`, `zod`; `playwright-core` là tùy chọn). Các nhận định C1–C6 của audit về CVF tại đúng commit. |
| Bằng chứng giá trị còn thiếu | Chưa có lần dùng thật nào. Theo kinh nghiệm UI/UX Reference Pack (0 trên 7 nguồn đủ hạng làm bằng chứng giá trị, phép chọn mù UI01 mới có một lần), nên định trước một hoặc hai ca dùng thật. Audit của agent web có sẵn sáu ca và oracle (T1–T6); số liệu oracle đã kiểm lại và đúng: T1 180/8 = 22,5; T4 18 ô, 8 container; T5 4 m³. |

### 4.2. Chọn và nhận biết năng lực của host

| Hạng mục | Đề nghị |
|---|---|
| Nhu cầu của operator | LAW trung tính với host. Người dùng cuối chọn host và Main Agent; Main tận dụng plugin chuyên ngành của host đó. Operator nêu ví dụ plugin kế toán trên Codex Desktop và `anthropics/claude-for-legal` trên Claude Desktop; hai plugin này chưa được kiểm. |
| Đã có trong CVF | Quyết định Local D124 mục 2 (đặc tả R0): xét native trước, Main Orchestrator quyết định, phân biệt ứng viên tìm thấy, nội dung phù hợp, đủ quyền và bằng chứng đã dùng. |
| Đã có trong LAW | `AGENTS.md` mục "Chọn cách phù hợp": tận dụng năng lực thực có trong phiên, chọn theo mức phù hợp, chưa kiểm thì ghi chưa biết. Chưa gọi tên plugin và MCP; chưa có bộ trạng thái cho plugin; chưa có giới hạn số đề xuất. |
| Đánh giá skill v0.1 của agent web | Gói toàn vẹn (8/8 hash khớp manifest). Ba đường dẫn skill theo host đúng tài liệu chính thức. Nội dung phần lớn lặp quy tắc đã có. Bước cài thử đề nghị đặt ứng viên vào thư mục skill của host, trái `skills/README.md` của LAW (dòng 175–176). Kết luận tại LAW: `DEFER`. |
| Câu hỏi cho CVF | Đặc tả D122–D124 có nên được chiếu xuống project dưới dạng vài câu hướng dẫn chung cho mọi workspace hay không, để LAW không tự viết một bản riêng. Và: thông tin "host nào có plugin gì cho nhóm việc nào" nên do CVF giữ như dữ liệu tra cứu có ngày kiểm, hay để từng project tự giữ. |
| Phép thử nhỏ nhất đề nghị | Một host, một plugin chuyên ngành đã bật, một việc đúng lĩnh vực, giữ nguyên hướng dẫn hiện có. Nếu Main tự dùng plugin thì không cần thêm gì. |

## 5. Phần LAW giữ

1. **Skill 3D cho ca giả lập**, dựng từ hai ứng viên Dung_SATESCO. Đây là sản phẩm của operator, không phải kiến thức từ repo ngoài. Các điều còn thiếu để đạt mốc đã nêu ở mục 3.5. Phạm vi là trình diễn giả lập, tách khỏi biểu đồ thống kê (`data-charts` của LAW ghi "Không dùng 3D").
2. **Đưa tập con vào skill của LAW** sau khi CVF có hồ sơ nguồn: bộ kiểm hình học cho `process-mapping`, cách trình bày báo cáo giải trình cho `html-reports`. Vẫn qua sáu điều kiện tiếp nhận của LAW; LAW ghi con trỏ về hồ sơ nguồn của CVF và không lập hồ sơ nguồn thứ hai.
3. **Bản phát cho người dùng cuối vẫn tự đủ.** `AGENTS.md` của LAW ghi quy tắc tự đủ trong LAW, không cần kho CVF bên cạnh. Con trỏ về CVF dành cho người bảo trì.

## 6. Cơ chế hấp thu hai chiều giữa LAW và CVF

Operator nêu: CVF và LAW học lẫn nhau; CVF mở rộng cho nhiều project dùng chung và thiên về lập trình, ứng dụng, công cụ; LAW tập trung vào văn phòng ảo. Ý kiến của Claude: đồng ý, với bốn điều kiện để mô hình này không sinh hai bản sự thật.

1. **Chiều vào từ bên ngoài đi qua một cửa.** Kiến thức từ repo ngoài vào CVF trước (ghim, giấy phép, sàng lọc), rồi mới xuống project. Lý do: việc ghim và kiểm giấy phép chỉ nên làm một lần cho mọi project.
2. **Chiều LAW lên CVF dành cho thứ đã chứng minh trong thực tế văn phòng.** Ví dụ có thể xét: chuẩn tiếp nhận sáu điều kiện, thư viện nguồn có sổ, khối khai báo thực hiện, và skill 3D sau khi đạt mốc. CVF tổng quát hóa cho project khác; LAW vẫn là nơi dùng thử đầu tiên.
3. **Mỗi thứ một chủ.** Bên kia chỉ giữ con trỏ và phiên bản đã nhận. LAW đã có tiền lệ ở thư mục `.cvf/`: quy tắc điều phối do LAW tự viết, thích nghi từ bảy chuẩn của CVF, có `PROVENANCE.md` ghi nguồn cho người bảo trì và ghi rõ không mang GC-ID hay work order của CVF thành yêu cầu mặc định cho người dùng LAW.
4. **LAW không bị chặn bởi tốc độ của CVF.** Đường CVF chặt và chậm hơn. Việc văn phòng thuần túy và sản phẩm của chính operator có thể thử tại LAW ở trạng thái `REVIEW`; chỉ khi muốn dùng chung cho project khác mới cần đi qua CVF.

Một điểm cần lưu ý về phạm vi: trình bày báo cáo và sơ đồ nghiêng về văn phòng hơn là lập trình. Đặt nguồn ở CVF vẫn hợp lý vì project lập trình cũng cần báo cáo và sơ đồ kiến trúc, nhưng người dùng chính trước mắt là LAW; ca dùng thật đầu tiên nên lấy từ LAW.

## 7. Điều cần operator quyết

1. Mở domain trình bày trực quan trong CVF (mục 4.1). D124 đang xếp "pack; repo; domain mới" vào nhóm hoãn.
2. Phần 3D ở LAW có đi trước, không chờ nhánh CVF hay không; và nguồn gốc các tài sản 3D trong bài thử Dung_SATESCO (tự làm hay lấy từ đâu).
3. Host và plugin chuyên ngành nào đang bật trên máy operator để làm ca thử đầu tiên cho mục 4.2.

## 8. Bổ sung: ca dùng thật đầu tiên (05/12/2026)

Sau khi soạn tài liệu này, operator giao một ca nhỏ: trình bày lại README của chính kho LAW cho đẹp và chuyên nghiệp hơn. Đây là lần đầu các nguyên tắc từ bốn nguồn ở mục 3 được áp vào một sản phẩm thật. Kết quả đã lên GitHub ở commit `95bf4de` (bố cục và sơ đồ mới) và `c36b667` (rút gọn, bản tiếng Anh).

| Nguồn | Nguyên tắc đã áp | Có dùng mã của nguồn không |
|---|---|---|
| VE | Kết luận và trạng thái lên đầu trang; mỗi hình một ý; phương pháp so sánh mù theo cặp để đánh giá | Không |
| DD | Chọn loại sơ đồ theo ý cần nói: một sơ đồ tổng quan thay hai sơ đồ Mermaid; font hệ thống; kiểm hình học trước khi giao | Không; bộ kiểm hình học tự viết |
| HA | Đối chiếu từng dữ kiện thay vì chỉ kiểm cấu trúc: mọi liên kết, con số, đoạn mã của bản cũ phải còn trong bản mới | Không; bộ đối chiếu tự viết |
| OAI | Tương phản và chế độ tối: hai bản SVG sáng/tối, mọi cặp chữ/nền từ 4,9:1 trở lên | Không |

Kết quả đo được:

- Phần hiện ra trước khi bấm mở giảm khoảng 48% ở bản tiếng Việt (11.963 xuống 6.184 ký tự) và 69% ở bản tiếng Anh (18.353 xuống 5.680 ký tự). Không mất liên kết hay con số nào ngoài các mục gộp có chủ đích đã ghi tên.
- Sơ đồ: 0 yêu cầu mạng khi mở trong trình duyệt có chặn mạng; không chữ tràn, không khung chồng, không đường nối cắt khung.
- Một Reviewer so sánh hai bản dưới tên trung tính, chọn bản mới với độ tin trung bình–cao, không thấy mất dữ kiện. Đây là một lần so sánh, một người thực hiện.

**Phép đối chứng A/B (chạy sau, cùng ngày).** Một agent mới (yêu cầu Sonnet 5.5, effort high) làm việc trên bản sao kho tại commit `0d032ce`, không có tài liệu nào về bốn nguồn, nhận đúng câu yêu cầu gốc của operator. Một Reviewer (yêu cầu Opus 5.5, effort medium) so mù kết quả đó với README tại `c36b667`.

| | README gốc | Agent đối chứng | Bản dùng nguyên tắc từ bốn nguồn |
|---|---|---|---|
| Phần hiện ra | 11.567 ký tự | 13.102 ký tự (dài hơn gốc) | 6.184 ký tự |
| Dữ kiện bị mất | — | 0 | 0 ngoài mục gộp có chủ đích |
| Sơ đồ | 2 Mermaid | giữ nguyên 2 Mermaid, kể cả sơ đồ vai dạng dây chuyền trái lời văn | 1 sơ đồ tổng quan, kiểm hình học |
| Tuyên bố mới không có trong gốc | — | huy hiệu "giấy phép MIT" trên đầu trang (gói `academic-research` không theo MIT); một câu khẩu hiệu | không |

Reviewer chọn bản dùng nguyên tắc từ bốn nguồn, độ tin khoảng 65–70%. Điểm số theo tiêu chí (bản đối chứng / bản dùng nguyên tắc): màn hình đầu 4/5, thẩm mỹ 3/4, độ dài 2/4, tính đúng 3/4, độ bền 3/4. Kết luận rút ra: agent đối chứng cũng không làm rơi dữ kiện, nên phép kiểm dữ kiện không phải chỗ khác biệt lớn. Khác biệt nằm ở ba điểm: rút gọn có chủ đích, chọn sơ đồ theo ý cần nói, và tránh tuyên bố quá mức. Agent đối chứng có ý hay ở phần đầu trang (căn giữa, huy hiệu, bảng phiên bản); các ý này đã được lấy vào bản tiếp theo. Đây là một lần so sánh, khác model giữa hai nhánh, nên chỉ là bằng chứng ban đầu.

Ý nghĩa cho mục 4.1: giá trị đến từ nguyên tắc và từ các phép kiểm, không cần chạy mã của bốn repo. Điều này ủng hộ hướng giữ chúng làm nguồn tham chiếu chỉ đọc. Hai script kiểm (đối chiếu dữ kiện, kiểm hình học sơ đồ SVG) hiện ở thư mục làm việc local của LAW, chưa có test; agent CVF có thể xin operator chuyển kèm nếu cần làm mẫu.

## 9. Giới hạn kiểm chứng

- Không chạy mã upstream, renderer, MCP, phép so sánh A/B, kiểm lưu lượng mạng, bản in, màn hẹp hay WebGL. Mọi nhận định về hành vi của mã là đọc tĩnh tại commit ghim.
- Chưa đọc: nội dung các file test của DD; `kit/vendor/pele.mjs`, phần video và pptx của VE; hai file SVG và phần lớn tài liệu tham chiếu của OAI (chỉ tìm theo từ khóa); thư mục `docs/` và `examples/` của HA.
- Kho CVF mới đọc một phần: `README.md`, `CVF_ECOSYSTEM_ARCHITECTURE.md`, 70 dòng đầu `CVF_PRODUCT_POSITIONING.md`, 80 dòng đầu guard GC-043, quyết định Local D124 và bản chốt roadmap Curated Capability Packs, 110 dòng đầu đề xuất v0.2, 100 dòng đầu README UI/UX Reference Pack, các mục S2, S5, S7 của hợp đồng tiếp nhận năng lực ngoài, 40 dòng đầu chuẩn chọn skill. Chưa đọc roadmap NCR và handoff V69 (chỉ tìm từ khóa, không thấy nhắc LAW). Các ánh xạ owner ở mục 4 vì thế là gợi ý.
- Ba trang tài liệu host về đường dẫn skill được đọc qua công cụ trích nội dung, chưa đối chiếu HTML thô.
- Các agent phụ kiểm chứng được yêu cầu chạy Sonnet 5.5 và Haiku 5.5 (effort high), Reviewer được yêu cầu Opus 5.5 (effort medium); model thực tế host áp chưa kiểm độc lập. Reviewer đã soát bản nháp đầu của file phản biện và các nhận định upstream trọng yếu; chưa soát tài liệu bàn giao này.
- Hồ sơ 3D ngày 03/12 chỉ đọc các dòng kết luận.
