# Brief cho Codex: sửa các lỗi Behaviour tests còn lại trên CI và chẩn đoán cổng hành vi quá hạn (29/11/2026)

**Người giao:** Claude (Main, orchestrator), theo lệnh operator ngày 29/11/2026: "promt giao codex làm".

**Owner:** Codex là owner tích hợp duy nhất khi operator giao, chỉ trong phạm vi dưới đây.

**Trạng thái:** BRIEF r1 / REVIEWED_PASS_WITH_LIMITS (29/11). Behaviour tests 5/5 ở `244792a`, hai job Python 3.8 còn lỗi build (ngoài vòng sửa, cần lần giao riêng). Review độc lập đạt có giới hạn, chi tiết ở HANDOFF.

## 1. Mốc và đối chiếu (AGENTS quy tắc 10)

- Mốc: **4.0** (kiểm source sạch) và **4.5** (CI xanh, ZIP từ CI, gate phát hành).
- Đã đạt có bằng chứng: Package check và Guides 5/5 job (run `46213706092`, commit `1b3b168`); 4 lỗi `test_release_gate` đã hết; clean clone Windows/Python 3.11 trên máy bảo trì 1.835 test OK.
- Lần giao này đóng (mục tiêu): Behaviour tests đạt trên cả năm job CI, để bước build/upload ZIP của CI chạy được; và kết luận nguyên nhân cổng hành vi quá hạn 1800 giây trên máy bảo trì (chỉ chẩn đoán, xem mục 4F).
- Còn lại sau lần giao, kể cả khi đạt: ZIP do CI tạo phải được tải về và kiểm; cài mới và nâng cấp từ ZIP đó; artifact54 (bị chặn, không chạy lại mù); quyền phát hành; tranche đề xuất chuyển mục quyết định operator 04/11 và 06/11 khỏi `PROJECT.md` (chờ operator quyết, **không làm ở đây**); 4.1b–4.4 và 4.6 không đổi.
- Xong brief này chưa có nghĩa đạt mốc 4.5.

## 2. Trạng thái phải kiểm trước khi làm

- `git log -3` phải có `1b3b168` ở `origin/main`. `git status --short` dự kiến: `.agent/HANDOFF.md` và `.agent/STATE.md` đã sửa (Claude ghi kết quả CI run `46213706092` sau push, operator đã biết) và file brief này chưa track. **Không dừng vì hai file đó:** đưa nguyên phần ghi của Claude vào commit đầu tiên của bạn, không sửa nội dung đó. Nếu thấy thay đổi khác chưa commit, dừng và báo.
- `git ls-files -v .agent/SKILL_INDEX.md` phải in `S`. Giữ nguyên cờ; không commit sổ live (HANDOFF mục `SUA_CI_PACKAGE_CHECK`).
- Giữ LF; Python chạy `python -X utf8 -B` (không dùng `-I`).
- Clone sạch trên Windows cần `git -c core.longpaths=true` (đường dẫn dài ở `archive/maintainer/`).

## 3. Lỗi cần sửa (CI run `46213706092`)

Đọc log thật của từng job trước khi kết luận (`gh run view 46213706092 --log-failed`). Mỗi nhóm: xác định nguyên nhân chính xác, ghi vào báo cáo **trước** khi sửa.

- **A. Mọi job:** `test_spreadsheet_status.StatusCLI.test_formula_and_missing_sheet`: `values['Data']['B2'].value` là `None`, kỳ vọng `30`. Lỗi cả ở Windows; trên máy bảo trì (Windows 3.11) test này đạt. Tìm điểm khác giữa môi trường (phiên bản openpyxl hay thư viện khác cài trên CI, cách ghi giá trị cache của công thức, yêu cầu phụ thuộc trong workflow).
- **B. Python 3.8 (Ubuntu 24.04, Windows):** 11 error `test_refresh_v3_policy_bindings`, do `Path.is_relative_to` không có ở 3.8. Sửa mã cho tương thích 3.8. Kiểm vì sao `python38_compat` của `check_package.py` không bắt; nếu cần thêm luật vào heuristic đó thì làm chặt hơn, không nới.
- **C. Windows 3.8:** `test_work_status.WorkStatus.test_view_no_scan_writer_or_process_call`: `HELD` thay vì `READY`, loader báo `DEPENDENCY_MISSING` cho yêu cầu jsonschema. Xác định đây là lỗi mã hay thiếu phụ thuộc trong workflow CI cho job này.
- **D. Windows 3.12 (2) và macOS (nhiều):** `test_check_quotes`. Windows trả `UNVERIFIED` "Input changed while reading or exceeded byte limit"; macOS trả "Symlink/junction/reparse point is not supported".
- **E. macOS:** `test_refresh_v3_policy_bindings` nâng `Refused('linked root')`; `test_artifacts.Routes.setUpClass` báo "the panel did not print its address".
- Giả thuyết của Main, **chưa kiểm**: ở D và E trên macOS, thư mục tạm nằm dưới `/var/folders/...`, mà `/var` là symlink tới `/private/var`, nên mã từ chối "linked root". Nếu đúng, xử lý theo nguyên tắc an toàn hiện có (ví dụ dùng đường dẫn đã resolve cho gốc tạm của test, hoặc phân biệt symlink hệ thống ở tổ tiên gốc với link trong vùng được bảo vệ); không bỏ kiểm symlink trong phạm vi được bảo vệ.

## 4. Ràng buộc

- Không bỏ, skip hay nới assertion của test để cho xanh; không tăng timeout; không đổi tiêu chí của checker theo hướng lỏng hơn. Nếu thấy test sai thật (kỳ vọng không còn đúng với hành vi đã chốt), dừng và báo kèm bằng chứng trước khi sửa test.
- Không đổi `release_templates/`, `PROJECT.md`, `en/PROJECT.md`, quyền, schema hay hợp đồng `.cvf/` khi chưa báo. Mã liên quan symlink, ghi file hoặc giao dịch là vùng rủi ro: sửa nhỏ nhất, giữ hành vi từ chối trong vùng bảo vệ.
- Sửa workflow CI (`.github/workflows/`) chỉ khi nguyên nhân nằm ở đó (ví dụ thiếu phụ thuộc); nêu rõ trong báo cáo.
- Không gọi model trả phí, không gọi agent phụ.
- **F. Cổng hành vi quá hạn (chỉ chẩn đoán):** `tools/build_release.py` dòng 36 `BEHAVIOUR_TEST_TIMEOUT_S = 1800`. Trên máy bảo trì, `unittest discover` riêng mất 3.216 giây nên cổng bị ngắt, không tạo ZIP; trên CI cùng bộ test mất khoảng 430–1.510 giây. Xem thư mục chẩn đoán `%TEMP%\local-agent-behaviour-yuup_uo7` (chỉ đọc), xác định test nào chiếm thời gian và vì sao máy này chậm. Báo kết luận và phương án; **không đổi giới hạn, không sửa** ở brief này.

## 5. Kiểm

1. Mỗi nhóm A–E: chạy lại đúng test của nhóm ở local (nhóm chỉ tái hiện trên macOS/Linux/3.8 thì ghi rõ "chỉ kiểm được qua CI").
2. `python -X utf8 -B tools/check_package.py --release` (exit 0) và `python -X utf8 -B tools/build_guides_html.py --check`.
3. Clean clone (Windows): `check_package.py --release`, `unittest discover -s tests` (ghi exit code, số test, lỗi còn lại). Không bắt buộc chạy `build_release.py --rc 0` ở máy này vì cổng sẽ quá hạn (mục 4F); nếu chạy, ghi kết quả.
4. Push rồi theo dõi CI; ghi kết luận từng job, bước đầu tiên thất bại, số test fail/error. Nếu CI tạo ZIP, ghi tên artifact và kích thước; không tải về hay phát hành.
5. Vòng sửa sau CI: tối đa **một** vòng sửa bổ sung cho lỗi còn lại có nguyên nhân rõ. Sau đó còn lỗi thì dừng, báo phần còn lại kèm nguyên nhân đã biết; không rerun mù.
6. Xóa thư mục tạm của chính mình; nếu chính sách môi trường chặn xóa, ghi đường dẫn. Không đụng `law-ci-package-76136d9765eb` và `local-agent-behaviour-yuup_uo7` ngoài việc đọc ở mục 4F.

## 6. Commit, push

- Commit theo nhóm nguyên nhân (một commit cho mỗi nhóm hoặc gộp các nhóm nhỏ cùng nguyên nhân); commit đầu tiên gồm cả phần ghi CI chưa commit của Claude ở HANDOFF/STATE và brief này (đổi dòng trạng thái). Message nêu nguyên nhân, cách sửa, kết quả kiểm.
- Push `origin main`; bị từ chối thì không force, dừng và báo.
- Thay đổi chạm mã symlink/ghi file và workflow CI là vùng cần **review độc lập trước khi gọi là hoàn tất** (AGENTS mục bảo trì). Sau khi push và có kết quả CI, đặt trạng thái `BRIEF r1 / DONE_PENDING_REVIEW` (hoặc `STOPPED_<lý do>`); Claude Main sẽ gọi Reviewer.

## 7. Bàn giao lại

- `.agent/HANDOFF.md`: mục mới ở đầu file `29/11/2026 — SUA_BEHAVIOUR_TESTS_CI / BRIEF r1 / <trạng thái>`: nguyên nhân từng nhóm A–F, cách sửa, file đã sửa, kết quả kiểm local và clean clone, CI từng job, lỗi còn lại, chẩn đoán cổng quá hạn và phương án đề xuất.
- `.agent/STATE.md`: chỉ cập nhật dòng 4.5 ở "Open items" và câu về CI ở "Next milestone"; giữ giới hạn khoảng 60 dòng.
- Trả lời operator: các commit, kết quả push, nguyên nhân từng nhóm, kết quả kiểm, CI từng job, phần chưa làm hoặc lệch, và khối "Khai báo thực hiện" theo `AGENTS.md`.
