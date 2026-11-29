# Brief cho Codex: dọn sạch phần còn lại của 4.5 mà bảo trì làm được (29/11/2026)

**Người giao:** Claude (Main, orchestrator), theo lệnh operator ngày 29/11/2026: "giao codex xử lý tất cả cho sạch".

**Owner:** Codex là owner tích hợp duy nhất khi operator giao, chỉ trong phạm vi dưới đây.

**Trạng thái:** BRIEF r1 / READY_TO_ASSIGN.

## 1. Mốc và đối chiếu (AGENTS quy tắc 10)

- **Mốc:** 4.5 (roadmap `ROADMAP_VAN_PHONG_NGHIEP_VU.md` §4.5): candidate từ CI xanh đạt ZIP, clone sạch, tạo mới VI/EN, adopt/upgrade/downgrade/recovery theo T39, mở APP, tài liệu khớp thực tế.
- **Đã đạt, có bằng chứng:**
  - Candidate `54e94a9` (HANDOFF `KIEM_CANDIDATE_4_5`, review độc lập): ZIP 5/5, clone sạch 1.837 ca OK, tạo mới VI/EN, adopt, từ chối hạ cấp, resume/rollback cùng baseline.
  - `860c668` (HANDOFF `DUONG_NANG_CVF_MACHINE`, review độc lập ĐẠT CÓ GIỚI HẠN): mở đường nâng rc1/rc2/rc4/rc5. Nâng thật trên cây bản giao tạm, CI `46275255325` xanh 5/5.
- **Lần giao này đóng (mọi phần bảo trì làm được):**
  - A. ba điểm "Nên sửa" của review `DUONG_NANG_CVF_MACHINE`;
  - B. một candidate mới từ CI chứa A;
  - C. kiểm lại phần dùng bản giao trên chính ZIP đó, gồm nâng thật từ rc4 và rc5;
  - D. tài liệu khớp candidate mới.
- **Không thuộc Codex, còn lại kể cả khi đạt:**
  - review độc lập lần giao này (Claude Main gọi);
  - luồng 4.1–4.2 trên bản đóng gói (phụ thuộc 4.1b và 4.2 chưa đạt);
  - phản hồi người dùng 4.6;
  - artifact54 (`BLOCKED_CAUSE`, không chạy lại);
  - quyền phát hành, tag, publish (operator);
  - license thật các thành phần khác của repo sharkrebel và hai skill của Nguyễn Duy Tùng (operator bổ sung nếu biết).
- Xong brief này chưa có nghĩa đạt mốc 4.5.

## 2. Trạng thái phải kiểm trước khi làm

- `git fetch`; `git status --short` sạch; HEAD trùng `origin/main` (từ `01e703d` trở lên).
- `git ls-files -v .agent/SKILL_INDEX.md` in `S`. Giữ cờ, không commit sổ live.
- Đọc mục review `DUONG_NANG_CVF_MACHINE` ở đầu `.agent/HANDOFF.md`.
- Giữ LF; Python chạy `python -X utf8 -B` (không `-I`). Clone Windows cần `git -c core.longpaths=true`.

## 3. Việc

**A. Ba điểm nên sửa (mã và tài liệu, một commit).**

1. **Bẫy cho bản phát hành sau** (`tools/check_package.py`, điều kiện `incoming not in CVF_RELEASE_MACHINE_HASHES`, khoảng dòng 608):
   - Nếu một bản sau có file máy trùng một bộ đã ghim, đường nâng hợp lệ (ví dụ rc4 lên bản đó) lại bị chặn. RELEASING chưa có bước "ghi thêm bộ hash của bản vừa giao".
   - Chọn cách sửa và ghi lý do trong HANDOFF. Cách được Reviewer đề xuất:
     - đổi điều kiện thành `before != incoming` (gói nguồn đã qua `source_package_problems`);
     - hoặc giữ điều kiện và ghi bất biến vào comment cạnh hằng số cùng RELEASING VI/EN §3 hoặc §5.
   - Dù chọn cách nào, RELEASING VI/EN phải có bước: khi phát hành, ghi thêm bộ hash file máy của bản vừa giao, lấy từ ZIP thật.
   - Không được nới. Các đường sau phải vẫn bị chặn và có test: closure trộn, thiếu, thừa, sửa tay, link; adopt; đi ngược từ bộ mới hơn về bộ cũ hơn.
2. **Câu báo đổi file quyền chỉ in stdout** (`tools/upgrade_package.py`, khoảng dòng 389–393):
   - Thêm vào envelope kết quả (`LAST_RESULT`) một finding mức `info` nêu đường dẫn file quyền sẽ thay, kèm câu giữ nguyên profile và grant.
   - Kiểm APP có đọc envelope này không. Nếu trang nâng cấp của APP có hiện findings thì kiểm câu hiện ra. Không hiện thì ghi đúng như vậy, không sửa UI trong lần giao này.
   - Có test cho finding.
3. **`v1&#46;8.0` trong README** (`README.md` khoảng dòng 7, `en/README.md` khoảng dòng 8): viết `v1.8.0` thường (trong backtick nếu cần).
   - Nếu entity được dùng để né một checker, nêu tên checker và chọn cách khác không né kiểm. Ghi lý do.
   - Không đổi mục license.

Kiểm A:
- Test bị ảnh hưởng: `test_upgrade_lifecycle`, `test_release_gate`, `test_package_v3`, `test_current_draft`, cùng test của APP nếu có đổi. Ghi exit code, số ca, thời gian.
- `check_package.py --release` và `build_guides_html.py --check` exit 0.
- Push, theo dõi CI. Một vòng sửa bổ sung tối đa cho lỗi có nguyên nhân rõ.

**B. Candidate mới.**

- Candidate là commit mới nhất trên `origin/main` chứa A, có CI `success` đủ 5/5 job. Ghi SHA và run id.
- Commit sau candidate chỉ đổi `.agent/` hoặc `roadmap/` thì không cần build lại; ghi rõ ZIP không chứa các commit đó.
- `gh run download <run> -D <thư mục tạm ngoài kho>` đủ 5 artifact. Ghi tên, kích thước, SHA-256.
- Kiểm như phần A của `roadmap/BRIEF_CODEX_KIEM_CANDIDATE_4_5_2026-11-29.md`:
  - manifest và báo cáo cổng;
  - so payload 5 ZIP;
  - `check_package.py --verify` và `--release` trên cây giải nén;
  - không có file chỉ thuộc kho nguồn;
  - gói `packs/academic-research/` cùng `LICENSE`/`NOTICE`: chỉ ghi, không gỡ.
- **Clone sạch:**
  - CI 5/5 trên checkout sạch thay cho lượt chạy toàn bộ test trên máy này. Ghi số ca, fail/error và skip theo từng job.
  - Trên clone sạch ở máy này chỉ chạy:
    - `check_package.py --release`;
    - `build_guides_html.py --check`;
    - bốn module ở phần A.
  - Không chạy `build_release.py --rc` ở máy này (cổng hành vi quá hạn 1800 giây).

**C. Dùng bản giao trên ZIP candidate** (Windows, `windows-latest-py3.12`; thêm `py3.8` nếu máy có Python 3.8, không có thì ghi chưa kiểm).

- Đọc `.github/RELEASING.md` §3–§5 và phạm vi T39 trước khi làm.
- Tạo project mới VI và EN từ ZIP bằng đường người dùng.
- **Nâng thật từ rc4 và rc5:**
  - Lấy rc4 qua `gh release download v1.9.0-rc4`; rc5 lấy trong `working/release-closure-20261031/attempt2/artifacts/`. Chỉ đọc cả hai.
  - Dựng project từ ZIP cũ, thêm dữ liệu giả, rồi preview, apply và verify từ ZIP candidate.
  - Kiểm:
    - file người dùng, profile và grant giữ nguyên bytes;
    - preview và envelope nêu file quyền với rc4;
    - 11 file máy khớp bản đến.
  - Thêm rc1 hoặc rc2 nếu còn thời gian; không có thì ghi chưa kiểm.
- **Recovery trên đường rc4:** ngắt bằng điểm thử sẵn có, rồi kiểm resume và rollback; cùng từ chối hạ cấp.
- **Mở APP** trên project mới và trên project vừa nâng: chỉ kiểm khởi động, trang chính, trang "Gói lĩnh vực" và trang nâng cấp nếu có.
- Dùng thư mục tạm ngoài kho và dữ liệu giả.

**D. Tài liệu khớp thực tế.**

- Đối chiếu với candidate mới và kết quả B–C:
  - VERSION, CHANGELOG;
  - support matrix và mục "Bằng chứng candidate CI nội bộ" trong RELEASING VI/EN;
  - README và START_HERE VI/EN.
- Cập nhật bằng chứng candidate sang SHA/run mới. Không đổi số phiên bản, không tạo tag, không đổi câu license.

## 4. Ràng buộc

- **Đổi mã chỉ thuộc A.** Gặp lỗi khác ở B–C thì dừng phần phụ thuộc, ghi bằng chứng và cách tái hiện, đặt `STOPPED_<lý do>` và báo Main. Sửa ngoài A cần lần giao riêng.
- Không nới guard, test, timeout hay checker. Không đổi `ROUTING_POLICY.json`, hợp đồng hay schema `.cvf/`, `release_templates/`, `PROJECT.md`.
- Không tag, không release, không publish, không đổi tags hoặc assets cũ.
- Mỗi phép kiểm hỏng chỉ chạy lại tối đa một lần, khi có lý do cụ thể.
- Không gọi model trả phí, không gọi agent phụ.
- **Không đụng:**
  - `D:\UNG DUNG AI\TOOL AI 2026\LAW-accounting-trial-20261129\`;
  - `working/accounting-native-audit-20261129/`, `working/accounting-host-check-20261129/`;
  - project thật của operator, `Nha tre Maika`.
- **Ghi HANDOFF/STATE:** checkpoint sau mỗi phần A–D (quota có thể dừng phiên). Trước khi ghi: `git pull --ff-only`; gặp mục mới của Main thì giữ nguyên. Push bị từ chối thì `git pull --rebase` chỉ khi không có xung đột; có xung đột thì dừng và báo. Không force.
- Trần khoảng 5 giờ thời gian thực, kể cả chờ CI. Chạm trần thì dừng, ghi phần đã xong và phần còn lại.
- Xóa thư mục tạm của mình; chính sách chặn xóa thì ghi đường dẫn.

## 5. Bàn giao lại

- **`.agent/HANDOFF.md`:** mục mới ở đầu file, `29/11/2026 — HOAN_TAT_4_5 / BRIEF r1 / <trạng thái>`, gồm:
  - cách sửa đã chọn cho A1 và lý do;
  - file đã sửa và kết quả kiểm A;
  - candidate (SHA, run, artifact và hash);
  - kết quả B–D theo từng mục: đạt, lỗi, chưa kiểm, kèm lý do;
  - phần còn lại so với mục 1.
- Trạng thái `DONE_PENDING_REVIEW` (đụng guard nâng cấp, cần review độc lập) hoặc `STOPPED_<lý do>`.
- **`.agent/STATE.md`:** chỉ cập nhật dòng 4.5 và câu đầu "Next milestone".
- Trả lời operator bằng lời thường, kèm khối "Khai báo thực hiện" theo `AGENTS.md`.
