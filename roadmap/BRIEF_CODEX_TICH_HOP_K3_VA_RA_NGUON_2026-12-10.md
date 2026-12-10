# Brief Codex: tích hợp K3 vào cây chính và rà trích nguyên văn nguồn ngoài

**10/12/2026 · Claude điều phối · BRIEF r1.** Owner tích hợp: Codex. Claude đang chạy K2 lô thật (ghi kho Drive và DB làm việc ttport). Việc này không đụng các thứ đó.

## 1. Đối chiếu mốc (quy tắc 10)

| Mốc | Đã đạt có bằng chứng | Lần giao này đóng | Còn lại sau lần giao |
|---|---|---|---|
| 4.3 nguồn, luồng K3 | Bản vá trên checkout `working/codex-r2-k3/source`: review Opus ACCEPT_WITH_FIXES, Codex sửa M1/L1–L5 (10/10 test K3), Claude chạy lại `k3_probe.py` 19/19 | Đưa bản vá vào cây chính và chạy test thư viện trên cây chính | Skill `source-library` (Claude làm song song); K3 trên sổ thật Dung_SATESCO (chờ K2 xong và operator duyệt); M2 đo trên Drive thật; dọn bản trùng; commit (operator quyết) |
| Quy tắc nguồn ngoài (operator chốt 10/12, `skills/README.md` đoạn "Học cách làm, viết lại theo LAW") | Quy tắc đã ghi vi/en | Rà các file chưa commit tìm đoạn chép nguyên văn từ repo ngoài | Sửa các đoạn tìm thấy (Claude hoặc operator quyết theo báo cáo); commit |

## 2. Việc A: tích hợp K3

Claude đã so trên cây chính lúc 10/12. Ở 8 file sau, bản trong cây chính trùng byte với `b0db5ea` (gốc của checkout), nên chép bản của checkout sang được: `tools/library.py`, `tools/library_sync.py`, `tools/library_audit.py`, `tools/app.py`, `tools/app_ui.html`, `tests/test_library_content.py`, `tests/test_library_intake.py`, `tests/test_library_sync.py`.

1. Ngay trước khi chép, so lại SHA-256 từng file cây chính với blob `b0db5ea`.
   - Còn trùng: chép bản checkout sang.
   - Khác: DỪNG ở file đó và báo. Không gộp tự động.
2. Thêm 3 file mới: `tools/library_repository.py`, `tools/library_repository_link.py`, `tests/test_library_repository.py`.
3. `tools/README.md` trong cây chính đã có sửa V1/V2 của chính Codex, nên khác gốc. Chỉ ghép tay hunk K3 (khoảng dòng 161 của checkout). Giữ nguyên các sửa khác.
4. Không sửa `skills/local/shared/source-library/SKILL.md` và bản `en/`; Claude làm theo §4 báo cáo `KET_QUA_CODEX_K3_SUA_SAU_REVIEW_2026-12-09.md`. Không sửa `tools/check_output.py`, `tests/test_word_output.py` (của V2). Không đụng `MANIFEST.sha256`.
5. Kiểm:
   - `python -X utf8 -B -m unittest discover -s tests -p "test_library*.py"` trên cây chính;
   - `python -X utf8 -B -m pytest tests/test_panel.py -q -p no:cacheprovider -k "library or open"`;
   - `node --check` khối script của `tools/app_ui.html`;
   - `git diff --check`;
   - `python tools/check_package.py --check-eol` trên các file đã đụng.
   - Máy đang bận (K2, việc dựng biểu mẫu của Dung_SATESCO): chạy tiền cảnh từng file test nếu được. Nếu gặp timeout, ghi rõ test nào và thời gian, không kết luận đạt.
6. Không commit, không chạy `--write-manifest`.

## 3. Việc B: rà trích nguyên văn nguồn ngoài (chỉ đọc, chỉ báo cáo)

**Phạm vi:**
- `roadmap/` (các file chưa track: `git ls-files --others --exclude-standard roadmap`);
- `LAW_Consolidated_Capability_Review_2026-12-09/` (trừ file `.zip`; zip chỉ liệt kê tên file bên trong).

**Nguồn cần so:**

| Repo | Commit | Ghi chú |
|---|---|---|
| `diginno-net/opc-vn-business-law` | `648d14f9` | |
| `kanazawahere/nd30` | | |
| `nclamvn/vbhc-benchmark` | | |
| `VuongNM/lawgical-claude-plugin` | | All rights reserved |
| `anthropics/claude-for-legal` | | |

Bundle `03_SOURCE_AND_PROVENANCE.md` và `LAW_Vietnamese_Administrative_Document_Assurance_Audit_Handoff_2026-12-08.md` có link và blob. Chỉ đọc qua mạng (GitHub raw/API), không clone vào cây chính; bản tạm để ở `working/codex-ra-nguon/`.

**Tìm và báo:**
- đoạn nguyên văn dài (khoảng từ 2 câu hoặc 30 từ liên tiếp trở lên);
- code hoặc regex chép lại;
- danh mục chép lại.

Câu trích ngắn để dẫn chứng, có ghi nguồn, thì ghi "giữ được". Với mỗi phát hiện, ghi file, dòng, nguồn và commit, độ dài, và đề xuất: giữ (trích ngắn có nguồn), viết lại, hoặc xóa.

Không sửa file nào trong việc B.

## 4. Nộp

- Báo cáo: `roadmap/KET_QUA_CODEX_TICH_HOP_K3_VA_RA_NGUON_2026-12-10.md`, gồm hai phần A và B, kết quả test, phần chưa kiểm và khối "Khai báo thực hiện".
- Tiến độ: ghi từng bước vào `working/codex-tich-hop-k3/RESULT.md`.
- Không gọi API trả phí.
