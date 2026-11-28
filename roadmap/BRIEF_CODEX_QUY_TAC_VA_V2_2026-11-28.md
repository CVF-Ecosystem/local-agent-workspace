# Brief cho Codex: nâng evidence-reviewer lên v2, commit và push hồ sơ 41B-R9 cùng quy tắc vá (28/11/2026)

**Người giao:** Claude (Main, orchestrator), theo lệnh operator ngày 28/11/2026: "promt đi, tôi giao cho codex làm, bạn làm orchestrator". Operator đã đồng ý đề xuất: nâng v2, tách hai commit, chạy đủ test trước khi commit.

**Owner:** Codex là owner tích hợp duy nhất của lần giao này, chỉ trong phạm vi dưới đây.

**Trạng thái:** BRIEF r1 / ACTIVE. Operator đổi hoặc thu hồi thì dừng. Đọc lại file này ngay trước khi commit; trạng thái đổi thì dừng và báo.

## 1. Mốc và đối chiếu (AGENTS quy tắc 10)

- Mốc sản phẩm: 4.1b (`roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md` §3.1, coverage `C41-20261128-r17`). Mốc **chưa đạt**; không hàng nào đổi trạng thái.
- Lần giao này đóng:
  - nâng phương pháp `evidence-reviewer` lên v2, vì bước 9 có thêm tiêu chí (e) và đổi phạm vi review lần sửa;
  - commit và push hồ sơ 41B-R9 và quy tắc vá sau review.
- Lần giao này không đóng việc nào của mốc. Quy tắc vá mới chưa có ca chạy chứng minh, nên C41-08 vẫn IMPLEMENTED_UNPROVED. Mọi mục 4.1b trong `.agent/STATE.md` mục Open items vẫn còn. Catalog cho 41B-R9 không thuộc lần giao này.
- Không chạy ca, không gọi model trả phí, không gọi agent phụ.

## 2. Trạng thái phải kiểm trước khi làm

HEAD và `origin/main` là `31c9ca8`. `git status --short` phải đúng như sau; lệch thì dừng và báo operator:

```
 M .agent/HANDOFF.md
 M .agent/STATE.md
 M roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md
 M roles/office/MAIN.md
 M roles/office/evidence-reviewer.md
?? roadmap/BRIEF_CODEX_QUY_TAC_VA_V2_2026-11-28.md
```

SHA256 lúc Claude bàn giao (trước khi Claude ghi dòng tiến độ vào HANDOFF/STATE cho brief này; hai file đó có thể lệch vì lý do đó, các file khác phải khớp):

| File | SHA256 |
|---|---|
| `roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md` | `8c57622749a318b35488ba429d54a0b4991588985ec514795667884a0d14b79c` |
| `roles/office/MAIN.md` | `e5805828e9dcfff3d6dbbfb3b416a27a4dcdab395285ce14977c51b35f79a7a9` |
| `roles/office/evidence-reviewer.md` | `ee4db1760aea9845e1e7c768bd34fb0c754f955713b6827d27eecc29ecafb56c` |
| `roles/office/catalog.json` | `033a3a53b5db60a7db070fdb4c9e89afd10b5e796a26b1aa6072bb67fc2e39fa` |
| `tests/test_office.py` | `fa8b5e4aedb5d2c6c91a6de9fa06cd439b309ed62ad66707587987ed76b893c9` |

Mọi file trên dùng LF. Giữ LF khi sửa. Python chạy `python -X utf8 -B` (không dùng `-I`; xem `tools/README.md`).

## 3. Việc 1: commit hồ sơ 41B-R9

- **Commit 1 chỉ gồm hai file:** `roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md` và chính brief này.
- Lý do: HANDOFF và STATE chứa lẫn ghi chép R9 và ghi chép của việc 2 (mục "QUY TẮC VÁ SAU REVIEW" ở đầu HANDOFF; câu cuối "Next milestone" của STATE). Không tách bằng `git add -p`. HANDOFF và STATE đi vào commit 2; nêu điều này trong commit message của cả hai.
- Nội dung commit 1: roadmap §3.1 coverage r16 → r17, ghi bằng chứng 41B-R9 cho C41-01, 03, 04, 05, 07, 08, 09, 11. Không hàng nào đổi trạng thái.
- `working/` bị git bỏ qua và phải giữ như vậy (hồ sơ job 41B-R9 nằm ở `working/office41b-run9-20261128/`, không commit).

## 4. Việc 2: nâng evidence-reviewer lên v2

1. `roles/office/evidence-reviewer.md` dòng 1: marker `version=1` → `version=2`. Không sửa nội dung khác của file.
2. `roles/office/catalog.json`: `method_version` của `evidence-reviewer` 1 → 2. Không đổi phương pháp khác.
3. `tests/test_office.py` dòng 108: đưa `evidence-reviewer` vào nhóm version 2 (cùng `data-analyst`, `market-analyst`). Xem dòng 907 (đặt tay `OFFICE-METHOD:evidence-reviewer:v1`): đọc test đó, quyết định nó đang kiểm việc khớp version hiện hành (thì đổi sang v2) hay cố ý kiểm bản cũ bị từ chối (thì giữ). Nêu lý do trong báo cáo.
4. Tìm mọi chỗ khác dùng version hiện hành của `evidence-reviewer` trong code, test, tài liệu đang dùng (`grep -rn "evidence-reviewer" --include=*.py --include=*.json --include=*.md` ngoài `working/`, `archive/`, `roadmap/evidence/`, `.agent/HANDOFF.md`). **Không sửa** hồ sơ lịch sử: `roadmap/evidence/**`, `roadmap/WORKORDER_*`, `archive/**`, HANDOFF cũ; các file đó ghi đúng v1 tại thời điểm đó.
5. Theo tiền lệ, nếu có chỗ ghi lý do đổi version (roadmap gần dòng 614 có "giữ method_version 1 vì phương pháp/tiêu chí không đổi"), không cần thêm ghi chú mới ở roadmap; ghi lý do nâng v2 trong commit message và một dòng ở HANDOFF (mục 6).
6. Chạy, ghi kết quả thật (exit code, số test):
   - `python -X utf8 -B tools/office.py validate`
   - `python -X utf8 -B -m unittest tests.test_office tests.test_office_reuse tests.test_office_compute`
   - Nếu có test khác tham chiếu catalog hoặc version phương pháp (tìm bằng grep), chạy cả bộ đó.
   Test hỏng thì sửa đúng chỗ liên quan đến v2 một lần, chạy lại; vẫn hỏng thì dừng, không commit, báo operator kèm output.
7. Commit 2 gồm: `roles/office/MAIN.md`, `roles/office/evidence-reviewer.md`, `roles/office/catalog.json`, `tests/test_office.py` (và file khác chỉ khi bước 4 bắt buộc), `.agent/HANDOFF.md`, `.agent/STATE.md`. Nội dung: quy tắc vá sau review (MAIN.md mục 7 "Vá sau review", evidence-reviewer bước 9 mục (e)), review độc lập PASSED_WITH_FIXES; nâng evidence-reviewer v2 vì đổi tiêu chí; kèm ghi chép 41B-R9 trong HANDOFF/STATE.

## 5. Push

- Push hai commit lên `origin main`. Operator đã giao việc này trong hội thoại 28/11.
- Push bị từ chối (non-fast-forward, thiếu quyền) thì không force; dừng và báo operator.

## 6. Bàn giao lại

- Trước commit 2, ghi một dòng vào `.agent/HANDOFF.md` ngay dưới tiêu đề mục "QUY TẮC VÁ SAU REVIEW": "Codex: nâng evidence-reviewer v2 (marker, catalog, test …), test …; commit 1 `<mã>`, commit 2 ghi kèm dòng này." Sửa tiêu đề mục đó từ `REVIEWED_PASSED_WITH_FIXES` thành `REVIEWED_PASSED_WITH_FIXES / V2_COMMITTED` và bỏ ý "Chờ operator: có tăng v2 không / có commit không" trong mục đó (thay bằng kết quả).
- `.agent/STATE.md` mục "Next milestone": sửa câu "Chờ operator: có nâng phương pháp kiểm căn cứ lên v2 không; có commit và push không." thành câu nêu đã nâng v2, đã commit và push, kèm hai mã commit. Không sửa phần khác của STATE.
- Không sửa `AGENTS.md`, `roles/office/MAIN.md` (ngoài nội dung đã có), file trong `working/`, `RUN*.json`. Không đọc `.agent/private/`, `oracle.json`, `oracle_calc.py`.
- Trả lời operator: hai mã commit, kết quả push, kết quả từng lệnh test, quyết định về dòng 907, danh sách mọi file đã sửa, phần chưa làm hoặc lệch, và khối "Khai báo thực hiện" theo `AGENTS.md`.
