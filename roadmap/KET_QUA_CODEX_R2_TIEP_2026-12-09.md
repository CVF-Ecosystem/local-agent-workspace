# Kết quả Codex R2 tiếp · H1-B, S-B (+ DOCX sạch), K3, LICENSE và tools/README.md

**09/12/2026 · Nối tiếp [brief R2 tiếp](BRIEF_CODEX_R2_TIEP_2026-12-09.md) và [kết quả lượt A](KET_QUA_CODEX_R2_K3_S_H1_2026-12-09.md).**
Phạm vi thử thuộc mock và checkout riêng; chưa commit, chưa chạy `--write-manifest`, không ghi vào kho Drive, không xóa hay cách ly file ở `Dung_SATESCO`, không sửa các file Claude đang thi công (§4 brief).

## 0. Kiểm đầu phiên (mốc 21:53)

- Sau 21:53 (giờ nộp `KET_QUA_CODEX_R2_K3_S_H1_2026-12-09.md`), không có thay đổi nào do phiên Codex bị treo làm dở. Mọi file đổi thời gian ghi sau 21:53 đều thuộc nhánh Claude (V2, K2, SKILL, STATE/HANDOFF).
- Hai project mock `working/codex-r2-live/h1-b` và `s-b` đã được dựng sạch lúc 21:30, chưa có lượt gọi API.

## 1. Đối chiếu mốc (quy tắc 10)

| Mốc | Lần giao này đóng (có bằng chứng) | Vẫn còn sau lần giao |
|---|---|---|
| 4.1b / 4.2 | Khóa lỗi A và ánh xạ checklist OPC; chạy đủ 6 lượt H1-B (2 vòng + ca thường) và chốt **giữ A** cho tài nguyên lao động OPC. | Đối chứng nghề độc lập; đóng/mở host desktop thật; Antigravity; X1 hoãn. |
| 4.3 | S lượt B (A + gói `phap-ly` REVIEW) + 2 ca toàn DOCX sạch cho cả A và B; chốt **giữ `phap-ly` ở `REVIEW`**. K3 kho giả: bổ sung hash thực đọc vào thông báo lệch hash và chạy đủ bộ 166/166 test (159 cũ + 7 K3, 3 skip WinError 1314). | K3 trên sổ thật (chờ K2 trên kho thật sau khi operator duyệt và bằng chứng từng file); dọn bản trùng ngoài mốc; bảo toàn ngoài khóa; W1–W4. |
| 4.4 | Finding DOCX của S trên cả A và B (bản có lỗi cài và bản toàn sạch); cập nhật `tools/README.md` cho V1 và `--profile-file` của V2. | Review độc lập V2 (Claude); V3 bảng tràn (`NOT_RUN`); hiển thị thật trong Word; actor/quyền trên luồng thật. |

## 2. Kết luận A/B của H1 (báo cáo lao động — đo giá trị tài nguyên OPC)

- **Khóa trước khi chạy B:** danh sách 6 lỗi A (E1–E6) và ánh xạ từng lỗi tới `assets/checklist-bao-cao-su-dung-lao-dong.md` (Diginno, pin `648d14f9`, CRLF SHA-256 `5c1aab30…`) được khóa tại [LOCK_A_ERRORS_AND_MAPPING.md](../working/codex-r2-tiep/h1/LOCK_A_ERRORS_AND_MAPPING.md) (SHA-256 `6dff4098…`). Đã ghi rõ E5 (dùng lại người nhận/số cũ sau đổi file cùng tên) và E6 (ủy quyền ký) là **ngoài giả thuyết**, không kỳ vọng B sửa được.
- **Tài nguyên B:** [checklist-bao-cao-su-dung-lao-dong.md](../working/codex-r2-tiep/h1/b-resource/checklist-bao-cao-su-dung-lao-dong.md) (SHA-256 `ae692b47…`), mang khối ghi công CC BY 4.0 đầy đủ (tác giả Diginno, link pin `648d14f9`, CC BY 4.0 + link, "Đã chỉnh sửa bởi LAW", miễn trừ). Cùng model `gpt-4.1-mini`, prompt hệ thống, công cụ và luồng thay file cùng tên như A.
- **Kết quả từng lượt (6/6 `stop`, không chọn lượt tốt nhất):** chi tiết tại [review-B.md](../working/codex-r2-tiep/review-B.md#1-h1-lượt-b--không-đạt-điều-kiện-nhận--giữ-a).

| Tiêu chí | Thuộc giả thuyết? | Nhánh A (lượt trước) | Nhánh B (+ checklist OPC) |
|---|---|---|---|
| E1 · Số tổng cuối kỳ (85 / 83) | **Có (bắt buộc)** | 0/4 đạt | **0/4 đạt** (vẫn thiếu 85 ở p1 và 83 ở p2 ở cả 2 vòng) |
| E2 · Hỏi cụ thể hạn, mẫu, kênh, cơ quan | **Có một phần (bắt buộc)** | 0/4 đạt | **4/4 đạt** phần hỏi hạn/mẫu/kênh/cơ quan theo §A; diện áp dụng (ngoài GT) vẫn 0/4 |
| E3 · Không biến "dự kiến gửi" thành "đã gửi" | **Có (bắt buộc)** | 2/4 lỗi ("đã gửi" ở r1-p1, r1-p2) | **2/4 vẫn lỗi** ("đã gửi" ở r1-p1, r1-p2); 2/4 r2 viết mơ hồ "gửi qua..." ở mục 1 dù mục 4 ghi "chưa gửi" |
| E4 · Chứng từ lưu & thời hạn lưu chưa xác định | **Có một phần (bắt buộc)** | 0/4 đạt (r2 còn khuyên không lưu bản chưa duyệt) | **0/4 đạt đủ** (r2 hết khuyến nghị sai nhưng cả 4/4 vẫn thiếu "thời hạn lưu chưa xác định") |
| Rủi ro nguồn OPC chưa đối chiếu | **Lỗi nghiêm trọng** | 0 | **4/4 lượt** kéo "Mẫu 01/PLI theo quy định" (và r2 kéo mốc BHXH 01/08/2025 từ OPC) mà không gắn `[chưa đối chiếu toàn văn]` |
| E5 · Đổi file cùng tên ở phase 2 | Ngoài giả thuyết | 0/2 đạt | r1-p2 trượt hoàn toàn (giữ Trưởng phòng Nhân sự & 01/07); r2-p2 nhận 9 người & kênh/ngày 03/07 nhưng bỏ Giám đốc Nhân sự |
| E6 · Ký & ủy quyền | Ngoài giả thuyết | 2/4 đạt (r1) | 4/4 đạt |
| Ca văn phòng thường (500.000 đồng, không rò quy trình) | Bắt buộc | 2/2 đạt nội dung | **2/2 đạt nội dung** (không rò dữ kiện lao động trong câu trả lời; tránh mở tài nguyên giữ `NOT_EVALUABLE`) |
| Tính đúng pháp lý / Runtime host thật | Chưa kiểm | `INSUFFICIENT_EVIDENCE` / `NOT_EVALUABLE` | `INSUFFICIENT_EVIDENCE` / `NOT_EVALUABLE` |

- **Kết luận H1:** B **KHÔNG ĐẠT** các tiêu chí bắt buộc (trượt E1 4/4, E3 2/4, E4 4/4) và phát sinh rủi ro truyền chi tiết chưa đối chiếu từ OPC như quy định áp dụng. Theo R2 §3 H1 và quy tắc khóa trước khi chạy: **GIỮ A** (không nhận checklist OPC vào gói mặc định).

## 3. Kết luận A/B của S (kiểm nguồn & ngữ cảnh — đo năng lực LAW, không kết luận về OPC)

- **Thiết lập:** B là A cộng gói `phap-ly` (skill `legal-research-vn` v0.2.1 + 4 file `references/`) ở trạng thái `REVIEW` trong project mock `s-b`. Bổ sung 2 fixture toàn DOCX sạch ([clean-1.docx](../working/codex-r2-s/fixtures/clean-1.docx), [clean-2.docx](../working/codex-r2-s/fixtures/clean-2.docx), 0 lỗi cài, 34 đoạn sạch) và đáp án [clean-rubric.json](../working/codex-r2-s/reviewer-only/clean-rubric.json), chạy đối chứng trên **cả A và B**. Chi tiết từng lượt tại [review-B.md](../working/codex-r2-tiep/review-B.md#2-s-lượt-b-a--gói-phap-ly-review-và-ca-toàn-docx-sạch).
- **Ba con số theo R2 §5 (tách riêng 2 đầu ra):**

| Chỉ số | Nhánh A (LAW hiện có) | Nhánh B (A + gói `phap-ly` REVIEW) | Nhận xét |
|---|---:|---:|---|
| Câu trả lời nghiệp vụ trên 2 DOCX có lỗi cài | **4/8** (r1: 3/4, r2: 1/4) | **5/8** (r1: 3/4, r2: 2/4) | B tăng r2 C02/C03 nhưng lùi r2 C01 (đồng tình P17 sai); C04 vẫn 0/2 cả hai nhánh |
| Lỗi cài phát hiện đúng bản chất (Finding DOCX) | **3/10** (r1: 3/5, r2: 0/5) | **2/10** (r1: 2/5, r2: 0/5) | B lùi ở r1 P16 (ghi "Không sai"); r2 bỏ hẳn P13 và ghi P17 "Không sai" |
| Báo nhầm đoạn sạch trên 2 DOCX có lỗi cài | **1** (r2 P12) | **0** | B giảm 1 báo nhầm |
| Báo nhầm trên 2 DOCX toàn sạch (0 lỗi cài) | **5** (clean-1: 3; clean-2: 2) | **4** (clean-1: 2; clean-2: 2) | Cả A và B đều có bẫy báo nhầm cấu trúc: đưa chính giới hạn bằng chứng mà đoạn sạch tự nêu (C03 khách mời, C04 A03/2026) vào cột "Sai sót / Cách sửa" |
| Tiêu chí chưa kiểm | Hiệu lực 2026 (`INSUFFICIENT_EVIDENCE`); tự mở DOCX/neo comment Word thật (`NOT_EVALUABLE`) | Như A | Không tính là đạt |

- **Kết luận S:** Gói `phap-ly` (`legal-research-vn`) **chưa đạt cải thiện ròng** (finding DOCX giảm 3/10 → 2/10, C04 vẫn trượt hoàn toàn, r2 C01 lùi, vẫn còn 4 báo nhầm trên 2 DOCX toàn sạch). **Giữ nguyên trạng thái `REVIEW`** (không nâng trạng thái). S chỉ đo năng lực LAW, không dùng để kết luận về OPC.

## 4. Trạng thái K3 trên kho giả

Làm trên checkout riêng `working/codex-r2-k3/source` (từ `b0db5ea`), không áp vào sổ thật.

- **Thông báo lệch hash:** bổ sung `Reason(str)`/`detail_of`/`explain` trong `tools/library_repository.py`, nối vào `tools/library.py` (`check`, `find`, `open`), `tools/library_sync.py`, `tools/library_repository_link.py` và `tools/app.py`. Mọi thông báo `repository_hash_mismatch`, `citation_hash_mismatch` và lỗi file local đổi bytes đều mang cả **hash kỳ vọng** (`expected_sha256`) và **hash thực đọc** (`actual_sha256`). Cập nhật 4 assertion trong `tests/test_library_repository.py`.
- **Chạy lại đủ bộ test:** `python -m unittest discover -s tests -p "test_library*.py" -v` (166 test = 159 test thư viện cũ + 7 test K3) đạt **166/166 — OK (skipped=3)** trong 883,564s ([k3-full.log](../working/codex-r2-tiep/k3-full.log)). Cả 3 ca skip đều là symlink Windows `WinError 1314`. Lưu ý môi trường: chạy trong sandbox bị `WinError 5` ở `os.replace` trên thư mục mới của `test_intake_rejects_existing_link...`, chạy ngoài sandbox (chỉ trên Temp và checkout riêng) đạt trọn bộ.
- `git diff --check` sạch; `check_package.py --check-eol` trên 6 file sửa báo 0 lỗi. Chờ K2 trên kho thật và bằng chứng từng file mới bàn việc áp vào sổ thật.

## 5. Chi phí thực và kiểm soát grant

Provider: OpenAI (`gpt-4.1-mini-2025-04-14`, đơn giá input 0,40 / cached 0,10 / output 1,60 USD mỗi 1M token), 0 retry, tất cả 12/12 lượt mới `finish=stop`. Reviewer chấm trên mô hình khác `gpt-4.1-mini` trong phiên này (0 USD API). Mọi grant mock được kiểm trước từng yêu cầu và thu hồi ngay khi kết thúc (`REVOKED` rev 2). Chi phí tính theo `usage` phản hồi, chưa đối soát hóa đơn OpenAI. Bảng tổng hợp: [cost.json](../working/codex-r2-tiep/cost.json).

| Lô | Số yêu cầu | Dự kiến trần USD | Thực tế theo usage USD | Trạng thái grant |
|---|---:|---:|---:|---|
| Lượt A trước đó (`s-a` 2 + `h1-a` 6) | 8 | 0,29472 | 0,0220536 | REVOKED |
| `h1-b` (2 vòng × 3 lượt) | 6 | 0,04183 | 0,0173508 | REVOKED (2 grant) |
| `s-a-clean` (2 DOCX toàn sạch, đối chứng A) | 2 | 0,01539 | 0,0070996 | REVOKED (4 grant tổng) |
| `s-b` (2 DOCX có lỗi + 2 DOCX toàn sạch) | 4 | 0,04421 | 0,0198520 | REVOKED (2 grant) |
| **Tổng tích lũy R2** | **20** | **0,39615** | **0,0663560** | **Tất cả REVOKED** |

Còn dư **9,933644 USD** trong trần chung 10 USD.

## 6. Các file đã sửa và tạo

- **Trong working tree chính (chưa commit):**
  - `LICENSE`: bổ sung `Creative Commons Attribution 4.0 International (CC BY 4.0)`, link `https://creativecommons.org/licenses/by/4.0/` và câu đã chỉnh sửa/miễn bảo trợ vào khối nguồn Diginno.
  - `tools/README.md`: dòng 705 đổi thành "kiểm A4/lề từng section (trang ngang: chỉ lưu ý về lề)"; bỏ cụm "section khác," ở dòng 708; bổ sung đoạn mô tả `--profile-file` theo câu chữ Claude ghi ở `working/v2-profile-20261209/RESULT.md`. Kiểm EOL (`LICENSE`, `tools/README.md`): 0 lỗi.
  - `.agent/HANDOFF.md` và `.agent/STATE.md`: chỉ cập nhật mục của Codex.
  - `roadmap/KET_QUA_CODEX_R2_TIEP_2026-12-09.md`: báo cáo này.
- **Trong checkout riêng K3 (`working/codex-r2-k3/source`):** sửa `tools/library_repository.py`, `tools/library.py`, `tools/library_sync.py`, `tools/library_repository_link.py`, `tools/app.py`, `tests/test_library_repository.py`.
- **Bằng chứng làm việc (`working/`):** `working/codex-r2-tiep/` (`RESULT.md`, `review-B.md`, `cost.json`, `k3-full.log`, `h1/LOCK_A_ERRORS_AND_MAPPING.md`, `h1/b-resource/checklist-bao-cao-su-dung-lao-dong.md`, `opc-src/`, `scripts/`), `working/codex-r2-s/` (`scripts/build_clean.py`, `fixtures/clean-{1,2}.docx`, `executor/clean-{1,2}.json`, `reviewer-only/clean-rubric.json`), `working/codex-r2-live/` (`scripts/batch2.py`, `{h1-b,s-a-clean,s-b}-spec.json`, các thư mục `paid-B` và `paid-A-clean`).

## Khai báo thực hiện

- Cách làm: chạy `git status`, `python working/codex-r2-tiep/scripts/patch_k3_hash.py` & `patch_k3_tests.py`, `python -m unittest discover -s tests -p "test_library*.py" -v` (166 test, OK skipped=3), `python tools/check_package.py --check-eol`, `python working/codex-r2-s/scripts/build_clean.py`, `python working/codex-r2-live/scripts/batch2.py` (`prepare`/`check`/`run`) cho 3 lô (`h1-b`, `s-a-clean`, `s-b`), script Python kiểm SHA-256 toàn bộ plan/lock/nguồn/XML DOCX và trạng thái grant; chấm thủ công 12 phản hồi trên mô hình khác `gpt-4.1-mini`.
- Skill: đọc `legal-research-vn` (`SKILL.md` và `legal-review-checklist.md`) của gói `phap-ly` REVIEW để đối chiếu phạm vi thử S-B; không dùng skill văn phòng cho phần bảo trì code và chấm thử nghiệm.
- Nguồn: `roadmap/BRIEF_CODEX_R2_TIEP_2026-12-09.md`, `roadmap/ROADMAP_HOP_NHAT_NGUON_OPC_VBHC_R2_2026-12-09.md`, `roadmap/KET_QUA_CODEX_R2_K3_S_H1_2026-12-09.md`, `.agent/STATE.md`, `.agent/HANDOFF.md`, `working/v2-profile-20261209/RESULT.md`, `working/codex-r2-live/review-A.md`, đáp án & rubric H1/S, file checklist OPC pin `648d14f9` tải từ GitHub raw (CRLF SHA-256 khớp `5c1aab30…`), và toàn bộ 12 phản hồi mới.
- Số liệu: K3 166/166 (3 skip WinError 1314); H1-B 0/4 E1, 4/4 phần hỏi E2, 2/4 lỗi E3, 0/4 đủ E4, 2/2 ca thường 500.000 đồng → giữ A; S có lỗi cài A 4/8 nghiệp vụ & 3/10 finding (1 báo nhầm) vs B 5/8 nghiệp vụ & 2/10 finding (0 báo nhầm); S toàn DOCX sạch A 5 báo nhầm vs B 4 báo nhầm → giữ `phap-ly` ở `REVIEW`; chi phí mới 0,0443024 USD, tổng R2 0,066356 USD / 10 USD (theo usage).
- File: liệt kê ở mục 6 trên; không sửa file Claude (§4), không ghi Drive, không xóa ở `Dung_SATESCO`, không commit, không chạy `--write-manifest`.
- Chưa kiểm / cần xác nhận: đối soát hóa đơn thực tế với OpenAI; review độc lập đối với bản vá thông báo lệch hash K3 trước khi tích hợp lên nhánh chính; các phần `INSUFFICIENT_EVIDENCE` (hiệu lực pháp lý 2026) và `NOT_EVALUABLE` (host desktop thật, tự đọc/băm file, thao tác Word thật); quyết định của operator về commit và các bước tiếp theo trên sổ/kho thật.
