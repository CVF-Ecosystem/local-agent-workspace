# PROJECT STATE
<!-- local-agent-workspace: maintainer-state -->
## Goal

Hoàn thiện LAW cho công việc văn phòng: Main tiếp nhận việc, chọn phương pháp, giao đúng vai, kiểm kết quả và bàn giao. Người dùng quyết định nghiệp vụ và lựa chọn provider/model.

## Current phase

Mốc 4.1a đã đạt trong phạm vi ba ca text với dữ liệu mẫu. 4.1b còn mở. Chưa sẵn sàng phát hành bản chính thức. Theo dõi tại roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md và roadmap/CATALOG_CAU_TRUC_VA_TIEN_DO.md.

## Completed

- Đã kiểm luồng tính số, lập báo cáo và nháp thư trên dữ liệu mẫu. Kết quả chi tiết theo từng ca trong HANDOFF (41B-R1 đến R27).
- Đã cập nhật hướng dẫn người dùng VI/EN ở L1. L2 chuyển quy tắc bảo trì khỏi bản giao và bổ sung cảnh báo dung lượng; reviewer độc lập đã chấm đạt cả hai lượt.
- Đợt 1 Dung_SATESCO xử lý 11 ứng viên và tích hợp hướng dẫn vào bốn skill hiện có. Hồ sơ ở working/tiep_nhan_Dung_SATESCO_dot1/r3/RESULT.md.
- 05/12: README tiếng Việt và tiếng Anh được trình bày lại: logo công ty, huy hiệu, ảnh bảng điều khiển, sơ đồ tổng quan, phần dài thu gọn, khối "Định hướng phát triển". Không mất dữ kiện; phép so mù với một agent làm lại từ đầu chọn bản mới. Tài liệu đích văn phòng ảo đã lên r4 sau ba lượt review độc lập.

## Current artifact

- Roadmap 3D và Capability ngày 07/12 đã đóng G, R, A. Cargo FREEZE tại 5fa595f. R2 Hòa 10/10–10/10; R1b giữ REVIEW ở working/r1-3d-block-20261207/ (candidate.html và NGUON_QUYEN_VA_BAN_GIAO.md). Kết quả và xác nhận: roadmap/KET_QUA_R2_3D_DOI_CHUNG_2026-12-07.md §6.
- HANDOFF đang dùng ở .agent/HANDOFF.md. Mục “Chỉ mục lưu trữ” dẫn đến hồ sơ tháng 10, tháng 11 và lịch sử trước đây của STATE.
- Ca mẫu OFFICE41 ở working/office-flow-quality-20261106/. Bằng chứng Word ở working/v4-office/acceptance-20261104/format-qa/, Excel173 ở working/excel-workflow-quality-20261029/.
- ZIP rc5 cũ ở working/release-closure-20261031/attempt2/artifacts/. Kết quả B–D áp dụng cho candidate bce52f1; đã có thay đổi sau candidate.

## Open items

- 4.1 — 4.1b còn thiếu ca ngoài mẫu, đối chứng chuyên môn, ổn định khi sửa và route trên host. HANDOFF: 41B-R25, 41B-R27 và WRITER_TASK_REVISION.
- 4.2 — Đã thử tiếp phiên trên dữ liệu mẫu; cần hoàn thiện luồng thay đổi/tiếp việc và kiểm trên bản đóng gói. HANDOFF: 41B-R16, 41B-R20 và THU_TIN_VA_TRANG_THAI_4_2.
- 4.3 — Sửa library sync đã qua review độc lập ngày 03/12 (đạt có giới hạn; Reviewer sửa thêm một lỗi hiển thị ở bảng điều khiển). Phạm vi nguồn, bảo toàn, gián đoạn và phục hồi còn mở. HANDOFF: SUA_LIBRARY_SYNC_4_3.
- 4.4 — Cần kiểm Word, Excel, HTML theo host thật; Excel173 còn thiếu tính, lưu, mở lại và in bằng Excel thật. HANDOFF: GPT_WORKER 41B-R22, R23 và Learning Excel173.
- 4.5 — Sau L1/L2 cần candidate và gate/review đúng bytes mới. Còn luồng 4.1–4.2 trên gói, T39/host (gồm Python 3.8 local), license, artifact54 và quyền phát hành. HANDOFF: KIEM_ZIP_BCE52F1 và HOAN_THIEN_NGOAI_ROADMAP.
- 4.6 và §5 — Chưa chạy phản hồi người dùng. Gói kế toán đang thử nội bộ: H01 sai thư mục; A-R01-1 trượt do tạo file; đang chờ B-R01-1. HANDOFF: ACCOUNTING_NATIVE_ADOPTION ngày 02/12.

- Ngoài roadmap — Trình bày trực quan và nhận biết năng lực host: đã đánh giá hai đề xuất của agent web (05/12) và bàn giao phần dùng chung cho CVF. Chưa tiếp nhận nguồn ngoài nào. Capability Awareness (07/12): giữ LAW hiện tại, hoãn B/B′. Ba ca đạt ở fixture v1; AW-05 trượt ở v1, đạt sau khi sửa fixture ở v2. A3 đóng, không thêm skill hay câu AGENTS; ZIP v0.1 vẫn không tiếp nhận (roadmap/KET_QUA_CAPABILITY_AWARENESS_A_2026-12-07.md). Hai bản Dung_SATESCO vẫn REJECT_VERSION. Đối chứng đã dùng ứng viên sạch R1b; R3 dừng theo khóa. Hồ sơ: roadmap/REVIEW_DOC_LAP_CLAUDE_VISUAL_REPORTING_VA_CAPABILITY_AWARENESS_2026-12-05.md. Script kiểm dữ kiện, kiểm sơ đồ và sinh ảnh README ở working/readme-visual-trial-20261205/scripts/ (chỉ trên máy này); bài học trong .agent/PENDING_LESSONS.md. 07/12: Claude và Codex chốt roadmap thử; ca 1 (báo cáo chọn hướng Đợt 2 của CVF) CHƯA ĐẠT: bản theo phương pháp 0 lỗi cứng so với 1 của bản đối chứng, đọc hiểu ngang nhau 4/6 nhưng không đạt mức 3/3 mỗi persona. Visual Explainer giữ mức tham khảo, không mở vòng hai. Hồ sơ: roadmap/KET_QUA_THU_VISUAL_REPORTING_CA1_2026-12-07.md.

## Waiting on user

- Ca kế toán chờ operator thực hiện bước B-R01-1 theo runbook r2. Lịch trình/push/phát hành theo quyền riêng của từng việc.
- Trình bày trực quan: CVF đã sàng lọc bốn nguồn ngày 06/12 (đều tạm giữ, chỉ dùng tham khảo); ba file gốc của agent web để ở roadmap/, không đưa lên git. Ca thử đầu chỉ dùng nguyên tắc, không cài plugin. Mở domain mới trong CVF thuộc quyền operator. Chủ Cargo giữ quyền nghiệm thu nghiệp vụ, merge và push.

## Decisions

- Bám roadmap và form CVF 1.4. Ưu tiên 4.1 rồi 4.2, áp chuẩn 4.3–4.4 xuyên suốt. Mỗi mốc giữ nguyên tiêu chí đã chốt.
- Phân vai bảo trì theo quyết định 29/11 và 01/12: khi Claude điều phối, Worker Haiku 5.5 High hoặc Sonnet 5.5 High cho việc khó; Reviewer Opus 5.5 Medium. L1–L3 có chỉ định riêng trong brief.
- Các ca mẫu 4.1b/4.2 trên Codex và Claude Code dùng grant riêng từng ca, chỉ đọc và tạo file mới, tối đa 6 lượt gọi vai, review trước và thu hồi sau. Xem working/office-route-grant-20261129/.
- Tín dụng OpenAI: operator báo 03/12 còn 99 USD, hạn 02/01/2027. Quyền sử dụng theo brief hoặc phê duyệt tương ứng.
- 05/12: skill, kiến thức, mã từ repo ngoài nhằm dùng chung nhiều project đi qua CVF trước (ghim, giấy phép, sàng lọc); LAW vẫn ghi đủ sáu điều kiện kèm con trỏ, và thử ở REVIEW tại LAW (khi người dùng đã đặt/cài) không chờ CVF. LAW và CVF học lẫn nhau; sản phẩm của chính operator được thử tại LAW mà không chờ CVF. LAW tập trung vào văn phòng ảo trung tâm; đích dài hạn (hai trục vai và lĩnh vực, tám ranh giới chống lệch hướng) ghi ở roadmap/DINH_VI_DICH_VAN_PHONG_AO_LAW.md, không đổi baseline r8.
- Logo công ty (CSG Saigon Port) dùng trong README và đi theo gói phát hành; operator xác nhận 05/12 được phép dùng.
- Không chạy lại artifact54 hoặc Excel COM khi chưa có bằng chứng mới. Dữ liệu pháp lý do project nguồn làm sạch; LAW dùng mẫu hoặc nguồn công khai trong quyền. Một số tiến trình Office cũ và cảnh báo vị trí script ở hồ sơ Word chưa được xử lý.

## Next milestone

Main theo dõi review 4.3 và bố trí review High cho task_revision_update trước khi cấp lại grant R28. Ca kế toán tiếp tục từ B-R01-1. L3 thuộc bảo trì hồ sơ; kích thước HANDOFF sau lưu trữ cần Main đối chiếu với mục tiêu khoảng 150 KB và các điều kiện bắt buộc giữ. Trước lần đóng gói tới, đối chiếu trạng thái lĩnh vực trong sơ đồ đích của README theo bước 1 checklist ở .github/RELEASING.md.
