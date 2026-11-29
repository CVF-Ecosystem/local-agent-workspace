# Brief cho Codex: ghim bộ hash file máy `.cvf` theo thứ tự phiên bản (30/11/2026)

**Người giao:** Claude (Main, orchestrator). Operator ngày 30/11/2026 bảo "viết sẵn đi. rồi lưu lại, mai làm tiếp". Brief này **chưa giao**; operator sẽ chuyển cho Codex.

**Owner:** khi được giao, Codex là owner tích hợp duy nhất, chỉ trong phạm vi dưới đây.

**Trạng thái:** BRIEF r1 / READY_TO_ASSIGN.

## 1. Mốc và đối chiếu (AGENTS quy tắc 10)

- **Mốc:** 4.5 (bản giao dùng được). Phần liên quan là đường nâng cấp an toàn cho các bản phát hành sau.
- **Đã đạt, có bằng chứng:**
  - `860c668` mở đường nâng từ rc1, rc2, rc4, rc5; review đạt có giới hạn.
  - `9a7ac44` + `66302d6` (HOAN_TAT_4_5): candidate CI `46288251252` xanh 5/5. Nâng thật rc2/rc4/rc5 trên ZIP; recovery rc4; APP. Review đạt có giới hạn (HANDOFF mục "Review độc lập HOAN_TAT_4_5", 30/11).
- **Lần giao này đóng:**
  - điểm "nên sửa 1" của review đó: bẫy bản phát hành sau;
  - "nên sửa 2": thêm câu không giao ZIP dev ra ngoài;
  - hai ghi nhận nhỏ về CHANGELOG và RELEASING.
- **Còn lại sau lần giao, kể cả khi đạt:**
  - review độc lập lần giao này (Claude Main gọi);
  - luồng 4.1–4.2 trên bản đóng gói;
  - phản hồi 4.6;
  - artifact54 (`BLOCKED_CAUSE`);
  - quyền phát hành, tag, publish (operator);
  - license còn chưa xác nhận.
- Xong brief này chưa có nghĩa đạt mốc 4.5.

## 2. Vấn đề (Reviewer độc lập đã chẩn đoán; tự kiểm lại trên code trước khi sửa)

- **Điều kiện hiện tại:** `tools/check_package.py` khoảng dòng 610: `before in CVF_RELEASE_MACHINE_HASHES and incoming not in CVF_RELEASE_MACHINE_HASHES`.
- **Bẫy:** candidate `9a7ac44` có bộ file máy thứ ba (khác rc5 chỉ ở loader `8573d14c…`). Theo RELEASING bước 6, khi phát hành bộ này phải được ghim. Nếu bản sau đó có file máy trùng bộ vừa ghim, `incoming` nằm trong danh sách, nên đường rc4 hoặc rc5 lên bản đó bị chặn `CVF_MACHINE_DIFFERS` dù hợp lệ. Bước 6 chỉ giúp phát hiện, không ngăn.
- **Không được đổi thành `before != incoming`:** Reviewer đã thử; test chiều ngược FAIL, và cho phép hạ `ROUTING_POLICY.json` từ rc5 về rc4.
- **Rủi ro phụ:** project mang bộ đã ghim vẫn đi được sang một ZIP dev chưa ghim, cũ hơn, cùng VERSION.

## 3. Hướng sửa (đề xuất của Reviewer, Main đồng ý)

1. **Ghim theo thứ tự.** Đổi hằng số thành danh sách có thứ tự `(nhãn, tuple)`, từ cũ đến mới. Chỉ nhận khi:
   - closure của project khớp trọn một bộ đã ghim;
   - và `incoming` **không** trùng bộ đó hay bất kỳ bộ nào cũ hơn nó.

   `incoming` là bộ đã ghim mới hơn, hoặc là bộ chưa ghim của source hiện hành, thì được nhận. Giữ nguyên mọi chặn hiện có: trộn, thiếu, thừa, sửa tay, link, adopt, MANIFEST đích.
2. **Test mới trong `tests/test_upgrade_lifecycle.py`** (dùng pin tổng hợp như test hiện có):
   - rc4 lên một nguồn mang đúng bộ rc5: phải đi qua;
   - rc5 lên nguồn mang bộ rc4: vẫn chặn;
   - cùng bộ lên cùng bộ: hành vi như hiện tại;
   - các ca chặn cũ vẫn đạt.
3. **Rủi ro ZIP dev.** Nếu ghim theo thứ tự không tự chặn được đường "bộ đã ghim → ZIP dev cũ hơn cùng VERSION", không mở rộng guard theo VERSION trong lần này. Ghi rõ giới hạn trong RELEASING và thêm câu: "Không giao ZIP dev/candidate chưa phát hành ra ngoài để nâng project thật."

## 4. Tài liệu (sửa cùng tranche, ngắn)

- **`.github/RELEASING.md` VI/EN:**
  - cập nhật bước 6 theo cách ghim mới (ghi bộ mới vào cuối danh sách, đúng thứ tự phát hành);
  - sửa thứ tự hoặc chú thích để không đọc nhầm bước 6 nằm sau bước 5 "Chính thức" mà lại áp cho RC;
  - thêm câu về ZIP dev ở mục 3.3.
- **`CHANGELOG.md`:** câu ngày 29/11 về GitHub Latest đang nằm dưới mục `## v1.8.0 — 2026-10-14`. Chuyển sang mục Unreleased hoặc một ghi chú riêng, giữ đúng nội dung. Kiểm lại `check_package.py` (khoảng dòng 958–965) không báo lệch VERSION.
- Không đổi câu license, README phần license, `ROUTING_POLICY.json`, hợp đồng hay schema `.cvf/`, `release_templates/`, `PROJECT.md`.

## 5. Kiểm

1. Các module bị ảnh hưởng: `test_upgrade_lifecycle`, `test_release_gate`, `test_package_v3`, `test_current_draft`. Ghi exit code, số ca, skip kèm lý do, thời gian.
2. `check_package.py --release` và `build_guides_html.py --check` exit 0.
3. **Thực tế:**
   - từ cây bản giao tạm do `check_package.materialize` dựng, nâng project tạo từ ZIP rc4 và rc5 thật (đã có, chỉ đọc), preview/apply/verify exit 0;
   - thêm một phép thử: nguồn mang bộ rc5 nâng project rc4 phải đi qua, chiều ngược bị chặn.
   - Không chạy `build_release.py --rc` ở máy này.
4. Push, theo dõi CI. Một vòng sửa bổ sung tối đa cho lỗi có nguyên nhân rõ.

## 6. Ràng buộc

- Đây là đổi guard quyền: review độc lập trước khi gọi là hoàn tất. Đặt `DONE_PENDING_REVIEW`; Claude Main gọi Reviewer.
- Không nới guard, test, timeout hay checker. Không `--force`, không tin MANIFEST đích. Không tag, không publish.
- Không gọi model trả phí, không gọi agent phụ. Giữ LF; Python `-X utf8 -B` (không `-I`); clone Windows cần `core.longpaths=true`.
- **Không đụng:**
  - `working/office41b-run*`, `working/openai-datamock-20261130/`, `working/office-route-grant-20261129/`;
  - `working/accounting-*`, `D:\UNG DUNG AI\TOOL AI 2026\LAW-accounting-trial-20261129\`;
  - project thật của operator.
- **Ghi HANDOFF/STATE:** checkpoint sau mỗi bước lớn (quota có thể dừng phiên). Trước khi ghi `git pull --ff-only`; giữ nguyên mục mới của Main. Push bị từ chối thì `git pull --rebase` chỉ khi không xung đột; không force.
- Trần khoảng 3 giờ thời gian thực, kể cả chờ CI. Xóa thư mục tạm của mình; chính sách chặn xóa thì ghi đường dẫn.

## 7. Bàn giao lại

- **`.agent/HANDOFF.md`:** mục mới ở đầu file, `30/11/2026 — GHIM_THEO_THU_TU / BRIEF r1 / <trạng thái>`, gồm:
  - chẩn đoán đã tự kiểm;
  - cách ghim đã chọn và lý do;
  - file đã sửa;
  - kết quả kiểm 1–4 và CI;
  - giới hạn còn lại (ZIP dev);
  - phần còn lại so với mục 1.
- **`.agent/STATE.md`:** chỉ cập nhật dòng 4.5 và một câu ở "Next milestone".
- Trả lời operator bằng lời thường, kèm khối "Khai báo thực hiện".
