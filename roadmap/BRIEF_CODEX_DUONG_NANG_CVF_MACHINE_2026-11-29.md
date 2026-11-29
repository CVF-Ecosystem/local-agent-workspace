# Brief cho Codex: mở đường nâng hợp lệ khi file máy `.cvf` đổi giữa hai bản giao (29/11/2026)

**Người giao:** Claude (Main, orchestrator), theo lệnh operator ngày 29/11/2026: "giao codex xử phần còn lại đi". Phần này là blocker còn lại của brief `KIEM_CANDIDATE_4_5` (trạng thái `STOPPED_RC5_UPGRADE_BLOCKED`).

**Owner:** Codex là owner tích hợp duy nhất khi operator giao, chỉ trong phạm vi dưới đây.

**Trạng thái:** BRIEF r1 / DONE_PENDING_REVIEW. Commit sửa `860c668`, CI `46275255325` xanh 5/5. Claude Main review độc lập; còn kiểm đường nâng và phục hồi trên ZIP CI mới.

## 1. Mốc và đối chiếu (AGENTS quy tắc 10)

- **Mốc:** 4.5. Điều kiện cần đạt: adopt/upgrade/downgrade/recovery theo phạm vi T39 trên bản giao.
- **Đã đạt, có bằng chứng (HANDOFF `KIEM_CANDIDATE_4_5`, review độc lập của Claude):** candidate `54e94a9` có ZIP 5/5, clone sạch 1.837 ca OK, tạo mới VI/EN, adopt, từ chối hạ cấp, resume/rollback trên fixture cùng baseline.
- **Lần giao này đóng:** đường nâng từ các bản đã giao có `.cvf` (rc1, rc2, rc4, rc5) lên source hiện hành. Hiện mọi đường này đều bị chặn ở `CVF_MACHINE_DIFFERS`; rc4 là bản dùng thử đang công bố, nên người dùng thật cũng bị chặn. Phải giữ nguyên tính chất chặn khi file máy bị sửa tay hoặc lệch một phần.
- **Còn lại sau lần giao, kể cả khi đạt:**
  - CI xanh và ZIP mới ở commit sửa; chạy lại phần C của brief candidate (upgrade rc4/rc5, recovery trên đúng đường đó) trên ZIP mới;
  - review độc lập (Claude Main gọi);
  - quyết định license gói học thuật (operator);
  - luồng 4.1–4.2 trên bản đóng gói;
  - phản hồi 4.6;
  - artifact54;
  - quyền phát hành.
- Xong brief này chưa có nghĩa đạt mốc 4.5.

## 2. Chẩn đoán đã có (Reviewer độc lập, chưa phải căn cứ: tự kiểm lại trên code)

- Chặn ở `tools/check_package.py` `cvf_target_problems` (khoảng dòng 541–571). Với mỗi file trong `CVF_MACHINE` (11 file, khoảng dòng 246–249), bytes trong project phải bằng bytes của bản giao mới (`_same_machine`). Hàm không đọc VERSION, nên đổi nhãn phiên bản không gỡ được chặn.
- `tools/upgrade_package.py` `compat_blocks` (khoảng dòng 238–262): mã chặn thuộc `CVF_BAD`, `--force` không vượt được.
  - Ngoại lệ "bytes nguyên bản của gói cũ thì cho thay" (biến `updating`) chỉ áp cho `CVF_DEPENDENCIES`, không áp cho `CVF_MACHINE`.
  - `SAME_LABEL_DIFFERENT_BASELINE` chỉ là nhãn mô tả.
  - Hướng dẫn trong `block_steps` (khoảng dòng 276–278) bảo người dùng khôi phục `.cvf` từ gói cùng phiên bản đã cài. Với project rc5 còn nguyên bản, làm theo thì không đổi gì, người dùng bị kẹt vòng lặp.
- So blob git 11 file máy:
  - rc1 = rc2 = rc4. So với hiện hành, các bản này khác ở `.cvf/rules/ROUTING_POLICY.json` và `.cvf/checks/v3/loader.py`.
  - rc5 chỉ khác ở `loader.py`.
  - 1.8.0 không có `.cvf` (nhánh ABSENT), không bị chặn này.

## 3. Hướng sửa (đề xuất của Reviewer, Main đồng ý)

- **Ghi cố định trong source** (không đọc từ project hay MANIFEST của project) các bộ hash closure file máy `.cvf` của từng bản đã giao: rc1/rc2/rc4 (một bộ) và rc5. Lấy hash từ ZIP đã phát hành hoặc từ bản lưu (`working/release-closure-20261031/attempt2/artifacts/`, release assets qua `gh release download`, chỉ đọc). Ghi nguồn và SHA của từng ZIP.
- **Chỉ cho nâng** khi toàn bộ closure máy của project khớp đúng một bộ đã ghi. Khi đó giao dịch thay cả closure trong một lần, dùng cơ chế giao dịch, resume và rollback sẵn có.
- **Vẫn chặn** khi khớp một phần, khi có file bị sửa tay, hoặc khi thiếu hay thừa file.
- Sửa lời `block_steps` để không dẫn người dùng vào vòng lặp. Thông báo phải nói rõ: lệch so với mọi bản đã giao thì liên hệ người bảo trì.
- **Không chấp nhận:**
  - nới guard thành "khác bytes cũng cho qua";
  - dùng `--force`, sửa MANIFEST hoặc tin MANIFEST đích;
  - khôi phục loader cũ (đưa lại lỗi CI 3.8, và không cứu được rc4 vì `ROUTING_POLICY` cũng khác);
  - đổi `ROUTING_POLICY.json` hay hợp đồng `.cvf/` để cho khớp.
- **Đổi quyền:** `ROUTING_POLICY.json` thay đổi khi nâng từ rc4. Hướng dẫn nâng cấp VI/EN và kết quả preview phải nói rõ file quyền nào được thay. Không tự cấp hay mở rộng grant nào trong project người dùng.

## 4. Kiểm

1. **Test mới trong `tests/test_upgrade_lifecycle.py` (hoặc test hiện có của owner):**
   - fixture closure rc4 và rc5 nâng được (preview, rồi apply);
   - fixture khớp một phần bị chặn;
   - file máy bị sửa một byte bị chặn;
   - resume và rollback giữa giao dịch trên đường mới;
   - file người dùng giữ nguyên bytes.
2. **Bộ test bị ảnh hưởng:** `test_upgrade_lifecycle`, `test_release_gate`, `test_package_v3`, `test_current_draft` (pin), cùng các test tự tìm thấy khi grep `CVF_MACHINE`. Ghi exit code và số ca.
3. **Kiểm gói:** `check_package.py --release` và `build_guides_html.py --check` exit 0.
4. **Thực tế trên máy bảo trì:**
   - ZIP candidate cũ không có bản sửa, nên dựng cây phát hành tạm từ source sửa bằng công cụ sẵn có (`check_package.py --release` trên cây tạm, hoặc cách test release_gate đang dùng);
   - từ cây đó, preview và apply nâng project dựng từ rc5 ZIP và rc4 ZIP (release asset, chỉ đọc);
   - verify exit 0, file người dùng giữ nguyên.
   - Không chạy `build_release.py --rc` ở máy này (cổng hành vi quá hạn 1800 giây).
5. Push, theo dõi CI. Một vòng sửa bổ sung tối đa cho lỗi có nguyên nhân rõ.

## 5. Ràng buộc

- Đây là migration, có đụng file quyền: review độc lập trước khi gọi là hoàn tất. Đặt `DONE_PENDING_REVIEW`; Claude Main gọi Reviewer.
- Không nới test, timeout hay checker theo hướng lỏng hơn. Không đổi `release_templates/`, `PROJECT.md`, schema hay hợp đồng `.cvf/`. Không tag, không publish, không đổi release cũ.
- **Tài liệu (sửa cùng tranche, ngắn):**
  - `.github/RELEASING.md` mục 5: nêu blocker ảnh hưởng rc1/rc2/rc4/rc5, không chỉ rc5, và trạng thái sau sửa;
  - README VI/EN: ghi thêm rằng trang GitHub Latest có tiêu đề "Local Agent Workspace v1.9.0" nhưng gắn tag `v1.8.0`, asset `…-v1.9.0-rc2.zip`, để người dùng không hiểu nhầm;
  - không đổi câu license (chờ operator).
- Không gọi model trả phí, không gọi agent phụ. Giữ LF; Python `-X utf8 -B`; clone Windows cần `core.longpaths=true`.
- Đợt thử kế toán đang hoãn: không đụng thư mục của đợt đó.
- Trần: khoảng 4 giờ thời gian thực; chạm trần thì dừng và ghi phần còn lại.

## 6. Bàn giao lại

- **`.agent/HANDOFF.md`:** mục mới ở đầu file, `29/11/2026 — DUONG_NANG_CVF_MACHINE / BRIEF r1 / <trạng thái>`, gồm:
  - nguyên nhân đã tự kiểm;
  - danh sách bộ hash và nguồn của từng bộ;
  - file đã sửa;
  - kết quả kiểm 1–5, kể cả nâng thật rc4/rc5;
  - CI;
  - phần còn lại so với mục 1.
- **`.agent/STATE.md`:** chỉ cập nhật dòng 4.5 và một câu ở "Next milestone".
- Trả lời operator bằng lời thường, kèm khối "Khai báo thực hiện".
