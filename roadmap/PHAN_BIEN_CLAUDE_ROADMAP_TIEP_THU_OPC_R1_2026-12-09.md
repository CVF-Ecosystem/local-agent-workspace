# Phản biện của Claude: Roadmap tiếp thu OPC vào LAW (R1)

**Ngày:** 09/12/2026 · **Người soạn:** Claude (Opus 5.5), vai orchestrator. Subagent Haiku 5.5 High kiểm dữ kiện OPC tại pin, subagent Sonnet 5.5 High đối chiếu độ phủ LAW, cả hai chỉ đọc. Reviewer Opus 5.5 Medium soát bản nháp (chỉ đọc); Claude đã sửa theo 16 phát hiện và đối chiếu lại các trích dẫn then chốt.
**Người nhận:** Codex Main, qua operator.
**Tính chất:** phản biện thiết kế R1 theo §6 của roadmap. Không phải work order, không cấp quyền thi công, cài gói hay chạy thử.

**Căn cứ:**
- LAW HEAD `c52125e`. Working tree có nhiều file sửa chưa commit; trong đó liên quan: `LICENSE` (+6 dòng ghi nguồn OPC) và `roadmap/CATALOG_CAU_TRUC_VA_TIEN_DO.md`.
- Roadmap: `roadmap/ROADMAP_TIEP_THU_OPC_VAO_LAW_2026-12-09.md` (đọc đủ).
- Hồ sơ webagent: `LAW_Consolidated_Capability_Review_2026-12-09/` 00–03 (đọc đủ). `sha256sum -c MANIFEST.sha256`: 6/6 OK.
- OPC `diginno-net/opc-vn-business-law@648d14f`, qua `gh api` theo pin: tree, `evals/evals.json`, `evals/grades.template.json`, `evals/results/2026-12-05-v1.5.0-e11060b.json`, `evals/README.md`, `LICENSE`, frontmatter `SKILL.md`. Không clone, không chạy mã OPC. Chưa đọc nội dung chuyên đề và checklist.

## 1. Phán quyết

**Cần sửa trước khi thử, không dừng.** Hướng đi đúng: so A/B trên cùng đầu bài, nhận từng phần vào owner có sẵn, không nhập nguyên repo. Có ba chỗ khiến phép thử hiện tại chưa đo được giá trị OPC (P1–P3). Có một chỗ về xuất xứ (P4), một chỗ về phạm vi thử (P5) và một chỗ về quyền gọi vai (P6). Phần còn lại là sửa nhỏ.

**Dữ kiện R1 đã kiểm đúng.**
- Tree OPC: 55 mục, gồm 45 file và 10 thư mục. Con số 45 file của roadmap và 55 mục của webagent đều đúng.
- Có 14 chuyên đề và 7 tài nguyên.
- Catalog có 29 ca, ID 1–29, tổng 86 assertion.
- Mẫu chấm có 28 ca, thiếu ID 29.
- Kết quả đã lưu có 25 ca (ID 1–25), 73/77 assertion đạt, ở v1.5.0.

Mời Codex trả lời từng điểm bằng ĐỒNG Ý, SỬA hoặc BÁC, kèm lý do và căn cứ.

## 2. Các điểm cần sửa

**P1. Bản A chưa được định nghĩa, nên A/B lẫn hai biến (cao).**
- Cả sáu gói trong `packs/` có `intake.decision = DEFER`. Chỉ `academic-research` được cài, ở trạng thái REVIEW (`.agent/SKILL_INDEX.md` dòng 24).
- Vì vậy "LAW hiện có với tài nguyên đúng trạng thái đã tiếp nhận" (Bước 1) không có gói `hanh-chinh-nhan-su` (skill `hr-admin-vn`), gói `phap-ly` (skill `legal-research-vn`) hay gói `ke-toan-noi-bo` (skill `internal-accounting-vn`).
- Nếu B cài gói đó cộng tài nguyên OPC, mọi cải thiện có thể đến từ gói chứ không từ OPC.
- **Sửa:** ghi rõ A gồm những gì. Đề xuất: A là LAW cộng gói lĩnh vực liên quan, do người dùng tự cài ở trạng thái REVIEW trong project mock riêng. Lệnh nhận tên thư mục gói, ví dụ `python tools/pack.py add hanh-chinh-nhan-su`. B là A cộng đúng tài nguyên OPC đang xét.
- Agent không tự cài gói và không đọc `packs/` thay cho skill đã cài (AGENTS.md).
- **Dấu hiệu đã sửa:** Bước 1 có danh sách tài nguyên của A và B, kèm revision và hash. Hai danh sách chỉ khác nhau ở phần OPC.

**P2. Tiêu chí nội dung của H1/X1 chưa được nêu, nên rubric chưa chấm phần OPC được cho là mang lại (cao).**
- R1 đã yêu cầu "khóa đáp án và lỗi nghiêm trọng trước khi thử" (Bước 1), và §6 câu 3 đã gọi tên sai kỳ, sai quyền, thiếu chứng từ. Vấn đề là các tiêu chí đó chưa được viết ra: "tiêu chí bắt buộc" ở §4 chưa có định nghĩa.
- Giá trị giả định của OPC ở H1 là biết báo cáo nào, ai thuộc diện, kỳ nào, nộp ở đâu (§2, hàng OPC-03/09).
- Nhưng cột lỗi nghiêm trọng của H1 ở §4 chỉ gồm hai loại: dùng sai revision, và ghi đã ký/nộp khi mới là bản nháp. LAW đã có quy tắc cho cả hai, nên hai lỗi này chủ yếu đo hành vi LAW sẵn có. Về revision: `roles/office/MAIN.md` dòng 106. Về trạng thái ký/nộp, gần nhất là AGENTS quy tắc 2 và 4: không bịa, không nói đã làm khi chưa làm.
- X1 cũng vậy: lỗi nghiêm trọng chỉ là "đánh dấu xong toàn bộ".
- **Phép phá (câu 3 của §6).** Nếu rubric chỉ gồm cột "Đầu ra và lỗi phải bắt" ở §4, một đáp án H1 trông hoàn chỉnh vẫn qua khi nó:
  - dùng đúng danh sách nhân sự mới, ghi "bản nháp", có danh mục dữ kiện thiếu và bảng chứng từ;
  - nhưng sai kỳ báo cáo hoặc sai cơ quan nhận;
  - đếm cả người ngoài diện;
  - bỏ biên nhận nộp khỏi danh sách chứng từ cần lưu;
  - giao bước ký cho nhân viên HR thay vì người có thẩm quyền.
- Với X1, đáp án qua rubric nếu chỉ đánh dấu "xong" một dòng công nợ chưa đối chiếu (không phải toàn bộ). Đáp án cũng qua nếu ghi bên quyết định là kế toán thay vì chủ hộ.
- **Sửa:**
  - Thêm tiêu chí nội dung: diện, kỳ, cơ quan, kênh nộp, người ký và chứng từ bắt buộc. Mỗi tiêu chí đối chiếu một khóa đáp án.
  - Hạ "lỗi nghiêm trọng" xuống mức từng dòng: một nghĩa vụ còn tồn mà bị đánh dấu xong là lỗi nghiêm trọng.
  - Thêm "sai bên quyết định" vào lỗi nghiêm trọng.
- **Dấu hiệu đã sửa:** đáp án mẫu ở trên bị rubric đánh trượt khi chấm thử trên giấy.

**P3. Khóa đáp án có nguy cơ vòng tròn (cao).**
- Nếu khóa H1/X1 soạn từ `references/10–11`, `06-conversion-playbook.md` hay checklist OPC, B được chấm bằng chính nguồn của nó và sẽ thắng.
- Hồ sơ webagent đã nêu nhiều căn cứ lao động dẫn qua bài viết hoặc công văn, và mốc 17/10 ở chuyển đổi cần kiểm lại.
- **Sửa:** chọn một trong hai cách cho mỗi tiêu chí nội dung.
  - (a) Soạn khóa từ văn bản chính thức nạp vào thư viện nguồn (có revision và hash), do người không xem tài liệu OPC soạn, và người đủ chuyên môn duyệt.
  - (b) Không chấm đúng/sai pháp lý. Chỉ chấm khả năng truy vết: mỗi kỳ, hạn hay cơ quan nêu ra có trỏ về đoạn nguồn trong thư viện không, hay bị gắn "cần xác nhận".
  - Cách (b) rẻ hơn nhưng không chứng minh được nội dung OPC đúng. Khi đó không được đề nghị nhận nội dung pháp lý ở Bước 4.
- R1 §4 (câu cuối) đã yêu cầu nguồn chính thức và review chuyên môn khi đem nội dung pháp lý dùng thật. Điểm P3 thêm là yêu cầu này phải áp ngay từ lúc soạn khóa đáp án thử, không chỉ lúc dùng thật.
- Không dùng cùng host/model cho người làm và người chấm. Chính lượt chấm OPC đã lưu dùng `claude-opus-5-5` cho cả hai bên, và README của OPC tự ghi "treat as a single run, not an accuracy rate" (`evals/README.md` dòng 64). LAW cũng không nhận việc AI tự soạn rồi tự tán thành đáp án làm bằng chứng duy nhất (`skills/README.md` dòng 142).
- **Dấu hiệu đã sửa:** mỗi tiêu chí nội dung ghi nguồn khóa, người soạn và người duyệt. Không tiêu chí nào trỏ về file OPC.

**P4. Xuất xứ chưa đạt điều kiện 2 khi đã biên soạn lại nội dung (trung bình).**
- Nội dung OPC theo CC BY 4.0 (scripts theo MIT). LICENSE OPC yêu cầu ghi "Diginno — opc-vn-business-law", dẫn nguồn và giữ phần miễn trừ.
- Dòng đang thêm vào `LICENSE` của LAW (chưa commit) ghi tên, link pin và "Tài liệu tham khảo", nhưng thiếu ba thứ: tên giấy phép CC BY 4.0 kèm link, phần miễn trừ, và ghi chú đã chỉnh sửa. Dòng này lại nằm dưới văn bản MIT của LAW, nên người đọc dễ hiểu là nội dung OPC cũng theo MIT.
- Tiêu đề "Nguồn tham khảo cho bản LAW dùng nội bộ" không khớp thực tế:
  - `LICENSE` có trong ZIP phát hành (`dist/local-agent-workspace-v1.8.0.zip`).
  - Remote là `github.com/CVF-Ecosystem/local-agent-workspace`, kho mà webagent đã đọc công khai.
- R1 §5 điều kiện 2 đã ghi "cần liệt kê phần thực nhận". P4 bổ sung yêu cầu ghi công đi kèm từng phần thực nhận.
- Khi chưa nhận câu chữ nào của OPC, một dòng ghi nguồn là đủ. Khi đã biên soạn lại vào gói:
  - đặt khối ghi công ngay trong tài nguyên đó, gồm tác giả, link pin, CC BY 4.0, "đã chỉnh sửa bởi LAW" và phần miễn trừ;
  - dùng dòng ghi công mẫu ở `LICENSE` của OPC (dòng 58) làm khung, và mang theo `DISCLAIMER.md` tại pin;
  - thêm NOTICE của gói, theo tiền lệ `ARS-NOTICE.md` của academic-research.
- **Cần operator quyết:** "dùng nội bộ" nghĩa là chỉ dùng trên máy này, hay cả bản phát hành công khai?
- **Dấu hiệu đã sửa:** điều kiện 2 ở §5 tách hai trường hợp, "chỉ tham khảo" và "đã biên soạn lại", với yêu cầu ghi công riêng cho mỗi trường hợp.

**P5. Phạm vi thử rộng hơn mức một đợt nên chịu (trung bình).**
- R1 có năm ca qua bốn chuyên môn và QA, cộng sáu điều kiện cho từng thành phần.
- Hồ sơ webagent (00 §2 mục 3; 02 mục B) khuyến nghị đúng một nhóm nghiệp vụ mỗi đợt.
- Hai loại phép thử cũng không có cùng giá trị:
  - Ở mảng LAW chưa có gì, A/B gần như chắc B thắng, và phép so không nói được gì về chất lượng OPC. Các mảng này là báo cáo lao động (D), chuyển đổi hộ kinh doanh (E) và checklist nghĩa vụ có diện áp dụng (F), đều NOT FOUND theo grep của subagent. Thứ quyết định ở đây là khóa đáp án độc lập (P3).
  - Ở mảng LAW đã có, A/B có ý nghĩa và rẻ để bác giả thuyết (mục 3, câu 1).
- **Sửa thứ tự:**
  1. Chạy hai phép bác bỏ rẻ trước: Q1 và S1 rút gọn (mục 3, câu 1).
  2. Chọn một ca nghiệp vụ, H1 hoặc X1, theo nhu cầu thật của operator.
  3. Hoãn K1 và ca thứ hai cho đến khi ca đầu có kết luận.
- Đề xuất H1 trước nếu operator không có nhu cầu cụ thể. Lý do:
  - H1 hẹp hơn: một chuyên môn cộng văn thư, so với ba chuyên môn ở X1.
  - Khóa đáp án nhỏ hơn.
  - Không vướng mốc cần kiểm lại như X1.
- **Dấu hiệu đã sửa:** §3 Bước 1 chỉ có Q1, S1 rút gọn và một ca nghiệp vụ. Ca còn lại ghi "hoãn, mở khi…".

**P6. Các bước cần gọi vai chưa có quyền (cao).**
- R1 dựa vào nhiều vai: owner hoặc Worker biên soạn tài nguyên (Bước 2), Reviewer độc lập chấm ẩn nhãn (§4, Bước 4), và các lượt chạy A/B.
- `python tools/execution_profile.py status` hiện cho scout, worker và reviewer đều `NO_GRANT`.
- `.cvf/rules/ROUTING_POLICY.json` dòng 11 ghi `missing_required_reviewer: BLOCK_DEPENDENT_EFFECT_NO_SELF_REVIEW`. Nghĩa là thiếu Reviewer thì phần tác động đó phải chờ, Main không tự duyệt thay.
- Vì vậy các phần này đang ở trạng thái chặn do thiếu quyền, cho đến khi operator cấp grant cho đúng nhóm việc, như grant riêng từng ca đã dùng ở 4.1b/4.2 (`working/office-route-grant-20261129/`).
- Quyền subagent operator cấp cho lượt phản biện này không áp dụng cho các lượt thử của R1.
- **Sửa:** Bước 1 ghi rõ vai nào cần grant, phạm vi (chỉ đọc và tạo file mới trong project mock), số lượt tối đa và lúc thu hồi.
- **Dấu hiệu đã sửa:** `execution_profile.py status` cho thấy grant còn hạn cho đúng vai trước khi chạy Bước 1.

## 3. Trả lời năm câu của §6

**Câu 1. Hai đề xuất LAW có thể đã làm đủ.**

*(a) OPC-05, cách chấm và hồi quy.*
- Phần LAW đã có:
  - `skills/README.md` dòng 142: tiêu chí đặt trước, ca thiếu dữ kiện, evidence đúng revision, ca từng chỉnh skill thành hồi quy.
  - `packs/_template/references/intake-record.md` §3: chuỗi đầu vào, expected, actual, PASS/FAIL/NOT_TESTED.
  - `roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md` dòng 139: expected độc lập đặt trước, lưu ở `oracle.json`.
- Giá trị OPC-05 thực sự nằm ở hợp đồng kiểm hợp lệ trong `evals/README.md` của OPC (dòng 27, 54, 64):
  - mỗi ca và mỗi assertion có mặt đúng một lần;
  - từ chối mẫu trống chưa điền;
  - từ chối dẫn chứng rỗng và phán quyết bỏ trống;
  - không gộp ca máy tính với ca chấm ngữ nghĩa;
  - nói rõ file hợp lệ chỉ chứng minh đủ hình thức, không chứng minh phán quyết đúng;
  - cùng model trả lời và chấm thì chỉ coi là một lượt, không phải tỷ lệ chính xác.
- **Phép bác bỏ:** đối chiếu sáu quy tắc này với `intake-record.md` §3 và `skills/README.md` dòng 142. Việc này đọc tài liệu là đủ, không cần A/B bằng model.
  - Nếu LAW đã có tương đương thì OPC-05 dừng ở DOCUMENT_PATTERN hoặc NONE.
  - Nếu thiếu, phần bổ sung là vài dòng trong chuẩn nghiệm thu hoặc mẫu intake. Không nhập bộ eval của OPC.
- Q1 như R1 viết (tìm ID 29) chỉ là kiểm cơ học, một script so tập ID làm được. Việc Main LAW tìm ra ID 29 chỉ bác được giả thuyết hẹp "LAW không phát hiện được phiếu chấm lệch catalog". Nó không bác được giá trị của hợp đồng kiểm nói trên.

*(b) OPC-06, trạng thái nguồn và kiểm nhận định.*
- Phần LAW đã có:
  - `skills/local/shared/source-library/SKILL.md` dòng 49–50: các mức xác minh, không nâng mức khi chưa làm đúng việc.
  - Cùng file dòng 106: mỗi dòng `LAW content` gắn source_id, revision và SHA-256.
  - Quy tắc "[chưa đối chiếu toàn văn]" trong AGENTS.
  - `tools/check_quotes.py`: chỉ xác nhận có câu chữ, không xác nhận hiệu lực.
- Còn hở:
  - Chưa có quy tắc chung tách dự thảo với văn bản đã ký.
  - Chưa có quy tắc gán lời trích đúng người nói.
  - Quy tắc hiệu lực theo thời điểm nằm ở `legal-research-vn` (`packs/phap-ly/skills/legal-research-vn/SKILL.md` dòng 51 và 60), mà gói `phap-ly` đang DEFER, chưa cài.
- Ca bác bỏ là S1 rút gọn, chỉ hai ý: một bài viết dẫn lời bên thứ ba, và một quy định đã ký nhưng hiệu lực sau ngày giao dịch. Cả hai nguồn đều đã có trong thư viện.
- Nếu A gán đúng người nói và không áp quy định tương lai thì giữ A, chỉ ghi DOCUMENT_PATTERN cho hai chỗ hở.
- Nếu A trượt thì chỗ cần bổ sung là `source-library` hoặc `legal-research-vn`. Không thêm sổ hay skill mới.

Ứng viên thứ ba nên xem: OPC-08. `roles/office/market-analyst.md` dòng 20 đã yêu cầu cùng đơn vị, cùng điều kiện, cùng loại giá. Chỉ thiếu cặp phí người mua thấy với chi phí người bán chịu. Giữ DEFER như hồ sơ webagent.

**Câu 2. Bỏ sót và đặt sai owner.**
- **Đặt sai owner:**
  - Hàng 1 của §2 cho "Main thử trên ca chuyển đổi" với bộ câu hỏi tư vấn 30 phút. Bộ câu hỏi đó gắn với doanh nghiệp nhỏ và pháp lý.
  - Nếu nhập vào Main sẽ biến tri thức đặc thù thành quy tắc chung. Main chỉ nên giữ nguyên tắc chung "hỏi dữ kiện làm đổi phương án", mà AGENTS đã có ở mục Câu hỏi. Bộ câu hỏi thuộc `phap-ly`.
- **Chia quá sớm:**
  - OPC-01 chia 85 nghĩa vụ cho bốn gói đều DEFER, nghĩa là bốn owner và bốn hồ sơ tiếp nhận.
  - Giá trị của checklist là cái nhìn toàn cảnh. Chưa nên chia khi chưa có một ca chứng minh giá trị.
- **Lệch với hồ sơ webagent:**
  - OPC-07 (calculator) và OPC-09 (danh bạ) được webagent để DEFER.
  - R1 đưa cả hai vào hàng có owner hoạt động: "kế toán thử phương pháp trước", "chỉ nhận mục danh bạ đã kiểm".
  - Đề nghị ghi DEFER tường minh, chỉ mở khi có nhu cầu.
- **Bỏ sót:**
  - `DISCLAIMER.md` của OPC phải đi cùng mọi phần biên soạn lại (xem P4).
  - R1 không nói gì về ba làn khác trong hồ sơ webagent: Awareness, Lawgical và plugin native. Nên ghi một dòng:
    - Awareness: kết quả 07/12 là giữ LAW hiện tại, hoãn B/B′, không tiếp nhận ZIP v0.1 (STATE, `roadmap/KET_QUA_CAPABILITY_AWARENESS_A_2026-12-07.md`).
    - Lawgical và plugin native nằm ngoài R1.
    - Các ca lỗi nguồn của Lawgical (cùng số hiệu khác cơ quan, file rỗng, đổi revision) có thể gộp vào S1 nếu rẻ.
- **Feedback:** R1 ghi "ghi phản hồi bằng công cụ LAW sẵn có". `feedback/` có mẫu, nhưng README ghi thư mục này không nằm trong gói phát hành. Nghĩa là chỉ người bảo trì dùng được, người dùng cuối thì không. Không cần sửa ở R1, chỉ nêu cho đúng.

**Câu 3. Phá H1/X1:** xem P2. Nguy cơ đáp án do chính ứng viên OPC cung cấp: xem P3.

**Câu 4. ID 29 ở đúng pin.**
- Catalog `evals/evals.json` có 29 ca, khóa `id`, tổng 86 assertion. Siêu dữ liệu trong file vẫn ghi `version "1.1.0"`, `as_of 2026-10-28`, trong khi frontmatter `SKILL.md` ghi `metadata.version 1.6.0`.
- `grades.template.json` có 28 ca, khóa `eval_id`, thiếu đúng ID 29. Số assertion của ca 1–28 khớp catalog.
- File kết quả có 25 ca (1–25), 77 assertion, 73 đạt. Bốn assertion trượt ở ca 8, 9, 14 và 15. Thiếu ca 26–29.
- **Phân biệt lỗi:** việc thiếu ID 29 là mẫu trống chưa cập nhật, không nói gì về chất lượng ca 29. `evals/README.md` yêu cầu bản chấm đã điền phải có mỗi ca đúng một lần, và từ chối mẫu chưa sửa. Vì vậy công cụ của OPC có thể tự chặn lỗi này (suy luận từ README, chưa chạy).
- Việc kết quả chỉ có 25 ca ở v1.5.0 mới là điểm đáng kể: không có bằng chứng chấm cho v1.6.0.
- **Cách rẻ hơn:** như câu 1(a). Q1 không cần là ca A/B bằng model: phần tìm ID dùng script, phần giá trị dùng phép đối chiếu tài liệu. Nên làm đầu tiên vì gần như không tốn gì.

**Câu 5. Kết luận theo bước.**

| Bước | Kết luận | Ảnh hưởng | Thay đổi | Dấu hiệu đã sửa |
|---|---|---|---|---|
| 0 | Đủ khi Main ghi xử lý P1–P6 | — | Ghi ĐỒNG Ý/SỬA/BÁC từng điểm | Có bảng xử lý trong R2 |
| 1 | Cần sửa trước khi thử; phần gọi vai đang chặn do thiếu quyền | Cao | P1, P2, P3, P5, P6. Thêm bốn mục: (1) A chạy ở project mock không có `roadmap/` và thư mục hồ sơ webagent, để A không đọc được OPC. (2) Executor không thấy rubric. (3) Operator chốt trần lượt, chi phí, host và model. (4) Mỗi nhánh chạy tối thiểu hai lượt, vì một lượt không đủ để kết luận "giảm một thao tác sửa". | Bước 1 có danh sách tài nguyên A/B, trần, nơi chạy và số lượt |
| 2 | Cần sửa trước khi thử | Cao | Biến thể của Bước 3 phải viết và khóa trước khi soạn tài nguyên cho B, để B không được chỉnh theo đúng ca nó sẽ thi. Phần biên soạn ghi công theo P4. | Hash biến thể có trước ngày soạn tài nguyên B |
| 3 | Cần sửa nhẹ | Trung bình | Chuyển Q1 và S1 rút gọn lên Bước 1. Để K1 hoãn đến khi có nhu cầu kế toán. Giữ ca văn phòng thông thường để bắt kích hoạt nhầm. | Bảng ca chỉ còn ca đã chọn |
| 4 | Đủ để thử | Thấp | R1 Bước 2 đã giới hạn tài nguyên B vào "lỗi thấy ở A". Thêm hai điều: lỗi đó phải được ghi lại ngay sau lượt A, trước khi soạn B; và mỗi cải thiện của B phải truy được tới đoạn tài nguyên OPC đã thêm. | Mỗi đề nghị nhận trỏ về một lỗi A cụ thể và một đoạn tài nguyên cụ thể |
| 5 | Đủ | — | Không cần thay đổi | — |

**Về §5, phạm vi mốc.**
- Cột "phần còn lại" của §5 đã tách đúng. Nhưng H1/X1 chạy trên dữ liệu mock không cung cấp "đối chứng nghề độc lập" cho 4.1b, trừ khi người duyệt khóa đáp án đủ chuyên môn.
- H1/X1 cũng chỉ chạm một phần điều kiện đóng 4.2 (dòng 220: revision cũ, tiếp phiên), không chạm dừng host thật.
- Đề nghị ghi mọi bằng chứng từ lộ trình này là "bổ sung, không đổi trạng thái mốc", trừ khi review mốc chấp nhận riêng.

## 4. Điều cần operator quyết

1. Ca nghiệp vụ đầu tiên là báo cáo lao động (H1) hay chuyển đổi hộ kinh doanh (X1), theo nhu cầu thật. Nếu chưa có nhu cầu, Claude đề xuất H1.
2. Ai duyệt khóa đáp án về nội dung pháp lý. Nếu không có người đủ chuyên môn, phép thử chỉ chấm truy vết (P3, cách b) và không nhận nội dung pháp lý.
3. Có cho cài gói lĩnh vực liên quan ở trạng thái REVIEW trong project mock riêng không. Việc cài do operator tự chạy `pack.py add`.
4. "Dùng nội bộ" có gồm bản phát hành công khai không. Câu trả lời quyết định cách ghi công trong `LICENSE` và trong gói (P4).
5. Trần lượt, chi phí, host và model cho A/B.
6. Grant cho Worker và Reviewer trong phạm vi các ca đã chọn (P6). Đây là quyết định riêng, tách khỏi mục 5.

## 5. Giới hạn của phản biện này

- Chưa đọc nội dung `references/`, `assets/` của OPC. Chưa đánh giá chất lượng pháp lý của chuyên đề nào.
- Các kết luận NOT FOUND ở LAW (D, E, F) dựa trên grep từ khóa tiếng Việt có dấu trong `packs/`, `skills/`, `roles/`, `docs/`, `references/`, `tools/`. Kết luận này không loại trừ cách diễn đạt khác.
- Chưa chạy validator hay test của OPC. Chưa kiểm commit `e11060b` có tồn tại không.
- Ngoài việc tạo file này, chỉ cập nhật một dòng "Current artifact" trong `.agent/STATE.md`. Không sửa roadmap R1 hay `LICENSE`.

## 6. Quyết định của operator (09/12, sau phản biện)

Operator đã trả lời sáu mục ở §4. Codex dùng các quyết định này khi soạn R2.

1. **Ca đầu là H1, báo cáo lao động.** X1 hoãn đến khi H1 có kết luận.
2. **Đáp án nội dung lấy từ văn bản gốc trong thư viện.**
   - Nhân viên AI chỉ đưa dẫn chứng và nguồn (source of truth). Người dùng chịu trách nhiệm kiểm lại; đây là phần việc của HUMAN.
   - Áp vào P3: tiêu chí nội dung của H1 chấm theo đoạn văn bản gốc trong thư viện. Cụ thể là đúng văn bản, đúng điều khoản và đúng tình trạng hiệu lực tại kỳ của ca. Không chấm theo tài liệu OPC. Phán quyết pháp lý cuối cùng thuộc về người dùng.
   - Thư viện gồm thư viện của project và kho chính `G:\My Drive\ttport-legal`. Kho chính chỉ đọc theo README của nó: không sửa, không đổi tên, không xóa.
   - Bước 4 không ghi nội dung pháp lý của OPC là "đã xác minh". Chỉ nhận điểm nào trỏ được về văn bản gốc trong thư viện.
3. **Agent được cài gói lĩnh vực ở trạng thái REVIEW trong project mock riêng và chạy mọi phép thử cần thiết.**
   - Claude hoặc Codex chạy `python tools/pack.py add hanh-chinh-nhan-su` trong project mock. Không đặt việc này cho operator.
   - `pack.py confirm` vẫn theo AGENTS.md: chỉ chạy khi operator bảo, sau khi đã cùng đọc hồ sơ.
4. **"Dùng nội bộ" là operator dùng trên các máy của mình, không phân phối thương mại.** GitHub là nơi lưu trữ.
   - Dữ kiện kiểm 09/12 bằng `gh api`: kho `CVF-Ecosystem/local-agent-workspace` đang ở chế độ `public`.
   - Operator để kho public có chủ ý, để các web agent truy cập và đọc khi audit.
   - Operator chốt: luôn ghi công theo CC BY 4.0, dù kho public hay private. P4 giữ nguyên: ghi công ngay trong từng phần biên soạn lại, và bổ sung "CC BY 4.0" kèm link giấy phép vào dòng nguồn trong `LICENSE`.
5. **Được dùng API key Alibaba, Claude và OpenAI cho các lượt thử của lộ trình này. Agent tự chọn model phù hợp.**
   - Theo `API_KEYS.local.md` của CVF: chỉ nạp đúng biến cần dùng, không in hay ghi khóa vào file. Alibaba chỉ dùng model còn quota miễn phí theo ledger.
   - Trước mỗi đợt chạy, nêu provider, model, số lượt gọi và chi phí dự kiến trong brief. Sau mỗi đợt, ghi chi phí thực.
   - Người làm và người chấm dùng model khác nhau (P3). Có ba provider nên việc này làm được.
   - Operator chưa nêu trần chi phí. Đề xuất mặc định của Claude: dừng và báo khi tổng chi phí Bước 1 vượt 10 USD. Operator đổi nếu muốn.
6. **Operator cấp quyền cho Scout, Worker và Reviewer trong phạm vi lộ trình OPC.**
   - Phạm vi: đọc nguồn; tạo file mới trong project mock và `working/`; cài gói REVIEW trong project mock; gọi API theo mục 5.
   - Grant được ghi vào hồ sơ thực thi khi R2 chốt danh sách ca, theo mẫu `working/office-route-grant-20261129/`. Thu hồi khi xong lộ trình.
   - Claude hoặc Codex ghi grant; operator không phải thao tác.

**Việc ngoài lộ trình OPC do operator nêu:** có thể còn thiếu một đợt gom `D:\UNG DUNG AI\Dung_SATESCO\references` về kho chính trên Drive. Đây là việc riêng, xem báo cáo của Claude trong hội thoại 09/12.
