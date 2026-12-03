Verdict: REVIEWED_PASS_LIMITED
Đếm: chặn 0 / cần sửa 0 / nên sửa 1 (Reviewer đã sửa) / quan sát 3

# Review độc lập bản sửa `library.py sync` theo brief SUA_LIBRARY_SYNC_4_3 (mốc 4.3) — 03/12/2026

**Reviewer:** Claude (Main, model `claude-opus-5-5`; effort của phiên không tự xác minh). Operator giao ngày 03/12: "Đồng ý, làm review 4.3 trước".

**Độc lập:** code do Codex viết (commit `5af0c08`); Reviewer không tham gia thi công. Brief §4 ghi "Claude Main gọi Opus 5.5 Medium"; lần này Main tự review trong phiên thay vì gọi một phiên Reviewer riêng. Đây là giới hạn về tách vai, không phải về tác giả code.

**Phạm vi:** commit `5af0c08` "Bind library sync writes to the reviewed plan", đối chiếu brief `roadmap/BRIEF_CODEX_SUA_LIBRARY_SYNC_4_3_2026-12-01.md` (P1–P4, Q3, O1) và biên bản R26 `working/office41b-run26-20261201/REVIEW.md`. Dữ liệu giả, project thử mới ngoài kho. Không đánh giá nội dung hay hiệu lực pháp lý.

## Kết luận theo điểm của brief

| Mã | Kết luận | Căn cứ code | Tái hiện của Reviewer |
|---|---|---|---|
| P1 | Đạt | Preview CLI trả `plan_token` = SHA-256 của `preview_binding` (sổ, nguồn, phạm vi) cộng danh sách thao tác (`library_sync.sync_plan_token`). `sync --apply --expect-plan TOKEN` kiểm cấu trúc token (`check_plan_token`), rồi so lại dưới khóa trong `locked_commit` (`compare_expected_preview`) trước mọi Transaction. `PreviewMismatch` là lớp con của `SyncError` nên CLI dừng có thông báo, không traceback. Giữ `--apply` không token cho tương thích, kèm cảnh báo stderr và `preview_bound=false`; chọn cách ít phá người dùng như brief cho phép. | Token 64 hex. Sửa nguồn sau preview rồi apply bằng token cũ: exit 1, bytes sổ không đổi. Preview lại rồi apply bằng token mới: exit 0, sổ đổi. `--expect-plan` thiếu giá trị: exit 1, không traceback. `--expect-plan` không kèm `--apply`: exit 1. `--apply` không token: exit 0, có cảnh báo stderr. |
| P2 | Đạt | `sources()` bọc `stat`/`digest`/`stat` trong `try`, `OSError` thành `SyncError` nêu đường dẫn tương đối và "chưa ghi gì". Fail-closed: một nguồn khóa chặn cả lượt sync, không đánh dấu MISSING. | Không tái hiện khóa thật; dựa test của Codex và đọc code. |
| P3 | Đạt trong phạm vi brief | Dòng mới có SHA bằng SHA chuỗi rỗng thì để trống "Có toàn văn"; `empty_sources` có trong preview và JSON; `check --content-audit` cảnh báo nguồn 0 byte. | `EMPTY-01.md` 0 byte: preview liệt kê; sau apply `find --json` trả `fulltext: false`; content-audit có cảnh báo. Xem quan sát O1. |
| P4 | Đạt ở CLI; **nên sửa ở bảng điều khiển, Reviewer đã sửa** | CLI: preview có ứng viên thì next_action nêu `--rename` trước và cảnh báo apply thường sẽ cấp ID mới; sau apply xóa ứng viên khỏi output. README ghi đường khôi phục bằng tên thứ ba. Bảng điều khiển (`tools/app.py` `library_sync_action`) sau khi ghi vẫn đưa ứng viên tính trước khi ghi vào envelope và in các dòng `--rename "…"` đã vô hiệu qua `library.sync_lines`. | Trước sửa: apply qua `app.library_sync_action` có `'--rename'` trong output và 1 ứng viên trong envelope. Sau sửa: không có `--rename`, ứng viên rỗng. |
| Q3 | Đạt | `stats` dùng `has_fulltext` chung với `find` (khai "Có" và file tồn tại). | `stats` đếm 2 dòng chưa có toàn văn (file rỗng mới và dòng MISSING), khớp `find`. |
| O1 | Đạt | `sync -h/--help` in cú pháp, exit 0, trước khi phân tích tham số. | `sync --help` exit 0. |

## Phần Reviewer tự sửa (nên sửa, trong phạm vi P4)

- `tools/app.py` `library_sync_action`: khi `apply`, đặt `result = dict(result, candidates=[])` trước khi dựng envelope và chữ in ra, cùng cách CLI đã làm. Ba dòng (hai dòng chú thích VI/EN và một dòng code). Không đổi hành vi xem trước, không đổi writer hay sổ.
- `tests/test_panel.py` `LibrarySyncApi.test_apply_does_not_echo_rename_candidates_that_the_write_made_void`: ghi lần đầu, đổi tên `a.txt` thành `b.txt`, preview có 1 ứng viên, apply qua bảng điều khiển, kiểm envelope không còn ứng viên và output không có `--rename`.
- Kiểm: test mới hỏng trên `tools/app.py` của HEAD (FAILED, failures=1) và đạt với bản sửa; `tests.test_panel.LibrarySyncApi` 9 test OK; `check_package.py --release` exit 0 (1 cảnh báo CRLF có sẵn ở `tools/source_response.py`); script tái hiện trên project mới cho kết quả như bảng trên.

## Quan sát (không chặn, không sửa)

- **O1 — dòng đã có mà nguồn bị cắt còn 0 byte vẫn giữ "Có toàn văn".** Brief P3 chỉ nói dòng mới. Tái hiện: `A-02.md` đã có trong sổ, ghi đè thành 0 byte, `sync --apply` theo token: `find A-02` vẫn in "Toàn văn: references/source-documents/A-02.md"; chỉ `check --content-audit` cảnh báo. Rủi ro giống P3 gốc (agent có thể "mở file, trích nguyên văn" từ file rỗng), nhưng hiếm hơn. Nếu muốn đóng, `has_fulltext` có thể đòi kích thước lớn hơn 0; cần tách giao việc vì đổi nghĩa cột hiển thị.
- **O2 — bảng điều khiển không có cảnh báo "đổi tên trước, ghi thường sẽ cấp ID mới" như CLI.** Bảng điều khiển không làm được `--rename`, nên người dùng phải sang CLI. Output preview vẫn in ứng viên và lệnh `--rename`, nên không dẫn vào bẫy im lặng.
- **O3 — tách vai review.** Xem mục "Độc lập" ở đầu.

## Lệnh và exit (Reviewer)

- `python -X utf8 -B -m unittest discover -s tests -p 'test_library_*.py'` → OK, 154 test, 3 skip (symlink trên Windows), 246 giây.
- `python -X utf8 -B tools/new_project.py --name REV43 --dest <scratchpad>\review43\proj --lang vi --apply` → 0 (thư mục đích tạo trước).
- Script tái hiện `repro43.py` ở scratchpad phiên (ngoài kho), chạy hai lần trên hai project mới (`proj`, `proj2`); kết quả như bảng.
- Test mới trên HEAD `tools/app.py` → FAILED; trên bản sửa → OK. `tests.test_panel.LibrarySyncApi` → OK, 9 test.
- `python -X utf8 -B tools/check_package.py --release` → exit 0.

## Chưa kiểm

- Không chạy toàn bộ suite (CI sẽ chạy khi push). Không khóa file thật cho P2. Không kiểm kill giữa lúc ghi, hai process đồng thời, Excel đang mở sổ, x14, symlink file thật, ACL từ chối đọc, `--lang en`, giao diện bảng điều khiển trên trình duyệt.

## Mốc 4.3 sau review

Brief SUA_LIBRARY_SYNC_4_3 đóng: P1–P4, Q3, O1 đạt (P4 ở bảng điều khiển sau sửa của Reviewer). **Mốc 4.3 vẫn mở:** Q1/Q2/Q4; O1 ở trên; Excel thật đang mở sổ; symlink file thật; ACL; UI53/bảng điều khiển trên trình duyệt; nguồn ngoài local (P2 INACTIVE, D1–D5 hoãn); bao phủ EN ngoài help/audit; toàn bộ bảo toàn, quyền và phục hồi theo §4.3 roadmap. Không hàng nào của roadmap đổi trạng thái chỉ vì review này.
