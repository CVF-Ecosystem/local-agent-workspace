# Brief giao Codex · R2 hợp nhất: K3, S và H1

**09/12/2026 · Claude (orchestrator) soạn theo lệnh operator.** Căn cứ: [roadmap hợp nhất R2](ROADMAP_HOP_NHAT_NGUON_OPC_VBHC_R2_2026-12-09.md), phần owner Codex đã nhận ở C1 trong [phản biện Codex](PHAN_BIEN_CODEX_ROADMAP_HOP_NHAT_NGUON_OPC_VBHC_R1_2026-12-09.md). Brief này không mở rộng R2; chỗ nào lệch thì R2 thắng.

## 1. Đối chiếu mốc (quy tắc 10)

| Mốc | Lần giao này đóng | Vẫn còn sau lần giao |
|---|---|---|
| 4.3 | Thiết kế K3 và thử trên kho giả. Đáp án và fixture của S. Lượt A của S, nếu đủ điều kiện ở §3. | K3 trên sổ thật, chờ bằng chứng từng file và K2. Bảo toàn ngoài khóa, W1–W4. |
| 4.1b / 4.2 | Đáp án, biến thể và danh sách tài nguyên của H1. Lượt A của H1, nếu đủ điều kiện. | Lượt B của H1, chỉ khi A có lỗi thuộc giả thuyết. Đối chứng nghề độc lập. Dừng host thật. Antigravity. |
| 4.4 | Finding gắn vị trí trong DOCX của S. | V1 và V2 thuộc Claude. Actor và quyền trên luồng thật. |

Phần dọn bản trùng ở project SASTECO nằm ngoài mốc.

## 2. Việc làm ngay

1. **K3, thiết kế và kho giả.**
   - Làm trên checkout hoặc worktree riêng từ `b0db5ea8`. Không làm trên working tree chung.
   - Thiết kế dòng sổ tham chiếu bản trong kho. Claude đề xuất định danh **(tên logic kho, `doc_id`, `kind`, `sha256`)**. Với bản PDF có lớp chữ do K2 thêm, Claude đề xuất `kind` theo họ có sẵn: `pdf_<mã nguồn>`. Codex đồng ý hoặc sửa bằng một file ngắn trong `roadmap/` **trước** khi Claude chốt K2.
   - Thử đủ các thao tác `find`, `check`, `sync`, intake, mở trích dẫn cũ và sổ cũ, cùng các ca: kho offline, hash sai, nhiều gốc trùng tên, ngắt giữa lô rồi chạy lại.
   - Inventory của 35 file nằm ở `working/kho-absorb-20261209/35_files.csv` (SHA-256 `d9026cd4c153553467a1749ee5119a439bea222822d103b5de849f9e14e662f6`).
2. **S, đáp án và fixture.**
   - Khóa nguồn theo cơ quan, ngày, phạm vi, locator và hash. Chỉ dùng snapshot đã đủ căn cứ.
   - Thiếu văn bản gốc hoặc chuỗi hiệu lực thì đáp án là "chưa đủ bằng chứng".
   - Chuẩn bị đủ bốn ca của R2 §3 S, và hai đầu ra chấm riêng.
3. **H1, đáp án, biến thể và tài nguyên.**
   - Người khóa đáp án chưa đọc OPC.
   - Khóa hash của đáp án, nguồn, biến thể và danh sách tài nguyên A/B (model, công cụ, prompt) trước lượt A.
   - Có đủ ca đóng rồi mở lại phiên, thay file cùng tên và ca văn phòng thông thường.

## 3. Lượt trả phí (lượt A của S và H1)

- **Điều kiện trước khi chạy:**
  - Đã có hồ sơ grant của lô, khớp cơ chế quyền thực của project mock và host.
  - Đáp án đã khóa.
  - Kiểm lại quyền ngay trước khi gọi key.
- **Ngân sách:** trần chung 10 USD cho mọi lượt trả phí của R2. Claude hiện không có lượt trả phí nào trong phần của mình, nên trần này dành cho S và H1, kể cả reviewer, biến thể và retry.
  - Trước mỗi lô: ghi provider, model, số lượt và chi phí dự kiến.
  - Sau mỗi lô: ghi chi phí thực.
  - Chạm trần thì dừng ở trạng thái chưa chạy.
- **Key:** theo `API_KEYS.local.md` của CVF. Chỉ nạp biến cần dùng, không in và không ghi khóa. Alibaba chỉ dùng quota miễn phí. Payload chỉ chứa dữ liệu mock và đoạn nguồn được phép gửi.
- **Sau lượt A** có ba lối ra theo P5: A đủ thì dừng; có lỗi thuộc giả thuyết thì khóa lỗi rồi mới soạn B; thiếu nguồn thì hoãn tiêu chí đó. Báo từng lượt.

## 4. Không làm

- Không ghi vào kho Drive. Không xóa hay cách ly file ở project SASTECO. Hai việc này cần operator duyệt từng lô, sau khi thử đạt trên kho giả.
- Không sửa các file Claude đang thi công:
  - `tools/check_output.py`, `tests/test_word_output.py`;
  - `AGENTS.md`, `en/AGENTS.md`;
  - `skills/local/shared/source-library/SKILL.md` và bản `en/`;
  - `PROJECT.md`, `en/PROJECT.md`.
- Không chạy `--write-manifest` trên working tree chung khi chưa thống nhất với Claude.
- Ngược lại, Claude không sửa các file đang có thay đổi chưa commit của Codex.
- Ngoại lệ là `.agent/STATE.md`, `.agent/HANDOFF.md` và `.agent/PENDING_LESSONS.md`. Cả hai bên cùng ghi vào ba file này, nhưng mỗi bên chỉ thêm hoặc sửa mục của mình. Đọc lại ngay trước khi ghi.

## 5. Đầu ra và báo lại

- **Sau mỗi bước:** ghi kết quả vào HANDOFF và STATE, gồm phần xong, phần còn lại và cách tiếp tục. Báo lại cho operator bằng file trong `roadmap/`, kèm đường dẫn bằng chứng ở `working/`.
- **Review độc lập theo cấu hình Codex:** Reviewer Sol 6.2 High cho K3, đáp án S và đáp án H1.
- **Dừng và báo khi:** baseline thư viện ở checkout không khớp; thiếu nguồn để khóa đáp án; chạm trần chi phí; xung đột file với Claude.
