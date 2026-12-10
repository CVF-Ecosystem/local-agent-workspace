# Brief Codex: bỏ quét sâu `working/` khi kiểm gói, và tiếp K3

**10/12/2026 · Claude điều phối · BRIEF r1.** Owner tích hợp: Codex. Reviewer: Opus, do Claude gọi sau khi Codex nộp, vì đây là cổng phát hành.

## 1. Đối chiếu mốc (quy tắc 10)

| Mốc | Đã đạt có bằng chứng | Lần giao này đóng | Còn lại sau lần giao |
|---|---|---|---|
| 4.4, hồi quy V2 | Nguyên nhân 4 lỗi `test_adopt_*` đã xác định (`roadmap/KET_QUA_CODEX_K3_CHUAN_BI_VA_ADOPT_2026-12-10.md` §3): `check_package._walk(ROOT)` duyệt 47.597 file dưới `working/`, và `tests/test_workflows.py:66` chép cả `working/` | Sửa hai chỗ đó; chạy lại `test_workflows.py` và các test của `check_package` | Review Opus; chạy đủ bộ hồi quy 5 file của V2 (Claude, khi máy rảnh) |
| 4.3, K3 trên sổ thật | Bước 1–3 của brief K3 chuẩn bị | Bước 4–6 của `BRIEF_CODEX_K3_CHUAN_BI_LO_THAT_VA_ADOPT_2026-12-10.md` cho lô nào đã có dòng "ĐÃ CÔNG BỐ" | Như brief đó |

## 2. Việc A: sửa quét `working/`

1. **Liệt kê nơi gọi.** Liệt kê mọi nơi gọi `_walk`, `all_files`, `delivery_selection`, `delivery_problems`, `private_files` (trong `tools/` và `tests/`). Với từng nơi, ghi nó quét gốc LAW hay quét project của người dùng.
2. **Sửa.** Gốc LAW không đệ quy vào thư mục con của `working/`, chỉ giữ file nằm trực tiếp ở `working/` (đang có `working/README.md`). Nếu `_walk` cũng được dùng cho project người dùng hoặc thư mục khác, không đổi hành vi ở đó: chặn theo đúng gốc, ví dụ như cách `ROOT_ONLY_SKIP` làm ở cấp gốc.
3. **Bằng chứng không đổi bản phát hành.** Chạy trước và sau khi sửa, trên cây chính và trên checkout `working/codex-r2-k3/source`. So các thứ sau phải giống hệt:
   - danh sách `delivery_selection()`;
   - danh sách file trong MANIFEST mà `check_package` sẽ ghi. Chỉ tính toán, không chạy `--write-manifest`;
   - kết quả `delivery_problems()`.

   Khác ở bất kỳ file nào thì DỪNG và báo.
4. **`tests/test_workflows.py:66`.** `package()` không chép thư mục con của `working/`, chỉ giữ `working/README.md`.
5. **Test mới.** Thêm test: tạo nhiều file trong một thư mục con của `working/` trên bản sao gói, kiểm `delivery_selection()` không đổi, và `_walk` không đi vào đó. Nếu được, thêm cả kiểm số file đã duyệt.
6. **Kiểm.**
   - `python -X utf8 -B -m pytest tests/test_workflows.py -q -p no:cacheprovider`;
   - các file test có gọi `check_package` (tìm bằng grep);
   - `git diff --check`;
   - `python tools/check_package.py --check-eol` trên file đã sửa.

   Ghi thời gian của 4 test `test_adopt_*` trước và sau khi sửa.
7. **Giới hạn.** Không sửa `tools/check_output.py`, `tests/test_word_output.py`, `MANIFEST.sha256`. Không commit.

## 3. Việc B: tiếp K3 bước 4–6

Theo `roadmap/BRIEF_CODEX_K3_CHUAN_BI_LO_THAT_VA_ADOPT_2026-12-10.md`, chạy cho lô nào đã có dòng "ĐÃ CÔNG BỐ" trong `working/k2-attach-20261209/RESULT.md`. Luôn chạy xem trước với `python -X utf8 -B` trên bản sao project.

## 4. Nộp

- Việc A: `roadmap/KET_QUA_CODEX_SUA_QUET_WORKING_2026-12-10.md`, gồm danh sách nơi gọi, diff tóm tắt, bằng chứng bản phát hành không đổi, kết quả test và thời gian, phần chưa kiểm, khối "Khai báo thực hiện".
- Việc B: cập nhật `roadmap/KET_QUA_CODEX_K3_CHUAN_BI_VA_ADOPT_2026-12-10.md` thành bản đủ khi xong bước 4–6. Nếu còn lô chưa công bố thì ghi rõ lô nào.
- Tiến độ: ghi vào `working/codex-k3-lo-that/RESULT.md`.
- Không gọi API trả phí. Không ghi vào Dung_SATESCO, `G:\` hay DB ttport.
