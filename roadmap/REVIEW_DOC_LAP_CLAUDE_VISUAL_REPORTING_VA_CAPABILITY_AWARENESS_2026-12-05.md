# Phản biện độc lập của Claude: Visual Reporting và Capability Awareness

**Ngày:** 05/12/2026 · **Người thực hiện:** Main, phiên Claude Code local (điều phối), có bốn agent phụ kiểm chứng và một lượt Reviewer.
**Đối tượng phản biện:** ba file do agent web gửi và bản đánh giá của Codex.
**Tính chất:** ý kiến thẩm định. Không sửa LAW, không cài đặt, không chạy mã upstream, không chạy thử A/B.

## 1. Kết luận dành cho người quyết định

1. **Visual Reporting: chưa tiếp nhận nguồn nào trong bốn nguồn.** Tôi đồng ý với Codex. Bản audit của agent web làm cẩn thận và đúng ở các nhận định đã kiểm, nhưng nó đi từ bốn ứng viên chứ chưa đi từ một báo cáo cụ thể mà cách làm hiện tại của LAW trình bày chưa đạt.
2. **LAW đã có tiền lệ về 3D mà cả agent web lẫn Codex đều không dẫn.** Ngày 03/12/2026, đợt tiếp nhận Dung_SATESCO đã xét hai ứng viên 3D lấy từ chính dự án của anh/chị (`demo-van-phong-3d-luong-2d` và `html-3d-dashboard`), đã thử phương án thay thế khi máy thiếu WebGL, đã đối chiếu thư viện Three.js r128, và kết luận chưa nhận cả hai vì thiếu quyền dùng tài sản và bằng chứng trên ứng viên thật. Nếu cần 3D, điểm bắt đầu gần nhất là hồ sơ đó, không phải một nguồn ngoài mới.
3. **Capability Awareness v0.1: hoãn (`DEFER`).** Tôi đồng ý với Codex. Trong sáu hành vi cốt lõi của skill ứng viên, hai đã có sẵn trong quy tắc LAW, ba có một phần hoặc lệch nhẹ, một là mới. Chính hồ sơ của agent web cũng ghi rằng nếu thử không thấy giá trị thì bỏ skill và chỉ giữ cách làm. Ngoài ra, bước cài thử mà hồ sơ đề nghị trái một quy tắc của LAW (mục 4.3, điểm 1).
4. **Bản audit web bỏ sót một điểm an toàn đáng kể:** Visual Explainer tự mở trang kết quả trong trình duyệt không giao diện, không chặn mạng (mục 3.2). Bản của Codex cũng chưa nêu điểm này.
5. **Bản của Codex chính xác ở mọi điểm tôi kiểm lại được.** Có năm chỗ nên bổ sung, không chỗ nào làm đổi kết luận của Codex (mục 5).

**Ba việc cần anh/chị xác nhận:**

- Nhu cầu 3D: anh/chị muốn xét lại hai ứng viên 3D đã có trong hồ sơ 03/12 (đang chờ quyền dùng tài sản), hay muốn một hướng khác? Câu này quyết định bốn nguồn ngoài có còn đáng xét cho phần 3D không.
- Nếu muốn cải thiện báo cáo HTML thông thường: xin một báo cáo thật (đã bỏ thông tin nhạy cảm) mà anh/chị thấy chưa đạt, kèm một câu nói rõ chưa đạt ở đâu.
- File bàn giao của agent web coi CVF là gốc quản trị và đòi áp GC-018, GC-043 cho việc của LAW. `AGENTS.md` của LAW ghi quy tắc tự đủ trong LAW, không phụ thuộc kho CVF. Tôi đề nghị dùng chuẩn tiếp nhận sáu điều kiện của LAW; cần anh/chị xác nhận.

## 2. Phạm vi và cách kiểm

| File | SHA-256 |
|---|---|
| `CVF_LAW_Visual_Reporting_Web_Audit_2026-12-04.md` | `162a7138a573732f92fcdb5b34f35fabfcf58ba396f499ff491c82926910d815` |
| `CVF_LAW_Visual_Reporting_Local_Handoff_2026-12-04.md` | `778fea36573db43eb94f03d7b751e94d8b9d53c31be395250b95be2a35b61fa9` |
| `LAW_Capability_Awareness_Discovery_v0.1_REVIEW.zip` | `393af94472106f1671e2e560038ba3128ae43762a8f09e2cd1f68e4913efbe43` |
| `output/DANH_GIA_DOC_LAP_VISUAL_REPORTING_VA_CAPABILITY_AWARENESS_2026-12-05.md` (Codex) | `f778a203f5a66e25b9fd3c5e1928a0797f8ab6d878d1dd4a54f5199d251c1b01` |

- Main đọc đủ cả bốn file; ZIP giải nén vào thư mục tạm riêng, `sha256sum -c MANIFEST.sha256` báo 8/8 OK.
- Hai agent phụ (yêu cầu Sonnet 5.5, effort high) tải file thô tại đúng commit đã pin của bốn repo upstream bằng `curl`, chỉ đọc, và đối chiếu từng nhận định D1–D6, H1–H4, V1–V4, O1–O6 theo số dòng.
- Một agent phụ (yêu cầu Haiku 5.5, effort high) kiểm L1–L6 trên kho LAW, các ghi nhận của Codex về kho CVF, và mức trùng của skill ứng viên với `AGENTS.md`, `skills/README.md`.
- Một agent phụ (yêu cầu Haiku 5.5, effort high) mở ba trang tài liệu chính thức của host về đường dẫn skill.
- Reviewer (yêu cầu Opus 5.5, effort medium) soát bản nháp của file này với file upstream thô và quy tắc LAW, kết luận `ACCEPT WITH FIXES` với 15 góp ý. Bản này đã sửa theo các góp ý đó; Reviewer chưa đọc lại bản đã sửa. Main tự kiểm lại các dòng Reviewer dẫn trong `.agent/STATE.md`, `.agent/HANDOFF.md`, hồ sơ `working/tiep_nhan_Dung_SATESCO_dot1/r3/` và `skills/README.md`.
- Quyền gọi vai: operator cấp trong hội thoại ngày 05/12 cho riêng việc này. `python tools/execution_profile.py status` vẫn báo `NO_GRANT` cho Scout, Worker, Reviewer; tôi không sửa profile. Model thực tế mà host áp cho từng agent phụ chưa được kiểm độc lập.

## 3. Bản audit Visual Reporting của agent web

### 3.1. Độ chính xác

Hai mươi nhận định về upstream được kiểm theo dòng và đều đúng ở phần chính; số dòng lệch nhẹ ở vài chỗ. Sáu mô tả L1–L6 về LAW đều đúng, và cả sáu file không đổi từ commit pin `09190e0` đến HEAD `0d032ce`.

**Một chỗ mô tả thiếu điều kiện (D1).** Audit viết dòng 203 của `SKILL.md` Diagram Design "chỉ dẫn system-font/offline thay font web". Dòng đó chỉ áp dụng khi người dùng yêu cầu offline. Mặc định của Diagram Design là tải Google Fonts (`style-guide.md` dòng 112 ghi `web (default)`; `SKILL.md` dòng 369 ghi "no external except Google Fonts"). Audit vẫn cảnh báo đúng rủi ro này ở D2, ở phần kết luận ("dùng font hệ thống") và ở ca âm N1, nên đây là chỗ dễ hiểu nhầm chứ không làm sai kết luận.

### 3.2. Điểm bỏ sót và điểm bổ sung

**Điểm bỏ sót về an toàn.** Visual Explainer tự mở trang kết quả trong Chromium không giao diện để kiểm (`kit/look.mjs` dòng 21–38), và không chặn yêu cầu mạng nào (dòng 304–325). Dòng lệnh làm việc này với trang dùng kit và không có phần kế hoạch, trừ khi thêm `--no-check` (`render.mjs` dòng 279); đường MCP luôn làm với trang dùng kit (`server.mjs` dòng 308). Bước này bị bỏ qua khi máy không có `playwright-core` hoặc không khởi động được trình duyệt. Mọi `<script>` trong HTML nguồn sẽ chạy ở bước đó; Reviewer tìm tĩnh không thấy chỗ nào loại bỏ thẻ script, chưa chạy thử. Audit không nêu đường này. Diagram Design có bước tương tự khi xuất PNG/PDF (`export_png.py` dòng 36–46 mở Chromium và chờ tải xong mạng); audit có nhắc Playwright ở D1 và D5.

**Các điểm bổ sung, không phải lỗi của audit:**

| # | Phát hiện tại commit pin | Ý nghĩa |
|---|---|---|
| 1 | "Model" của Visual Explainer là JavaScript viết trong HTML nguồn, chạy bằng một tiến trình Node con với quyền của người dùng (`kit/machine.mjs` dòng 50, 379). Dòng lệnh bật mặc định; MCP phải bật bằng biến môi trường. Tài liệu upstream ghi "it is not a sandbox". Bộ lọc chỉ xét các dòng `import … from` tĩnh; việc nó có chặn được `import()` động hay không là suy luận, chưa thử. | Audit đã nêu đúng (V2, V3, N3, cổng H-G3). Tôi bổ sung mức độ: dùng dòng lệnh của VE trên một HTML không tin cậy là chạy mã tùy ý. |
| 2 | Các bộ kiểm chuyên biệt của Diagram Design (`verify-axonometric-plan.py`, `verify-requirement-traceability.py` và các bộ khác, 45 file) chỉ có ở `scripts/` gốc repo. Thư mục skill chỉ có `verify_geometry.py`. | Nếu chỉ chép thư mục skill thì không có các bộ kiểm chuyên biệt này. |
| 3 | Diagram Design có sẵn cờ `self_check.py --offline` (dòng 1203–1207) và `export_svg.py --system-fonts`. | Dùng được làm bước soát trước. Cờ này chỉ dò liên kết Google Fonts trong mã, không thay được việc chặn và ghi nhận mạng khi chạy mà audit yêu cầu ở cổng H-G2. |
| 4 | Xuất file của Diagram Design qua MCP ghi đè im lặng file cùng tên cạnh nguồn (`mcp_server.py` dòng 185–203); đường dẫn nguồn không bị giới hạn thư mục. | Audit đã nêu (D5). Tôi xác nhận và nhấn mạnh vì trái quy tắc 3 của LAW. |
| 5 | Plugin OpenAI khai `"license": "MIT"` trong manifest nhưng không có file giấy phép nào ở gốc repo hay trong thư mục plugin; cây repo đọc đủ, không bị cắt, và các plugin khác cùng repo có file giấy phép. Bộ skill giả định môi trường JavaScript có Playwright và bước sinh ảnh của Codex. | Audit đã nêu chuyện giấy phép và đã ghi không có bằng chứng bảo đảm HTML offline. Tôi xác nhận bằng cây repo đầy đủ. |
| 6 | Bộ kiểm của HTML Artifact Report cho qua một nhận định ghi `supported` với danh sách căn cứ rỗng, không tìm mã nhận định trong HTML, và không kiểm tài nguyên tải từ mạng. | Củng cố kết luận của audit: đúng mã và đúng hash chưa nói gì về số hiển thị. |

### 3.3. Phản biện về cách đặt vấn đề

1. **Chưa có vấn đề được chứng minh cho báo cáo thông thường.** Audit tự ghi "không có mẫu HTML thực tế của operator". Các "gap" ở bảng baseline vì thế là khả năng còn thiếu so với ứng viên, chưa phải điều người đọc báo cáo của LAW đang gặp.
2. **Agent web không thấy được tiền lệ local.** File bàn giao có yêu cầu agent local chỉ ra các phần đã có mà web không thấy. Có hai phần:
   - Đợt Dung_SATESCO ngày 03/12 đã bổ sung cho `html-reports` 1.5 (điều hướng, màn hẹp, in báo cáo nhiều mục) và `process-mapping` 1.3 (kiểm đích nhánh, điểm bàn giao). Audit đọc đúng hai phiên bản này nhưng không biết chúng vừa được bổ sung từ nhu cầu thật.
   - Cùng đợt đó đã xét hai ứng viên 3D và ghi `REJECT_VERSION` (`working/tiep_nhan_Dung_SATESCO_dot1/r3/RESULT.md`). Hồ sơ `r3/c/RESULT.md` ghi đã thử hiển thị thay thế khi thiếu WebGL trên Edge không giao diện, chặn yêu cầu mạng thử ở hai ngữ cảnh, đối chiếu hash Three.js r128 và văn bản MIT của Three.js, Chart.js. Lý do chưa nhận: chưa đủ quyền dùng tài sản, chưa có bằng chứng cô lập trên ứng viên thật, chưa có ca vận hành so sánh.
   Vì vậy các ca T4, T5 của audit (bãi container, đóng hàng) nếu mở thì nên dựng trên hồ sơ này, và phần hướng dẫn Three.js của OpenAI chỉ còn giá trị tham khảo.
3. **Kế hoạch thử lớn so với bằng chứng.** Sáu ca, năm cổng cứng, tám ca âm, ba nhánh A/B/C. Nếu chạy đủ ba nhánh và lặp hai lần cho T1–T3 thì tới khoảng 18 lượt sinh báo cáo, cộng chấm mù theo cặp bởi người hoặc reviewer. Audit có ghi điều chỉnh theo ngân sách và chỉ thử nhánh C khi nhánh B chưa đạt, nên con số này là mức trần. Tôi vẫn cho rằng một ca với một điểm yếu nêu trước là đủ để quyết định có đi tiếp hay không.
4. **Chi phí của 3D được liệt kê nhưng chưa được cân.** Audit có yêu cầu đo dung lượng file, kiểm giấy phép thư viện và thử máy chậm. Nó chưa đặt các chi phí đó cạnh lợi ích cho một báo cáo văn phòng. `data-charts` của LAW ghi "Không dùng 3D" cho biểu đồ; audit tôn trọng quy tắc này.
5. **Số liệu trong các ca thử đúng.** T1: 180 lượt / 8 giờ = 22,5 lượt/giờ. T4: 2 × 3 × 3 = 18 ô, 8 container. T5: 4 kiện × 1 m³ = 4 m³.
6. **Điểm mạnh nên giữ:** tách rõ điều đã thấy, suy luận và chưa biết; không chạy mã upstream; không chấm điểm gộp; ánh xạ đúng bốn skill đang phụ trách; và nhận định "kiểm manifest không phải kiểm sự thật" về HTML Artifact Report.

### 3.4. Phán quyết theo từng nguồn

| Nguồn | Phán quyết của tôi | So với audit web |
|---|---|---|
| OpenAI Build Web Data Visualization | Chỉ đọc tham khảo nguyên tắc chọn biểu đồ. Không chép nội dung. | Giống audit. |
| Diagram Design | Chưa thử. Nếu có một sơ đồ thật khó đọc, chỉ xét riêng `verify_geometry.py` như bộ kiểm tĩnh, với font hệ thống, sau khi được cấp quyền. Không nhận MCP, không dùng bước xuất PNG/PDF. | Audit xếp thử nghiệm hẹp ngay; tôi cho là cần một sơ đồ thật có vấn đề trước. |
| Visual Explainer | Không chạy renderer, dòng lệnh hay MCP. Ý tưởng bố cục (kết luận trước, mỗi hình một nhận định) có thể thử bằng `html-reports` hiện có, không cần mã của VE. | Audit để ngỏ phương án thay thế hẹp sau A/B. Với bước tự mở trình duyệt và việc chạy model mặc định, tôi đề nghị loại phương án nhận kit trong giai đoạn này. Đây là đánh giá của tôi. |
| HTML Artifact Report | Không nhận. Giữ lại một ý: thử sửa một số hiển thị xem quy trình có bắt được không. | Giống audit. |

## 4. Gói Capability Awareness v0.1

### 4.1. Điều kiểm được

- ZIP toàn vẹn. Ba đường dẫn skill theo host đúng với tài liệu chính thức: Claude Code `.claude/skills/`, Codex `.agents/skills/`, Antigravity `.agents/skills/`. Câu về Cowork không đọc `~/.claude/skills` có nguyên văn trên trang tài liệu Claude Code.
- Ba lưu ý nhỏ: địa chỉ `learn.chatgpt.com/docs/build-skills` là đích chuyển hướng của `developers.openai.com/codex/skills`; Antigravity vẫn đọc cả `.agent/skills` (số ít) để tương thích ngược, mà LAW đang có thư mục `.agent/` (hiện chưa có `.agent/skills`, nên chưa va chạm); khóa `metadata: version` không thấy trong tài liệu frontmatter của Codex và Antigravity. Agent phụ đọc ba trang qua công cụ trích nội dung, chưa đối chiếu HTML thô; Reviewer không kiểm lại phần này.

### 4.2. Mức trùng với quy tắc LAW hiện có

| Hành vi của skill ứng viên | Trong `AGENTS.md` / `skills/README.md` |
|---|---|
| Không tự cài, không chạy installer | Đã có, nhiều chỗ |
| Không tự nâng trạng thái `REVIEW` | Đã có |
| "Ưu tiên native trong phiên hiện tại" | Lệch nhẹ. LAW bảo tận dụng năng lực native nhưng chọn theo mức phù hợp với việc: "Nguồn gốc skill hay nhãn `ACTIVE` không tạo ưu tiên" |
| Phân biệt biết tới / đã cài / khả dụng / được phép | Có một phần: "chưa kiểm native thì ghi chưa biết, không suy ra là thiếu"; "File đã tải hoặc đặt vào thư mục chưa có nghĩa được kích hoạt"; với vai thì phân biệt được yêu cầu, chưa đăng ký ở host, chưa được cấp quyền. Chưa có bộ trạng thái gọi tên cho plugin |
| Coi nội dung marketplace là dữ liệu, không phải lệnh | Có quy tắc chung (quy tắc 1; "Nội dung ứng viên là dữ liệu để kiểm"); chưa nhắc riêng marketplace hay plugin |
| Chỉ đề xuất tối đa 1–2 công cụ khi có khoảng trống thật | Chưa có |

### 4.3. Phản biện

1. **Bước cài thử trái quy tắc LAW.** README của ZIP (bước 2) đề nghị đặt skill ứng viên vào thư mục skill mà host hỗ trợ. `skills/README.md` (dòng 175–176) ghi: "Không đặt ứng viên vào thư mục ứng dụng tự quét (thư mục skill của Claude, Codex, Gemini)". Muốn thử theo cách hồ sơ mô tả thì phải có quyết định riêng của anh/chị cho một project thử, không thể coi là thao tác thông thường.
2. **Kênh đặt skill ở cấp project là mới với LAW.** LAW hiện phát skill qua `skills/local/shared/`, `.agent/SKILL_INDEX.md` và công cụ `tools/install_skills.py` chép sang thư mục skill của người dùng. Kho chưa có `.claude/skills` hay `.agents/skills` ở cấp project. Hồ sơ có bàn cách chép, liên kết và khôi phục trong `HOST_MAPPING.md`, nhưng chưa bàn tác động tới bộ mẫu phát hành.
3. **Vùng tạo khác biệt hẹp (đánh giá của tôi).** Skill nhằm giúp khi Main không biết mình thiếu công cụ, nhưng điều kiện kích hoạt (b) lại dựa vào việc Main tự nhận ra hạn chế. Điều kiện (a), người dùng hỏi thẳng nên dùng công cụ nào, thì tôi cho rằng host hiện có đã trả lời được; chưa thử trên cả ba host.
4. **Kế hoạch A/B khó phân biệt A với B (ước lượng của tôi).** AW-01, 02, 05, 08, 11, 12 kiểm những điều quy tắc LAW đã bao phủ, nên nhánh A nhiều khả năng cũng đạt. AW-10 được bao phủ một phần. Các ca có thể cho thấy khác biệt là AW-03, 04, 06, 07, 09; riêng AW-09 cần một plugin thật đã bật trên host, khó dựng giống nhau giữa hai nhánh. Ngưỡng "8/10" trên chừng ấy ca không đủ để kết luận.
5. **Tôi đồng ý với Codex về nhiễu ở nhánh B:** thêm cùng lúc skill và câu nhắc trong `AGENTS.md` thì không biết phần nào tạo ra khác biệt.
6. **Nhu cầu gốc có thật nhưng skill không giải trọn.** Hồ sơ nêu người dùng khó theo kịp plugin mới. Skill tự ghi nó không chạy định kỳ và không tự báo tin; nhánh Discovery chỉ chạy khi được hỏi. Việc "cập nhật giúp tôi có gì mới" vẫn là một yêu cầu nghiên cứu anh/chị giao khi cần.
7. **Hồ sơ tự nhận chưa đọc được hợp đồng bàn giao** `03_CVF_HANDOFF_CONTRACT.md`; các trường bàn giao chưa đối chiếu với bản gốc.

**Phán quyết theo sáu điều kiện tiếp nhận của LAW:**

| Điều kiện | Kết quả |
|---|---|
| 1. Nhu cầu và phần tăng thêm | CHƯA ĐỦ BẰNG CHỨNG: chưa có ca nào cách hiện tại bỏ sót |
| 2. Xuất xứ | CHƯA ĐỦ BẰNG CHỨNG: gói toàn vẹn; tuyên bố tự viết toàn bộ chưa kiểm độc lập |
| 3. Quyền và an toàn | CHƯA ĐỦ BẰNG CHỨNG: gói chỉ có văn bản, nhưng nhánh Discovery dẫn agent đi đọc web và marketplace, và hành vi nạp của host chưa thử |
| 4. Hiệu quả đã kiểm | CHƯA ĐỦ BẰNG CHỨNG: chỉ có kế hoạch |
| 5. Dùng được, không gây hại phần đã có | CHƯA ĐỦ BẰNG CHỨNG: chưa thử host thật; có một chỗ lệch với quy tắc chọn công cụ của LAW (bảng 4.2) |
| 6. Phạm vi tái dùng | CHƯA ĐỦ BẰNG CHỨNG |

Kết luận: `DEFER`. Nếu sau này có một ca Main bỏ sót công cụ phù hợp, hướng tôi đề nghị xét trước là thêm vài câu vào hướng dẫn hiện có (bộ trạng thái cho plugin, giới hạn 1–2 đề xuất). Hồ sơ của agent web cũng để ngỏ hướng này.

## 5. Bản đánh giá của Codex

**Kiểm lại và khớp:** HEAD LAW `0d032ce` hơn pin một commit, sáu file L1–L6 không đổi; HEAD CVF `7edfcfa`, có thay đổi chưa commit (tôi đếm được 14 mục), commit pin `5e31218` không phân giải được ở local; mục UI01 ngày 21/11/2026 và ghi chú n=1; ZIP 9 file, 8 hash khớp; LICENSE gốc repo OpenAI trả 404; `renderPage` mặc định `models=true`; `NO_GRANT` cho ba vai.

**Đồng ý:** cả hai kết luận chính, nhận xét về nhiễu ở nhánh B, và việc chọn ca thử theo vấn đề người đọc gặp.

**Năm chỗ nên bổ sung:**

1. Codex viết "model" của Visual Explainer là "mã mô hình trạng thái của sơ đồ". Câu này đúng về kỹ thuật nhưng nhẹ về mức độ: đó là JavaScript trong HTML nguồn, chạy bằng Node với quyền người dùng.
2. Codex chưa nêu bước Visual Explainer tự mở Chromium và mặc định Google Fonts của Diagram Design.
3. Codex viết "Chưa có bằng chứng local để ưu tiên thử 3D". Hồ sơ 03/12 của chính LAW có bằng chứng liên quan (mục 3.3, điểm 2); nên dẫn nó, dù kết luận chưa ưu tiên vẫn đứng được.
4. Codex dẫn `LAW_Capability_Awareness_Discovery_v0.1_HANDOFF.md` làm nguồn và ghi nó trùng nội dung handoff trong ZIP. File này không có trong workspace; tôi không kiểm lại được câu đó. Đề nghị Codex ghi rõ file nằm ở đâu.
5. Codex chưa đối chiếu skill ứng viên với `AGENTS.md` theo từng hành vi và chưa nêu quy tắc cấm đặt ứng viên vào thư mục ứng dụng tự quét; bảng 4.2 và mục 4.3 điểm 1 bổ sung phần đó. Lý do `USE_NATIVE` của Codex dựa trên công cụ của riêng phiên Codex; Codex đã ghi đúng giới hạn với Cowork và Antigravity.

## 6. Bổ sung sau ý kiến operator (05/12/2026, trong hội thoại)

**Operator cho biết:**

- Cần trình diễn 3D cho các trường hợp giả lập, vì sinh động và hiệu quả thị giác cao. Báo cáo 3D đã làm trong Dung_SATESCO là bài thử và operator khá hài lòng.
- Hai đề xuất của agent web xuất phát từ trao đổi giữa operator và agent web, theo nhu cầu của operator. Operator không áp đặt, muốn thống nhất với agent local.
- Mục tiêu của Capability Awareness: LAW thành văn phòng ảo trung tâm, trung tính với host, tận dụng năng lực sẵn có của provider. Người dùng cuối tự chọn host và Main Agent. Ví dụ operator nêu: plugin kế toán trên Codex Desktop, `anthropics/claude-for-legal` trên Claude Desktop (tôi chưa kiểm hai plugin này).

**Điều chỉnh của tôi:**

1. **Rút lại lý do "chưa có nhu cầu được chứng minh" đối với 3D và đối với hướng tận dụng plugin của host.** Nhu cầu là quyết định nghiệp vụ của operator và đã được nêu rõ. Mục 1, câu hỏi xác nhận thứ nhất coi như đã trả lời.
2. **3D: đề nghị làm, nhưng nguồn chính là sản phẩm của chính operator chứ không phải bốn repo ngoài.** Phạm vi là trình diễn giả lập, tách khỏi biểu đồ thống kê, nên không đụng quy tắc "Không dùng 3D" của `data-charts`. Mốc đề nghị: một skill ứng viên trạng thái `REVIEW` dựng từ hai ứng viên 03/12. Những điều hồ sơ 03/12 ghi còn thiếu, cần đóng để đạt mốc: quyền dùng các tài sản 3D đi kèm; bằng chứng cô lập file và mạng trên chính ứng viên; một ca vận hành so sánh; luồng tích hợp vào LAW; điểm tích hợp cho phần xử lý nhãn. Từ bốn nguồn ngoài chỉ nên mượn danh mục kiểm của OpenAI cho Three.js (đọc tham khảo) và, nếu cần 2.5D nhẹ, cách chiếu trục đo của Diagram Design. Visual Explainer và HTML Artifact Report không liên quan tới 3D; phán quyết ở mục 3.4 giữ nguyên.
3. **Capability Awareness: đồng ý mục tiêu, chưa đồng ý cơ chế của bản v0.1.** Tôi thấy có hai thời điểm khác nhau:
   - *Lúc chọn host:* người dùng cần biết host nào có plugin nào cho phòng ban nào. Đây là thông tin tra cứu có ngày kiểm, hợp với một bảng "phòng ban → plugin theo host" hơn là một skill chạy trong phiên.
   - *Lúc làm việc:* Main phải nhận ra và dùng plugin đang bật. `AGENTS.md` đã yêu cầu tận dụng năng lực thực có trong phiên nhưng chưa gọi tên plugin và MCP. Nếu cần nhắc thêm, vài câu trong `AGENTS.md` (file luôn được nạp) chắc hơn một skill phải chờ host tự kích hoạt.
   Phép thử nhỏ nhất tôi đề nghị: một host operator đang dùng, một plugin chuyên ngành đã bật, một việc đúng lĩnh vực, LAW giữ nguyên. Nếu Main tự dùng plugin thì phần "lúc làm việc" không cần thêm gì. Nếu Main bỏ qua thì thêm câu nhắc và thử lại. Phán quyết `DEFER` cho ZIP v0.1 giữ nguyên cho tới khi có kết quả phép thử này.
4. Các đề nghị ở điểm 2 và 3 chưa được operator duyệt và chưa thi công.

### 6.1. Xét lại bốn nguồn theo mục tiêu văn phòng ảo trung tâm (sau phản hồi thứ hai của operator)

Operator hỏi vì sao tôi coi bốn nguồn là không cần cho mục tiêu này. Các mục 3 và 3.4 xét theo câu hỏi "đã có lỗ hổng được chứng minh chưa" (điều kiện 1 của chuẩn tiếp nhận). Xét theo mục tiêu sản phẩm thì trình bày trực quan là năng lực dùng chung cho mọi phòng ban, và đánh giá của tôi đổi như sau. Đây là đề xuất, chưa được duyệt, chưa thi công.

| Nguồn | Giá trị cho văn phòng ảo | Cách đưa vào LAW tôi đề nghị |
|---|---|---|
| Diagram Design | Cao. 54 loại sơ đồ và bộ kiểm hình học, trong khi `process-mapping` chỉ có bảng bước, Mermaid, sơ đồ làn và không có bước kiểm hình học. Giấy phép MIT rõ, có hồ sơ bên thứ ba. | Ứng viên thử trực tiếp đầu tiên: font hệ thống, bộ kiểm tĩnh, không MCP, không bước xuất PNG/PDF. |
| Visual Explainer | Khá. Bố cục báo cáo giải trình và quyết định là loại việc mọi phòng ban đều cần. | Hấp thụ cách trình bày thành phần bổ sung cho `html-reports`, viết lại, không nhận renderer hay MCP. |
| OpenAI Build Web Data Visualization | Khá về phương pháp (chọn dạng hình, kiểm 3D). Trên host Codex đây là năng lực native. | Trên Codex: Main dùng native. Ở host khác: viết lại nguyên tắc vào skill 3D và `data-charts`; không chép vì không có văn bản giấy phép. |
| HTML Artifact Report | Ý tưởng có giá trị cho báo cáo kế toán, pháp chế cần truy vết nhận định về nguồn; bản cài đặt yếu. | Xét sau, khi làm báo cáo mức thận trọng cao. |

Nơi đặt: tôi đề nghị gom thành một gói lĩnh vực "trình bày trực quan" trong `packs/` của LAW (3D trình diễn từ bài thử Dung_SATESCO, sơ đồ nâng cao, bố cục báo cáo giải trình), không đẩy sang CVF. Tôi chưa đọc cấu trúc capability packages của CVF nên chưa so được hai nơi.

### 6.2. Sau khi đọc kho CVF: đi từ CVF xuống (thay cho đề nghị nơi đặt ở 6.1)

Operator yêu cầu đọc kho CVF (HEAD `7edfcfa`). Đã đọc: `README.md`, `CVF_ECOSYSTEM_ARCHITECTURE.md`, 70 dòng đầu `ECOSYSTEM/doctrine/CVF_PRODUCT_POSITIONING.md`, guard GC-043, ba tài liệu chuỗi Curated Capability Packs ngày 06/11 (đề xuất v0.2 phần đầu, bản chốt roadmap, quyết định Local D124) và 100 dòng đầu README của UI/UX Reference Pack.

1. **CVF đã có sẵn cơ chế cho đúng việc này.** Đề xuất Curated Capability Packs ghi định hướng của operator: UI/UX là nhóm đầu, cách tổ chức dùng được cho domain khác; pack gom tài liệu tham chiếu, skill hoặc phần hữu ích của repo độc lập và giữ nguồn gốc; "CVF giữ phần dùng chung. Agent ở từng project bổ sung tiêu chí domain"; không mặc định viết lại một skill toàn diện riêng cho CVF/LAW. UI/UX Reference Pack (08/11, `REFERENCE_ONLY`) là bản thực hiện đầu tiên: nguồn ghim commit, có hồ sơ chọn nguồn, chỉ đọc, không chạy script của upstream.
2. **Tôi rút lại hai điều.** Đề nghị ở 6.1 gom thành gói viết lại trong `packs/` của LAW đi ngược định hướng trên. Đề nghị ở mục 1 chỉ dùng sáu điều kiện của LAW cũng chưa đúng: GC-043 áp dụng khi CVF hấp thụ kiến thức từ repo ngoài, nên file bàn giao của agent web viện dẫn GC-043 và GC-018 là đúng canon CVF.
3. **Phân tầng tôi đề nghị.** Bốn repo ngoài đi vào CVF như nguồn tham chiếu có ghim và sàng lọc; theo nguyên tắc "no new surface by default" thì nên là nhánh mới của reference pack hiện có trước khi nghĩ tới pack riêng. LAW dùng tập con cần thiết và ghi con trỏ về hồ sơ nguồn của CVF, phần đưa vào skill của LAW vẫn qua sáu điều kiện của LAW. Phần 3D từ bài thử Dung_SATESCO là sản phẩm của chính operator, không phải kiến thức ngoài, nên tiếp tục theo hồ sơ tiếp nhận 03/12 của LAW.
4. **Capability Awareness.** CVF đã có đặc tả chọn năng lực cho agent trong D122–D124 (native trước, Main Orchestrator quyết định, phân biệt ứng viên tìm thấy, phù hợp, đủ quyền và đã dùng). Skill v0.1 của agent web lặp lại ý này ở tầng LAW. Hướng đi từ CVF xuống là để `AGENTS.md` của LAW mang một bản chiếu ngắn của đặc tả đó.
5. **Điều cần operator quyết.** Quyết định D124 xếp "pack; repo ngoài; domain thứ hai" vào nhóm hoãn, trở lại operator. Mở domain trình bày trực quan trong CVF vì vậy cần quyết định mới của operator và trạng thái GC-018 mới. Handoff hiện hành của CVF (V69, 04/12) không nhắc tới LAW; đây sẽ là một nhánh việc mới bên CVF.
6. **Kỳ vọng thực tế.** Đợt sàng lọc GC-044 của UI/UX Reference Pack kết luận 0 trên 7 nguồn đủ hạng dùng làm bằng chứng giá trị, và phép chọn mù UI01 mới có một lần. Đường CVF chặt và chậm hơn đường LAW.

Chưa đọc: chuẩn chọn skill của CVF, thân hợp đồng tiếp nhận năng lực ngoài, roadmap NCR, nội dung handoff V69 ngoài phép tìm từ khóa.

## 7. Giới hạn

- Không chạy mã upstream, renderer, MCP, A/B, kiểm lưu lượng mạng, bản in, màn hẹp hay WebGL. Mọi nhận định về hành vi của mã là đọc tĩnh.
- Chưa chạy `tests/test_data_charts.py`.
- Chưa đọc: nội dung các file test của Diagram Design, `pele.mjs`, phần video và pptx của Visual Explainer, hai file SVG và phần lớn tài liệu tham chiếu của plugin OpenAI (chỉ tìm theo từ khóa).
- Các nhận định C1–C6 về CVF chỉ đối chiếu với file trên đĩa local, không đối chiếu được với commit pin.
- Hồ sơ 3D ngày 03/12 chỉ đọc các dòng kết luận, không kiểm lại phép thử.
- Chưa kiểm host thật nào về việc tự nạp skill.
- Reviewer chưa đọc lại bản đã sửa này.
