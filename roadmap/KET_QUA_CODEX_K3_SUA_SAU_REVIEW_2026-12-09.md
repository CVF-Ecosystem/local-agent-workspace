# Kết quả Codex: sửa K3 sau review Opus

**09/12/2026 · Theo [brief r1](BRIEF_CODEX_K3_SUA_SAU_REVIEW_2026-12-09.md) và [review độc lập Opus](../working/codex-r2-tiep/REVIEW_OPUS_K3.md) (`ACCEPT_WITH_FIXES`).**
Phạm vi: chỉ sửa trong checkout riêng `working/codex-r2-k3/source` (gốc `b0db5ea`). Không đụng kho `G:\`, `Dung_SATESCO`, cây chính, git (không commit) và không gọi API trả phí (0 USD).

## 1. Đối chiếu mốc (quy tắc 10)

| Mốc 4.3, luồng K3 | Trạng thái sau lượt sửa |
|---|---|
| Định danh `(kho, doc_id, kind, sha256)`; lệch hash cùng `(doc_id, kind)` thì dừng | Đạt (đã qua review, giữ nguyên) |
| Kho chỉ đọc; tham chiếu không thoát gốc kho | Đạt (đã qua review, kiểm lại bằng 19 ca probe) |
| Thông báo lệch hiện đủ hash kỳ vọng và hash thực (M1) | **Đóng**: đã bổ sung vào `repository_revision_changed` và `repository_catalog_binding_mismatch`, in qua `explain()`, API `detail` và APP UI |
| Hỏng nhỏ L1–L5, test bổ sung, dọn `debug.log` | **Đóng**: đã sửa đủ L1–L5, thêm 3 nhóm test (tổng 10 test K3) và xóa `debug.log` khỏi checkout |
| Hiệu năng băm trên Drive thật (M2) | **Hoãn** theo brief (đo trên lô K2 thật trước khi áp sổ thật) |
| L6 (TOCTOU cố hữu), L7 (module mới khi chép lẻ) | Không sửa theo brief; L7 ghi ở mục tích hợp |
| K3 trên sổ thật, tích hợp vào cây chính, dọn bản trùng | **Còn lại**, chờ K2 trên kho thật, review chốt nếu cần và phê duyệt của operator |

## 2. Chi tiết từng mục sửa (M1, L1–L5) và test phủ

| Mục | File sửa (trong `working/codex-r2-k3/source`) | Nội dung sửa | Test phủ (`tests/test_library_repository.py`) |
|---|---|---|---|
| **M1** | `tools/library_repository.py` (`explain`, `locate` hai điểm kiểm `_row`); `tools/library.py` (`locate_catalog_source`, `open` CLI `set_result`); `tools/library_audit.py` (cảnh báo không đọc được nguồn) | `repository_revision_changed` trả `Reason` mang `expected_sha256` và `catalog_sha256` ở cả bước kiểm đầu lẫn bước đọc lại sau băm. `repository_catalog_binding_mismatch` trả `Reason` mang `expected_sha256` (cột `LAW SHA-256`) và `reference_sha256` (SHA trong locator). `explain()` định dạng đủ hai hash cho cả `actual_sha256`, `catalog_sha256` và `reference_sha256`. | `test_panel_and_failure_modes_never_fall_back_to_remaining_local_copy` (chữ thông báo `check`, `open` JSON `detail`, APP `/api/library/open` `detail` cho `repository_revision_changed`); `test_size_mismatch_case_insensitive_hashes_and_binding_mismatch_messages` (`check` và APP `/api/library/open` cho `repository_catalog_binding_mismatch`). |
| **L1** | `tools/app_ui.html` (từ điển `D` quanh dòng 760; nhánh `repository_` quanh dòng 1351) | Đưa toàn bộ nhãn VI/EN vào từ điển `D` (`lb_open_repo_unverified`, `lb_repo_expected`, `lb_repo_actual`, `lb_repo_catalog`, `lb_repo_reference`, `lb_repo_size`), bỏ chuỗi viết cứng; hiển thị `x.detail` (hai hash hoặc hai kích thước) trong thông báo mở nguồn kho. | `test_app_ui_dictionary_and_audit_is_reference_consistency` + kiểm cú pháp JS `node --check` (`rc=0`). |
| **L2** | `tools/library_repository.py` (`locate`, `explain`) | Tách kiểm `actual != sha` (`repository_hash_mismatch`) khỏi kiểm `size` (`repository_size_mismatch` kèm `recorded_size`, `actual_size`). Không còn báo `repository_hash_mismatch` với hai hash giống nhau khi chỉ lệch kích thước ghi sổ. | `test_size_mismatch_case_insensitive_hashes_and_binding_mismatch_messages` (`open` JSON và chữ thông báo `check`). |
| **L3** | `tools/library_repository.py` (`DECLARATION`, `_root`) | `field[1].strip()` và regex cho phép khoảng trắng sau `**`, nhận dạng `**Kho nguồn dùng chung:** ttport-legal tại ...` (kể cả bọc backtick/nháy kép). Tự tách ghi chú đuôi `(chỉ đọc)` / `(read-only)`. Ghi chú đuôi lạ không khớp thư mục thực, dấu ngoặc nhọn `<...>` hoặc nháy không khép trả `repository_bad_declaration` thay vì `repository_offline`. | `test_declarations_missing_root_and_corrupt_or_invalid_catalog_db` (in đậm + backtick, `(chỉ đọc)`, `(read-only)`, `(ghi chú khác)` → `repository_bad_declaration`, `../Kho` → `repository_bad_declaration`, placeholder `[...]` → `repository_not_declared`). |
| **L4** | `tools/library_repository.py` (`locate`); `tools/library.py` (`open_citation`) | Chuẩn hóa `recorded` trong DB bằng `.strip().lower()` trước khi so với `sha` của locator; chuẩn hóa tham số `--sha256` trong `open_citation` bằng `.strip().lower()`. | `test_size_mismatch_case_insensitive_hashes_and_binding_mismatch_messages` (DB lưu SHA chữ hoa + CLI `open --sha256` chữ hoa đều mở đạt). |
| **L5** | `tools/library_audit.py` (dòng ~166) | Thay `path.startswith('kho://')` bằng `library_repository.is_reference(path)` để nhất quán với toàn bộ mã K3. | `test_app_ui_dictionary_and_audit_is_reference_consistency` + toàn bộ `tests.test_library_audit` (12/12). |
| **Test bổ sung (§2.7)** | `tests/test_library_repository.py` | Bổ sung đủ ca gốc kho mất (`repository_offline`), DB mất (`repository_offline`), DB rác (`repository_catalog_unreadable`), DB sai schema thiếu cột (`repository_catalog_unreadable`), `files` là VIEW (`repository_catalog_invalid`), khai báo sai, lệch binding và chữ thông báo M1. | `test_declarations_missing_root_and_corrupt_or_invalid_catalog_db`, `test_size_mismatch_case_insensitive_hashes_and_binding_mismatch_messages`. |
| **Dọn (§2.8)** | `working/codex-r2-k3/source/debug.log` | Đã xóa file log Chromium chưa track; `git status --short` trong checkout chỉ còn đúng 9 file sửa + 3 file K3 mới. | `git status --short` và `git diff --check`. |

## 3. Kết quả kiểm

- `python -X utf8 -B -m unittest tests.test_library_repository -v` (chạy ngoài sandbox vì `test_intake_rejects_existing_link...` gặp `WinError 5` ở `os.replace` trong sandbox Windows): **10/10 OK** (396,150s; log [k3-review-fixes.log](../working/codex-r2-tiep/k3-review-fixes.log)).
- `python -X utf8 -B -m unittest tests.test_library_audit -v` (ngoài sandbox vì `test_junction_does_not_open_target` tạo junction bằng `mklink /J`): **12/12 OK** (17,200s).
- `python -X utf8 -B -m unittest tests.test_panel -k strip_a_second -k open_library -v`: **1/1 OK** (`test_open_does_not_strip_a_second_references_prefix_from_the_bound_locator`, 57,288s).
- Kiểm cú pháp JS trong `tools/app_ui.html` bằng `node --check`: **rc=0** (1 block `<script>`).
- Chạy lại kịch bản probe đối kháng của reviewer (`k3_probe.py` trên fixture Temp, chỉ đọc): **19/19 ca đúng kỳ vọng** (gồm DB hash chữ hoa → mở được; cùng `(doc_id, kind)` đổi hash → `repository_revision_changed` kèm đủ 2 hash trong `explain()` và `detail`; sai `size` byte khớp → `repository_size_mismatch [recorded size 999; actual 6]`; khai báo in đậm + backtick và khai báo có `(chỉ đọc)` → mở được; kho giữ nguyên mtime/size sau 3 lần `locate`).
- `git diff --check` trong checkout sạch; `python tools/check_package.py --check-eol` trên 5 file sửa (`tools/app_ui.html`, `tools/library.py`, `tools/library_audit.py`, `tools/library_repository.py`, `tests/test_library_repository.py`) báo **0 lỗi**.

## 4. Ghi chú cho lúc tích hợp vào cây chính (§3 brief — chưa làm bây giờ)

Khi tích hợp K3 vào cây chính, Claude cần cập nhật skill `source-library` (VI/EN) cho khớp các điểm sau:

1. **Dạng locator trong sổ `_INDEX.xlsx`:** `kho://<tên-kho>/<doc_id>/<kind>/<sha256>` (tên kho `[a-z][a-z0-9-]{0,62}`, `doc_id` số nguyên dương, `sha256` 64 ký tự hex thường; không chứa đường dẫn máy). Phân biệt dạng tham chiếu hiển thị trong văn bản với chuỗi `kho://` lưu ở cột đường dẫn của sổ.
2. **Quy ước `kind`:** thay ví dụ `pdf, ocr, docx` bằng họ chuẩn đã chốt `(?:pdf|ocr)(?:_[a-z0-9]+)*|docx` — cụ thể `pdf_<mã nguồn>` (ví dụ `pdf_cb`, `pdf_vmw`, `pdf_cp`) cho PDF chính thức có lớp chữ, `ocr_<mã nguồn>` cho bản tự OCR, `pdf` cho bản cũ sẵn có, `docx` cho Word.
3. **Lệnh `repository-link` (khác với `intake`):** nêu rõ `intake` dùng để nhập file mới từ staging vào `references/`, còn khi đổi đường dẫn dòng đã lập sổ sang bản trùng byte trong kho dùng `python tools/library.py repository-link "<ID>=kho://..."` (xem trước trả `plan_token`) và `--apply --expect-plan TOKEN` (giữ ID, revision, SHA, lịch sử, mức xác minh; lưu vị trí local trước đó ở cột `LAW prior local path`).
4. **Lệnh mở trích dẫn:** `python tools/library.py open <ID> <REVISION> [--sha256 <SHA256>]` (kiểm lại hash bytes hiện hành trước khi trả đường dẫn; `--sha256` không phân biệt hoa/thường).
5. **Dòng khai báo trong `PROJECT.md`:** chấp nhận dạng gạch đầu dòng hoặc in đậm `**Kho nguồn dùng chung:** ttport-legal tại <đường dẫn tuyệt đối>`, có thể bọc backtick/nháy kép và có ghi chú đuôi `(chỉ đọc)` / `(read-only)`.
6. **Phụ thuộc đóng gói (L7):** khi gộp vào cây chính hoặc đóng gói bản phát hành, phải đưa kèm cả hai module mới `tools/library_repository.py` và `tools/library_repository_link.py` cạnh `tools/library.py`.

## 5. Phần chưa kiểm

- Không chạy lại toàn bộ 166 test `test_library*.py` (theo §4 brief không bắt buộc khi chỉ sửa trong phạm vi M1, L1–L5; lượt 166/166 trước đã ghi ở `working/codex-r2-tiep/k3-full.log`).
- Chưa chạy trình duyệt Chromium thật để quan sát dòng thông báo `lbMsg` trong `app_ui.html` (đã kiểm cú pháp JS bằng `node --check`, đối chiếu mã nguồn và chạy test API `/api/library/open`).
- Kho thật `G:\My Drive\ttport-legal` (tốc độ băm M2, thuộc tính file stream Drive, sidecar thật), sổ thật `Dung_SATESCO`, và tích hợp vào cây chính: chưa chạm theo yêu cầu.

## Khai báo thực hiện

- Cách làm: đọc review Opus, brief và mã trong `working/codex-r2-k3/source`; sửa bằng `edit_file` giữ LF; chạy `python -X utf8 -B -m unittest tests.test_library_repository -v` (10/10 OK), `python -X utf8 -B -m unittest tests.test_library_audit -v` (12/12 OK), `python -X utf8 -B -m unittest tests.test_panel -k strip_a_second -k open_library -v` (1/1 OK), `node --check` cho `<script>` của `tools/app_ui.html` (rc=0), `python -X utf8 -B .../k3_probe.py working/codex-r2-k3/source/tools` (19/19 ca), `git diff --check` và `python tools/check_package.py --check-eol` (0 lỗi).
- Skill: không dùng skill văn phòng (bảo trì mã Python/JS trong checkout K3 theo quy tắc bảo trì LAW; chỉ đọc `skills/local/shared/source-library/SKILL.md` để ghi mục tích hợp §3).
- Nguồn: `roadmap/BRIEF_CODEX_K3_SUA_SAU_REVIEW_2026-12-09.md`, `working/codex-r2-tiep/REVIEW_OPUS_K3.md`, `C:\Users\DELL\AppData\Local\Temp\claude\s\628553913230\scratchpad\k3_probe.py` (chỉ đọc), `skills/local/shared/source-library/SKILL.md` (chỉ đọc, mục Kho nguồn dùng chung), và 5 file sửa trong `working/codex-r2-k3/source`.
- Số liệu: `test_library_repository` 10/10 OK (396,15s; tăng từ 7 lên 10 test); `test_library_audit` 12/12 OK (17,20s); `test_panel` lọc open 1/1 OK (57,29s); `k3_probe.py` 19/19 ca đúng kỳ vọng; EOL 0 lỗi; chi phí API 0 USD.
- File: sửa 5 file trong checkout `working/codex-r2-k3/source` (`tools/library_repository.py`, `tools/library.py`, `tools/app_ui.html`, `tools/library_audit.py`, `tests/test_library_repository.py`) và xóa `working/codex-r2-k3/source/debug.log`; cập nhật `working/codex-r2-tiep/RESULT.md`, tạo `working/codex-r2-tiep/k3-review-fixes.log` và `roadmap/KET_QUA_CODEX_K3_SUA_SAU_REVIEW_2026-12-09.md`. Không sửa cây chính, không đụng `G:\`, `Dung_SATESCO`, không commit.
- Chưa kiểm / cần xác nhận: bộ 166 test đầy đủ sau lần sửa này, hiển thị DOM thật trên Chromium, M2 trên Drive thật, và quyết định tích hợp/commit của operator.
