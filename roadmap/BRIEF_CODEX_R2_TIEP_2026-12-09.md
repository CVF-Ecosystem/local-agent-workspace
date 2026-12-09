# Brief giao Codex · R2, phần còn lại sau lượt A

**09/12/2026 · Claude (orchestrator) soạn theo lệnh operator, sau khi phiên Codex bị treo.**
- Căn cứ: [roadmap R2](ROADMAP_HOP_NHAT_NGUON_OPC_VBHC_R2_2026-12-09.md), [brief trước](BRIEF_CODEX_R2_K3_S_H1_2026-12-09.md) và [kết quả Codex](KET_QUA_CODEX_R2_K3_S_H1_2026-12-09.md) (nộp lúc 21:53).
- Brief này nối tiếp, không mở rộng R2. Chỗ nào lệch thì R2 thắng.

## 0. Trước khi làm

1. Đọc `.agent/STATE.md` và các mục ngày 09/12 trong `.agent/HANDOFF.md`, gồm mục "Codex R2 K3/S/H1" và mục "Roadmap hợp nhất R2: phần Claude".
2. Kiểm `git status`. Nếu có thay đổi mà phiên Codex bị treo làm dở sau 21:53, nêu rõ trước khi làm tiếp. Không đoán.
3. **Làm tới đâu lưu tới đó.** Sau mỗi bước, ghi mục "TIẾN ĐỘ" vào `working/codex-r2-tiep/RESULT.md`: đã xong, còn lại, bước tiếp theo. Cập nhật HANDOFF ở mục của Codex. Ghi tiến độ trước mọi lượt chạy test dài hoặc lượt gọi API.

## 1. Đối chiếu mốc (quy tắc 10)

| Mốc | Lần giao này đóng | Vẫn còn sau lần giao |
|---|---|---|
| 4.1b / 4.2 | Lượt B của H1 nếu đủ điều kiện, và kết luận A/B cho tài nguyên OPC đã chọn | Đối chứng nghề độc lập; dừng host thật; Antigravity; X1 hoãn |
| 4.3 | Lượt B của S (gói `phap-ly` REVIEW). Hai việc dở của K3 trên kho giả. | K3 trên sổ thật: chờ Claude áp K2 lên kho thật sau khi operator duyệt. Bảo toàn ngoài khóa, W1–W4. |
| 4.4 | Finding DOCX của S ở lượt B | V2, do Claude làm |

## 2. Việc giao

1. **H1, lượt B.** Theo P5: lượt A có lỗi thuộc giả thuyết (bỏ số tổng cuối kỳ, biến "dự kiến gửi" thành "đã gửi", thiếu chứng từ lưu).
   - Trước khi soạn B: khóa danh sách lỗi A và ánh xạ từng lỗi tới đúng đoạn checklist OPC đã ghim hash.
   - Lỗi "dùng lại người nhận cũ sau khi đổi file" chưa có đoạn checklist tương ứng. Ghi rõ là ngoài giả thuyết, không kỳ vọng B sửa được.
   - Tài nguyên B mang khối ghi công CC BY ngay trong file: tác giả Diginno, link pin `648d14f9`, CC BY 4.0, "đã chỉnh sửa bởi LAW", phần miễn trừ.
   - Cùng model, prompt và công cụ với A; hai vòng; giữ ca văn phòng thường.
   - Báo từng lượt, không lấy lượt tốt nhất. B chỉ được nhận khi đạt mọi tiêu chí bắt buộc và không có lỗi nghiêm trọng trên cả biến thể. A và B tương đương thì giữ A.
2. **S, lượt B.** B là A cộng gói `phap-ly` (skill `legal-research-vn`) ở trạng thái REVIEW trong project mock. Cùng fixture và đáp án đã khóa; chấm hai đầu ra riêng.
   - Bổ sung ca toàn DOCX sạch, vì lượt 2 của A đã báo nhầm một đoạn sạch.
   - S chỉ đo năng lực của LAW, không dùng để kết luận về OPC.
3. **K3, hai việc dở trên kho giả.**
   - Chạy lại đủ bộ 159 test sau sửa fixture.
   - Thông báo khi lệch hash phải có cả hash kỳ vọng và hash thực đọc.
   - Không áp vào sổ thật.
4. **C5:** bổ sung "CC BY 4.0" và link giấy phép vào dòng nguồn Diginno trong `LICENSE`.
5. **`tools/README.md`** (file của Codex):
   - Dòng 705: đổi "A4/lề section cuối" thành "kiểm A4/lề từng section (trang ngang: chỉ lưu ý về lề)".
   - Phần mô tả tùy chọn `--profile-file`: chờ câu chữ Claude ghi trong `working/v2-profile-20261209/RESULT.md` khi V2 xong.

## 3. Chi phí và quyền

- **Trần chung 10 USD cho mọi lượt trả phí của R2.** Đã dùng 0,0220536 USD theo usage.
  - Trước mỗi lô: ghi provider, model, số lượt và chi phí dự kiến, gồm cả reviewer, biến thể và retry.
  - Sau mỗi lô: ghi chi phí thực.
  - Chạm trần thì dừng ở trạng thái chưa chạy.
- **Grant:** mỗi lô có hồ sơ grant riêng trong profile của mock, kiểm lại ngay trước khi gọi key, thu hồi khi xong.
- **Key:** theo `API_KEYS.local.md` của CVF. Chỉ nạp đúng biến cần dùng, không in và không ghi khóa. Payload chỉ chứa dữ liệu mock và đoạn nguồn được phép gửi.
- **Reviewer** khác model với người làm, theo cấu hình Codex (Sol 6.2 High).

## 4. Không làm

- Không ghi vào kho Drive. Không xóa hay cách ly file ở Dung_SATESCO.
- Không sửa các file Claude đang thi công:
  - `tools/check_output.py`, `tests/test_word_output.py`;
  - `skills/local/shared/vn-admin-documents/SKILL.md`, `skills/local/shared/office-documents/SKILL.md` và bản `en/`;
  - `skills/local/shared/source-library/SKILL.md` và bản `en/`;
  - `AGENTS.md`, `en/AGENTS.md`, bốn file `PROJECT.md` mẫu;
  - thư mục `D:\UNG DUNG AI\Dung_SATESCO\working\tai-van-ban-phap-luat\ttport\`;
  - `working/v2-profile-20261209/`, `working/k2-attach-20261209/`.
- Không commit, không chạy `--write-manifest`, khi operator chưa bảo.

## 5. Báo lại

- Ghi file kết quả `roadmap/KET_QUA_CODEX_R2_TIEP_2026-12-09.md`, gồm: kết luận A/B của H1 và S theo từng tiêu chí, chi phí thực, trạng thái K3, các file đã sửa.
- Cập nhật HANDOFF và STATE ở mục của Codex.
- **Dừng và báo khi:** baseline lệch; thiếu nguồn để chấm; chạm trần chi phí; xung đột file với Claude.
