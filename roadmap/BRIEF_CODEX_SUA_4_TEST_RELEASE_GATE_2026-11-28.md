# Brief cho Codex: sửa 4 test `test_release_gate` lỗi do tham chiếu file chỉ có ở kho nguồn (28/11/2026)

**Người giao:** Claude (Main, orchestrator), theo lệnh operator ngày 28/11/2026: "prompt sửa 4 test cho codex. nhưng lưu lại, làm sau".

**Owner:** Codex là owner tích hợp duy nhất khi operator giao, chỉ trong phạm vi dưới đây.

**Trạng thái:** BRIEF r2 / FIXED_REVIEWED_PUSHED_CI_PENDING (29/11/2026, owner tích hợp: Claude Main; Reviewer độc lập: đạt có giới hạn). Kết quả CI ghi ở HANDOFF.

**r2 (29/11/2026).** Operator giao r1 cho Codex sáng 29/11; Codex dừng ở mục 2 (ba file hồ sơ 41B-R10 chưa commit), theo lệnh operator "commit" đã commit `acbbcc4` (đúng ba file, chưa push), không sửa test. Operator sau đó giao Claude làm orchestrator: Worker subagent Haiku 5.5 High (Sonnet 5.5 High nếu khó), Reviewer độc lập Opus 5.5 Medium. Owner tích hợp đổi sang Claude Main; Codex không còn giữ brief này. Commit của lần sửa sẽ push kèm `acbbcc4`.

Chẩn đoán của Main (mục 3, đã làm, chỉ đọc): tái hiện `test_branding_ships_in_zip_and_can_be_left_out` thất bại với `LỖI: en/PROJECT.md: đường dẫn roadmap/CVF_ROADMAP_PROGRESS_FORM.md không tồn tại`. Fixture `tests/test_release_gate.py` dòng 37 chép cây nguồn bỏ `roadmap/` nhưng giữ `release_templates/`. `tools/check_package.py` dòng 979 bỏ qua kiểm đường dẫn cho file `user_owned`; `PROJECT.md` nằm trong `USER_FILES`, `en/PROJECT.md` thì không. Hai bản dùng cùng dạng backtick, nên khác biệt do quyền sở hữu file, không do cách viết. `en/PROJECT.md` không vào gói (lớp phủ `release_templates/en/PROJECT.md`, dòng 264), nên không phải lỗi đóng gói sai. Cách sửa r2: bỏ cặp backtick quanh đường dẫn ở `en/PROJECT.md` dòng 94, giữ nguyên chữ; không đổi checker. Phương án đưa `en/` của `USER_FILES` vào `user_owned` là đổi checker, ngoài brief, chờ operator. Cảnh báo CRLF `tools/source_response.py` chỉ có ở bản làm việc của máy bảo trì (index LF), ngoài phạm vi.

Đối chiếu quy tắc 10 (r2): mốc 4.0 và 4.5. Lần giao đóng: 4 test `test_release_gate` và phần package_check của cổng RC liên quan. Còn lại sau lần giao: các lỗi Behaviour tests ở mục 1; ZIP mới; cài đặt và nâng cấp; artifact54 (bị chặn); quyền phát hành; 4.1b–4.4, 4.6 không đổi. Bằng chứng dùng lại: run `46136149881`, mục `SUA_CI_PACKAGE_CHECK` trong HANDOFF.

Kiểm r2 (thay mục 5.1 và 5.3 để không chạy trùng): mỗi test `test_release_gate` mất khoảng 8 phút, nên bước 1 và 3 chạy một lần trong clean clone qua `unittest discover` (đủ 4 test, toàn bộ `test_release_gate` và `test_office`). Ở máy bảo trì chỉ chạy bước 2. Clean clone lấy từ HEAD local với `core.autocrlf=false`, áp đúng diff `en/PROJECT.md`, đặt trong scratchpad của phiên.

## 1. Mốc và đối chiếu (AGENTS quy tắc 10)

- Mốc: **4.0** (kiểm source sạch) và **4.5** (gate phát hành, ZIP).
- Lần giao này đóng: 4 lỗi `test_release_gate` lặp ở cả năm job CI của `001843d` (run `46136149881`), và lỗi tương ứng của `build_release.py --rc 0` (cổng hành vi báo thiếu đường dẫn, không tạo ZIP). (r2 thu hẹp: lần giao chỉ đóng phần package_check của cổng RC; ZIP vẫn chưa tạo được vì cổng hành vi quá hạn 1800 giây trên máy bảo trì, xem HANDOFF.)
- Lần giao này **không** đóng (ghi nguyên, chỉ báo lại nếu đổi): các lỗi khác của Behaviour tests trong run đó:
  - `test_spreadsheet_status.StatusCLI.test_formula_and_missing_sheet` (mọi job);
  - Python 3.8: `test_refresh_v3_policy_bindings` (`Path.is_relative_to`);
  - Windows 3.8: `test_work_status...test_view_no_scan_writer_or_process_call`;
  - Windows 3.12 và macOS: `test_check_quotes`;
  - macOS: `test_refresh_v3_policy_bindings` ("linked root"), `test_artifacts.Routes.setUpClass`.
  Các lỗi này cần brief riêng. CI vẫn có thể đỏ sau lần sửa này; đó không phải tiêu chí thất bại của brief.
- Không nới checker, không bỏ test, không đổi `release_templates/` trừ khi nguyên nhân nằm đúng ở đó (khi đó dừng và báo trước khi sửa). Không gọi model trả phí, không gọi agent phụ.

## 2. Trạng thái phải kiểm trước khi làm

- `origin/main` đã chứa `001843d` (có thể có commit mới hơn của Claude ghi hồ sơ 41B-R10). Đọc `git log -3` và `git status --short`; nếu có thay đổi chưa commit ở `.agent/HANDOFF.md`, `.agent/STATE.md`, `roadmap/`, dừng và báo operator (đó là việc của Claude, không gộp vào commit này).
- `git ls-files -v .agent/SKILL_INDEX.md` phải in `S`. Giữ nguyên cờ; không commit sổ live (xem HANDOFF mục `SUA_CI_PACKAGE_CHECK`).
- Giữ LF; Python chạy `python -X utf8 -B`.

## 3. Lỗi và nguyên nhân đã biết

Theo HANDOFF mục `SUA_CI_PACKAGE_CHECK` (Codex ghi, 28/11/2026):
- Bốn test lỗi: `test_behaviour_report_keeps_skipped_test_names_and_reasons`, `test_branding_ships_in_zip_and_can_be_left_out`, `test_gate_report_platform_python_hash_and_reproducible_zip`, `test_other_user_files_in_assets_still_block_release`.
- Nguyên nhân Codex quan sát: bản dịch mới thêm vào `en/PROJECT.md` (mục operator 04/11 và tiểu mục 06/11) tham chiếu `roadmap/CVF_ROADMAP_PROGRESS_FORM.md`, file chỉ có ở kho nguồn. Trong cây phát hành thử, checker báo thiếu đường dẫn đó. `PROJECT.md` tiếng Việt có câu tương ứng ở dòng 88.

**Việc đầu tiên: xác định chính xác** (không sửa trước):
1. Tái hiện một test (ví dụ `python -X utf8 -B -m unittest tests.test_release_gate -k test_branding_ships_in_zip_and_can_be_left_out -v`), đọc thông báo lỗi nguyên văn.
2. Vì sao câu ở `PROJECT.md` tiếng Việt không làm lỗi còn câu ở `en/PROJECT.md` thì có (cách checker nhận diện đường dẫn: dạng link, backtick, chữ thường; file nào vào cây phát hành; ánh xạ `release_templates/` trong `tools/check_package.py` gần dòng 264)?
3. Ghi kết luận nguyên nhân vào báo cáo trước khi sửa.

## 4. Cách sửa (chọn theo nguyên nhân, nhỏ nhất)

- Ưu tiên sửa ở chính `en/PROJECT.md`: viết lại tham chiếu theo đúng dạng mà `PROJECT.md` tiếng Việt đang dùng (để hai bản cùng nghĩa và cùng được checker đối xử như nhau), không thêm, không bớt ý. Số mục `##` của hai bản phải vẫn bằng nhau.
- Nếu nguyên nhân là `en/PROJECT.md` bị đưa vào cây phát hành sai (thay vì `release_templates/en/PROJECT.md`), dừng và báo operator kèm bằng chứng; không tự đổi cơ chế đóng gói.
- Không sửa `PROJECT.md` tiếng Việt trừ khi cần để hai bản khớp nghĩa; nếu cần, nêu lý do.

## 5. Kiểm

1. Chạy lại đúng 4 test: phải đạt.
2. `python -X utf8 -B tools/check_package.py --release` (exit 0) và `python -X utf8 -B tools/build_guides_html.py --check`.
3. `python -X utf8 -B -m unittest tests.test_release_gate tests.test_office -v`.
4. Clean clone (như brief `SUA_CI_PACKAGE_CHECK` mục 5): `check_package.py --release`, `unittest discover -s tests`, `build_release.py --rc 0 --out <tạm>`. Ghi exit code, số test, các lỗi còn lại (đối chiếu danh sách ngoài phạm vi ở mục 1). Xóa thư mục tạm của chính mình; nếu chính sách môi trường chặn xóa, ghi đường dẫn để operator xóa.
5. Lưu ý: còn một cây clone tạm từ lần trước chưa xóa được, `law-ci-package-76136d9765eb` trong TEMP; không đụng vào nếu không xóa được, chỉ nhắc lại cho operator.

## 6. Commit, push, CI

- Một commit gồm: `en/PROJECT.md` (và `PROJECT.md` chỉ khi mục 4 cần), chính brief này (đổi dòng trạng thái), `.agent/HANDOFF.md`, `.agent/STATE.md`. Không đưa file khác. Commit message nêu nguyên nhân, cách sửa, kết quả kiểm.
- Push `origin main`; bị từ chối thì không force, dừng và báo.
- Theo dõi CI; ghi kết luận từng job và bước đầu tiên thất bại. Không rerun mù.

## 7. Bàn giao lại

- `.agent/HANDOFF.md`: thêm mục mới ở đầu file `28/11/2026 — SUA_4_TEST_RELEASE_GATE / BRIEF r1 / <trạng thái>` (nguyên nhân, cách sửa, kết quả kiểm local và clean clone, CI từng job, lỗi còn lại).
- `.agent/STATE.md`: mục "Open items" dòng 4.5 và câu về CI ở "Next milestone": cập nhật đúng kết quả. Không sửa phần khác.
- Trả lời operator: mã commit, kết quả push, nguyên nhân, kết quả kiểm, CI từng job, phần chưa làm hoặc lệch, và khối "Khai báo thực hiện" theo `AGENTS.md`.
