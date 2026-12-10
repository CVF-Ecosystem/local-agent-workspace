# Kết quả Codex: bỏ quét sâu `working/` khi kiểm gói (`tools/check_package.py` và `tests/test_workflows.py`)

**10/12/2026 · Theo [brief r1](BRIEF_CODEX_SUA_QUET_WORKING_2026-12-10.md).**
**Trạng thái:** hoàn tất **Việc A** (đủ danh sách nơi gọi, sửa 2 file, chứng minh bản phát hành không đổi trên cả cây chính lẫn checkout `working/codex-r2-k3/source`, thêm test chống thoái lui, đo lại 4 test `test_adopt_*` và các bộ test `check_package`).
Không sửa `tools/check_output.py`, `tests/test_word_output.py`, `MANIFEST.sha256`; không ghi `D:\UNG DUNG AI\Dung_SATESCO`, `G:\`, DB làm việc ttport; không commit; không gọi API trả phí (0 USD).

## 1. Đối chiếu mốc (quy tắc 10)

| Mốc | Đã đạt có bằng chứng (trước + sau lần này) | Lần giao này đóng | Còn lại sau lần giao |
|---|---|---|---|
| 4.4, hồi quy V2 | Nguyên nhân 4 lỗi `test_adopt_*` đã xác định (`KET_QUA_CODEX_K3_CHUAN_BI_VA_ADOPT_2026-12-10.md` §3). Đã sửa `tools/check_package.py` và `tests/test_workflows.py:66`; chứng minh `delivery_selection()`, danh sách file MANIFEST và `delivery_problems()` giống hệt trước/sau trên cả hai cây; cả 6/6 test `test_adopt_*` và test mới đều đạt (`1,16s–26,11s`). | Sửa `_walk` ở `tools/check_package.py`, sửa `package()` và thêm test ở `tests/test_workflows.py`, bằng chứng tương đương, chạy `test_workflows.py` + các bộ test `check_package`, kiểm EOL & `git diff --check`. | Review Opus (cổng phát hành); xử lý 3 lỗi tiền hữu của cây hiện tại (`LAW_Consolidated_Capability_Review_2026-12-09/`, `` `goc/` `` trong `tools/README.md`, CRLF ở `tools/source_response.py`) nếu cần chạy cổng `--release`/RC xanh; chạy đủ bộ hồi quy 5 file V2 (Claude). |
| 4.3, K3 trên sổ thật | Bước 1–3 cho cả 3 lô; **đã xong bước 4–6 cho lô `K2-A2`** (xem báo cáo cập nhật `roadmap/KET_QUA_CODEX_K3_CHUAN_BI_VA_ADOPT_2026-12-10.md` và `working/codex-k3-lo-that/APPROVAL_PACKET.md`). | Bước 4–6 cho `K2-A2` (lô duy nhất đã có `"ĐÃ CÔNG BỐ"`). | Bước 4–6 cho `K2-B` (đang bước 6–7) và `K2-NQ253` (chưa chạy); sau đó là duyệt `--apply` từng lô, cách ly/xóa trùng, 5 file khác byte, 3 file HOLD. |

---

## 2. Danh sách nơi gọi `_walk`, `all_files`, `delivery_selection`, `delivery_problems`, `private_files`

### 2.1. Trong `tools/`

| File & dòng | Hàm được gọi | Quét gốc LAW hay project / cây phát hành | Ghi chú |
|---|---|---|---|
| `tools/check_package.py:138` | `def _walk(base, skip_private=True)` | Cả hai (tùy `base`) | Phân biệt bằng `os.path.isdir(os.path.join(base, 'release_templates'))` (cùng dấu hiệu canonical ở dòng 907, 956, 1110, 1118, 1136, 1153). |
| `tools/check_package.py:162–163` | `def all_files()` → `_walk(ROOT)` | Gốc LAW hoặc project / cây phát hành (tùy `ROOT`) | Dùng chung cho selection, manifest, kiểm py38, `check_all`. |
| `tools/check_package.py:166–169` | `def private_files(base=None)` → `_walk(base or ROOT, skip_private=False)` | Cây phát hành / thư mục bất kỳ (chỉ được gọi từ `tree_problems()` khi không có `release_templates/`, hoặc test truyền `base`) | Trên cây phát hành/project (`release_templates/` vắng mặt), vẫn duyệt sâu `working/` để chặn lộ khóa/tài khoản thật. |
| `tools/check_package.py:424, 429` | `def delivery_selection(branding=True)` → `all_files()` | Gốc LAW (`maintainer`) hoặc bộ mẫu sạch (`clean`) | Danh sách file giao đi (không gồm `MANIFEST.sha256`). |
| `tools/check_package.py:517, 537` | `def delivery_problems(branding=True)` → `delivery_selection(branding)` | Gốc LAW (`maintainer`) hoặc bộ mẫu sạch (`clean`) | Kiểm lỗi projection/nguồn trước khi dựng gói hoặc tạo/tiếp nhận project. |
| `tools/check_package.py:559, 562` | `materialize()` → `delivery_problems()`, `delivery_selection()` | Gốc LAW hoặc bộ mẫu sạch | Xuất bản giao vào thư mục đích. |
| `tools/check_package.py:715` | `tree_problems()` → `private_files()` | **Cây phát hành** (chỉ gọi tại dòng 1139 khi `not os.path.isdir(P('release_templates'))`) | Không chạy trên gốc LAW; hành vi trên cây phát hành không đổi. |
| `tools/check_package.py:763` | `write_manifest()` → `all_files()` | Gốc LAW (người bảo trì) hoặc bản sao sạch trong test | Đã chứng minh danh sách `write_manifest_files` giống hệt trước/sau. |
| `tools/check_package.py:891` | `check_py38()` → `all_files()` | Gốc LAW hoặc project / cây phát hành | Lọc `not user_owned(f)`, nên file dưới `working/*` vốn đã bị loại. |
| `tools/check_package.py:953` | `check_all(release=False)` → `all_files()` | Gốc LAW hoặc cây phát hành / project | Trên gốc LAW (`source_tree=True`), dòng 959–962 & 1130 vốn đã bỏ `user_owned(f)` trừ `USER_FILES` và `assets/`. |
| `tools/check_package.py:1137` | `check_all(release=True)` → `delivery_problems()` | **Gốc LAW** (nhánh `if os.path.isdir(P('release_templates'))`) | Kiểm nguồn giao được. |
| `tools/adopt_project.py:94, 100` | `cp.delivery_problems()`, `cp.delivery_selection()` | Gốc LAW hoặc bộ mẫu sạch đang làm nguồn `adopt` | Không quét project đích bằng hai hàm này. |
| `tools/new_project.py:95, 99` | `cp.delivery_problems()`, `cp.delivery_selection()` | Gốc LAW hoặc bộ mẫu sạch đang làm nguồn `new` | Không quét project đích bằng hai hàm này. |

*Ghi chú loại trừ:* `tools/publish_new.py` (dòng 418, 1002, 1005, 1078, 1161), `tools/context_update.py:215`, `tools/task_checkpoint.py:186` dùng hàm `publish_new._walk(...)` khác hoàn toàn (kiểm tra đường dẫn an toàn không symlink trên project người dùng), không liên quan `check_package._walk`.

### 2.2. Trong `tests/`

| File & dòng | Hàm được gọi | Đối tượng quét trong test |
|---|---|---|
| `tests/test_delivery_repairs.py:68, 69, 115` | `cp.all_files()`, `cp.delivery_selection(branding=False)` | Dòng 68–69: fixture `clean` tạm; dòng 115: gốc LAW (`ROOT`). |
| `tests/test_execution_profile.py:843, 850` | `cp.delivery_selection()`, `cp.delivery_problems()` | Bản sao nguồn `maintainer` tạm. |
| `tests/test_factory_context.py:68, 86` | `cp.delivery_selection(branding=False)` | Dòng 68: gốc LAW (`ROOT`); dòng 86: fixture `maintainer` tổng hợp. |
| `tests/test_intake_config_ownership.py:161, 163` | `mock(cp.all_files)`, `cp.delivery_selection(branding=False)` | Mock `clean` cho kiểm phân loại đường dẫn. |
| `tests/test_maintainer_registry.py:16` | `cp.delivery_selection(branding=False)` | Fixture `maintainer` tổng hợp. |
| `tests/test_native_agents.py:1476, 1520` | `cp.all_files()`, `cp.delivery_selection(branding=False)` | Dòng 1476: bản sao gói `clean` (`self.pkg`); dòng 1520: gốc LAW (`ROOT`). |
| `tests/test_package_user_boundary.py:73, 237–244` | `cp.delivery_selection()`, `cp.all_files()`, `cp.private_files()`, `cp._walk()` | Bản sao gói `clean` (`self.pkg` / `self.package` — không có `release_templates/`). |
| `tests/test_package_v3.py:156, 244, 247, 724` | `cp.delivery_selection()`, `cp.delivery_problems()` | Dòng 156, 244, 247: gốc LAW (`ROOT`); dòng 724: bản sao gói `clean`. |
| `tests/test_private_namespace.py:42–44, 54–56` | `cp.private_files()`, `cp._walk()`, `cp.delivery_selection()` | Fixture tạm không có `release_templates/`. |
| `tests/test_workflows.py:80–81, 93–94` *(mới)* | `cp.all_files()`, `cp.delivery_selection(branding=False)` | Bản sao gốc LAW từ `self.package()` (có `release_templates/`). |

*(Các file test khác chỉ `import check_package as cp` để lấy hằng số/hàm khác hoặc chạy CLI: `test_cli_encoding.py`, `test_merge_entrypoints.py`, `test_merge_scripts.py`, `test_office.py`, `test_release_gate.py`, `test_skill_intake.py`, `test_structured_tools.py`, `test_transactions.py`, `test_ui_browser.py`, `test_upgrade_lifecycle.py`.)*

---

## 3. Tóm tắt diff

1. **`tools/check_package.py` (`_walk`, dòng 138–159):**
   - Xác định `source_tree = os.path.isdir(os.path.join(base, 'release_templates'))`.
   - Khi đang đứng tại `working` của kho nguồn LAW (`source_tree and os.path.relpath(d, base).replace(os.sep, '/') == 'working'`), gán `dirs[:] = []` để không đệ quy vào bất kỳ thư mục con nào dưới `working/`, vẫn duyệt bình thường các file nằm trực tiếp ở `working/` (đang có `working/README.md`).
   - Trên project người dùng hoặc cây phát hành (không có `release_templates/`), nhánh `else` giữ nguyên 100% logic cũ, nên kiểm tra `working/private/...` hay file nhạy cảm dưới `working/` của bản phát hành không đổi.
2. **`tests/test_workflows.py`:**
   - `Workflows.package()` (dòng 64–75): thay `shutil.ignore_patterns(...)` bằng hàm `_ignore(folder, names)` giữ nguyên `base_skip = {'.git', '__pycache__', 'dist', 'roadmap', 'tests', 'feedback'}` và khi `Path(folder) == ROOT / 'working'` bỏ qua mọi mục khác `'README.md'`.
   - Thêm test `test_source_tree_walk_skips_working_subdirs_without_changing_delivery` (dòng 77–99): tạo 50 file trong `working/nested-scratch/deep` trên bản sao gói từ `self.package()`, cài spy lên `cp.os.walk` và khẳng định `delivery_selection(branding=False)` không đổi, giữ `'working/README.md'`, `all_files()` không đổi (số file duyệt không tăng), và `os.walk` không hề bước vào `nested-scratch` hay `deep`.

---

## 4. Bằng chứng bản phát hành không đổi trước/sau khi sửa

Script đối chiếu (`working/codex-k3-lo-that/scripts/verify_before_after.py` so với baseline chụp trước khi sửa `working/codex-k3-lo-that/check_package_before.json`, chỉ tính trong bộ nhớ, **không chạy `--write-manifest`**):

| Cây kiểm | `delivery_selection()` | Danh sách file `delivery_manifest()` | Danh sách file `write_manifest` | `delivery_problems()` | SHA-256 bytes `delivery_manifest()` | Số file `_walk` duyệt | Thời gian đo tổng |
|---|---:|---:|---:|---:|---|---:|---:|
| **Cây chính (`main`) — TRƯỚC** | 344 file | 340 file | 431 file | `[]` (0 lỗi) | `40b1c47458f4714a…` | **48.473** | ~256s *(kèm `k3src`)* |
| **Cây chính (`main`) — SAU** | **344 file (khớp 100%)** | **340 file (khớp 100%)** | **431 file (khớp 100%)** | **`[]` (khớp 100%)** | `15a4a87f7e984509…` *(xem ghi chú 1)* | **879** *(giảm 98,2%)* | **1,267s** |
| **Checkout `working/codex-r2-k3/source` — TRƯỚC** | 333 file | 332 file | 423 file | `[]` (0 lỗi) | `f90c40662cf318ce…` | 830 | — |
| **Checkout `working/codex-r2-k3/source` — SAU** *(nạp `check_package` đã sửa, `ROOT=k3src`)* | **333 file (khớp 100%)** | **332 file (khớp 100%)** | **423 file (khớp 100%)** | **`[]` (khớp 100%)** | **`f90c40662cf318ce…` (khớp 100% từng byte)** | **830** | **1,131s** |

- **Ghi chú 1:** Trên `main`, SHA-256 của bytes `delivery_manifest()` đổi từ `40b1c47458f4714a…` sang `15a4a87f7e984509…` **duy nhất** vì chính `tools/check_package.py` nằm trong MANIFEST và vừa được sửa; toàn bộ 344 đường dẫn của `delivery_selection()`, 340 đường dẫn của `delivery_manifest()`, 431 đường dẫn của `write_manifest` và 0 lỗi của `delivery_problems()` khớp tuyệt đối. Trên `working/codex-r2-k3/source` (nơi `tools/check_package.py` trên đĩa không đổi), cả 5 mục kể cả SHA-256 bytes `delivery_manifest()` khớp từng byte (`f90c40662cf318ce…`).
- **Ghi chú 2 về `private_files()`:** Trước khi sửa, `cp.private_files()` trên gốc `main` trả 2 file nằm sâu trong `working/release-boundary-20261104/_scratch/...` (không được `check_all` dùng trên gốc LAW vì `tree_problems()` chỉ chạy trên cây phát hành không có `release_templates/`). Sau khi sửa, `private_files()` trên gốc LAW bỏ qua thư mục con của `working/`, còn trên cây phát hành và project người dùng (không có `release_templates/`) vẫn quét đầy đủ `working/` như cũ (được chứng minh qua các test đạt của `test_package_user_boundary.py` và `test_private_namespace.py`).

---

## 5. Kết quả kiểm thử và thời gian trước/sau

### 5.1. Thời gian 4 test `test_adopt_*` (và 3 test liên quan trong `tests/test_workflows.py`)

Chạy riêng từng test bằng `python -X utf8 -B -m unittest tests.test_workflows.Workflows.<tên> -v` (`working/codex-k3-lo-that/scripts/time_adopt_after.py`):

| Test | TRƯỚC khi sửa (cây chính) | SAU khi sửa (cây chính) | Tăng tốc |
|---|---:|---:|---:|
| `test_adopt_child_failure_is_not_reported_as_complete` | **FAIL** `TimeoutExpired(60s)` · `61,32s` | **OK** · `1,16s` | ~53× |
| `test_adopt_conflicting_pending_file_blocks_all_writes` | **FAIL** `TimeoutExpired(60s)` · `61,78s` | **OK** · `1,98s` | ~31× |
| `test_adopt_identical_instruction_has_no_pending_copy` | **FAIL** `TimeoutExpired(60s)` · `64,39s` | **OK** · `9,97s` | ~6,5× |
| `test_adopt_preserves_instructions_both_languages_and_rerun` | **FAIL** `TimeoutExpired(60s)` × 2 · `122,03s` | **OK** · `26,11s` | ~4,7× |
| `test_adopt_write_failure_keeps_original` | *(không chạy riêng trước)* | **OK** · `4,20s` | — |
| `test_adopt_and_upgrade_emit_structured_results` | *(không chạy riêng trước)* | **OK** · `1,73s` | — |
| `test_source_tree_walk_skips_working_subdirs_without_changing_delivery` *(test mới)* | — | **OK** · `3,93s` | — |

### 5.2. Các lệnh kiểm theo §2.6 brief

| Lệnh kiểm | Kết quả | Phân tích lỗi/ngoại lệ |
|---|---|---|
| `git diff --check` | **0 lỗi** (rỗng) | Sạch. |
| `python -X utf8 -B tools/check_package.py --check-eol tools/check_package.py tests/test_workflows.py` | **0 lỗi** (`Kiểm EOL: 0 lỗi; không sửa file.`) | Sạch. |
| `python -X utf8 -B -m pytest tests/test_workflows.py -q -p no:cacheprovider` | **28 passed, 1 failed** trong `70,40s` | 1 lỗi duy nhất `test_release_uses_clean_templates_without_changing_worktree`: `build_release.py` bị chặn bởi cổng `package_check` với **17 lỗi tiền hữu** không liên quan `working/` (16 lỗi do thư mục chưa track `LAW_Consolidated_Capability_Review_2026-12-09/` ở gốc repo + 1 lỗi `tools/README.md: đường dẫn \`goc/\` không tồn tại` từ phần tài liệu K3). |
| `python -X utf8 -B -m pytest tests/test_delivery_repairs.py tests/test_package_user_boundary.py tests/test_package_v3.py tests/test_private_namespace.py tests/test_maintainer_registry.py tests/test_intake_config_ownership.py tests/test_factory_context.py -q --tb=short -p no:cacheprovider` | **55 passed, 4 failed, 24 errors** trong `316,14s` | **0 lỗi do sửa `_walk`.** Toàn bộ 4 failed + 24 errors do đúng 3 vấn đề tiền hữu trên cây hiện tại:<br>• `tools/source_response.py` dùng CRLF → `test_delivery_repairs.py:115` (`['tools/source_response.py'] != []`).<br>• `LAW_Consolidated_Capability_Review_2026-12-09/` (16–20 lỗi) + `` `goc/` `` ở `tools/README.md` (1 lỗi) → làm `check_package.py --release` / `build_release.py` trả mã 1 ở 2 test `test_package_user_boundary.py` (`test_doc_exception_requires_a_matching_example_json`, `test_zip_new_project_and_adopt_share_filtered_selection`), 1 test `test_intake_config_ownership.py` (`test_10_no_config_default_consumer_and_standalone_init`), và `Rc.setUpClass()` của `test_package_v3.py` (24 setup errors; trong khi 4/4 test `SourceProjection` của `test_package_v3.py` đạt).<br>• Các bộ đạt toàn phần: `test_private_namespace.py` (6/6), `test_maintainer_registry.py` (3/3), `test_factory_context.py` (4/4). |
| `python -X utf8 -B -m pytest tests/test_cli_encoding.py -q --tb=short -p no:cacheprovider` | **5 passed** trong `7,31s` *(ngoài sandbox; trong sandbox 1 test `git init` vào `Temp` bị mã 128)* | Toàn phần đạt. |

---

## 6. Phần chưa kiểm

- Chưa chạy hết toàn bộ các file test dài khác có `import check_package` nhưng không phải mục tiêu chính của `working/` (`test_execution_profile.py` đã hủy giữa chừng sau >2 phút để ưu tiên chạy K3 `K2-A2`, `test_upgrade_lifecycle.py` bị hủy ở 71% sau >5 phút, `test_native_agents.py`, `test_release_gate.py`, `test_merge_entrypoints.py`, `test_merge_scripts.py`, `test_office.py`, `test_skill_intake.py`, `test_structured_tools.py`, `test_transactions.py`, `test_ui_browser.py`).
- Chưa chạy lại bộ hồi quy 5 file của V2 và chưa qua review độc lập Opus (Claude điều phối sau khi nộp).
- Chưa xử lý 3 lỗi tiền hữu của cây chính (`LAW_Consolidated_Capability_Review_2026-12-09/`, `` `goc/` `` trong `tools/README.md`, CRLF ở `tools/source_response.py`) vì nằm ngoài phạm vi brief.

## Khai báo thực hiện

- Cách làm: grep toàn bộ nơi gọi `_walk`, `all_files`, `delivery_selection`, `delivery_problems`, `private_files` trong `tools/` và `tests/`; chụp baseline trước khi sửa vào `working/codex-k3-lo-that/check_package_before.json`; sửa `tools/check_package.py` và `tests/test_workflows.py`; chạy `python -X utf8 -B working/codex-k3-lo-that/scripts/verify_before_after.py` đối chiếu trên cả `main` và `working/codex-r2-k3/source`; chạy `working/codex-k3-lo-that/scripts/time_adopt_after.py`; chạy `python -X utf8 -B -m pytest tests/test_workflows.py -q -p no:cacheprovider`, 7 bộ test `check_package` (`test_delivery_repairs.py`, `test_package_user_boundary.py`, `test_package_v3.py`, `test_private_namespace.py`, `test_maintainer_registry.py`, `test_intake_config_ownership.py`, `test_factory_context.py`), `tests/test_cli_encoding.py`, `git diff --check`, và `python -X utf8 -B tools/check_package.py --check-eol tools/check_package.py tests/test_workflows.py`.
- Skill: không dùng skill văn phòng (bảo trì mã nguồn và kiểm thử LAW theo `roadmap/QUY_TAC_BAO_TRI_LAW.md`).
- Nguồn: `roadmap/BRIEF_CODEX_SUA_QUET_WORKING_2026-12-10.md`, `tools/check_package.py`, `tools/adopt_project.py`, `tools/new_project.py`, `tests/test_workflows.py` và các file test gọi `check_package` nêu ở §2.2.
- Số liệu: `main` — `delivery_selection` 344/344 khớp, `delivery_manifest_files` 340/340 khớp, `write_manifest_files` 431/431 khớp, `delivery_problems` 0/0 khớp, file duyệt giảm 48.473 → 879 (-98,2%), thời gian tổng giảm ~256s → 1,267s; `k3src` — cả 5 trường kể cả `delivery_manifest_sha256` (`f90c40662cf318ce…`) khớp 100%, 830 file trong 1,131s; 4 test `test_adopt_*`: `61,32s→1,16s`, `61,78s→1,98s`, `64,39s→9,97s`, `122,03s→26,11s`; `test_workflows.py` 28 passed / 1 failed tiền hữu; 7 bộ test `check_package` 55 passed / 4 failed tiền hữu / 24 errors tiền hữu; `test_cli_encoding.py` 5/5 passed; 0 lỗi EOL / `git diff --check`; 0 USD API.
- File: sửa `tools/check_package.py` và `tests/test_workflows.py`; tạo báo cáo `roadmap/KET_QUA_CODEX_SUA_QUET_WORKING_2026-12-10.md` và bằng chứng đo trong `working/codex-k3-lo-that/` (`check_package_before.json`, `check_package_after.json`, `scripts/verify_before_after.py`, `scripts/time_adopt_after.py`). Không sửa `tools/check_output.py`, `tests/test_word_output.py`, `MANIFEST.sha256`; không commit.
- Chưa kiểm / cần xác nhận: review Opus cho sửa đổi ở cổng phát hành `tools/check_package.py`; các file test nặng chưa chạy trọn ở §6; xử lý 3 lỗi tiền hữu của cây chính trước khi chạy cổng `--release`/RC xanh.
