# Kết quả Codex (bản đủ): chuẩn bị K3 lô thật cho cả 3 lô (`K2-A2`, `K2-B`, `K2-NQ253`) và gỡ lỗi 4 test `test_adopt_*`

**10/12/2026 · Theo [brief K3 r1](BRIEF_CODEX_K3_CHUAN_BI_LO_THAT_VA_ADOPT_2026-12-10.md) và [brief sửa quét `working/` r1](BRIEF_CODEX_SUA_QUET_WORKING_2026-12-10.md).**
**Trạng thái:** **HOÀN TẤT TOÀN BỘ VIỆC A (BƯỚC 1–6 CHO CẢ 3 LÔ `K2-A2`, `K2-B`, `K2-NQ253`) VÀ VIỆC B.**
- Cả 3 lô đều đã có dòng `"ĐÃ CÔNG BỐ"` trong `working/k2-attach-20261209/RESULT.md`: `K2-A2` (01:02, dòng 137), `K2-B` (01:54, dòng 144), `K2-NQ253` (02:09, dòng 146).
- Đã hoàn tất xem trước `repository-link` (không ghi, `-B`), đo hiệu năng M2 sau khi trỏ thử đủ **25/25 dòng** trên bản sao `working/codex-k3-lo-that/sasteco_copy/` trỏ `G:\My Drive\ttport-legal`, kiểm `open` 25/25 đạt, và hoàn tất hồ sơ duyệt [APPROVAL_PACKET.md](../working/codex-k3-lo-that/APPROVAL_PACKET.md) cho cả 3 lô.
- Không ghi vào `D:\UNG DUNG AI\Dung_SATESCO` (SHA-256 `_INDEX.xlsx` gốc không đổi trước/sau: `f8cd3c46c9edd481…`), không ghi `G:\` hay DB làm việc ttport; không sửa `tools/check_package.py`, `tests/test_workflows.py` (Opus đang review), `tools/check_output.py`, `tests/test_word_output.py`, `MANIFEST.sha256`; không commit; không gọi API trả phí (0 USD).

## 1. Đối chiếu mốc (quy tắc 10)

| Mốc | Lần giao này đóng (có bằng chứng) | Còn lại sau lần giao |
|---|---|---|
| 4.3, K3 trên sổ thật | **Đóng trọn bộ bước 1–6 cho cả 3 lô (`K2-A2`, `K2-B`, `K2-NQ253`, đủ 25/25 dòng):** phân loại đủ 35/35 file (0 lệch hash), lập 25/25 ánh xạ từ bản sao `_INDEX.xlsx`, chứng minh lệnh xem trước `-B` không ghi gì, xem trước `repository-link` đủ cả 3 lô trên `sasteco_copy` trỏ `G:\My Drive\ttport-legal` (`0` file ghi), đo M2 với đủ **25 dòng** đạt xa ngưỡng 60s (`check` `17,02s` còn bản local / `4,93s` sau cách ly thử, `find` `1,39s–8,09s`, `open` **25/25 đạt**), hoàn tất [APPROVAL_PACKET.md](../working/codex-k3-lo-that/APPROVAL_PACKET.md). | Operator duyệt và chạy `--apply --expect-plan` tuần tự từng lô (`K2-A2` → `K2-B` → `K2-NQ253`) trên sổ thật `D:\UNG DUNG AI\Dung_SATESCO` (sau khi xác nhận `tools/` của project đã nâng cấp K3); bước cách ly di chuyển file trùng và bước xóa hẳn riêng sau khi dùng ổn định; xử lý 5 file lớp A khác byte và 3 file HOLD (`101/VBHN-BXD`, `110/VBHN-BXD`, `74/VBHN-VPQH`). |
| 4.4, hồi quy V2 (`test_adopt_*`) | Đã xác định nguyên nhân và đã sửa `tools/check_package.py` + `tests/test_workflows.py:66` ở lượt trước (`4/4` test `test_adopt_*` giảm từ timeout 61s–122s xuống **1,16s–26,11s**; xem [KET_QUA_CODEX_SUA_QUET_WORKING_2026-12-10.md](KET_QUA_CODEX_SUA_QUET_WORKING_2026-12-10.md)). Lượt này không sửa hai file đó. | Review Opus cho `tools/check_package.py` / `tests/test_workflows.py`; chạy đủ bộ hồi quy 5 file V2 (Claude). |

---

## 2. Việc A (bước 1–3): Phân loại 35 file, nối sổ và kiểm hành vi ghi của lệnh xem trước

### 2.1. Phân loại 35 file và nối với bản sao sổ `Dung_SATESCO` (bước 1–2)
Script chỉ đọc `working/codex-k3-lo-that/scripts/classify_and_map.py` sao chép `D:\UNG DUNG AI\Dung_SATESCO\references\_INDEX.xlsx` sang `working/codex-k3-lo-that/index_copy/references/_INDEX.xlsx` (SHA-256 `f8cd3c46c9edd4813c692edc18bb6defaeafafc0a8dd241ca0ed06c4b62ca91b`, 479 dòng sổ), băm lại đủ 35 file local và đối chiếu với `working/kho-absorb-20261209/35_files.csv` cùng 4 manifest K2 (`K2-A2`, `K2-B`, `K2-NQ253`, `K2-HOLD`): **0/35 file lệch hash/kích thước**, **0 lỗi nối sổ** trên 25 file thuộc 3 lô trỏ. Chi tiết tại [LOT_MAPPINGS.md](../working/codex-k3-lo-that/LOT_MAPPINGS.md) và [classification.json](../working/codex-k3-lo-that/classification.json).

| Nhóm | Số file | Byte nhận diện | Quy đổi MiB | Trạng thái K2 & K3 |
|---|---:|---:|---:|---|
| Trỏ được sau **`K2-A2`** | 13 | 11.376.592 | 10,85 | Đã công bố (01:02) · **Đã xong bước 4–6** (§3) |
| Trỏ được sau **`K2-B`** | 11 | 13.512.253 | 12,89 | Đã công bố (01:54) · **Đã xong bước 4–6** (§3) |
| Trỏ được sau **`K2-NQ253`** | 1 | 2.155.134 | 2,06 | Đã công bố (02:09) · **Đã xong bước 4–6** (§3) |
| *Tổng 3 lô K3* | *25* | *27.043.979* | *25,79* | *Byte sẽ cách ly: 27.043.979 B · Byte thu hồi thật: trống (chưa xóa)* |
| **Lô HOLD không gắn** (`PL-CH-006`, `PL-CH-004`, `PL-DT-002`) | 3 | 7.883.003 | 7,52 | Giữ nguyên local |
| **Lớp A khác byte** (`PL-LD-003`, `PL-CH-001`, `PL-TK-005`, `PL-TK-003`, `PL-TK-006`) | 5 | 11.833.711 | 11,29 | "Hai bản liên quan", không vào luồng dọn |
| **Định dạng `.rtf`** (`PL-HD-002`) | 1 | 524.316 | 0,50 | Ngoài phạm vi cổng K2 |
| **README** (`_moi_tai/README.md`) | 1 | 756 | 0,00 | 0 dòng sổ |
| **Tổng cộng** | **35** | **47.285.765** | **45,09** | Đủ 35/35 file |

### 2.2. Lệnh xem trước `repository-link` có ghi gì không? (bước 3)
- Đọc mã (`tools/library_repository_link.py`, `tools/library_sync.py`, `tools/transaction.py`) và thực nghiệm (`probe_preview_writes.py`):
  - `python -X utf8 -B tools/library.py repository-link ...` (không `--apply`): **0 file thêm/xóa/đổi** (xử lý workbook trong `io.BytesIO`, không tạo khóa/journal/backup).
  - Thiếu `-B`: tạo **7 file `.pyc`** trong `tools/__pycache__/`.
- Quy tắc áp dụng: luôn dùng `python -X utf8 -B` và chạy toàn bộ bước chuẩn bị trên bản sao `working/codex-k3-lo-that/sasteco_copy/`.

---

## 3. Việc A (bước 4–6): Kết quả đầy đủ cho cả 3 lô (`K2-A2`, `K2-B`, `K2-NQ253`)

### 3.1. Bước 4 — Xem trước `repository-link` tuần tự 3 lô trên `sasteco_copy/` (trỏ thật `G:\My Drive\ttport-legal`)

Chạy tuần tự `K2-A2` (`run_k3_a2_steps45.py`) rồi `K2-B` → `K2-NQ253` (`run_k3_b_nq253_steps45.py`), mỗi lô đều kiểm snapshot trước/sau lệnh xem trước xác nhận **0 file ghi** trên bản sao:

| Lô | Thời gian xem trước | Trạng thái | `notices` | Byte nhận diện | Byte sẽ cách ly | Byte thu hồi thật | `snapshot` lúc xem trước | `plan_token` tham chiếu (trên bản sao) | File JSON đầy đủ |
|---|---:|---|---|---:|---:|---|---|---|---|
| **`K2-A2`** (13 dòng) | `3,997s` | `rc=0`, 13/13 `changed=true`, 0 ghi | `[]` | `11.376.592` (`10,85 MiB`) | `11.376.592` | *(trống)* | `f8cd3c46c9edd481…` *(sổ gốc)* | `bc236375cd80cdaa99d5eed6734b860dd84e217060b18b3fe8e28133110b6692` | [preview_K2-A2.json](../working/codex-k3-lo-that/preview_K2-A2.json) |
| **`K2-B`** (11 dòng) | `2,559s` | `rc=0`, 11/11 `changed=true`, 0 ghi | `[]` | `13.512.253` (`12,89 MiB`) | `13.512.253` | *(trống)* | `2fc8ec847dd92e35…` *(sau A2)* | `4ab90dc84671b428843fadfa5963b1641e11d0dc0a62018c12846cc11d512491` | [preview_K2-B.json](../working/codex-k3-lo-that/preview_K2-B.json) |
| **`K2-NQ253`** (1 dòng) | `1,360s` | `rc=0`, 1/1 `changed=true`, 0 ghi | `[]` | `2.155.134` (`2,06 MiB`) | `2.155.134` | *(trống)* | `f8e4fd917de02d27…` *(sau A2+B)* | `08243e0c8be62c36ecb20176e4ebe1b1ddc859bbfda67c5954710bd33664677e` | [preview_K2-NQ253.json](../working/codex-k3-lo-that/preview_K2-NQ253.json) |
| **Tổng 3 lô** | — | **25/25 `changed=true`** | `[]` | **`27.043.979`** (`25,79 MiB`) | **`27.043.979`** | *(trống)* | — | — | — |

#### Tóm tắt từng dòng kết quả xem trước (đủ 25/25 dòng, toàn bộ `changed=true`)

- **Lô `K2-A2` (13 dòng · `pdf_cb`):** `PL-CH-003` (dòng 26, Rev 1, `197099`), `PL-CH-005` (dòng 28, Rev 1, `198095`), `PL-DT-003` (dòng 7, Rev 1, `114482`), `PL-LD-001` (dòng 14, Rev 2, `137625`), `PL-LD-002` (dòng 15, Rev 3, `117156`), `PL-LD-004` (dòng 17, Rev 3, `177499`), `PL-LD-005` (dòng 18, Rev 2, `71187`), `PL-LD-006` (dòng 19, Rev 2, `202335`), `PL-LD-008` (dòng 21, Rev 1, `55036`), `PL-TK-001` (dòng 32, Rev 1, `222445`), `PL-TK-002` (dòng 33, Rev 1, `78433`), `PL-TK-004` (dòng 35, Rev 1, `170132`), `PL-VN-001` (dòng 9, Rev 1, `169945`). *(Lưu ý từ K2: 11/13 bản lệch số trang so với bản quét cũ, có ghi chú `"chưa đối chiếu đủ trang/phụ lục"` trong `verdict_reason` — chưa dùng trích dẫn nguyên văn cho tới khi đối chiếu đủ trang/phụ lục.)*
- **Lô `K2-B` (11 dòng · `pdf_cb`):** `PL-CH-002` (dòng 25, Rev 4, `21169`), `PL-CT-001` (dòng 12, Rev 1, `222265`), `PL-CT-002` (dòng 13, Rev 2, `106882`), `PL-DT-001` (dòng 5, Rev 1, `63285`), `PL-DT-004` (dòng 8, Rev 3, `30390`), `PL-HD-001` (dòng 30, Rev 2, `167231`), `PL-LD-007` (dòng 20, Rev 2, `39565`), `PL-LD-009` (dòng 22, Rev 3, `29903`), `PL-LD-010` (dòng 23, Rev 3, `29908`), `PL-TK-007` (dòng 38, Rev 2, `43793`), `PL-VN-002` (dòng 10, Rev 3, `217224`).
- **Lô `K2-NQ253` (1 dòng · `ocr_cb`):** `PL-VN-003` (dòng 11, Rev 1, `27490/ocr_cb`, `legal/von-nha-nuoc/2025-253-NQ-CP_cong-bo-cac-nghi-dinh-huong-dan.pdf` → `goc/27/27490.cb.ocr.pdf`). *(Bản OCR: khi trích nguyên văn vẫn soát với ảnh trang theo chuẩn 5 điều.)*

*(Bảng đầy đủ từng cột `ID`, dòng Excel, Rev, `from`, `to`, kích thước byte chính xác của cả 25 dòng nằm trong [APPROVAL_PACKET.md](../working/codex-k3-lo-that/APPROVAL_PACKET.md).)*

### 3.2. Bước 5 — Đo hiệu năng M2 trên bản sao sau khi trỏ thử đủ 13 dòng (`K2-A2`) và đủ 25 dòng (`K2-A2 + K2-B + K2-NQ253`)

Áp thử `--apply --expect-plan` **chỉ trên bản sao `sasteco_copy`**: `K2-A2` (`8,553s`), `K2-B` (`3,880s`), `K2-NQ253` (`1,910s`), tất cả `rc=0`, `applied=true`. Kết quả đo M2 (dữ liệu gốc tại [m2_K2-A2.json](../working/codex-k3-lo-that/m2_K2-A2.json) và [m2_25_rows.json](../working/codex-k3-lo-that/m2_25_rows.json)):

| Lệnh đo trên `sasteco_copy` (trỏ thật `G:\My Drive\ttport-legal`) | Sau 13 dòng (`K2-A2`) | Sau đủ 25 dòng — còn 25 bản local | Sau đủ 25 dòng — sau cách ly thử cả 25 bản local | Kết luận M2 |
|---|---:|---:|---:|---|
| `python -X utf8 -B tools/library.py check` | `7,138s` / `7,958s` *(0 lỗi ở 13 dòng)* | **`17,017s`** *(0 lỗi ở cả 25 dòng trỏ kho; 454 lỗi thiếu file ở 454 dòng còn lại không chép vào bản sao)* | **`4,929s`** *(0 lỗi ở cả 25 dòng trỏ kho)* | **ĐẠT** (rất xa ngưỡng 60s / 600s) |
| `python -X utf8 -B tools/library.py find "Luật"` (114 kết quả) | `3,687s` / `4,569s` | **`8,094s`** (`rc=0`) | **`3,817s`** (`rc=0`) | **ĐẠT** |
| `python -X utf8 -B tools/library.py find PL-TK-007` (5,48 MB, `K2-B`) | — | **`1,751s`** (`rc=0`, `matched_bytes`) | — | **ĐẠT** |
| `python -X utf8 -B tools/library.py find PL-VN-003` (`ocr_cb`, `K2-NQ253`) | — | **`1,390s`** (`rc=0`, `matched_bytes`) | — | **ĐẠT** |
| `open` mẫu đại diện 3 lô:<br>• `PL-LD-004 3` (`K2-A2`, `goc/177/177499.cb.pdf`)<br>• `PL-TK-007 2` (`K2-B`, `goc/43/43793.cb.pdf`)<br>• `PL-VN-003 1` (`K2-NQ253`, `goc/27/27490.cb.ocr.pdf`) | `2,786s` | — | **`1,337s`** (`rc=0`)<br>**`1,399s`** (`rc=0`)<br>**`1,374s`** (`rc=0`) | **ĐẠT** (`ok: true` cả 3) |
| Kiểm `open` toàn bộ **25/25 dòng** sau cách ly thử | — | — | **25/25 đạt** (tổng `61,293s`, TB ~`2,45s`/lệnh) | **25/25 ĐẠT** |

**Kết luận M2:** Ngay cả khi trỏ đủ cả **25 dòng** (`27,04 MB`) sang `G:\My Drive\ttport-legal`, `check` chỉ mất **`17,02s`** (khi còn đủ 25 bản local phải đối chiếu thêm `same_local_copy`) và giảm xuống **`4,93s`** sau khi cách ly 25 bản local; `find "Luật"` mất **`3,82s–8,09s`**; `open` mỗi văn bản ~`1,3–2,5s` (**25/25 đạt**). Tất cả đều thấp hơn xa ngưỡng 60s mỗi lệnh và giới hạn 600s của bảng điều khiển — **chưa cần đổi chiến lược băm ở lượt này**.

### 3.3. Bước 6 — Hồ sơ duyệt hoàn chỉnh cho cả 3 lô
Đã sinh tự động từ dữ liệu JSON đã kiểm (`working/codex-k3-lo-that/scripts/build_approval_packet.py`) ra [working/codex-k3-lo-that/APPROVAL_PACKET.md](../working/codex-k3-lo-that/APPROVAL_PACKET.md), gồm đầy đủ cho từng lô `K2-A2`, `K2-B`, `K2-NQ253`:
- bảng đầy đủ các dòng sổ sẽ trỏ (`ID`, dòng Excel, Rev, `from`, `to`, kích thước byte chính xác);
- lệnh sao lưu `_INDEX.xlsx` kèm kiểm SHA-256 trước khi ghi;
- lệnh xem trước `-B` xác nhận `plan_token` (kèm lưu ý `snapshot` của `K2-B`/`K2-NQ253` trên sổ thật có thể khác metadata `.xlsx` sau khi áp lô trước, nên luôn xác nhận `plan_token` ngay tại Bước 2);
- lệnh `--apply --expect-plan` và các lệnh `check`/`find`/`open` kiểm sau khi áp;
- kế hoạch cách ly di chuyển từng lô vào `D:\UNG DUNG AI\Dung_SATESCO\working\k3-quarantine\<ten-lo>\` (không xóa; xóa hẳn là bước riêng do operator duyệt sau) và quy trình hoàn nguyên đầy đủ;
- danh sách 10 file (3 HOLD, 5 lớp A khác byte, 1 `.rtf`, 1 `README`) giữ nguyên local ngoài luồng K3.

---

## 4. Việc B: Gỡ lỗi 4 test `test_workflows.py::test_adopt_*` (tóm tắt)

Đã hoàn tất chẩn đoán và sửa theo `roadmap/BRIEF_CODEX_SUA_QUET_WORKING_2026-12-10.md`: 4/4 test `test_adopt_*` giảm từ timeout 61s–122s xuống **1,16s–26,11s**, bằng chứng `delivery_selection()` / danh sách MANIFEST / `delivery_problems()` giống hệt trước/sau trên cả cây chính lẫn checkout `working/codex-r2-k3/source`. Xem chi tiết tại [KET_QUA_CODEX_SUA_QUET_WORKING_2026-12-10.md](KET_QUA_CODEX_SUA_QUET_WORKING_2026-12-10.md). Lượt này **không sửa** `tools/check_package.py` hay `tests/test_workflows.py`.

## 5. Phần chưa kiểm

- Chưa chạy bất kỳ thao tác ghi nào trên `D:\UNG DUNG AI\Dung_SATESCO` thật (chờ operator duyệt từng lô trong `APPROVAL_PACKET.md` và xác nhận `tools/` của `Dung_SATESCO` đã nâng cấp K3).
- Trên `sasteco_copy` chỉ chép 25 PDF của 3 lô K3; 454 dòng còn lại trong `_INDEX.xlsx` là đường dẫn local không có file trong bản sao (khi `check` chạy, `cmd_check` chỉ gọi `os.path.isfile` cho các dòng local nên ảnh hưởng thời gian nhỏ, nhưng tổng thời gian `check` trên project thật đủ toàn bộ file local cần ghi nhận lại sau khi áp thật).
- Kiểm đọc từ `G:\My Drive\ttport-legal` mới thực hiện trên máy này (chưa kiểm từ máy đọc Google Drive khác).

## Khai báo thực hiện

- Cách làm: đọc xác nhận dòng `"ĐÃ CÔNG BỐ"` của `K2-A2` (01:02), `K2-B` (01:54), `K2-NQ253` (02:09) trong `working/k2-attach-20261209/RESULT.md`; chạy `python -X utf8 -B working/codex-k3-lo-that/scripts/run_k3_a2_steps45.py` (cho `K2-A2`) và `python -X utf8 -B working/codex-k3-lo-that/scripts/run_k3_b_nq253_steps45.py` (cho `K2-B`, `K2-NQ253` và đo M2 đủ 25 dòng + kiểm `open` 25/25) trên bản sao `working/codex-k3-lo-that/sasteco_copy/` trỏ `G:\My Drive\ttport-legal`; chạy `python -X utf8 -B working/codex-k3-lo-that/scripts/build_approval_packet.py` sinh `APPROVAL_PACKET.md` từ dữ liệu JSON đã kiểm; đối chiếu SHA-256 `D:\UNG DUNG AI\Dung_SATESCO\references\_INDEX.xlsx` trước/sau không đổi.
- Skill: không dùng skill văn phòng (chuẩn bị vận hành K3 và đo hiệu năng trên bản sao theo brief bảo trì LAW).
- Nguồn: `roadmap/BRIEF_CODEX_K3_CHUAN_BI_LO_THAT_VA_ADOPT_2026-12-10.md`, `working/k2-attach-20261209/RESULT.md` (tới dòng 155), `working/codex-k3-lo-that/classification.json`, `LOT_MAPPINGS.md`, bản chỉ đọc `D:\UNG DUNG AI\Dung_SATESCO\PROJECT.md`, `references\_INDEX.xlsx` (SHA-256 `f8cd3c46c9edd481…`), 25 file PDF thuộc 3 lô và kho đọc `G:\My Drive\ttport-legal`.
- Số liệu: đủ 3 lô / 25 dòng — `K2-A2`: 13 dòng, `11.376.592 B` (`10,85 MiB`), preview `3,997s` (0 ghi), `plan_token=bc236375…`; `K2-B`: 11 dòng, `13.512.253 B` (`12,89 MiB`), preview `2,559s` (0 ghi), `plan_token=4ab90dc8…`; `K2-NQ253`: 1 dòng (`ocr_cb`), `2.155.134 B` (`2,06 MiB`), preview `1,360s` (0 ghi), `plan_token=08243e0c…`; tổng 3 lô: `27.043.979 B` (`25,79 MiB`) nhận diện / `27.043.979 B` sẽ cách ly / thu hồi thật: trống; M2 sau trỏ đủ 25 dòng trên bản sao: `check` `17,017s` (còn 25 bản local, 0 lỗi ở 25 dòng) / `4,929s` (sau cách ly thử, 0 lỗi ở 25 dòng), `find "Luật"` `8,094s` / `3,817s`, `find PL-TK-007` `1,751s`, `find PL-VN-003` `1,390s`, `open` mẫu 3 lô `1,337s`/`1,399s`/`1,374s`, `open` toàn bộ **25/25 đạt** (`61,293s`); 0 USD API.
- File: tạo/cập nhật trong `working/codex-k3-lo-that/` (`preview_K2-B.json`, `preview_K2-NQ253.json`, `m2_25_rows.json`, `APPROVAL_PACKET.md`, `RESULT.md`, `sasteco_copy/`, `scripts/run_k3_b_nq253_steps45.py`, `scripts/build_approval_packet.py`) và cập nhật `roadmap/KET_QUA_CODEX_K3_CHUAN_BI_VA_ADOPT_2026-12-10.md`. Không ghi `D:\UNG DUNG AI\Dung_SATESCO`, `G:\`, DB ttport; không sửa `tools/check_package.py`, `tests/test_workflows.py`, `tools/check_output.py`, `tests/test_word_output.py`, `MANIFEST.sha256`; không commit.
- Chưa kiểm / cần xác nhận: phê duyệt của operator cho từng lô (`K2-A2` → `K2-B` → `K2-NQ253`) trong `working/codex-k3-lo-that/APPROVAL_PACKET.md`, xác nhận nâng cấp `tools/` của `Dung_SATESCO` lên K3 trước khi chạy trên sổ thật, và quyết định riêng cho 10 file ngoài luồng (3 HOLD, 5 lớp A khác byte, 1 `.rtf`, 1 `README`).
