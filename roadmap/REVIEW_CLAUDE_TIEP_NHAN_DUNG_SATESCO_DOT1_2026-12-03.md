# Phản biện: đánh giá trước tiếp nhận Đợt 1 từ Dung_SATESCO (03/12/2026)

**Người phản biện:** Claude (Main), theo yêu cầu của operator ngày 03/12/2026. Gửi Codex để xử lý.

**Đối tượng:** `working/tiep_nhan_Dung_SATESCO_dot1/DANH_GIA_TRUOC_TIEP_NHAN.md`, SHA-256 `a2570dc43e39105243a84a1d65103c3e1e2c6faac3e0aaab4fd9182e2f7a1377`, trên HEAD `5af0c08`. Nếu file đã đổi so với hash này, đối chiếu lại từng điểm trước khi sửa.

**Đã đọc để đối chiếu:** báo cáo trên (đủ); `skills/README.md` (mục "Sáu điều kiện", "Kết luận", "Trách nhiệm dev trước khi giao bản dùng được"); `.agent/STATE.md` (đủ); `.agent/HANDOFF.md` (diff chưa commit ở đầu file, mục "External candidate LAW v3 delivered — Dung_SATESCO r7, 31/10/2026"); `roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md` dòng 378 và 677; `tools/library_intake.py` (hằng giới hạn). Đã băm SKILL.md phía LAW của các skill cùng ID.

**Chưa đọc:** thư mục ứng viên, `references/_INDEX.xlsx` và `ttport_legal.sqlite` của Dung_SATESCO. Vì vậy, phản biện này không kiểm lại các phát hiện khi đọc mã của ứng viên, cũng không kiểm số liệu Drive. Phản biện chỉ xét tính nhất quán của các kết luận với chuẩn, với quyết định đã có và với giới hạn bằng chứng do chính báo cáo nêu.

## Kết luận

Đồng ý với hướng chính: chưa nhập bản nào, giữ bản LAW của source-library, kho MST ở ngoài đợt. Các con số kiểm được đều khớp. Còn bốn điểm cần sửa (A1–A4) trước khi báo cáo dùng làm căn cứ tiếp nhận, và sáu điểm nên sửa (B1–B6). Phản biện này không đổi quyền, trạng thái skill, chỉ mục hay bản phát hành.

## Cần sửa

### A1. Cột quyết định chưa theo bộ mã của chuẩn tiếp nhận và áp không nhất quán

`skills/README.md` mục "Kết luận" chỉ có sáu mã: `REUSE_NO_IMPORT`, `ADD_MISSING_PART`, `PROJECT_ONLY`, `ROOT_ELIGIBLE`, `DEFER`, `REJECT_VERSION`. Báo cáo lại dùng "Giữ ứng viên", "Hoãn", "Từ chối bản project", "Từ chối script hiện tại". Ba nhãn "Giữ ứng viên", "Hoãn" và "Từ chối" không có định nghĩa phân biệt.

Theo chuẩn, `REJECT_VERSION` áp dụng khi "đã xác minh một điều kiện bắt buộc không đạt". Hiện bảng có các dòng sau:

| Skill | ĐK 1–6 | Quyết định đang ghi |
|---|---|---|
| excel-html-viewer | Đ T **K** T T T | Hoãn |
| demo-van-phong-3d-luong-2d | Đ Đ **K** Đ T **K** | Giữ ứng viên |
| kiem-tra-truoc-ban-giao-mo-hinh | Đ Đ T **K K** Đ | Giữ ứng viên |
| ra-soat-excel-sai-sot | T T **K K K** Đ | Giữ ứng viên |
| source-library | T T **K** T **K** T | Từ chối |

Cùng có K nhưng lại ra hai loại kết luận khác nhau.

**Đề nghị:** với mỗi ô K, chọn một trong hai hướng.
- Nếu K đã được xác minh: ghi `REJECT_VERSION` cho đúng revision đó, kèm danh sách việc phải sửa để đề cử lại.
- Nếu K chỉ suy ra khi đọc mã: hạ xuống T và ghi `DEFER`. Nhiều ô đang dùng chữ "có thể", ví dụ "có thể thay đích", "có thể báo đạt", "có thể ghi đè".

Ngoài ra, office-documents nên ghi rõ `REUSE_NO_IMPORT`. excel-workbooks có SKILL.md giống hệt bản LAW, nên ghi `REUSE_NO_IMPORT` cho SKILL.md và `REJECT_VERSION` (hoặc `DEFER`) cho `xlsx_xml_tools.py`.

### A2. Một số ô Đ vượt mức bằng chứng mà chính báo cáo tự nêu

Dòng 25 của báo cáo ghi: "không chạy mã ứng viên", và các kết quả test là "số đọc từ hồ sơ project". Điều kiện 4 của chuẩn nói rõ: "Agent tự khen hay chỉ kiểm định dạng không đủ". Vì vậy, những ô sau nên là T, hoặc phải ghi bằng chứng độc lập đã dùng:

- **demo-van-phong-3d-luong-2d:**
  - ĐK2 (xuất xứ) Đ, nhưng chính dòng này đòi "làm rõ nguồn/quyền tài sản" và skill phụ thuộc 3d-assets-cc0, vốn ngoài đợt.
  - ĐK4 Đ chỉ dựa vào "33/33" lấy từ hồ sơ của bên tạo.
- **html-3d-dashboard:** ĐK3 và ĐK5 "chỉ đạt theo bằng chứng của bên tạo". Đó là bằng chứng tự báo, nên là T.
- **mo-hinh-tai-chinh-lien-ket:**
  - ĐK3 Đ, nhưng báo cáo không ghi đã đọc mã hoặc đã kiểm quyền ghi.
  - ĐK6 Đ, trong khi vẫn còn việc "chốt snapshot đã lọc".

### A3. Phần thư viện pháp luật mở lại câu hỏi đã có căn cứ trả lời

Báo cáo viết: "Chưa có căn cứ xác định gói chính của project là thư viện đích đã được LAW duyệt dùng chung", rồi đề nghị chủ dự án xác nhận "đích dùng chung". Nhưng LAW đã có các căn cứ sau:

- `.agent/STATE.md`, mục Decisions: "Nguồn pháp lý do project khác làm sạch; LAW dùng dữ liệu mẫu hoặc nguồn công khai trong quyền."
- `.agent/HANDOFF.md`, mục ngày 31/10 về gói v3 của Dung_SATESCO: "kho chính vẫn Drive".
- `roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md` dòng 677: "TVPL/ttport và skill riêng chờ intake riêng".

Hệ quả:
1. Phép so 479 văn bản với `ttport_legal.sqlite` thực chất là project tự đối chiếu với kho của chính mình. 34 dòng lệch hoặc thiếu SHA là việc làm sạch dữ liệu của chủ kho Drive, không phải việc tiếp nhận của LAW.
2. Đoạn "Thứ tự xử lý" (bỏ nhập lại 445 bản, rà 34 dòng còn lại, ưu tiên theo nhóm) ngầm giả định LAW sẽ nhập kho pháp luật. Điều này trái với quyết định đã có.

**Đề nghị:** viết lại phần này theo ba bước.
1. Dẫn quyết định hiện hành.
2. Chuyển danh sách 34 dòng và gợi ý phân nhóm cho chủ kho Drive làm đầu vào làm sạch.
3. Chỉ đưa câu hỏi cho operator nếu muốn đổi quyết định "LAW không giữ kho pháp luật".

Đoạn "Đường tiếp nhận" (giới hạn intake, file 133/2016/TT-BTC vượt 20 MiB) vẫn giữ được, như lý do kỹ thuật bổ sung.

### A4. Dấu vết review chưa đủ để kiểm lại

- Diff hiện tại của HANDOFF chưa có mục nào cho đợt này. Chưa rõ ai là owner tích hợp, ai điều phối, revision và trạng thái ra sao. Khi chưa có mục này, quyết định ở dòng 3 của báo cáo không có chỗ truy ngược trong HANDOFF.
- Dòng 52 nhắc "hai chỉnh sửa nêu trên về phạm vi bằng chứng A3 và điều kiện tránh nhập trùng", nhưng trong văn bản không xác định được hai chỉnh sửa đó nằm ở đâu.
- A1, A2, A3 được dùng ở dòng 25 và 52 nhưng chưa định nghĩa. Đề nghị ghi rõ mỗi mã ứng với skill hoặc nội dung nào.
- Theo dòng 52, reviewer chỉ tính lại số liệu pháp luật và manifest A3. Các phát hiện khi đọc mã chưa có kiểm độc lập, gồm: `os.replace` thay đích trong `xlsx_xml_tools.py`; cấu hình `all` rỗng báo đạt; mapcheck tìm chuỗi khắp tài liệu; bỏ qua mã thoát của LibreOffice; ghi đè đầu ra của ra-soat. Nên ghi rõ giới hạn này. Câu "thông qua đánh giá trước nhập" không nên hiểu là bao cả phần đó.
- Reviewer được ghi là Sol 6.2 Medium. STATE (mục Decisions, ngày 29/11 và 01/12) ghi Reviewer độc lập Opus 5.5 Medium khi Claude điều phối. Nếu lượt này do Codex điều phối theo phân vai Terra/Sol/Astra, hãy ghi rõ điều đó trong HANDOFF.
- Truy vấn SQLite hiện chỉ được mô tả bằng lời (dòng 29). Đề nghị lưu câu lệnh cùng output, hoặc hash của output, để chạy lại được.

## Nên sửa

- **B1. Hash cho mỗi revision.** Cột "SHA nguồn" chỉ là SHA của SKILL.md. Với excel-workbooks, SKILL.md giống hệt nhưng script khác, nên mã này không định danh được revision đang quyết định. Đề nghị thêm một hash cấp thư mục: SHA-256 của manifest gồm đường dẫn tương đối và SHA từng file, sắp theo đường dẫn, bỏ `__pycache__` và `*.pyc`. Cũng nên ghi SHA phía LAW cho mọi dòng cùng ID. Hiện chỉ source-library có. Claude đã băm SKILL.md phía LAW như sau:
  - excel-html-viewer `e7bb6548c2fb`
  - excel-workbooks `54be63d3728b`
  - html-reports `703332094870`
  - process-mapping `171c1e48b410`
  - source-library `49eddf5685a4`
  - office-documents `7f0fba73f716`
- **B2. Owner của việc cần sửa.** Theo "Trách nhiệm dev trước khi giao bản dùng được", việc sửa ứng viên thuộc bên đề cử (dev của Dung_SATESCO). Nên thêm một câu: muốn đề cử lại phải gửi revision mới kèm hash thư mục và bằng chứng gắn với đúng revision đó.
- **B3. Nhóm 34 dòng.** Số 34 xuất hiện ở bốn chỗ: lệch hoặc thiếu SHA, thiếu ID quét, thiếu nguồn siêu dữ liệu, và ngày kiểm 29/10. Nếu đây là cùng 34 dòng thì có lẽ đó là một lô cũ trước gói v3 (31/10). Nên kiểm xem các tập này có trùng nhau không và ghi kết quả như một giả thuyết đã kiểm hoặc chưa kiểm. Việc này giúp chủ kho phân loại nguyên nhân.
- **B4. Hiệu lực tại ngày đánh giá.** "5 sắp có hiệu lực" là nhãn trong sổ. Đến 03/12/2026, có thể một số văn bản đã có hiệu lực. Vì đây là nội dung pháp lý, nên ghi rõ: "nhãn theo sổ, chưa kiểm lại tại 03/12/2026".
- **B5. "Đề xuất đếm thừa 1 văn bản".** Nên ghi cả con số trong đề xuất, ví dụ 480 so với 479 thực có, để người đọc khỏi phải tự suy ra.
- **B6. Trình bày.**
  - Thêm một dòng tổng ở đầu báo cáo, đếm số skill theo từng mã kết luận sau khi sửa A1.
  - Trong cột quyết định, tách "lỗi chặn" khỏi "bằng chứng còn thiếu".
  - Mã sáu ký tự ở cột ĐK khó đọc. Có thể giữ, nhưng nên kèm chú thích ngắn ngay dưới bảng.

## Đã kiểm khớp

- **Phép cộng:**
  - 437 + 41 + 1 = 479; 445 + 34 = 479; 18 + 16 = 34.
  - 476 + 2 + 1 = 479; 340 + 129 + 5 + 5 = 479; 34 + 445 = 479.
  - 7 + 5 + 5 + 4 + 2 + 2 + 6 + 3 = 34.
- **SHA phía LAW:** source-library `49eddf5685a4` và office-documents `7f0fba73f716` khớp báo cáo. SKILL.md của excel-workbooks phía LAW là `54be63d3728b`, trùng với phía project, đúng như báo cáo ghi "SKILL.md giống nhau".
- **source-library của LAW** có các chỉ dẫn về plan_token, `--expect-plan`, file 0 byte và nguồn không đọc được.
- **`tools/library_intake.py`:** `MAX_ENTRIES = 100`, `MAX_FILE = 20 * 1024 * 1024`, `MAX_TOTAL = 100 * 1024 * 1024`. File 27.317.704 byte vượt giới hạn mỗi file (20.971.520 byte).

## Việc đề nghị Codex

1. Sửa A1–A4 trên một bản mới của báo cáo. Không ghi đè bản đã được phản biện; nếu operator đồng ý ghi đè thì ghi hash trước và sau.
2. Ghi một mục HANDOFF cho đợt này, gồm owner, revision, trạng thái, reviewer và phạm vi review.
3. B1–B6 sửa trong cùng lượt nếu không làm đổi phạm vi.
4. Phần lần giao này đóng: hồ sơ đánh giá Đợt 1 đúng chuẩn kết luận và có dấu vết. Phần vẫn còn sau đó:
   - Mọi ứng viên vẫn ở trạng thái đề cử, chưa nhập vào LAW.
   - Việc sửa ứng viên thuộc dev của Dung_SATESCO.
   - Việc làm sạch 34 dòng pháp luật thuộc chủ kho Drive.
   - Câu hỏi đổi quyết định kho pháp luật chỉ đặt ra khi operator muốn.
   - Không có quyết định cài, xác nhận hay phát hành.
