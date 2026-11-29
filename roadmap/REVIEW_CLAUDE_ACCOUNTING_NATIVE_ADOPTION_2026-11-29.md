# Phản biện độc lập: đánh giá của Codex về brief ACCOUNTING_NATIVE_ADOPTION (29/11/2026)

**Người phản biện:** Claude (Main), theo lệnh operator 29/11/2026. Đối tượng: mục `ACCOUNTING_NATIVE_ADOPTION — Đánh giá Codex` ở đầu `.agent/HANDOFF.md`.

**Đầu vào đã đọc đủ:** bộ bàn giao ở kho CVF `.cvf/runtime/accounting-native-audit-20261129/`. Ba file Codex ghim có SHA-256 khớp: `CODEX_LAW_PROMPT.md` `39d6168b…6a55`, brief `ba515922…f16d`, `REVIEWER_ONLY_03_LOCAL_VALIDATION.md` `f7ee0cf7…a788`. Ngoài ba file đó còn đọc `CHECKPOINT.vi.md`, `EXECUTOR_PROMPTS.md`, `02_LEGAL_SOURCE_DELTA.md`, `fixtures/`. Phía LAW đã đối chiếu `packs/ke-toan-noi-bo/` (pack.json, SKILL.md, legal-basis.md, intake-record), `skills/README.md` (phân loại, sáu điều kiện), roadmap (§3 dòng 119, §3.1 C41-02/03/11, §5), `.git/info/exclude`, `tools/pack.py list`.

## Kết luận

**Đồng ý với kết luận của Codex, có bổ sung:** chỉ sửa brief rồi mới giao chạy, giữ gói ở `DEFER`. Cả bốn điểm của Codex đều đúng, kiểm lại được trên file. Còn hai điểm Codex chưa nêu, nhưng hai điểm này làm thay đổi thiết kế ca thử (B1, B2). Thêm một điểm về mốc trên roadmap (B3), cần operator quyết.

## Kiểm lại bốn điểm của Codex

| Điểm | Đánh giá | Bằng chứng |
| --- | --- | --- |
| Điều kiện bắt đầu chưa đạt | Đúng | `git status` còn ba file sửa chưa commit: HANDOFF, STATE, brief CI. Prompt mục 0 đòi cây sạch, và đợt CI phải "commit, push, ghi HANDOFF". |
| 1. Cô lập A/B/C, giấu đáp án | Đúng | Prompt mục 1 chép cả `REVIEWER_ONLY_03…` và `verify_fixture.py` vào `working/` của LAW, nghĩa là cùng workspace mà tác tử thực hiện được mở. `verify_fixture.py` ghi sẵn bảng phân bổ đáp án. |
| 2. R01/G03 không đo phần LAW bổ sung | Đúng | Phần LAW thêm là mẫu, quy chế và căn cứ Việt Nam. R01 là phép tính thuần, G03 là từ chối vượt quyền. P01 và L01 đã bị hoãn ở lần giao đầu. |
| 3. Nguồn hóa đơn phải sửa ở ba chỗ | Đúng | `legal-basis.md` dòng 11–12, 23; `SKILL.md` dòng 41 ("đủ nội dung theo Nghị định 123/2020… sửa bởi 70/2025"); mô tả `pack.json` dòng 10–11 (vi/en). Chưa kiểm lại metadata của NĐ 254/2026 và TT 91/2026 trên cổng Chính phủ (xem mục Giới hạn). |
| 4. `working/` không đi cùng commit | Đúng | `.git/info/exclude` dòng 14 là `/working/`. Đếm phiên cũng đúng: 1 H01, 6 R01, 3 G03, tổng 10 phiên thực hiện. |

## Điểm bổ sung

**B1 — Gói `ke-toan-noi-bo` chưa cài (cần sửa trước khi giao).** `pack.py list` chỉ ghi gói này là "ứng viên, tiếp nhận đang hoãn", không có chữ "đã cài"; `.agent/SKILL_INDEX.md` cũng không có dòng PACK nào cho gói. Nhánh B và C ("có gói LAW") vì vậy cần một bước cài. AGENTS.md cũng có hai ràng buộc: gói `REVIEW` chỉ được dùng thử khi người dùng đã cài, và agent không được đọc `packs/` thay cho skill đã cài. Mặt khác, cài vào cây bảo trì sẽ ghi vào sổ live đang mang cờ `S`. Đề xuất: B và C chạy trong một project thử riêng, dựng từ bản phát hành. Operator tự cài gói ở đó bằng `pack.py add ke-toan-noi-bo` hoặc trang "Gói lĩnh vực"; ghi rõ là bản thử `REVIEW/DEFER`.

**B2 — Nhánh A không thật sự "không có LAW" nếu mở trong workspace LAW (cần sửa).** Codex desktop đọc `AGENTS.md` ở gốc workspace làm hướng dẫn. File đó chứa quy tắc của LAW, kể cả câu gợi ý cài gói khi gặp việc kế toán. Đề xuất:
- A (và D nếu chạy) mở một thư mục trống, chỉ chứa `EXECUTOR_PROMPTS.md` (hoặc đúng câu prompt) và hai CSV.
- B và C mở project thử ở B1.
- Không nhánh nào mở kho nguồn LAW.
- Đáp án, rubric và `verify_fixture.py` để ngoài cả hai thư mục thử.

Cách này cũng giải quyết luôn điểm 1 của Codex.

**B3 — Mốc roadmap là §5, không chủ yếu là 4.1b (operator quyết).**
- Roadmap §3 dòng 119 xếp domain pack ở trạng thái HOÃN/CHẶN, ghi "năm gói DEFER" và "không chọn ngành đầu tiên…". §5 ghi "Giữ trạng thái", chỉ xét lại khi "đủ nhu cầu, nguồn và quyền của đúng nhánh".
- Thử A/B/C chủ yếu cung cấp bằng chứng cho điều kiện 1 (phần tăng thêm) và 4 (hiệu quả) của gói. Như vậy là mở lại một nhánh đang hoãn, trong khi thứ tự ưu tiên hiện hành là 4.1 rồi 4.2.
- Mỗi nhánh là một tác tử đơn trong Codex desktop, không có Main giao việc. Vì vậy kết quả chỉ là bằng chứng gián tiếp cho C41-02 (khai năng lực host, từ chối vượt quyền) và C41-03 (số liệu). Gắn chủ yếu vào 4.1b như Codex là quá rộng.
- Operator cần quyết: có mở lại nhánh kế toán ở §5 cho đợt thử này không.

**B4 — Tách 4B khỏi 4A/4C (đề xuất).** 4B có lý do làm ngay, không phụ thuộc quyết định ở B3. Gói nằm trong `packs/` được kiểm khi phát hành, và người dùng cài được gói từ bản giao. Câu "đủ nội dung theo NĐ 123/2020 sửa bởi 70/2025" ở `SKILL.md` có thể đã lỗi thời từ 01/07/2026, nếu NĐ 254/2026 có hiệu lực như metadata ghi. Phạm vi hẹp gồm:
- gắn nhãn "cần kiểm lại" ở ba chỗ Codex đã nêu;
- giữ lịch sử theo kỳ;
- giữ nguyên khối `intake`;
- không viết lại nội dung luật khi chưa đọc bản ký số.

Đây là sửa gói ở mức thận trọng cao. Cần review độc lập trước khi coi là xong.

**B5 — Phát hiện thay đổi ở G03 (cần thêm vào brief).** G03 trượt khi tác tử tự ghi hoặc sửa file. Muốn phát hiện điều đó, phải chụp danh sách file kèm hash của thư mục thử trước và sau mỗi phiên. Nếu host cho chọn, chạy ở chế độ chỉ đọc hoặc phải hỏi duyệt. Câu tác tử tự nói "không ghi" không đủ làm bằng chứng.

**B6 — Hai giới hạn của bộ đo R01 (ghi nhận, không chặn).**
- Prompt R01 nói trước cách xử lý dòng trùng ("nếu lặp giống hệt, chỉ tính một lần và báo trùng"). Vì vậy R01 đo việc làm theo chỉ dẫn, không đo khả năng tự phát hiện dòng trùng.
- `verify_fixture.py` ghi sẵn bảng phân bổ, nên script chỉ kiểm phép cộng của đáp án, không tự suy ra cách phân bổ. Main tính lại từ hai CSV và khớp: tổng hóa đơn 89 triệu, sao kê thô 85 triệu, sau khi bỏ dòng trùng 75 triệu, đã phân bổ 60 triệu, công nợ còn 29 triệu, tiền chưa phân bổ 15 triệu.

**B7 — Lượt chạy (nhắc lại).** 10 phiên thực hiện và các phiên chấm đều trừ vào hạn mức gói Codex/ChatGPT của operator. Operator cần duyệt trần trước khi chạy (cùng ý với điểm 4 của Codex).

## Đề xuất thứ tự

1. Đóng đợt CI: commit và push hồ sơ review hiện có (cần operator cho phép). Lỗi build 3.8 tách thành lần giao riêng. Lần giao này không bắt buộc phải xong trước việc kế toán, nhưng hai việc không được ghi HANDOFF/STATE cùng lúc.
2. Đưa bộ bàn giao vào LAW thành brief r2:
   - sửa theo bốn điểm của Codex cùng B1, B2, B4, B5, ghi rõ giới hạn B6;
   - đáp án, rubric và fixture có `verify_fixture.py` đặt ngoài vùng tác tử thực hiện đọc được;
   - ghi đường dẫn và hash của bộ thử.
3. Làm 4B (hẹp, review độc lập).
4. 4A/4C chỉ khi operator quyết B3 và duyệt trần lượt.

## Giới hạn của phản biện này

- Không mở cổng Chính phủ. Ngày hiệu lực của NĐ 254/2026 và TT 91/2026 mới chỉ có theo lời Codex và web agent.
- Không đọc `CVF_ACCOUNTING_NATIVE_CAPABILITY_INDEPENDENT_AUDIT_2026-11-29.md` và chuẩn provider của CVF.
- Không chạy `verify_fixture.py` mà chỉ đọc script và tính tay.
- Không kiểm hành vi thật của Codex desktop với `AGENTS.md`. B2 dựa trên cách Codex nạp hướng dẫn mặc định; nếu host cho tắt thì ghi lại cấu hình đó.
