# Brief cho Codex: sửa hai lỗi chặn CI ở bước Package check (28/11/2026)

**Người giao:** Claude (Main, orchestrator), theo lệnh operator ngày 28/11/2026 ("đồng ý" thứ tự: sửa CI trước). Căn cứ: góp ý audit của web agent `LAW_PAPER_ORCHESTRA_AUDIT_20261128.md` mục 2.4 (operator dán trong hội thoại, không nằm trong repo). Main đã kiểm lại trên máy: cả hai lỗi còn ở HEAD `32a984b`, CI run của `32a984b` vẫn failure.

**Owner:** Codex là owner tích hợp duy nhất của lần giao này, chỉ trong phạm vi dưới đây.

**Trạng thái:** BRIEF r1 / ACTIVE. Operator đổi hoặc thu hồi thì dừng. Đọc lại file này ngay trước khi commit; trạng thái đổi thì dừng và báo.

## 1. Mốc và đối chiếu (AGENTS quy tắc 10)

- Mốc sản phẩm: **4.0** (khôi phục kiểm source sạch; `roadmap/CATALOG_CAU_TRUC_VA_TIEN_DO.md` dòng 4.0 ghi "Clean-clone PACK target/source/CI/gate còn thiếu"). Liên quan 4.5 (gate phát hành).
- Lần giao này đóng: hai lỗi làm bước `Package check (release)` của CI thất bại trên clean clone; sau đó các bước sau của CI được chạy lần đầu kể từ khi bị chặn.
- Lần giao này **không** đóng: toàn 4.0 (gate, clean-clone PACK target, artifact54), 4.5; mọi lỗi mới lộ ra ở các bước CI sau (behaviour tests, build) chỉ được báo, không sửa trong brief này.
- Không đổi checker để dễ đạt. Không xóa hay gỡ gói đã cài ở máy bảo trì. Không gọi model trả phí, không gọi agent phụ.

## 2. Trạng thái phải kiểm trước khi làm

- HEAD và `origin/main` là `32a984b`; `git status --short` chỉ có file này (`?? roadmap/BRIEF_CODEX_SUA_CI_PACKAGE_CHECK_2026-11-28.md`) và các thay đổi checkpoint của Claude ở `.agent/HANDOFF.md`, `.agent/STATE.md` (nếu có). Lệch khác thì dừng và báo.
- `git ls-files -v .agent/SKILL_INDEX.md` hiện in `H` (không có cờ skip-worktree/assume-unchanged).
- Lỗi tái hiện (log CI run `46104317749`, cùng loại ở run của `32a984b`):
  ```text
  .agent/SKILL_INDEX.md: law-academic-research trỏ tới file không có
  (skills/local/packs/academic-research/skills/law-academic-research/SKILL.md).
  Song ngữ: PROJECT.md có 8 mục "##", en/PROJECT.md có 7.
  ```
- Giữ LF; Python chạy `python -X utf8 -B` (không `-I`).

## 3. Lỗi 1: dòng PACK trong SKILL_INDEX đã commit

**Nguyên nhân (Main đã kiểm):**
- `.agent/SKILL_INDEX.md` vừa là sổ skill live của máy bảo trì, vừa là file nguồn được commit.
- Máy bảo trì đã cài gói `academic-research` vào `skills/local/packs/`. Đường dẫn này bị loại khỏi Git bởi `.git/info/exclude` (`/skills/local/packs/`), nên clean clone không có file.
- Trước đây W40 đã sửa đúng bằng cách bỏ một dòng PACK ở bản staged (HANDOFF mục W40, blob `c71ce0ef4246950eec7c19453a87224d02839985`). Checkpoint `27def91` sau đó commit lại sổ live có dòng PACK, nên lỗi quay lại.
- `tools/check_package.py` dòng 874–889: dòng PACK phải trỏ tới file có thật; mẫu sạch không được có dòng PACK. Checker đúng, không sửa.

**Cách sửa (bảo toàn sổ live):**
1. Đọc `tools/pack.py` và `tools/check_package.py` để xác nhận: bản source commit không cần dòng PACK; dòng PACK là trạng thái cài cục bộ. Nếu thấy code, test hay tài liệu nào **cần** dòng PACK có trong bản commit, dừng và báo.
2. Ghi vào Git index một bản `.agent/SKILL_INDEX.md` giống hệt HEAD, chỉ bỏ đúng một dòng `| law-academic-research | LOCAL | PACK | … |`. Làm bằng `git hash-object -w` + `git update-index --cacheinfo` (hoặc tương đương), **không sửa file trên đĩa**. Kiểm: blob mới so với HEAD chỉ khác đúng một dòng.
3. Đặt `git update-index --skip-worktree .agent/SKILL_INDEX.md` để các commit sau không đưa lại dòng PACK từ sổ live. Ghi rõ trong HANDOFF (mục 6): khi cần commit thay đổi thật của SKILL_INDEX, phải bỏ cờ, áp thay đổi lên bản không có dòng PACK, rồi đặt lại cờ.
4. Kiểm sau: file trên đĩa vẫn đúng SHA256 trước khi làm (ghi giá trị trước/sau); `python -X utf8 -B tools/pack.py list` vẫn thấy gói `academic-research` đã cài như trước (ghi output trước và sau).

## 4. Lỗi 2: PROJECT.md song ngữ lệch một mục

**Nguyên nhân:** `PROJECT.md` có mục `## Quyết định operator về sửa lỗi khi bảo trì LAW — 04/11/2026` (kèm tiểu mục `### Đích sản phẩm LAW do operator chốt lại — 06/11/2026`), thêm ở `27def91`; `en/PROJECT.md` chưa có bản tương ứng. Checker so số mục `##` (`tools/check_package.py` cặp `PAIRS`).

**Cách sửa:** thêm vào cuối `en/PROJECT.md` bản tiếng Anh của đúng mục đó (cả tiểu mục `###`), dịch sát nghĩa, không thêm, không bớt, không đổi quyết định. Giữ nguyên `PROJECT.md`. Không sửa `release_templates/` (bản phát hành dùng mẫu riêng; nếu checker báo cần đồng bộ mẫu thì dừng và báo). Kiểm: số mục `##` hai file bằng nhau; nếu checker có kiểm khác cho cặp này (độ dài, tiêu đề), chạy và ghi kết quả.

## 5. Kiểm như CI, trên clean clone

Sau khi sửa (trước commit), tạo một clean worktree tạm ngoài thư mục project từ index hiện tại (ví dụ commit tạm trên nhánh tạm rồi `git worktree add <thư mục tạm> <nhánh>`, hoặc `git clone` từ repo local sau khi commit trên nhánh tạm). Trong clean worktree đó chạy đúng các bước của `.github/workflows/ci.yml`:

1. `python tools/check_package.py --release`
2. `python tools/build_guides_html.py --check`
3. `python -B -m unittest discover -s tests -v`
4. `python tools/build_release.py --rc 0 --out <thư mục tạm khác>`

Ghi exit code và tóm tắt kết quả từng bước. Bước 1 phải đạt. Các bước 2–4 có lỗi thì **không sửa** trong brief này: ghi đúng lỗi (tên test, thông báo) vào báo cáo, vẫn commit phần sửa bước 1 nếu bước 1 đạt. Xóa worktree, nhánh và thư mục tạm sau khi xong (chỉ những gì chính Codex tạo).

## 6. Commit, push và theo dõi CI

- Một commit gồm: blob SKILL_INDEX mới (từ index), `en/PROJECT.md`, chính brief này, `.agent/HANDOFF.md`, `.agent/STATE.md`. Không đưa file nào khác. Commit message nêu: nguyên nhân hai lỗi, cách giữ sổ live (skip-worktree), kết quả clean-clone.
- Push lên `origin main`. Bị từ chối thì không force; dừng và báo.
- Theo dõi CI của commit mới (`gh run list`, `gh run view`). Ghi kết luận từng job matrix và bước đầu tiên thất bại (nếu có). Không rerun mù.

## 7. Bàn giao lại

- `.agent/HANDOFF.md`: thêm mục mới ở đầu file, tiêu đề `28/11/2026 — SUA_CI_PACKAGE_CHECK / BRIEF r1 / <trạng thái>`, gồm: mã commit, SHA256 SKILL_INDEX trên đĩa trước/sau (phải bằng nhau), blob SKILL_INDEX trong commit, cờ skip-worktree và cách commit thay đổi SKILL_INDEX về sau, kết quả bốn bước clean-clone, kết quả CI từng job, lỗi mới lộ ra (nếu có).
- `.agent/STATE.md`: mục "Next milestone", thêm một câu đầu đoạn: CI package check đã sửa (mã commit), kết quả CI, lỗi còn lại nếu có. Mục "Open items" dòng 4.5: nếu CI xanh hoặc lộ lỗi mới, cập nhật đúng câu về CI. Không sửa phần khác.
- Không sửa `AGENTS.md`, `PROJECT.md`, `tools/`, `tests/`, roadmap, catalog, `working/`. Không đọc `.agent/private/`.
- Trả lời operator: mã commit, kết quả push, bốn bước clean-clone, CI từng job, cách giữ sổ live, phần chưa làm hoặc lệch, và khối "Khai báo thực hiện" theo `AGENTS.md`.
