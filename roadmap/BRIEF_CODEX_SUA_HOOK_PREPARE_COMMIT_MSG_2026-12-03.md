# Brief cho Codex: sửa hook prepare-commit-msg làm hủy commit (03/12/2026)

**Người giao:** Claude (Main), theo lệnh operator trong hội thoại ngày 03/12/2026: "Viết brief giao Codex sửa hook prepare-commit-msg".

**Owner tích hợp:** Codex, chỉ trong phạm vi dưới đây.

**Trạng thái:** BRIEF r1 / READY_TO_ASSIGN. Operator đổi hoặc thu hồi thì dừng. Đọc lại file này ngay trước khi ghi hook.

## 1. Mốc và đối chiếu (AGENTS quy tắc 10)

- **Mốc:** không thuộc mốc sản phẩm. Đây là công cụ cục bộ của máy bảo trì kho nguồn (quy trình bảo trì, `roadmap/QUY_TAC_BAO_TRI_LAW.md`). Hook nằm ở `.git/hooks/`, không được Git theo dõi, không vào gói và không chạy trong CI.
- **Lần giao này đóng:** hook không còn trả mã khác 0 khi message đã có trailer Codex nhưng thiếu trailer Claude.
- **Không đóng và không làm:**
  - Không đưa hook vào kho (ví dụ `.githooks/` cộng `core.hooksPath`). Việc đó đổi cách mọi phiên commit và cần operator quyết riêng.
  - Không đổi nội dung hai trailer hay quy ước ghi công.
  - Không động tới mốc 4.1b–4.6, §5 hay các việc còn mở trong STATE.
- Không gọi model trả phí, không gọi agent phụ, không đổi `git config`.

## 2. Hiện trạng và lỗi (Main đã tái hiện)

- **Hook:** `.git/hooks/prepare-commit-msg`, 870 byte, tạo ngày 13/10/2026, SHA-256 `435152cd5ed073eb5c83332e48b57b2e18e363037b132d0c3bef71b8543bf93c`, LF, có quyền chạy.
- **Việc hook làm:** chèn hai trailer `Co-authored-by: Claude <81847+claude@users.noreply.github.com>` và `Co-authored-by: Codex <267193182+codex@users.noreply.github.com>` nếu message còn thiếu; bỏ qua merge và squash.
- **Nguyên nhân lỗi:** trong khối `if`, hai lệnh cuối có dạng `"$x_missing" && printf ...`. Khi `codex_missing=false`, lệnh cuối là `false && ...`, trả 1. Mã này thành mã thoát của script, nên Git hủy commit mà không in thông báo nào.
- **Tái hiện ngày 03/12:** chạy bản sao hook bằng `sh hook <file> message` trên file tạm, không ghi hook thật.

  | Message ban đầu | Exit | Số trailer sau hook |
  |---|---:|---:|
  | Không có trailer nào | 0 | 2 |
  | Chỉ có trailer Claude | 0 | 2 |
  | **Chỉ có trailer Codex** | **1** | 2 |
  | Có đủ cả hai | 0 | 2 |
  | Nguồn `merge` | 0 | (không đổi) |

- **Hệ quả đã gặp:** commit L3 ngày 03/12 bị hủy âm thầm. Message có trailer Codex và dòng `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, nhưng thiếu trailer Claude dạng noreply mà hook so khớp. Main đã né bằng cách ghi đủ hai trailer (commit `fc49a93`). Commit của Codex chỉ ghi trailer Codex cũng sẽ bị hủy theo cách này.

## 3. Cách sửa

1. **Trước khi ghi:**
   - Kiểm SHA-256 của hook vẫn là giá trị ở mục 2. Lệch thì dừng và báo.
   - Lưu bản cũ thành `.git/hooks/prepare-commit-msg.bak-20261203`, nằm ngoài cây làm việc nên không vào Git.
2. **Sửa tối thiểu:**
   - Mỗi trailer dùng một khối `if ...; then ...; fi` riêng thay cho `&&`.
   - Kết thúc script bằng `exit 0`.
   - Giữ nguyên logic:
     - bỏ qua `merge` và `squash`;
     - so khớp không phân biệt hoa thường (`grep -Fqi`);
     - đúng chuỗi hai trailer;
     - chèn một dòng trống trước khối trailer, chỉ khi có trailer thiếu;
     - không chèn trùng.
3. **Giữ đúng dạng file:** LF, `#!/bin/sh`, POSIX sh (không dùng cú pháp bash), giữ quyền chạy.
4. **Không sửa** `git config`, file khác trong `.git/` hay file nào trong kho.

## 4. Kiểm

1. **Bảng ca chạy trên bản sao trong thư mục tạm,** dùng file message tạm, hook mới:
   - Năm ca ở mục 2: cả năm đều phải exit 0, và bốn ca đầu sau hook đều có đúng 2 trailer, không trùng.
   - Thêm hai ca: trailer viết khác hoa thường không bị chèn trùng; message rỗng.
   - Ghi bảng kết quả.
2. **Ca thật trên kho, không để lại dấu vết:** tạo một nhánh tạm, commit rỗng (`--allow-empty`) với message chỉ có trailer Codex, kiểm commit được tạo và có đủ 2 trailer. Sau đó xóa nhánh tạm và về lại `main`, `git status` sạch. Không push nhánh tạm.
3. **Ghi lại:** SHA-256 hook mới và diff giữa hook cũ và mới.

## 5. Review và bàn giao

- **Review:** đây là sửa nhỏ, rõ nguyên nhân, chỉ ở máy bảo trì, không đổi dữ liệu, quyền hay bản phát hành. Không cần Reviewer độc lập riêng. Main (Claude) đối chiếu diff và bảng ca sau bàn giao.
- **HANDOFF:** ghi một mục ngắn ở đầu, gồm:
  - SHA hook trước và sau;
  - diff;
  - bảng ca kèm exit code;
  - ca commit thật;
  - đường dẫn bản lưu `.bak`;
  - model/effort thực tế, ghi UNKNOWN nếu không quan sát được.
- **Commit/push:** hook không được Git theo dõi, nên phần sửa hook không có commit. Chỉ commit mục HANDOFF (cùng brief nếu chưa commit) khi operator bảo. Push chỉ khi operator xác nhận.
- **Hoàn tác:** chép `.bak-20261203` đè lại hook.
