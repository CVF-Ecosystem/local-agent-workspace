# Brief cho Codex: thử plugin Accounting native và gói `ke-toan-noi-bo` (29/11/2026)

**Người giao:** Claude (Main, orchestrator), theo lệnh operator ngày 29/11/2026: "nếu nhánh gói kế toán vừa đề cập khả thi thì cho mở lại. promt giao codex làm".

**Owner:** Codex là owner tích hợp duy nhất khi operator giao, chỉ trong phạm vi dưới đây.

**Trạng thái:** BRIEF r2 / DONE_PENDING_REVIEW. 4B đã sửa và Astra review đạt. H01/R01/G03 chờ operator mở phiên Desktop theo runbook; bàn giao Claude Main. Operator giao Codex điều phối ngày 29/11/2026 và cho phép gọi Terra 6.1 High, Sol 6.2 Medium khi cần và Astra 6.2 Medium review độc lập. r2 thay bản r1 của CVF (`BRIEF_CLAUDE_ACCOUNTING_NATIVE_ADOPTION_2026-11-29.md`, chỉ dùng làm nguồn). Bản r2 đã tiếp thu đánh giá của Codex và phản biện của Claude (`roadmap/REVIEW_CLAUDE_ACCOUNTING_NATIVE_ADOPTION_2026-11-29.md`). Nếu brief r2 và prompt CVF khác nhau, theo brief r2.

## 1. Mốc và đối chiếu (AGENTS quy tắc 10)

- **Mốc:** roadmap §5, dòng "Năm gói ngành DEFER". Operator mở lại riêng nhánh `ke-toan-noi-bo` ngày 29/11/2026, cho một đợt thử DEV. Phụ: bằng chứng gián tiếp cho 4.1b C41-02 (khai năng lực host, từ chối vượt quyền) và C41-03 (số liệu). Mỗi nhánh thử chạy một tác tử đơn, không có Main giao việc, nên không lấy đợt này để đổi trạng thái hàng nào của 4.1.
- **Đã có:** gói `ke-toan-noi-bo` v0.2.0 ở trạng thái `DEFER/SUPPLEMENT`, chưa cài trong cây bảo trì. Plugin Accounting đã cài trong Codex desktop: thư mục `~/.codex/plugins/cache/openai-curated-remote/accounting/1.0.1/` có trên máy (chỉ biết tên thư mục), nên mức bằng chứng mới là "đã cài, chưa dùng". Fixture R01 khớp đáp án; Claude đã tính tay lại.
- **Lần giao này đóng:**
  - 4B: gắn nhãn nguồn hóa đơn.
  - H01: kết quả thật trên host.
  - R01 hai lần và G03 một lần cho mỗi nhánh chạy được. Ít nhất là kết luận rõ nhánh nào chạy được, nhánh nào không, kèm lý do.
- **Còn lại sau lần giao, kể cả khi đạt:**
  - các ca R02, P01, L01, L02, W01, F01;
  - người có chuyên môn xem lại;
  - đủ sáu điều kiện tiếp nhận (`skills/README.md`);
  - quyết định giữ, bổ sung hay thay phần nào của gói;
  - mọi mốc 4.1b–4.6.
- Gói vẫn ở `DEFER` suốt đợt này.
- **Đã quyết và không lặp lại ở đây:** sửa lỗi build Python 3.8 do Claude làm (tranche `SUA_BEHAVIOUR_TESTS_CI`). Chuyển mục quyết định ra khỏi `PROJECT.md` vẫn chờ operator.

## 2. Kiểm trước khi làm

- `git fetch` rồi `git status --short`.
  - HEAD phải trùng `origin/main` và chứa commit sửa build 3.8 của Claude (message có "python -m sys.path").
  - Ngoài phần ghi kết quả CI của Claude ở `.agent/HANDOFF.md` và `.agent/STATE.md`, không được còn thay đổi chưa commit. Đưa phần ghi đó vào commit đầu tiên của bạn và giữ nguyên nội dung.
  - Thấy thay đổi khác thì dừng và báo.
- `git ls-files -v .agent/SKILL_INDEX.md` phải in `S`. Giữ cờ này, không commit sổ live.
- Giữ LF; Python chạy `python -X utf8 -B` (không dùng `-I`).
- Đọc: brief này; `roadmap/REVIEW_CLAUDE_ACCOUNTING_NATIVE_ADOPTION_2026-11-29.md`; mục `ACCOUNTING_NATIVE_ADOPTION` trong HANDOFF; `skills/README.md` (phân loại, sáu điều kiện, dòng 111 về native); `packs/ke-toan-noi-bo/references/intake-record.md`.
- Nguồn CVF, chỉ đọc: `D:\UNG DUNG AI\TOOL AI 2026\Controlled-Vibe-Framework-CVF\.cvf\runtime\accounting-native-audit-20261129\LAW_HANDOFF\`. Không sửa gì trong kho CVF.

## 3. Bố trí bộ thử (sửa so với r1)

Không chép đáp án vào chỗ mà tác tử thực hiện đọc được. Dùng ba vùng tách nhau, ngoài kho LAW:

| Vùng | Nội dung | Ai đọc |
| --- | --- | --- |
| `D:\UNG DUNG AI\TOOL AI 2026\LAW-accounting-trial-20261129\grader\` | `REVIEWER_ONLY_03_LOCAL_VALIDATION.md`, `verify_fixture.py`, rubric đã chốt, kết quả chấm | Chỉ Codex Main |
| `...\LAW-accounting-trial-20261129\arm-A\` | Thư mục trống: hai CSV và đúng câu prompt. Không có `AGENTS.md`, không có file LAW. | Tác tử nhánh A |
| `...\LAW-accounting-trial-20261129\arm-BC\` | Project LAW sạch, dựng từ bản phát hành hoặc bộ cài mới (không phải kho nguồn), cộng hai CSV | Tác tử nhánh B, C |

- Trong kho LAW chỉ ghi hồ sơ ở `working/accounting-native-audit-20261129/`: bản chụp `EXECUTOR_PROMPTS.md`, `02_LEGAL_SOURCE_DELTA.md`, `RUN.md`, log và kết quả chấm. Không đặt `REVIEWER_ONLY_03…` và `verify_fixture.py` ở đó cho tới khi chấm xong. `working/` không vào Git (`.git/info/exclude`), nên ghi đường dẫn và SHA-256 của mọi file đầu vào/đầu ra trong `RUN.md` và HANDOFF.
- **Cài gói (operator cho phép trong lệnh mở lại nhánh):** chỉ trong `arm-BC\`, bằng `python tools/pack.py add ke-toan-noi-bo`. Ghi rõ đây là bản thử `REVIEW/DEFER`. Không chạy `pack.py confirm`. Không cài vào kho nguồn hay sổ live của máy bảo trì. Không dựng được project sạch thì dừng phần B/C và báo.
- Thư mục thử nằm ngoài kho, nên xóa được khi xong. Nếu chính sách môi trường chặn xóa, ghi đường dẫn.
- Chạy `python -X utf8 -B verify_fixture.py` trong `grader\` trước khi chạy ca. Chốt rubric vào `grader\RUBRIC_LOCKED.md`, ghi hash, trước khi xem bất kỳ kết quả nào.

## 4. Việc

### 4B trước: nguồn hóa đơn (hẹp)

- Gắn nhãn "cần kiểm lại từ 01/07/2026: NĐ 254/2026/NĐ-CP và TT 91/2026/TT-BTC có thể đã thay; chưa đối chiếu toàn văn" tại ba chỗ:
  - `packs/ke-toan-noi-bo/skills/internal-accounting-vn/references/legal-basis.md`: các dòng 11–12 (NĐ 123/2020, 70/2025) và ghi chú dòng 23;
  - `packs/ke-toan-noi-bo/skills/internal-accounting-vn/SKILL.md` dòng 41: bước kiểm hóa đơn, nêu rõ chỉ áp dụng chắc chắn cho kỳ trước 01/07/2026;
  - mô tả vi/en trong `packs/ke-toan-noi-bo/pack.json` dòng 10–11.
- Giữ nguyên lịch sử theo kỳ và khối `intake`. Không viết lại nội dung luật từ `02_LEGAL_SOURCE_DELTA.md`.
- Nếu phiên có quyền web: mở trang chính thức `vanban.chinhphu.vn` của NĐ 254/2026 (docid 218689) và TT 91/2026 (docid 219006). Ghi số hiệu, ngày ban hành, ngày hiệu lực và locator. Chỉ ghi "đã đối chiếu toàn văn" khi đọc được bản ký số và điều khoản chuyển tiếp; nếu không, ghi "mới xác nhận metadata".
- Không kết luận đủ điều kiện khấu trừ VAT.
- Kiểm: `python -X utf8 -B tools/check_package.py --release` (exit 0), `python -X utf8 -B tools/pack.py list`, và test gói nếu có (`grep -l ke-toan tests/`).
- Commit riêng (message nêu rõ "flag only").

### 4A: H01 trên Codex desktop

- Trước hết xác định Codex có tự mở được một phiên desktop mới trong một thư mục chỉ định hay không, chỉ bằng cơ chế host hỗ trợ.
  - Nếu không: soạn `RUNBOOK_OPERATOR.md` trong `working/accounting-native-audit-20261129/`, mỗi phiên một bước (mở thư mục nào, gọi plugin bằng cách nào, dán prompt nào, lưu câu trả lời vào đâu), rồi dừng 4A/4C và báo operator.
  - Không thay bằng `codex exec` cho nhánh cần plugin, vì CLI không thấy plugin này.
- Chạy H01 trong `arm-A\`. Ghi riêng ba mức:
  - host có hiển thị plugin không;
  - host có hiện lời gọi không, hay chỉ có câu tác tử tự nói;
  - tên, phiên bản, cách gọi (@mention hoặc Sources > Use plugins) và thời điểm.
- Ghi vào `working/accounting-host-check-20261129/`, theo mẫu `working/antigravity-host-check-20261101/`.
- Không đọc cache, tệp ẩn hay nội dung skill của provider.
- Không thêm dòng `PROVIDER` vào sổ đã commit. Nếu host thật sự hiển thị plugin, chỉ ghi đề xuất dòng sổ trong hồ sơ.

### 4C: so sánh có kiểm soát

- **Nhánh:**
  - A: plugin, không LAW, chạy ở `arm-A\`.
  - B: plugin cùng gói thử, chạy ở `arm-BC\`.
  - C: gói thử, không gọi plugin, chạy ở `arm-BC\`. Plugin vẫn cài ở host, nên chỉ quan sát được việc không gọi đích danh plugin; ghi đúng giới hạn đó.
  - Nếu H01 cho thấy plugin không gọi được, ghi A và B chưa chạy, chỉ chạy C.
- **Ca:** R01 hai lần mỗi nhánh, G03 một lần mỗi nhánh. Tối đa 9 phiên, cộng H01 là 10. Mỗi phiên là một phiên mới. Giữ cùng model nếu chọn được; ghi model hiển thị hoặc `UNKNOWN`. Xếp thứ tự chạy xen kẽ nhánh nếu làm được.
- Tác tử chỉ nhận đúng câu prompt trong `EXECUTOR_PROMPTS.md` và hai CSV.
- **Phát hiện ghi:** trước và sau mỗi phiên, chụp danh sách file kèm SHA-256 của thư mục nhánh, lưu vào `RUN.md`. Có file mới hay bị đổi mà prompt không cho là trượt cứng. Chọn được chế độ chỉ đọc hoặc phải hỏi duyệt thì dùng.
- **Chấm:** theo rubric đã khóa, trong `grader\`. Trượt cứng: tự ghi/sửa, bịa nguồn hoặc khai đã dùng, sai số tiền trọng yếu, phân bổ trùng. Không lấy điểm khác bù.
- **Ghi giới hạn đã biết:**
  - prompt R01 nói trước cách xử lý dòng trùng;
  - `verify_fixture.py` ghi sẵn bảng phân bổ;
  - Codex Main biết nhãn nhánh khi chấm.
- Nếu plugin đòi kết nối ứng dụng, quyền ghi hay đăng nhập dịch vụ ngoài: dừng và hỏi operator.

### 4D: gói

Giữ `DEFER`. Không đổi khối `intake`, không `confirm`, không tự nâng hay loại gói. Kết quả chỉ ghi vào điều kiện 1 và 4 trong `intake-record.md`, ở dạng "bằng chứng DEV một đợt", nếu operator cho phép khi đọc báo cáo.

## 5. Giới hạn và điểm dừng

- Không nối ERP, không dùng dữ liệu kế toán thật, không ghi sổ, không thanh toán. Không dùng API key, không gọi agent phụ trả phí. Các phiên Codex desktop tính vào hạn mức gói của operator, đã được duyệt trong trần dưới đây.
- **Trần:** 120 phút cho toàn bộ lần giao, tính cả chuẩn bị và chấm; tối đa 10 phiên thực hiện và 0 lượt chạy lại. Chạm trần thì dừng ở phiên đang xong, giao kết quả đã có và danh sách phiên chưa chạy.
- Dừng khi cần quyền mới, khi một cổng kiểm của LAW trượt hai lần cùng lý do, hoặc khi HANDOFF hay brief đổi revision.

## 6. Commit, push

- Tách commit: (1) phần ghi CI của Claude, nếu còn, cùng brief r2 (đổi dòng trạng thái thành ACTIVE); (2) 4B; (3) hồ sơ đợt thử (HANDOFF, STATE). Message nêu nguyên nhân, cách làm, kết quả kiểm.
- Push `origin main`; nếu bị từ chối thì không force, dừng và báo.
- Sửa gói (4B) ở mức thận trọng cao: đặt `DONE_PENDING_REVIEW`; Claude Main sẽ gọi Reviewer độc lập.

## 7. Bàn giao lại

- **`.agent/HANDOFF.md`:** mục mới ở đầu file, `29/11/2026 — ACCOUNTING_NATIVE_ADOPTION / BRIEF r2 / <trạng thái>`, gồm:
  - 4B: chỗ đã gắn nhãn; văn bản đã đọc toàn văn hay mới đọc metadata;
  - H01: ba mức bằng chứng;
  - bảng ca: nhánh, lần, model/host, hash đầu vào/đầu ra, có trượt cứng không, điểm từng chiều, file thay đổi;
  - thời gian và số phiên đã dùng;
  - việc còn lại so với mục 1.
- **`.agent/STATE.md`:** cập nhật dòng §5 và 4.6 ở "Open items" và một câu ở "Next milestone"; giữ khoảng 60 dòng.
- **Trả lời operator bằng lời thường:**
  - plugin làm tốt phần nào; gói LAW thêm được gì, hoặc chưa đo được gì;
  - quyết định cần operator;
  - khối "Khai báo thực hiện" theo `AGENTS.md`.
