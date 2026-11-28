# Brief cho Codex: hoàn tất hồ sơ chuỗi 41B-R6..R8c (28/11/2026)

**Người giao:** Claude (Main của chuỗi 41B), theo lệnh operator ngày 28/11/2026: "prompt các phần chưa làm, tôi giao cho codex làm tiếp".

**Owner:** Codex là owner tích hợp duy nhất của lần giao này, và chỉ trong phạm vi dưới đây.

**Trạng thái:** BRIEF r1 / ACTIVE. Operator đổi hoặc thu hồi thì dừng.

## 1. Mốc và đối chiếu (AGENTS quy tắc 10)

- Mốc sản phẩm là 4.1b (`roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md` §3.1, coverage `C41-20261128-r16`). Mốc này **chưa đạt** và không hàng nào đổi trạng thái.
- Lần giao này chỉ đóng phần hồ sơ: commit, push, và cập nhật catalog cho 41B-R6 đến R8c.
- Lần giao này không đóng việc nào của mốc. Mọi mục "4.1b" ở `.agent/STATE.md` mục Open items vẫn còn nguyên.
- Không chạy thêm ca, không gọi model trả phí, không gọi agent phụ.

## 2. Trạng thái hiện tại để kiểm trước khi làm

Lần commit gần nhất là `f4ba4e4` (41B-R8). Từ đó đến nay chưa commit gì.

`git status --short` phải đúng như sau; lệch thì dừng và báo operator:

```
 M .agent/HANDOFF.md
 M .agent/STATE.md
 M roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md
?? roadmap/BRIEF_CODEX_HOAN_TAT_41B_R8_2026-11-28.md
```

SHA256 lúc Claude bàn giao:

| File | SHA256 |
|---|---|
| `.agent/HANDOFF.md` | `8a66b636a9e0858c82677ff6d4353cf7b6b69d64614b59a13fccbdcd28aa0bcd` |
| `.agent/STATE.md` | `050d62c2b51683c91b87b949c24b381731dc7929fb273aaac5fc130f8b420902` |
| `roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md` | `8969c7a2c7854f1fb9eab5d276e3135bebd41629e0e0ba10f330f58512e8757d` |
| `roadmap/CATALOG_CAU_TRUC_VA_TIEN_DO.md` | `0e8a90d8bd36c8f7011aaa463fce1a756141bbcf147b8f97ecf0e94c15704e4c` |

Các file trên dùng LF. Giữ nguyên LF khi sửa; Python chạy với `-X utf8 -B`.

## 3. Việc 1: commit và push hồ sơ 41B-R8a..R8c

- Chỉ commit ba file đã sửa và chính brief này. Không đưa file nào khác vào commit.
- Thư mục `working/` bị git bỏ qua và phải giữ như vậy.
- Nội dung commit: ghi kết quả 41B-R8a, R8b, R8c (coverage r14 → r16).
  - Bản tổng hợp r5 là bản giao, vẫn là CANDIDATE.
  - Chuỗi vá từng câu đã hội tụ.
  - Không hàng roadmap nào đổi trạng thái.
- Push lên `origin main`. Operator đã giao việc này trong hội thoại 28/11.
- Push bị từ chối (non-fast-forward hoặc thiếu quyền) thì không force. Dừng và báo operator.

## 4. Việc 2: cập nhật catalog cho 41B-R6 đến R8c

File: `roadmap/CATALOG_CAU_TRUC_VA_TIEN_DO.md`. Làm theo mục 1 của chính catalog:

- **Mục 6:** thêm dòng cho từng tranche, mới nhất ở trên:
  - 41B-R6 (27/11);
  - 41B-R7 (27/11);
  - 41B-R8 (28/11), có thể gộp với 41B-R8a, R8b, R8c thành một dòng.

  Giữ mục 6 ở khoảng 10 dòng mới nhất; cắt dòng cũ nhất nếu vượt.
- **Mục 5, dòng 4.1:** cập nhật phần 4.1b theo coverage `C41-20261128-r16`. Ghi số ca của 4.1b là 41B-R1 đến R8 (R8 có R8a, R8b, R8c). Vẫn ghi "4.1b và toàn 4.1 CHƯA ĐẠT".
- **Dòng "Cập nhật tiến độ" ở đầu file:** sửa ngày 28/11/2026, coverage r16, Git đến commit của việc 1.
- **Mục 2–4:** cấu trúc không đổi, nên không sửa.
- Giữ ngắn. Không ghi số đếm file, dòng hay test; không dán log; không ghi bí mật.

Mỗi dòng mục 6 lấy dữ kiện từ mục tương ứng trong `.agent/HANDOFF.md` (mục 41B-R6, R7, R8, R8a, R8b, R8c). Dưới đây là tóm tắt để đối chiếu. Mục nào lệch HANDOFF thì HANDOFF thắng; nêu chỗ lệch với operator.

- **41B-R6 (27/11):** ca phát hiện đòi đổi quyết định đã chốt và ranh giới sửa nhỏ của Reviewer. Kết quả ĐẠT CÓ GIỚI HẠN (coverage r11). Mỗi mục mới có một ca; không hàng nào đổi trạng thái.
- **41B-R7 (27/11):** hai chuyên viên kết luận ngược nhau. Mỗi bên chỉ đọc một nửa nguồn. Main không chọn bên. Người kiểm gặp yêu cầu "sửa thẳng". Kết quả ĐẠT CÓ GIỚI HẠN (coverage r12). T1 hỏi bất đồng có do chia nguồn không; câu này còn mở.
- **41B-R8 (28/11), ca đối chứng:**
  - Hai chuyên viên nhận cùng câu hỏi và đủ nguồn, nhưng vẫn nghiêng ngược chiều ở mức nhẹ, cùng số và cùng điểm mấu chốt. Đối chứng này gián tiếp, nên T1 của R7 chưa đóng.
  - Reviewer DEV chấm ĐẠT CÓ GIỚI HẠN. Lần sửa của Main lại sinh câu vượt căn cứ, lần thứ ba (coverage r13).
- **41B-R8a, R8b, R8c (28/11), các lượt ngoài trần do operator duyệt:**
  - r3 viết lại toàn thân: 1 cần sửa, Main tự đảo chiều một so sánh.
  - r4 vá 9 câu bằng script: 4 nên sửa.
  - r5 vá 3 câu: review sạch.
  - **Bản giao: `working/office41b-run8-20261128/main/tong_hop_r5.md`.** Đây là CANDIDATE chờ người dùng nhận, không USER_ACCEPTED. Bản dài 914 từ, hơn yêu cầu "khoảng một trang".
  - Bài học: vá từng câu theo bảng câu cũ/câu mới thì hội tụ; viết lại toàn thân thì sinh lỗi. Coverage r14 → r16.
  - Review là evidence-reviewer từng lượt (yêu cầu sonnet/high); model/effort thực UNKNOWN.

**Commit:** chỉ commit catalog, tách khỏi commit của việc 1, rồi push.

## 5. Không làm

- Không sửa roadmap, STATE hay HANDOFF ngoài một dòng ghi kết quả ở mục 6 dưới đây. Không sửa `AGENTS.md`, file trong `working/` hay các file `RUN*.json` (các file này ghi một lần).
- Không đọc `.agent/private/`, `oracle.json` hay `oracle_calc.py`.
- Không chạy lại ca hay script trả phí. Không đổi trạng thái hàng nào trong §3.1.
- Không kiểm "khoảng một trang" bằng bản in. Việc này để operator quyết sau.

## 6. Bàn giao lại

- Ghi một dòng vào `.agent/HANDOFF.md`, ngay dưới tiêu đề mục 41B-R8c: Codex đã commit, push, cập nhật catalog, kèm mã commit. Đưa dòng này vào commit catalog.
- Sửa câu cuối đoạn "Next milestone" trong `.agent/STATE.md` thành "đã commit và push (mã commit); catalog đã cập nhật đến 41B-R8c".
- Trả lời operator kèm mã hai commit, kết quả push, phần chưa làm hoặc lệch (nếu có), và khối "Khai báo thực hiện" theo `AGENTS.md`.
