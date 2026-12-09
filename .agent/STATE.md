# PROJECT STATE
<!-- local-agent-workspace: maintainer-state -->
## Goal

Hoàn thiện LAW cho công việc văn phòng: Main tiếp nhận việc, chọn phương pháp, giao đúng vai, kiểm kết quả và bàn giao. Người dùng quyết định nghiệp vụ và lựa chọn provider/model.

## Current phase

Mốc 4.1a đã đạt trong phạm vi ba ca text với dữ liệu mẫu. 4.1b còn mở. Chưa sẵn sàng phát hành bản chính thức. Theo dõi tại roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md và roadmap/CATALOG_CAU_TRUC_VA_TIEN_DO.md.

## Completed

- 09/12: 4.3 đã bổ sung cảnh báo ID mới khi xem trước đổi tên. 4.5 đã sửa khởi tạo tiếng Anh với ảnh PNG, kiểm phục hồi và bảo toàn backup trên bản thử. Hai sửa đã qua review có giới hạn. Writer R28 đã tăng revision và loại liên kết RESULT cũ thành công trên bản sao của ca R27.
- 09/12: 4.0 đạt ở source c52125e trên Windows/Python 3.11.9. Đã kiểm clone sạch cùng registry và gói cài riêng. 4.3 đã qua review phần find/stats cho nguồn đã lập sổ bị rỗng. Xem HANDOFF 09/12.
- Đã kiểm luồng tính số, lập báo cáo và nháp thư trên dữ liệu mẫu. Kết quả chi tiết theo từng ca trong HANDOFF (41B-R1 đến R27).
- Đã cập nhật hướng dẫn người dùng VI/EN ở L1. L2 chuyển quy tắc bảo trì khỏi bản giao và bổ sung cảnh báo dung lượng; reviewer độc lập đã chấm đạt cả hai lượt.
- Đợt 1 Dung_SATESCO xử lý 11 ứng viên và tích hợp hướng dẫn vào bốn skill hiện có. Hồ sơ ở working/tiep_nhan_Dung_SATESCO_dot1/r3/RESULT.md.
- 05/12: README tiếng Việt và tiếng Anh được trình bày lại: logo công ty, huy hiệu, ảnh bảng điều khiển, sơ đồ tổng quan, phần dài thu gọn, khối "Định hướng phát triển". Không mất dữ kiện; phép so mù với một agent làm lại từ đầu chọn bản mới. Tài liệu đích văn phòng ảo đã lên r4 sau ba lượt review độc lập.

## Current artifact

- Codex R2 (đã xong phần giao tiếp 09/12): K3 kho giả 166/166 test (3 skip WinError 1314), thông báo lệch hash có cả hash kỳ vọng và thực đọc; H1 lượt B không đạt tiêu chí bắt buộc → giữ A (không nhận checklist OPC); S lượt B (+ gói `phap-ly` REVIEW) và 2 DOCX toàn sạch không đạt cải thiện ròng (finding 2/10 vs A 3/10; báo nhầm toàn sạch 4 vs A 5) → giữ `phap-ly` ở REVIEW; đã cập nhật LICENSE (CC BY 4.0) và tools/README.md (V1 + `--profile-file`). Tổng chi phí R2 0,066356 USD / 10 USD theo usage, mọi grant đã thu hồi. Xem roadmap/KET_QUA_CODEX_R2_TIEP_2026-12-09.md. Chưa commit, chưa áp sổ thật.

- Roadmap hợp nhất R2 (roadmap/ROADMAP_HOP_NHAT_NGUON_OPC_VBHC_R2_2026-12-09.md). Đã xong và qua review:
  - V1: kiểm lề từng section.
  - V2: kiểm theo file quy tắc mẫu công ty; profile SASTECO loại B; 17 biểu mẫu loại B đạt.
  - K1: khai báo kho nguồn dùng chung.
  - K3: đã vào cây chính, skill source-library 1.3.
  - Quy tắc "học cách làm, viết lại theo LAW" cho nguồn ngoài.
  - 10/12 K2 lô thật xong: 25 bản gốc có lớp chữ đã vào kho Drive (13 + 11 + NQ 253); 101/110/74 để lại. Sao lưu ở D:\ttport-k2-backups\.
- Còn lại:
  - Codex: trỏ sổ Dung_SATESCO sang kho rồi dọn bản trùng (chờ operator duyệt từng lô); sửa chỗ check_package quét working/ (chờ Opus review).
  - Claude: bộ test tổng khi máy rảnh.
  - Chưa commit. Chi tiết trong HANDOFF mục 09/12 "Roadmap hợp nhất R2".

- Hai roadmap R1 và phản biện OPC giữ làm lịch sử; quyết định operator nằm ở §6 của roadmap/PHAN_BIEN_CLAUDE_ROADMAP_TIEP_THU_OPC_R1_2026-12-09.md và §2 của roadmap hợp nhất.

- Roadmap 3D và Capability ngày 07/12 đã đóng G, R, A. Cargo FREEZE tại 5fa595f. R2 Hòa 10/10–10/10; R1b giữ REVIEW ở working/r1-3d-block-20261207/ (candidate.html và NGUON_QUYEN_VA_BAN_GIAO.md). Kết quả và xác nhận: roadmap/KET_QUA_R2_3D_DOI_CHUNG_2026-12-07.md §6.
- HANDOFF đang dùng ở .agent/HANDOFF.md. Mục “Chỉ mục lưu trữ” dẫn đến hồ sơ tháng 10, tháng 11 và lịch sử trước đây của STATE.
- Ca mẫu OFFICE41 ở working/office-flow-quality-20261106/. Bằng chứng Word ở working/v4-office/acceptance-20261104/format-qa/, Excel173 ở working/excel-workflow-quality-20261029/.
- ZIP rc5 cũ ở working/release-closure-20261031/attempt2/artifacts/. Kết quả B–D áp dụng cho candidate bce52f1; đã có thay đổi sau candidate.

## Open items

- 4.1b — Ca thư ngoài mẫu đạt 8/8 sau sửa, hai chuyên môn đối chiếu cùng nguồn. Còn đối chứng nghề độc lập và chất lượng rộng hơn trên tuyến sản phẩm.
- 4.2 — Đã kiểm sửa revision, loại kết quả cũ, mở lại đúng bản bằng APP/Chromium trên ZIP thử. Chưa xác nhận dừng host thật và hành trình Antigravity.
- 4.3 — Bốn hồi quy phục hồi thư viện đã sửa và qua review có giới hạn. Còn bảo toàn ngoài khóa, phạm vi nguồn và W1–W4 theo bên sở hữu.
- 4.4 — Word A/HTML A có QA theo host. Bản in LibreOffice Excel173 đạt 5 trang cho bản trống và 5 dòng mẫu. Excel desktop 16.0.20326 đã tính theo oracle 12 tổ hợp, kiểm ngưỡng/201 dòng/lỗi dữ liệu, lưu–mở lại và in đúng 5 trang; nguồn giữ hash và tiến trình riêng đã thoát.
- 4.5 — RC0 20791ce đạt 4/4 gate trên Windows local và 5/5 job CI Windows/Ubuntu/macOS. ZIP Windows ef86545e trùng SHA với gói đã kiểm vòng đời. Các hệ có cùng nội dung 332 mục. Chi tiết và số ca skip theo host ở support-matrix/verified.json trong hồ sơ 09/12.
- 4.6/§5 — Operator xác nhận chưa dùng thực tế 7 thư, chưa có phản hồi sử dụng. Thử kế toán B-R01-1 chờ thao tác trên desktop. Ưu tiên tiếng Việt.

- Ngoài roadmap — Trình bày trực quan và nhận biết năng lực host: đã đánh giá hai đề xuất của agent web (05/12) và bàn giao phần dùng chung cho CVF. Chưa tiếp nhận nguồn ngoài nào. Capability Awareness (07/12): giữ LAW hiện tại, hoãn B/B′. Ba ca đạt ở fixture v1; AW-05 trượt ở v1, đạt sau khi sửa fixture ở v2. A3 đóng, không thêm skill hay câu AGENTS; ZIP v0.1 vẫn không tiếp nhận (roadmap/KET_QUA_CAPABILITY_AWARENESS_A_2026-12-07.md). Hai bản Dung_SATESCO vẫn REJECT_VERSION. Đối chứng đã dùng ứng viên sạch R1b; R3 dừng theo khóa. Hồ sơ: roadmap/REVIEW_DOC_LAP_CLAUDE_VISUAL_REPORTING_VA_CAPABILITY_AWARENESS_2026-12-05.md. Script kiểm dữ kiện, kiểm sơ đồ và sinh ảnh README ở working/readme-visual-trial-20261205/scripts/ (chỉ trên máy này); bài học trong .agent/PENDING_LESSONS.md. 07/12: Claude và Codex chốt roadmap thử; ca 1 (báo cáo chọn hướng Đợt 2 của CVF) CHƯA ĐẠT: bản theo phương pháp 0 lỗi cứng so với 1 của bản đối chứng, đọc hiểu ngang nhau 4/6 nhưng không đạt mức 3/3 mỗi persona. Visual Explainer giữ mức tham khảo, không mở vòng hai. Hồ sơ: roadmap/KET_QUA_THU_VISUAL_REPORTING_CA1_2026-12-07.md.

## Waiting on user

- Ca kế toán chờ operator thực hiện bước B-R01-1 theo runbook r2. Lịch trình/push/phát hành theo quyền riêng của từng việc.
- Trình bày trực quan: CVF đã sàng lọc bốn nguồn ngày 06/12 (đều tạm giữ, chỉ dùng tham khảo); ba file gốc của agent web để ở roadmap/, không đưa lên git. Ca thử đầu chỉ dùng nguyên tắc, không cài plugin. Mở domain mới trong CVF thuộc quyền operator. Chủ Cargo giữ quyền nghiệm thu nghiệp vụ, merge và push.

## Decisions

- 09/12: ưu tiên luồng tiếng Việt; hoãn việc mở rộng tiếng Anh. Với lượt Codex: Worker Terra 6.1 High, việc khó Sol 6.2 Medium, Reviewer Sol 6.2 High. Haiku là cấu hình của lượt Claude trước.

- Bám roadmap và form CVF 1.4. Ưu tiên 4.1 rồi 4.2, áp chuẩn 4.3–4.4 xuyên suốt. Mỗi mốc giữ nguyên tiêu chí đã chốt.
- Phân vai bảo trì theo quyết định 29/11 và 01/12: khi Claude điều phối, Worker Haiku 5.5 High hoặc Sonnet 5.5 High cho việc khó; Reviewer Opus 5.5 Medium. L1–L3 có chỉ định riêng trong brief.
- Các ca mẫu 4.1b/4.2 trên Codex và Claude Code dùng grant riêng từng ca, chỉ đọc và tạo file mới, tối đa 6 lượt gọi vai, review trước và thu hồi sau. Xem working/office-route-grant-20261129/.
- Tín dụng OpenAI: operator báo 03/12 còn 99 USD, hạn 02/01/2027. Quyền sử dụng theo brief hoặc phê duyệt tương ứng.
- 05/12: skill, kiến thức, mã từ repo ngoài nhằm dùng chung nhiều project đi qua CVF trước (ghim, giấy phép, sàng lọc); LAW vẫn ghi đủ sáu điều kiện kèm con trỏ, và thử ở REVIEW tại LAW (khi người dùng đã đặt/cài) không chờ CVF. LAW và CVF học lẫn nhau; sản phẩm của chính operator được thử tại LAW mà không chờ CVF. LAW tập trung vào văn phòng ảo trung tâm; đích dài hạn (hai trục vai và lĩnh vực, tám ranh giới chống lệch hướng) ghi ở roadmap/DINH_VI_DICH_VAN_PHONG_AO_LAW.md, không đổi baseline r8.
- Logo công ty (CSG Saigon Port) dùng trong README và đi theo gói phát hành; operator xác nhận 05/12 được phép dùng.
- Không chạy lại artifact54 hoặc Excel COM khi chưa có bằng chứng mới. Dữ liệu pháp lý do project nguồn làm sạch; LAW dùng mẫu hoặc nguồn công khai trong quyền. Một số tiến trình Office cũ và cảnh báo vị trí script ở hồ sơ Word chưa được xử lý.

## Next milestone

Hồ sơ 09/12 tại working/law-closure-20261209/. Đã đóng phần kiểm kỹ thuật được giao cho Excel173 r6.15 và RC0. Phát hành chính thức còn phụ thuộc phạm vi bảo toàn, luồng sản phẩm, rà giấy phép/hướng dẫn hỗ trợ và quyết định phát hành. Timeout artifact54 giữ ở lịch sử. R28/R29 giữ quyết định gốc.
