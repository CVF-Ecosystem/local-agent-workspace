# Kết quả Codex: tích hợp K3 vào cây chính và rà trích nguyên văn nguồn ngoài

**10/12/2026 · Theo [brief r1](BRIEF_CODEX_TICH_HOP_K3_VA_RA_NGUON_2026-12-10.md).**
Không đụng kho `G:\`, `Dung_SATESCO`, DB ttport; không sửa skill `source-library` (vi/en), `tools/check_output.py`, `tests/test_word_output.py`, `MANIFEST.sha256`; không commit; không gọi API trả phí (0 USD). Việc B chỉ đọc và báo cáo, không sửa bất kỳ file nào.

## 1. Đối chiếu mốc (quy tắc 10)

| Mốc | Lần giao này đóng (có bằng chứng) | Còn lại sau lần giao |
|---|---|---|
| 4.3 nguồn, luồng K3 | Đưa toàn bộ bản vá K3 (đã qua review Opus và sửa M1/L1–L5) vào cây chính; chạy đủ `test_library*.py` (169/169 OK, 3 skip) và `test_panel.py -k "library or open"` (39 passed) trên cây chính. | Skill `source-library` VI/EN (Claude làm song song); K3 trên sổ thật `Dung_SATESCO` (chờ K2 thật xong và operator duyệt); đo M2 trên Drive thật; dọn bản trùng; commit (operator quyết). |
| Quy tắc nguồn ngoài (`skills/README.md` "Học cách làm, viết lại theo LAW") | Rà toàn bộ 16 file `.md` chưa track ở `roadmap/` và 7 file phi-zip ở `LAW_Consolidated_Capability_Review_2026-12-09/` so với 5 repo ngoài; liệt kê mục bên trong 2 file `.zip`. | Quyết định của Claude/operator với 1 trích regex ngắn từ repo `All rights reserved` (giữ hay viết lại bằng lời); commit. |

---

## 2. Việc A: Tích hợp K3 vào cây chính

### 2.1. Đối chiếu trước khi chép và tệp đã tích hợp
Ngay trước khi chép từ checkout `working/codex-r2-k3/source` (gốc `b0db5ea`), cả **8/8 file** trong cây chính đều khớp byte SHA-256 với blob `b0db5ea`:

| File | SHA-256 trước khi chép (khớp `b0db5ea`) | Thao tác |
|---|---|---|
| `tools/library.py` | `109bf0839ef1…` | Chép từ checkout K3 |
| `tools/library_sync.py` | `a22b271faa0e…` | Chép từ checkout K3 |
| `tools/library_audit.py` | `ba1221d6c3ee…` | Chép từ checkout K3 |
| `tools/app.py` | `5330bfcbf8d2…` | Chép từ checkout K3 |
| `tools/app_ui.html` | `ec7dfdbd89a1…` | Chép từ checkout K3 |
| `tests/test_library_content.py` | `54362791169d…` | Chép từ checkout K3 |
| `tests/test_library_intake.py` | `2efb487a17fa…` | Chép từ checkout K3 |
| `tests/test_library_sync.py` | `f41682b1dde2…` | Chép từ checkout K3 |
| `tools/library_repository.py` | *(chưa tồn tại)* | Thêm mới từ checkout K3 |
| `tools/library_repository_link.py` | *(chưa tồn tại)* | Thêm mới từ checkout K3 |
| `tests/test_library_repository.py` | *(chưa tồn tại)* | Thêm mới từ checkout K3 |
| `tools/README.md` | *(khác `b0db5ea` do sửa V1/V2 & `task_checkpoint`)* | Ghép tay đúng hunk K3 (+21 dòng dưới `## library.py`), giữ nguyên mọi sửa khác |

Xác nhận không đưa `debug.log` (đã xóa ở lượt trước); không chạm `skills/local/shared/source-library/SKILL.md` (vi/en), `tools/check_output.py`, `tests/test_word_output.py`, `MANIFEST.sha256`.

### 2.2. Kết quả kiểm trên cây chính

| Lệnh kiểm | Kết quả | Thời gian / Bằng chứng |
|---|---|---|
| `python -X utf8 -B -m unittest discover -s tests -p "test_library*.py" -v` (ngoài sandbox để tránh lỗi `WinError 5`/`mklink /J` của sandbox Windows) | **169/169 OK (skipped=3)** (159 test cũ + 10 test K3; 3 skip đều là symlink Windows `WinError 1314`) | 179,118s · [test_library_main.log](../working/codex-tich-hop-k3/test_library_main.log) |
| `python -X utf8 -B -m pytest tests/test_panel.py -q -p no:cacheprovider -k "library or open"` (ngoài sandbox) | **39 passed, 121 deselected** | 116,97s · [test_panel_main.log](../working/codex-tich-hop-k3/test_panel_main.log) |
| `node --check` khối `<script>` của `tools/app_ui.html` | **rc=0** (0 lỗi cú pháp) | 1 khối `<script>` |
| `git diff --check` | **Sạch** (exit 0, không lỗi khoảng trắng/xung đột) | Cây chính |
| `python tools/check_package.py --check-eol <12 file đã đụng>` | **0 lỗi** (giữ nguyên LF) | Đủ 12 file |

---

## 3. Việc B: Rà trích nguyên văn nguồn ngoài (chỉ đọc, chỉ báo cáo)

### 3.1. Phạm vi và snapshot 5 repo đối chiếu
- **Tệp rà (23 tệp phi-zip + 2 tệp `.zip` chỉ liệt kê):**
  - 16 tệp `.md` chưa track trong `roadmap/` (từ `git ls-files --others --exclude-standard roadmap`, trừ 1 file `.zip`).
  - 7 tệp phi-zip trong `LAW_Consolidated_Capability_Review_2026-12-09/` (`00_LOCAL_AGENT_HANDOFF.md`, `01_CONSOLIDATED_AUDIT_AND_PROPOSAL.md`, `02_VALIDATION_MATRIX.md`, `03_SOURCE_AND_PROVENANCE.md`, `LAW_Vietnamese_Administrative_Document_Assurance_Audit_Handoff_2026-12-08.md`, `MANIFEST.sha256`, `references/CVF_LAW_LAWGICAL_DEEP_AUDIT_2026-11-09.md`).
- **5 repo tải tạm chỉ đọc về `working/codex-ra-nguon/repos/`** ([repos_meta.json](../working/codex-ra-nguon/repos_meta.json)):

| Repo | Commit đối chiếu | Giấy phép | Số file đã lập chỉ mục quét |
|---|---|---|---|
| `diginno-net/opc-vn-business-law` | `648d14f9b0` | CC BY 4.0 (nội dung) / MIT (scripts) | 44/45 (chỉ bỏ `docs/diagrams/opc-context.svg`) |
| `kanazawahere/nd30` | `b683ff9a3d` | MIT | 50/55 (chỉ bỏ 5 file `.docx` mẫu) |
| `nclamvn/vbhc-benchmark` | `a47be7e8e5` | Apache-2.0 (mã) / `LICENSE-DATA.md` (dữ liệu) | 536 file (đủ toàn bộ `scripts/`, `engine/`, `docs/`, `ban_soan_thao/`, gốc + phần cache; bỏ qua `.jsonl.xz`, ảnh `.jpg` và phần còn lại của `ket_qua/`/`data/`/`k3mp/`) |
| `VuongNM/lawgical-claude-plugin` | `b7401a7870` | **All rights reserved** | 12/12 (toàn bộ repo) |
| `anthropics/claude-for-legal` | `4a6c651889` | Apache-2.0 | 315/315 (toàn bộ repo) |

- **Phương pháp quét** ([scan_overlaps.py](../working/codex-ra-nguon/scan_overlaps.py), [deep_inspect.py](../working/codex-ra-nguon/deep_inspect.py), [quote_check.py](../working/codex-ra-nguon/quote_check.py)): lập chỉ mục 957 file nguồn (973.045 cụm 8 từ, 12.432 dòng code >= 24 ký tự), tìm đoạn trùng liên tiếp cực đại từ 8 từ trở lên, dòng/ô bảng trùng >= 25 ký tự, mọi khối code rào `` ``` ``, mọi token regex/code trong backtick, mọi câu trích trong ngoặc kép >= 18 ký tự, và quét riêng 5-gram nghiêm ngặt với `VuongNM/lawgical-claude-plugin`.

### 3.2. Kết quả tổng hợp
- **Đoạn nguyên văn dài (>= 2 câu hoặc >= 30 từ liên tiếp):** **0 phát hiện** trên cả 23 file. Khớp chuỗi liên tiếp dài nhất toàn tập chỉ là 12 từ (tên file + nhãn số lượng).
- **Khối code hoặc dòng code (>= 24 ký tự) chép lại:** **0 phát hiện**.
- **Danh mục nội dung chép lại** (85 nghĩa vụ, 29 thủ tục, 34 tỉnh, 29 eval…): **0 phát hiện**. Chỉ có bảng liệt kê tên file/đường dẫn/tên hàm để kiểm kê nguồn.
- **Repo `anthropics/claude-for-legal@4a6c651889`:** **0 phát hiện** trích nguyên văn, code hay danh mục.

### 3.3. Bảng chi tiết từng phát hiện (trích ngắn, regex, bảng liệt kê tệp nguồn)

| STT | File và dòng | Nguồn và commit | Loại & độ dài | Trích ngắn / mô tả | Đề xuất |
|---|---|---|---|---|---|
| 1 | `LAW_Consolidated_Capability_Review_2026-12-09/references/CVF_LAW_LAWGICAL_DEEP_AUDIT_2026-11-09.md:66` | `VuongNM/lawgical-claude-plugin@b7401a7870` (`skills/tra-cuu-phap-luat/SKILL.md:134`, **All rights reserved**) | Regex trích dẫn, 12 ký tự | `` Regex `Điều (\d+)\.` `` (trích mẫu lỗi parser ở `LWG-06`, kèm nguồn) | **Giữ được** (trích rất ngắn có nguồn để phân tích lỗi); nếu muốn phòng ngừa tối đa với repo `All rights reserved` trước khi đẩy công khai thì **viết lại** bằng mô tả lời ("regex bắt `Điều` kèm chữ số và dấu chấm"). |
| 2 | `roadmap/PHAN_BIEN_CLAUDE_ROADMAP_TIEP_THU_OPC_R1_2026-12-09.md:62` | `diginno-net/opc-vn-business-law@648d14f9b0` (`evals/README.md:64`, CC BY 4.0) | Câu trích ngắn, 9 từ | `"treat as a single run, not an accuracy rate"` (ghi rõ nguồn `evals/README.md` dòng 64) | **Giữ được** (trích ngắn có nguồn). |
| 3 | `roadmap/PHAN_BIEN_CLAUDE_ROADMAP_TIEP_THU_OPC_R1_2026-12-09.md:66, 163` | `diginno-net/opc-vn-business-law@648d14f9b0` (`LICENSE:18`, `evals/evals.json:3-4`) | Trích nhãn ghi công & siêu dữ liệu, 3–8 từ | `"Diginno — opc-vn-business-law"`; `version "1.1.0"`, `as_of 2026-10-28` | **Giữ được** (trích ngắn có nguồn). |
| 4 | `LAW_Consolidated_Capability_Review_2026-12-09/01_CONSOLIDATED_AUDIT_AND_PROPOSAL.md:43-52, 101-113` | `diginno-net/opc-vn-business-law@648d14f9b0` (CC BY 4.0) | Bảng kiểm kê tên tệp & mã đề xuất (11 dòng ở §7.1, 10 dòng `OPC-01..10`) | Liệt kê tên tệp nguồn (`assets/checklist-tuan-thu-doanh-nghiep.md`, …) kèm tóm tắt và phân công owner do webagent tự viết; không chép nội dung bên trong | **Giữ được** (đã dẫn link pin `@648d14f9` và điều kiện CC BY 4.0 ở §7 & `03_SOURCE_AND_PROVENANCE.md`). |
| 5 | `LAW_Consolidated_Capability_Review_2026-12-09/03_SOURCE_AND_PROVENANCE.md:30-32` | `diginno-net/opc-vn-business-law@648d14f9b0` | Nhật ký truy xuất (14 tên tệp đã đọc) | Đường dẫn tương đối các tệp đã đọc để chứng minh provenance | **Giữ được**. |
| 6 | `LAW_Consolidated_Capability_Review_2026-12-09/LAW_Vietnamese_Administrative_Document_Assurance_Audit_Handoff_2026-12-08.md:20-27, 47-51` | `kanazawahere/nd30@b683ff9a3d` (MIT) & `nclamvn/vbhc-benchmark@a47be7e8e5` (Apache-2.0) | Bảng 8 đường dẫn + blob SHA; tên hàm kiểm toán (`check_font_and_color`, `kiem_trich_dan`, …) | Chỉ dẫn danh tính tệp/hàm và nhận xét phân tích riêng, không chép mã nguồn | **Giữ được**. |
| 7 | `LAW_Consolidated_Capability_Review_2026-12-09/references/CVF_LAW_LAWGICAL_DEEP_AUDIT_2026-11-09.md:14, 44, 208-215` (và tóm tắt lại ở `01_CONSOLIDATED_AUDIT_AND_PROPOSAL.md:59`) | `VuongNM/lawgical-claude-plugin@b7401a7870` (**All rights reserved**) | Danh sách tên 6 MCP tool, 6 tên thư mục skill và 8 URL GitHub công khai | Tên định danh công khai và link tham khảo; quét 5-gram nghiêm ngặt xác nhận **không có đoạn văn hay hướng dẫn nào** chép từ `SKILL.md` (trùng dài nhất chỉ 5 từ phổ thông `"nhầm văn bản dẫn chiếu"`) | **Giữ được** trong hồ sơ audit nội bộ (không trích thêm nội dung từ `SKILL.md`). |

### 3.4. Danh sách tệp bên trong 2 file `.zip` (chỉ liệt kê, không sửa/không giải nén vào cây chính)
Hai tệp `roadmap/LAW_Capability_Awareness_Discovery_v0.1_REVIEW.zip` và `LAW_Consolidated_Capability_Review_2026-12-09/references/LAW_Capability_Awareness_Discovery_v0.1_REVIEW.zip` có cùng 9 mục bên trong:
- `MANIFEST.sha256` (775 B)
- `README.md` (5.899 B)
- `SOURCE_NOTES.md` (3.635 B)
- `adapters/HOST_MAPPING.md` (3.708 B)
- `adapters/OPTIONAL_ENTRYPOINT.md` (1.241 B)
- `candidate/law-capability-awareness/SKILL.md` (5.358 B)
- `candidate/law-capability-awareness/references/discovery-guidance.md` (4.162 B)
- `handoff/LOCAL_AGENT_REVIEW.md` (6.040 B)
- `tests/AB_EVAL_PLAN.md` (6.574 B)

## 4. Phần chưa kiểm

- Việc A: chưa chạy toàn bộ 1.870 test của repo (chỉ chạy đúng bộ `test_library*.py` 169 test và `test_panel.py -k "library or open"` 39 test theo brief); 3 ca symlink Windows (`WinError 1314`) vẫn skip; chưa thử DOM thật trên Chromium; chưa chạy K3 trên sổ thật `Dung_SATESCO` hoặc đo M2 trên Drive thật `G:\`.
- Việc B: không kiểm nội dung bên trong 2 tệp `.zip` (theo §3 brief chỉ liệt kê tên file); không tải 3 tệp nén `.jsonl.xz`, 4 ảnh `.jpg`, 5 `.docx` mẫu và phần tệp kết quả hàng loạt còn lại trong `ket_qua/`/`data/`/`k3mp/` của `nclamvn/vbhc-benchmark`; 2 tệp `CVF_LAW_Visual_Reporting_*` trong `roadmap/` thuộc chủ đề Visual Explainer (không nhắc 5 repo trong bảng và không so với repo Visual Explainer vì ngoài danh sách §3).

## Khai báo thực hiện

- Cách làm: so SHA-256 8 file cây chính với `git show b0db5ea:<file>` (khớp 8/8), chép 11 file từ `working/codex-r2-k3/source`, ghép tay hunk K3 vào `tools/README.md`; chạy `git diff --check`, `python tools/check_package.py --check-eol` (12 file, 0 lỗi), `node --check` cho `tools/app_ui.html` (rc=0), `python -X utf8 -B -m unittest discover -s tests -p "test_library*.py" -v` (169/169 OK, skipped=3), `python -X utf8 -B -m pytest tests/test_panel.py -q -p no:cacheprovider -k "library or open"` (39 passed, 121 deselected). Cho Việc B: tải snapshot chỉ đọc 5 repo ngoài vào `working/codex-ra-nguon/repos/` bằng `fetch_repos.py` (không dùng API key), chạy `scan_overlaps.py`, `deep_inspect.py`, `quote_check.py`, và liệt kê 2 file `.zip` bằng `zipfile`; đối chiếu thủ công từng phát hiện.
- Skill: không dùng skill văn phòng (tích hợp mã theo quy tắc bảo trì LAW và rà nguồn chỉ đọc).
- Nguồn: `roadmap/BRIEF_CODEX_TICH_HOP_K3_VA_RA_NGUON_2026-12-10.md`, checkout `working/codex-r2-k3/source`, 23 tệp mục tiêu (16 `.md` chưa track ở `roadmap/` + 7 tệp phi-zip ở `LAW_Consolidated_Capability_Review_2026-12-09/`), 2 tệp `.zip` (chỉ đọc mục lục), và 957 tệp tải tạm từ 5 repo GitHub công khai.
- Số liệu: Việc A 8/8 file khớp `b0db5ea` + 3 file mới + 1 hunk `tools/README.md` (+21 dòng); `test_library*.py` 169/169 OK (3 skip WinError 1314, 179,12s); `test_panel.py` 39 passed / 121 deselected (116,97s); EOL 0 lỗi. Việc B: 0 đoạn nguyên văn dài (>= 2 câu / >= 30 từ), 0 khối/dòng code chép lại, 0 danh mục nội dung chép lại; 1 regex 12 ký tự từ repo `All rights reserved` (`CVF_LAW_LAWGICAL_DEEP_AUDIT_2026-11-09.md:66`) và 6 nhóm trích ngắn/bảng kiểm kê có nguồn; 0 USD API.
- File: Việc A sửa 9 file (`tools/library.py`, `tools/library_sync.py`, `tools/library_audit.py`, `tools/app.py`, `tools/app_ui.html`, `tools/README.md`, `tests/test_library_content.py`, `tests/test_library_intake.py`, `tests/test_library_sync.py`) và thêm 3 file (`tools/library_repository.py`, `tools/library_repository_link.py`, `tests/test_library_repository.py`); ghi tiến độ `working/codex-tich-hop-k3/RESULT.md`, log test và báo cáo `roadmap/KET_QUA_CODEX_TICH_HOP_K3_VA_RA_NGUON_2026-12-10.md`; dữ liệu tạm Việc B ở `working/codex-ra-nguon/`. Việc B không sửa file nào. Không đụng `G:\`, `Dung_SATESCO`, DB ttport, skill `source-library`, `tools/check_output.py`, `tests/test_word_output.py`, `MANIFEST.sha256`; không commit.
- Chưa kiểm / cần xác nhận: các mục ở §4 (phần chưa kiểm); quyết định có viết lại câu chữ thay regex `Điều (\d+)\.` ở `CVF_LAW_LAWGICAL_DEEP_AUDIT_2026-11-09.md:66` hay giữ làm trích lỗi ngắn; quyết định commit và triển khai K3 trên sổ thật của operator.
