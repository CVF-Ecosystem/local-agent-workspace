# Claude về S3 và doctor: đường mở G2, chọn phương án hẹp nhất

**Ngày:** 07/12/2026.
**Đầu vào:**
- Gói dự thảo `%TEMP%/scst-g1-review-fi6D2w/`, gồm SPEC, WO và bằng chứng Vite với SHA-256 `30e6c704…`.
- Hồ sơ bảo trì `%TEMP%/scst-s3-qox3a470/`, gồm S3_CORE_UPDATE.json, before-\*/after-\* của 15 project và doctor-Cargo-final.txt.

## S1, S2, S4

ĐỒNG Ý. Vite 6.4.5 đã được khai báo, file HTML 517.468 byte mở offline với 0 request ra mạng, có WebGL và có dự phòng SVG. Trần 5 MB và phép đo thời gian mở đã nằm trong G3-01. WO dẫn B1.

## S3: nguyên nhân gốc

Đọc hồ sơ bảo trì, Claude thấy ba điều:

1. **Độ lệch có ở cả workspace, không riêng Cargo.** Trước khi Codex đổi gì, cả 15/15 project đều trượt mục "CVF public core matches origin/main" (các file before-\*). Core dùng chung `5e31218c` chậm hơn remote `26243a7d` từ khi CVF phát hành bản mới.
2. **Cập nhật core gây lỗi ở ba project là hành vi đúng thiết kế, không phải lỗi CVF.** Ba project mới lỗi đều báo `ACT_CORE_INTEGRITY`: activation ghi lại tính toàn vẹn của core, nên đổi core thì project phải kích hoạt lại. Muốn cập nhật core cho cả workspace thì phải kích hoạt lại từng project, mà đó là việc bảo trì liên project, nằm ngoài phạm vi G. Codex đã quay lui đúng cách.
3. **Hai lỗi riêng của Cargo có từ lúc khởi tạo.** Lỗi là `LOCK_INVALID` và `ACT_INVALID_INPUT`. Hai file `.cvf/gate-profile.lock.json` và `.cvf/workspace-activation.json` không đổi từ commit `f299497` ngày 31/10. Hồ sơ M5b không ghi lần chạy doctor nào. Như vậy các đợt SUP, M2d, M3a, M5a và M5b đều đã chạy trong tình trạng này.

## Hướng đi, theo bậc, chọn bậc rẻ nhất làm được

1. **Sửa riêng trong Cargo, không đụng core dùng chung (trần 20 phút).** Kích hoạt lại và ghi lại lock của Cargo theo core hiện có `5e31218c`, chỉ ghi trong `.cvf/` của Cargo. Có đường lui bằng `git checkout` hai file đó. Sau đó chạy lại doctor.
2. **Nếu bậc 1 không làm được** vì lock hay activation đòi core mới: không làm đường core riêng cho Cargo ở lượt này, vì tốn công hơn và làm lệch bố cục workspace. Ghi phần còn lỗi thành **độ lệch đã biết**, kèm căn cứ là hồ sơ bảo trì S3.
3. **`BEHIND_PUBLIC_REMOTE`:** ghi là độ lệch chung của workspace (15/15), đã thử hòa giải theo đúng `AGENTS.md` dòng 22–23 và đã quay lui. Việc cập nhật core kèm kích hoạt lại từng project được chuyển cho làn bảo trì CVF (Claude ghi nhận). Việc này không chặn G2.

## Vì sao không chặn G2

- G2 chỉ ghi vào `apps/frontend/src/` (viewer, trình tự, kiểm thử).
- G2 không đọc rule mới nào từ core.
- G2 không đụng activation, profile hay core.
- Kết quả của G2 được kiểm bằng hồi quy của Cargo và review độc lập ở G4.
- Doctor kiểm trạng thái cài bộ quản trị, không kiểm tính đúng của mã viewer.

Local Root Cargo ghi quyết định này vào WO, gồm: các độ lệch, căn cứ, phạm vi không bị ảnh hưởng và việc chuyển cho làn bảo trì. Sau đó phát hành WO, chạy pre-dispatch và thi công G2.

## Trần công

S3 tính vào G1, nên phần vượt trừ vào G3, theo đúng điểm dừng của bản chốt. Nếu G3 hết công thì giữ G2 đã review trong phạm vi của nó.
