# Brief cho Codex: kiểm candidate từ CI xanh cho mốc 4.5 (29/11/2026)

**Người giao:** Claude (Main, orchestrator), theo lệnh operator ngày 29/11/2026: "giao codex xử phần còn lại đi".

**Owner:** Codex là owner tích hợp duy nhất khi operator giao, chỉ trong phạm vi dưới đây.

**Trạng thái:** BRIEF r1 / READY_TO_ASSIGN.

## 1. Mốc và đối chiếu (AGENTS quy tắc 10)

- **Mốc:** 4.5 (roadmap `ROADMAP_VAN_PHONG_NGHIEP_VU.md` §4.5) và phần kiểm source sạch của 4.0.
- **Đã đạt, có bằng chứng:**
  - CI lần đầu xanh 5/5 job ở `39c6062` (run `46258499422`), có 5 ZIP;
  - review độc lập các sửa Behaviour tests và sửa build 3.8 (HANDOFF, hai mục `SUA_*` ngày 29/11);
  - gói kế toán gắn nhãn ở `ae998ca`, đã review.
- **Lần giao này đóng:** kiểm một candidate cố định từ CI, gồm:
  - ZIP và checksum;
  - toàn bộ test trên clone sạch;
  - tạo mới VI/EN;
  - adopt/upgrade/downgrade/recovery theo phạm vi T39 đã chốt;
  - mở APP;
  - hướng dẫn, VERSION/CHANGELOG và support matrix khớp thực tế.
- **Ngoài phạm vi, còn lại sau lần giao kể cả khi đạt:**
  - quyền phát hành, tag, publish (operator);
  - artifact54 (`BLOCKED_CAUSE`, không chạy lại);
  - luồng 4.1–4.2 trên bản đóng gói (phụ thuộc 4.1b và 4.2 chưa đạt);
  - review độc lập lần giao này (Claude Main gọi);
  - phản hồi người dùng (4.6);
  - đợt thử kế toán (operator và Main đang chạy, xem mục 4).
- Xong brief này chưa có nghĩa đạt mốc 4.5.

## 2. Trạng thái phải kiểm trước khi làm

- `git fetch`; `git status --short` phải sạch; HEAD trùng `origin/main`.
- `git ls-files -v .agent/SKILL_INDEX.md` phải in `S`. Giữ cờ này, không commit sổ live.
- Giữ LF; Python chạy `python -X utf8 -B` (không dùng `-I`). Clone trên Windows cần `git -c core.longpaths=true`.
- **Chọn candidate:**
  - Candidate là commit mới nhất trên `origin/main` có CI `success` đủ 5/5 job, và phải chứa `ae998ca`, vì gói nằm trong bản giao. Ghi SHA và run id.
  - Nếu chưa có commit nào thỏa điều kiện, dừng và báo; không tự mở CI mới chỉ để có run.
  - Commit chỉ đổi `.agent/` hoặc `roadmap/` sau candidate thì không cần build lại. Phải ghi rõ ZIP không chứa các commit đó.

## 3. Việc

**A. ZIP từ CI.**
- `gh run download <run> -D <thư mục tạm ngoài kho>` cho đủ 5 artifact. Ghi tên, kích thước, SHA-256.
- Trong từng ZIP, kiểm:
  - manifest/checksum đi kèm (theo `.github/RELEASING.md` §4);
  - báo cáo cổng: commit, nền tảng, Python, trạng thái từng cổng, skip có lý do.
- So danh sách file và hash nội dung giữa 5 ZIP. Giải thích mọi khác biệt (thời gian, EOL, file theo nền tảng). Khác biệt không giải thích được thì ghi là phát hiện.
- Chạy `check_package.py --release` trên cây giải nén nếu công cụ hỗ trợ. Xác nhận không có file chỉ thuộc kho nguồn (`roadmap/`, `tests/`, `.agent/` live, `working/`).

**B. Clone sạch ở candidate (Windows, máy bảo trì).**
- Chạy `check_package.py --release`, `build_guides_html.py --check`, `unittest discover -s tests -v`.
- Ghi exit code, số ca, fail/error/skip kèm lý do và thời gian. Lần trước bộ này mất khoảng 5.352 giây; chạy nền và checkpoint.
- Không chạy `build_release.py --rc` ở máy này: cổng hành vi quá hạn 1800 giây (đã chẩn đoán, giữ giới hạn). ZIP lấy từ CI.

**C. Dùng bản giao (Windows, ZIP `windows-latest-py3.12`, và `py3.8` nếu có Python 3.8; không có thì ghi chưa kiểm).**
- Đọc `.github/RELEASING.md` §3–§5 và phạm vi T39 trong roadmap trước khi làm.
- Tạo project mới VI và EN từ ZIP bằng đường người dùng (`SETUP`/`new_project.py`).
- Adopt/upgrade từ bản giao cũ gần nhất còn giữ (`working/release-closure-20261031/attempt2/artifacts/`, rc5) lên candidate. Kiểm file người dùng giữ nguyên bytes, hướng dẫn quay lại, downgrade/recovery theo T39.
- Mở APP trên project mới, chỉ kiểm khởi động, trang chính và trang "Gói lĩnh vực".
- Dùng thư mục tạm ngoài kho và dữ liệu giả. Không đụng project thật của operator, `D:\UNG DUNG AI\TOOL AI 2026\LAW-accounting-trial-20261129\` hay `Nha tre Maika`.

**D. Tài liệu khớp thực tế.**
- Đối chiếu VERSION, CHANGELOG, support matrix (`.github/RELEASING.md` §1), README/START_HERE VI/EN với candidate và kết quả A–C.
- Lệch rõ ràng: sửa hẹp trong commit riêng, ghi để review. Không đổi số phiên bản, không tạo tag.

## 4. Ràng buộc

- Không tag, không tạo release, không publish, không đổi tags/assets cũ.
- Không sửa mã sản phẩm. Phát hiện lỗi thì dừng phần phụ thuộc, ghi bằng chứng và cách tái hiện, báo Main. Sửa mã cần lần giao riêng.
- Không nới test hay timeout, không chạy lại mù. Mỗi phép kiểm hỏng: tối đa một lần chạy lại khi có lý do cụ thể (ví dụ lỗi mạng khi tải).
- Không gọi model trả phí, không gọi agent phụ.
- **Đợt thử kế toán đang chạy song song:** Main ghi `working/accounting-native-audit-20261129/` và có thể commit HANDOFF/STATE.
  - Không sửa thư mục `working/accounting-native-audit-20261129/` và `working/accounting-host-check-20261129/`.
  - Chỉ ghi HANDOFF/STATE một lần ở cuối. Trước khi ghi, `git pull --ff-only`; gặp mục mới của Main thì giữ nguyên.
  - Push bị từ chối: `git pull --rebase` chỉ khi không có xung đột; có xung đột thì dừng và báo. Không force.
- Trần: khoảng 4 giờ thời gian thực, gồm cả lượt chạy bộ test dài. Chạm trần thì dừng, ghi phần đã xong và phần chưa làm.
- Xóa thư mục tạm của mình; chính sách chặn xóa thì ghi đường dẫn.

## 5. Bàn giao lại

- **`.agent/HANDOFF.md`:** mục mới ở đầu file, `29/11/2026 — KIEM_CANDIDATE_4_5 / BRIEF r1 / <trạng thái>`, gồm:
  - candidate (SHA, run, artifact và hash);
  - kết quả A–D theo từng mục: đạt, lỗi, chưa kiểm, kèm lý do;
  - phát hiện kèm bằng chứng;
  - file đã sửa;
  - phần còn lại so với mục 1.
- Trạng thái `DONE_PENDING_REVIEW` hoặc `STOPPED_<lý do>`.
- **`.agent/STATE.md`:** chỉ cập nhật dòng 4.5 và một câu ở "Next milestone".
- Trả lời operator bằng lời thường, kèm khối "Khai báo thực hiện" theo `AGENTS.md`.

## 6. Bổ sung 29/11/2026 (operator đồng ý) — chỉ thêm, không đổi mục 1–5

- Trong phần A, kiểm thêm: ZIP candidate có chứa `packs/academic-research/` không (gói CC BY-NC 4.0, ứng viên `REVIEW/DEFER`, nhánh học thuật đang PAUSED). Nếu có, ghi đúng đường dẫn, kèm việc `LICENSE`/`NOTICE` của gói có đi cùng không và hash `pack.json`. Đối chiếu với các câu về license trong README/RELEASING/CHANGELOG (phần D).
- Chỉ báo phát hiện. Không gỡ gói khỏi bản giao, không đổi build hay danh mục phát hành. Quyết định có cho gói CC BY-NC đi kèm bản phát hành thuộc operator.
