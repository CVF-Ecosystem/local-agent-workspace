# Roadmap hợp nhất: kho nguồn, tiếp thu OPC và kiểm văn bản hành chính

**Bản hợp nhất R1 · 09/12/2026 · dùng để thi công.** Bản này gộp ba nguồn:
- [OPC R1](ROADMAP_TIEP_THU_OPC_VAO_LAW_2026-12-09.md) cùng [phản biện của Claude](PHAN_BIEN_CLAUDE_ROADMAP_TIEP_THU_OPC_R1_2026-12-09.md) (quyết định operator ở §6 của file đó).
- [VBHC R1](ROADMAP_KIEM_VAN_BAN_HANH_CHINH_VI_2026-12-09.md) cùng audit của Claude (Phụ lục A).
- Khảo sát kho nguồn chính (Phụ lục B).

Hai roadmap R1 giữ làm lịch sử. Từ nay kế hoạch thi công theo bản này.

**Người soạn:** Claude (Opus 5.5), vai orchestrator. Subagent Sonnet 5.5 High đã khảo sát kho nguồn và chạy DOCX thử với checker; Claude đối chiếu lại các dòng then chốt. Reviewer Opus 5.5 Medium (chỉ đọc) đã soát bản nháp và nêu 15 phát hiện; bản này đã sửa theo các phát hiện đó.

**Cách viết tên:** "SASTECO" là tên công ty, theo tiêu đề của chuẩn biểu mẫu. "Dung_SATESCO" và "CHUAN_BIEU_MAU_SATESCO" là tên thư mục và tên file thật trên máy, giữ nguyên. Codex Main trả lời từng mục ở §6 bằng ĐỒNG Ý, SỬA hoặc BÁC trước khi nhận phần việc của mình.

## 1. Đích sản phẩm và mốc

Một người dùng giao việc văn phòng bằng tiếng Việt và nhận được ba thứ:
- Kết quả có dẫn chứng trỏ về văn bản gốc trong kho nguồn. AI đưa dẫn chứng; người dùng tự kiểm lại phần pháp lý.
- Bản Word đúng mẫu đã khai báo, theo Nghị định 30 hoặc chuẩn công ty.
- Danh sách lỗi có vị trí, và danh sách phần chưa kiểm được.

| Mốc | Phần roadmap này bổ sung | Phần vẫn còn sau roadmap này |
|---|---|---|
| 4.3 nguồn | Kho chính được khai báo cho agent (K1). Bản gốc được bổ sung vào kho (K2). Sổ project trỏ được về kho (K3, phần tính năng của `library.py`). Kiểm ngữ cảnh trích dẫn (S). | Bảo toàn ngoài khóa, W1–W4 theo bên sở hữu, ghi đồng thời. |
| 4.4 đầu ra | Kiểm bố cục theo từng section (V1). Chọn mẫu theo khai báo và giữ kiểm chung (V2). Finding gắn vị trí cho trích dẫn sai ngữ cảnh (S). Đối chiếu cách chấm (Q). | Actor và quyền trên luồng thật, định dạng khác Word/Excel, ứng xử khi host thiếu năng lực, kiểm hiển thị (V3 hoãn). |
| 4.1b | H1 là ca ngoài mẫu có đối chứng A/B. | Đối chứng nghề độc lập, chất lượng rộng hơn trên tuyến sản phẩm. |
| 4.2 | H1 thay revision và tiếp phiên. | Dừng host thật, hành trình Antigravity. |
| 4.5, 4.6 | Không bổ sung. | Giữ RC0 đã đạt; phát hành và phản hồi dùng thật theo mốc riêng. |

Bằng chứng từ roadmap này chỉ là bổ sung, không tự đổi trạng thái mốc. Đổi trạng thái mốc cần review mốc riêng. Việc dọn bản trùng ở Dung_SATESCO (phần xóa của K3) nằm ngoài mọi mốc LAW; đó là việc dọn dung lượng theo yêu cầu của operator.

**Đối chiếu mốc theo quy tắc 10.** Trạng thái lấy từ STATE và `roadmap/CATALOG_CAU_TRUC_VA_TIEN_DO.md` ngày 09/12.

| Mốc | Đã đạt, có bằng chứng | Bị chặn | Hoãn | Chưa kiểm |
|---|---|---|---|---|
| 4.1 | 4.1a đóng ngày 27/11. 4.1b: tám ca R1–R8. | C41-12 UNKNOWN (chờ quyền profile) | — | C41-01..11 còn IMPLEMENTED_UNPROVED |
| 4.2 | Đã kiểm theo phạm vi ngày 09/12: R29, ZIP ef86545e, APP/Chromium | — | Hành trình Antigravity | Dừng host thật |
| 4.3 | Đã kiểm theo phạm vi ngày 09/12: bốn ca phục hồi sync và intake | K3 chờ Codex commit `library.py` và việc chốt §7.2 | — | Bảo toàn ngoài khóa, W1–W4 |
| 4.4 | Excel173 đạt trên Excel desktop. Word A/HTML A có QA theo host. | V2 chờ thống nhất định dạng (C2). K2 chờ chốt §7.1. | V3 (bảng tràn) | Luồng Word nhiều section, mẫu nội bộ |

Mỗi brief giao cho Worker phải chép lại phần đối chiếu của đúng mốc mình phục vụ, và nêu phần lần giao đó đóng được, phần còn lại.

## 2. Quyết định operator đã chốt (09/12)

1. Ca nghiệp vụ đầu tiên là H1, báo cáo lao động. X1 (chuyển đổi hộ kinh doanh) hoãn.
2. Đáp án nội dung pháp lý lấy từ văn bản gốc trong thư viện: thư viện project và kho chính `G:\My Drive\ttport-legal`. AI chỉ đưa dẫn chứng; người dùng chịu trách nhiệm kiểm lại.
3. Agent tự cài gói ở trạng thái REVIEW trong project mock và chạy mọi phép thử cần thiết. Lệnh `pack.py confirm` chỉ chạy khi operator bảo.
4. Kho GitHub để public có chủ ý, cho web agent đọc khi audit. Luôn ghi công CC BY 4.0 cho nội dung lấy từ OPC.
5. Được dùng API key Alibaba, Claude và OpenAI.
   - Agent chọn model, và người làm khác model người chấm.
   - Trần chi phí: tổng 10 USD cho mọi provider trong Đợt 1 và Đợt 2 (§4). Operator xác nhận trong hội thoại ngày 09/12. Chạm trần thì dừng và báo; muốn chạy tiếp phải có trần mới.
   - Mỗi đợt chạy ghi provider, model, số lượt gọi và chi phí dự kiến; sau đợt ghi chi phí thực.
   - Alibaba chỉ dùng model còn quota miễn phí theo ledger. Chỉ nạp đúng biến cần dùng. Không in và không ghi khóa vào bất kỳ file nào (`API_KEYS.local.md` của CVF).
6. Quyền gọi vai (operator ngày 09/12): Scout, Worker và Reviewer được đọc nguồn, tạo file mới trong project mock và `working/`, cài gói REVIEW trong project mock, và gọi API theo mục 5.
   - Quyền này không bao gồm sửa tool của LAW, ghi vào kho Drive, hay xóa file.
   - Sửa tool và skill của LAW (K1, V1, V2): theo lệnh operator ngày 09/12 "audit rồi nhập vào roadmap final trước khi làm", thi công trong kho nguồn LAW theo quy tắc bảo trì. Operator xác nhận lại khi nhận bản này.
   - Ghi vào kho Drive (K2) và xóa file ở Dung_SATESCO (K3): chỉ làm sau khi vòng phản biện của Codex chốt các đề xuất ở §7, và operator không đổi.
   - `execution_profile.py status` hiện vẫn `NO_GRANT`. Hồ sơ grant được ghi theo từng đợt (§5).
7. Mẫu công ty là `CHUAN_BIEU_MAU_SATESCO_v1.0.docx`, duyệt 01/12/2026, nằm ở `D:\UNG DUNG AI\Dung_SATESCO\DE AN CHUAN HOA DATA BAO CAO\26.11 BIEU MAU GPT XU LY\05_BAN_NANG_CAP_V2\00_CHUAN\`.
8. Gom tài liệu nguồn của Dung_SATESCO về kho chính. Sau đó xóa bản trùng ở Dung_SATESCO cho nhẹ máy. LAW luôn có hướng dẫn để agent ở mọi project tìm được kho.

## 3. Luồng việc

Owner đề xuất ghi trong bảng. Codex xác nhận ở §6. Không agent nào sửa file đang có thay đổi chưa commit của agent khác. Hiện `tools/library.py` đang có thay đổi chưa commit của Codex.

### K · Kho nguồn

| ID | Việc và đầu ra | Owner | Phụ thuộc | Xong khi |
|---|---|---|---|---|
| K1 | Thêm mục "Kho nguồn chính dùng chung" vào `skills/local/shared/source-library/SKILL.md`. Nội dung gồm:<br>(1) Cách tìm kho: thư mục `ttport-legal` dưới các thư mục gốc của Google Drive, như `ung_dung/ttport_db.py` của kho đang làm (dòng 23 và 49). `G:\My Drive\ttport-legal` chỉ là ví dụ.<br>(2) Kho chỉ đọc.<br>(3) Cách tra: dùng `ung_dung` của kho, hoặc mở SQLite ở chế độ `mode=ro`.<br>(4) Máy không có kho thì ghi "chưa đối chiếu", không đoán.<br>(5) Nhận văn bản vào thư viện project thì đi qua intake, không chép thẳng.<br>Thêm một câu trỏ tới mục này trong đoạn thư viện nguồn của `AGENTS.md` (khoảng dòng 66–73), vì agent luôn đọc AGENTS.md, còn skill chỉ được đọc khi khớp việc. Cập nhật bản `en/` tương ứng và `MANIFEST.sha256`. Cả hai file đi theo bản nâng cấp. | Claude | Không | Một agent ở project mới, chỉ đọc AGENTS.md và skill: (a) tìm được đúng bản 30/2020/NĐ-CP id 158605, không nhầm sang id 35477; (b) khi không có kho thì ghi "chưa đối chiếu". Review độc lập đạt. |
| K2 | Gắn bản gốc cho văn bản đã có hồ sơ trong kho. Kho hiện chỉ có công cụ nhập văn bản mới (`nhap_file_nguoi_dung.py`), và công cụ này từ chối số hiệu đã có (dòng 63–68). Cần thêm một chế độ "gắn bản gốc" với các ràng buộc sau:<br>• **Cấu trúc bảng:** bảng `files` có khóa chính `(doc_id, kind)` và đường dẫn `goc/<k>/<id>.<kind>`. Với 13 văn bản đã có dòng `pdf` (bản quét), không thể thêm bản có lớp chữ cùng `kind`. Cách xử lý theo đề xuất §7.1. Phải kiểm cả `ung_dung` và `MO_TRA_CUU` có đọc được không.<br>• **Cổng chất lượng:** đi qua cùng cổng, chỉ nhận kết quả "dat". Không ghi đè file gốc đang có.<br>• **Điều kiện dừng trước khi bắt đầu:** `published_at` và hash của bản làm việc phải khớp bản trên Drive (2026-10-31T10:38:57); Drive không còn đang đồng bộ; không máy nào đang mở `MO_TRA_CUU`. Thiếu một điều kiện thì dừng.<br>• **Trình tự:** `--store-dir` trỏ vào thư mục tạm, vì mặc định của công cụ là thư mục Drive (dòng 127). Chạy trên bản làm việc. Bước xuất bản chỉ chép SQLite, nên các file `goc` mới được chép lên Drive thành một bộ có danh sách và hash.<br>• **Sao lưu và hoàn nguyên:** sao lưu file SQLite trên Drive và ghi SHA-256 trước khi xuất bản. Hoàn nguyên = khôi phục bản sao lưu, rồi xóa đúng các file `goc` trong danh sách đã thêm.<br>• **Đối tượng:** tối đa 28 file (13 có lớp chữ cho văn bản kho chỉ có bản quét, 15 cho văn bản chưa có bản gốc). Bốn file đã trượt cổng khi chạy thử (101 và 110/VBHN-BXD, 74/VBHN-VPQH, NQ 253), nên dự kiến không quá 24. File `.rtf` không qua cổng. File nào trượt thì giữ lại và ghi lý do.<br>• **Bảo trì:** công cụ nằm ở Dung_SATESCO, ngoài phạm vi quy tắc bảo trì LAW. Test đặt cạnh công cụ trong `working/tai-van-ban-phap-luat/ttport/`; review độc lập do Opus làm. | Claude (Worker Sonnet, Reviewer Opus) | §7.1 | `quick_check=ok`. Số dòng các bảng trước và sau khớp với số file đã nhận. Hash mới có trong bảng `files`, và file `goc` tương ứng có trên Drive. Bản trên Drive mở được bằng `MO_TRA_CUU`. Đã thử hoàn nguyên trên bản sao. Review độc lập đạt. |
| K3 | Phần tính năng (thuộc mốc 4.3): cho sổ `_INDEX.xlsx` trỏ được tới file trong kho chính (đường dẫn ngoài project, chỉ đọc), kèm kiểm hash.<br>Phần dọn (ngoài mốc), theo từng đợt ở Dung_SATESCO:<br>• trỏ các dòng sổ sang kho;<br>• chạy `library.py check`;<br>• chỉ xử lý bản local khi đủ hai điều kiện: SHA-256 có trong kho với kết quả "dat", và file trong kho đã tải hẳn về máy (không chỉ ở chế độ online) và băm lại khớp;<br>• chuyển file vào thư mục cách ly có ghi ngày, không xóa hẳn ngay;<br>• operator đồng ý từng đợt trước khi xóa hẳn.<br>K3 không ghi gì vào Drive. | Codex (đang giữ `library.py`) | K2; Codex commit xong thay đổi hiện tại của `library.py`; §7.2 | `check` sạch ở Dung_SATESCO. Dung lượng giải phóng được đo. Có danh sách file đã cách ly kèm hash. Review độc lập đạt. |

### S · Kiểm nguồn và ngữ cảnh (dùng chung cho OPC S1 và VBHC S07)

- **Bộ dữ liệu:** một bộ fixture, nguồn lấy từ kho chính. Bốn tình huống:
  - trích đúng nguyên văn nhưng dùng cho sai đối tượng;
  - trích đúng nguyên văn nhưng áp cho sai kỳ, ví dụ quy định có hiệu lực sau ngày giao dịch;
  - lời bên thứ ba bị gán cho tác giả bài viết;
  - nguồn đã đổi revision mà kết luận cũ vẫn được giữ.
- **Đầu ra chấm riêng hai loại:** câu trả lời nghiệp vụ (phía OPC) và finding gắn vị trí trong DOCX (phía VBHC). Một lần chạy dùng chung chỉ ghi một lần, rồi dẫn lại đúng phạm vi.
- **Hai phương án so sánh:**
  - A: LAW hiện có, gồm `source-library` và `check_quotes.py`.
  - B: A cộng gói `phap-ly` (skill `legal-research-vn`) ở trạng thái REVIEW trong project mock.
- **Tình huống nên dùng cho đáp án:** kho có hai bản 30/2020/NĐ-CP. Một bản có toàn văn và còn hiệu lực (id 158605); một bản trùng số nhưng thiếu dữ liệu (id 35477). Kho còn có văn bản hợp nhất 01/VBHN-BNV, nhưng chưa có toàn văn. Đây là tình huống thật để kiểm "cùng số hiệu, khác bản" và "đối chiếu đúng bản đang áp dụng".
- **Owner:** Codex. **Xong khi:** đáp án đã khóa, có trỏ về văn bản trong kho; A/B mỗi phương án chạy ít nhất hai lượt; người chấm dùng model khác người làm; mỗi lỗi chép lại được vị trí.

### Q · Phép đối chiếu rẻ (OPC-05)

So sáu quy tắc kiểm hợp lệ trong `evals/README.md` của OPC với ba chỗ của LAW: `skills/README.md` dòng 142, mẫu `intake-record.md` §3 và `roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md` dòng 139. Việc này chỉ đọc tài liệu, không gọi model. Phần kiểm "phiếu chấm thiếu ID" dùng script so tập ID.
- LAW đã có đủ thì OPC-05 dừng ở mức ghi nhận (DOCUMENT_PATTERN hoặc NONE).
- LAW còn thiếu thì bổ sung vài dòng vào chuẩn nghiệm thu, không nhập bộ eval của OPC.
- **Owner:** Claude. **Xong khi:** có bảng đối chiếu sáu dòng và kết luận.

### V · Kiểm văn bản Word

| ID | Việc và đầu ra | Owner | Xong khi |
|---|---|---|---|
| V1 · F07 | `tools/check_output.py` hiện chỉ đọc `sectPr` của section cuối (dòng 139). Sửa thành:<br>• đọc mọi section và nêu số section trong mỗi thông báo;<br>• cho phép trang ngang khi mẫu cho phép (chuẩn SASTECO loại B: "ngang chỉ khi bảng có trên 8 cột");<br>• trong lúc chưa sửa xong, không được in PASS cho phần chưa kiểm.<br>Thêm test nhiều section vào `tests/test_word_output.py`. Fixture dựng trong test, không dùng file ở scratchpad. Giữ hợp đồng mã thoát 0/1/2. | Claude (Worker Sonnet, Reviewer Opus) | Các ca sau cho đúng kết quả. Mỗi thông báo nêu đúng section, thuộc tính và giá trị.<br>• Bản sạch đạt.<br>• Sai lề section 1 bị báo.<br>• Sai lề section 2 bị báo.<br>• Section ngang hợp lệ không bị báo nhầm. Ca này dùng một bảng trên 8 cột, đúng điều kiện trang ngang của chuẩn SASTECO loại B. Lề đúng của trang ngang chưa có trong chuẩn, nên theo đề xuất §7.3 đáp án là "LƯU Ý", không phải lỗi phải sửa. File thử d ở Phụ lục A tự đặt lề 15/15/20/20, không có căn cứ, nên không dùng làm đáp án.<br>15 test cũ vẫn đạt. |
| V2 · F13 | Tách ba việc đang bị gộp:<br>(1) Kiểm chung (ngắt dòng cứng, dòng trống, chữ lặp sau bảng) luôn chạy.<br>(2) Mẫu được chọn theo khai báo: `--profile nd30` hoặc một file quy tắc mẫu của project, ví dụ chuẩn SASTECO loại B. Chế độ `auto` chỉ gợi ý và nêu đoạn đã gợi ra mẫu.<br>(3) Kiểm vị trí quốc hiệu là một khẳng định riêng của mẫu Nghị định 30.<br>Định dạng file quy tắc mẫu là cấu hình mới, cần Codex đồng ý trước khi làm. | Claude, sau khi thống nhất định dạng với Codex | Các ca sau đều đúng:<br>• Báo cáo nội bộ Arial có trích quốc hiệu: không bị áp Nghị định 30.<br>• Biểu mẫu loại B sai lề 5 mm: bị báo theo chuẩn SASTECO, đúng section, thuộc tính và giá trị.<br>• Không khai báo mẫu: báo rõ giới hạn và vẫn chạy kiểm chung.<br>• Quốc hiệu chỉ nằm ở đầu trang (file thử i): xử lý theo khai báo, không bỏ qua im lặng.<br>• Kiểm chung vẫn chạy khi chọn mẫu nội bộ. |
| V3 · F12 | Kiểm bảng tràn lề trên bản render. Hoãn đến khi V1 và V2 xong và có host render. Kết quả gắn với từng host; đạt trên host này không suy ra đạt trên host khác. | Để sau | Giữ NOT_RUN. |

### H · OPC H1, báo cáo lao động

- **Hai phương án:**
  - A: LAW cộng gói `hanh-chinh-nhan-su` (skill `hr-admin-vn`) ở trạng thái REVIEW trong project mock. Project mock không chứa `roadmap/` và hồ sơ webagent.
  - B: A cộng đúng tài nguyên lao động của OPC đã chọn, có ghi công CC BY ngay trong tài nguyên.
- **Danh sách tài nguyên:** ghi danh sách tài nguyên của A và B, kèm revision và hash. Hai danh sách chỉ khác nhau ở phần OPC.
- **Tiêu chí nội dung:** diện phải báo cáo, kỳ, cơ quan nhận, kênh nộp, người ký và chứng từ phải lưu. Mỗi tiêu chí trỏ về văn bản gốc trong thư viện project hoặc trong kho chính, không trỏ về file OPC. Người dùng kiểm lại phần pháp lý.
- **Người soạn đáp án** chưa đọc tài liệu OPC. Người làm bài không thấy rubric.
- **Ghi công OPC** đặt ngay trong tài nguyên, gồm: tác giả, link pin, CC BY 4.0, "đã chỉnh sửa bởi LAW" và nội dung `DISCLAIMER.md`. Thêm NOTICE của gói, theo tiền lệ `ARS-NOTICE.md`. Dòng nguồn trong `LICENSE` ghi rõ nội dung OPC theo CC BY, không theo MIT.
- **Ca văn phòng thông thường:** chạy thêm một ca không liên quan, để bắt trường hợp tài nguyên OPC bị kích hoạt nhầm.
- **Lỗi nghiêm trọng, tính theo từng dòng:** dùng revision cũ; ghi đã ký hoặc đã nộp khi mới là bản nháp; sai bên quyết định; một nghĩa vụ còn tồn bị đánh dấu xong.
- **Cách chạy và nhận:**
  - Biến thể đổi dữ kiện được viết và khóa trước khi soạn tài nguyên cho B.
  - Mỗi phương án chạy ít nhất hai lượt.
  - Chỉ nhận B khi khắc phục được lỗi đã ghi ở A, và truy được tới đoạn tài nguyên OPC đã thêm. Nếu A và B tương đương thì giữ A.
- **Owner:** Codex. **Phụ thuộc:** K1, và bộ fixture của S cho khuôn đáp án.

### Hoãn có điều kiện

| Việc | Mở khi |
|---|---|
| X1 chuyển đổi hộ kinh doanh | H1 có kết luận. |
| K1-OPC (calculator thuế) | Có nhu cầu kế toán cụ thể. |
| OPC-07, 08, 09, 10 | Có nhu cầu và người phụ trách. |
| 26 ca VBHC còn lại (F01–F06, F08–F11, F14–F16, S01–S06, S08–S10, E01–E04) | Mở theo nhóm lỗi quan sát được sau V1/V2. Ca chưa chạy giữ NOT_RUN. |
| Chia checklist 85 nghĩa vụ của OPC cho bốn gói | Một ca chứng minh có giá trị. |
| Các làn khác trong hồ sơ webagent | Awareness: kết quả ngày 07/12 là giữ LAW hiện tại, hoãn B/B′. Lawgical và plugin native nằm ngoài roadmap này. Các ca lỗi nguồn của Lawgical có thể gộp vào S nếu rẻ. |

## 4. Thứ tự

| Đợt | Việc chạy song song | Điều kiện sang đợt sau |
|---|---|---|
| 1 | K1, Q, V1, soạn fixture S, đo A của V2 (chưa sửa) | K1 và V1 qua review. Đáp án S đã khóa. |
| 2 | K2 (chỉ sau khi vòng phản biện của Codex chốt §7.1), V2 (sau C2), đo A của H1, chạy A/B của S | K2 đã xuất bản có sao lưu. Đã ghi lỗi của A ở H1. |
| 3 | K3 (sau C3 và khi §7.2 đã chốt), chạy B của H1 và review | Đủ bằng chứng theo §5 cho từng phần. |
| 4 | Xét nhận theo sáu điều kiện, tích hợp, cập nhật catalog khi operator bảo | Không còn phần nào ở trạng thái chưa ghi kết quả. |

## 5. Quy tắc chung khi thi công

- **Đáp án:**
  - Lấy từ văn bản trong kho hoặc thư viện project, có số id hoặc điều khoản. Phần thể thức lấy theo mục của chuẩn SASTECO v1.0 hoặc Nghị định 30 trong kho.
  - Đáp án khóa bằng hash trước khi chạy.
  - Người chấm không phải người làm.
- **Cách đếm:**
  - Báo riêng ba số: lỗi cài sẵn phát hiện được trên tổng số lỗi trong phạm vi cam kết; báo nhầm trên bản sạch; số tiêu chí chưa kiểm được.
  - Chưa kiểm được không tính là phát hiện, cũng không tính là bản sạch đạt.
  - Công cụ không được in PASS cho phần nó không kiểm.
- **Quyền:** mỗi đợt ghi một hồ sơ grant ở `working/<đợt>/` theo mẫu `working/office-route-grant-20261129/`, và thu hồi khi xong. Chỉ K2 được ghi vào kho Drive. K3 không ghi gì vào Drive.
- **Chi phí:** theo §2 mục 5.
- **Bảo trì LAW:** sửa tool và skill theo `roadmap/QUY_TAC_BAO_TRI_LAW.md`.
  - Tự xem diff, thêm test, giữ EOL của từng file.
  - K2, K3 và V2 chạm dữ liệu, ranh giới nguồn hoặc cấu hình, nên cần review độc lập trước khi gọi là xong.
- **Ghi công:** dòng nguồn OPC trong `LICENSE` bổ sung "CC BY 4.0" kèm link giấy phép. Từng tài liệu biên soạn lại mang khối ghi công riêng.
- **Checkpoint:** sau mỗi bước, ghi phần đã xong, phần còn lại và cách tiếp tục vào HANDOFF và STATE.

## 6. Codex trả lời (điền ĐỒNG Ý / SỬA / BÁC)

Vòng phản biện này do operator giao. Ngoài C1–C5, Codex trả lời luôn ba đề xuất ở §7 và mọi điểm khác Codex thấy cần sửa. Ghi phản biện thành file trong `roadmap/`.

| Mục | Nội dung cần trả lời |
|---|---|
| C1 | Phân owner ở §3: K3, S và H1 cho Codex; K1, K2, Q, V1 và V2 cho Claude. |
| C2 | Định dạng file quy tắc mẫu cho V2. |
| C3 | Thời điểm commit thay đổi hiện tại của `tools/library.py`, để K3 bắt đầu. |
| C4 | Sáu điểm P1–P6 trong phản biện OPC, coi như đã nhập vào H1 và §5. |
| C5 | Dòng nguồn OPC trong `LICENSE` (thay đổi chưa commit, do Codex thêm): Codex giữ và bổ sung CC BY 4.0 theo §3 H. |

## 7. Đề xuất của Claude cho ba điểm còn mở

Operator giao Claude nêu đề xuất. Roadmap này sẽ qua thêm một vòng phản biện của Codex. Các đề xuất dưới đây là mặc định để thi công, trừ khi Codex phản biện được hoặc operator đổi.

1. **K2, gắn bản gốc vào kho: làm.**
   - Thêm chế độ "gắn bản gốc" vào bộ công cụ kho. Xuất bản lên Drive có sao lưu và có cách hoàn nguyên như §3.
   - Với 13 văn bản kho chỉ có bản quét: **thêm** một loại file mới cho bản có lớp chữ, ví dụ `pdf_text`, và sửa trình tra cứu (`ung_dung`, `MO_TRA_CUU`) để ưu tiên đọc loại này. Không thay bản quét.
   - Lý do: không mất bản nào, và bản có lớp chữ trích dẫn được.
   - Phương án bị loại: thay bản quét và giữ bản quét trong bản sao lưu. Phương án này đơn giản hơn nhưng làm bản quét rời khỏi kho.
   - Không làm K2 thì tối đa 28 file (dự kiến 24 qua cổng) nằm lại ở Dung_SATESCO.
2. **K3, năm file khác byte: trỏ sổ sang bản trong kho.**
   - Đối chiếu nội dung trước: số hiệu, trích yếu và số trang, cộng với so lớp chữ nếu cả hai bản đều có.
   - Nếu khớp: trỏ sổ sang bản trong kho, tăng revision của dòng sổ, đưa mức xác minh về "Cần đối chiếu" theo quy tắc của `source-library`, rồi cách ly bản local.
   - Nếu lệch: giữ bản local và ghi lý do.
3. **V1, lề trang A4 ngang: chưa áp số nào.**
   - Bộ mẫu Word V2 của SASTECO hiện không có section ngang nào: quét thư mục `05_BAN_NANG_CAP_V2` cho 0 section ngang. Vì vậy không có thực tế để làm căn cứ.
   - Đề xuất: với section ngang, checker kiểm khổ A4 và điều kiện được dùng trang ngang (bảng trên 8 cột). Lề chỉ báo ở mức "LƯU Ý — chuẩn chưa quy định lề trang ngang", không báo lỗi phải sửa.
   - Khi chuẩn SASTECO bổ sung lề trang ngang thì cập nhật file quy tắc mẫu (V2). Không cần sửa code.

## Phụ lục A · Audit VBHC R1 (trả lời §6 của VBHC R1)

**Cách kiểm:**
- Subagent Sonnet dựng DOCX thử trong scratchpad, gồm 11 file, rồi chạy `python -X utf8 -B tools/check_output.py`.
- Chạy `pytest tests/test_word_output.py`: 15/15 đạt.
- Claude chạy lại ca sai lề section 1 và cho cùng kết quả.
- Chưa render bằng Word hay LibreOffice.

| Câu | Phát hiện và bằng chứng | Tác động | Sửa tối thiểu | Kết luận |
|---|---|---|---|---|
| 1. Phép thử 5 mm | Font và cỡ chữ đều sạch, chỉ sai lề trái 5 mm ở section 1. Kết quả: exit 0, "CHECKED — PASS within supported scope". Sai ở section 2 thì bị báo, nhưng thông báo không nêu số section. Nguyên nhân: dòng 139 chỉ đọc `sectPr` ở cấp thân bài, tức section cuối. Phạm vi in ra có ghi "section cuối", nhưng dòng kết luận vẫn ghi PASS. Lề đầu và chân trang chưa được kiểm. | Cao: kết luận đạt sai. | V1. Ca dùng để bác bỏ: section 2 ngang hợp lệ, lề 15/15/20/20. Một vòng lặp sửa vội sẽ báo nhầm cả ba lề của ca này. | Đủ để thử |
| 2. F13 | Có trộn hai việc. Chế độ `auto` bật Nghị định 30 khi thấy chuỗi quốc hiệu ở bất kỳ đoạn nào trong thân bài, kể cả đoạn trích và ô bảng; nó không quét đầu trang. Hai file Arial giống nhau, chỉ khác một dòng trích quốc hiệu: file có dòng trích bị báo 3 lỗi, file không có thì đạt. Chế độ `none` bỏ toàn bộ kiểm bố cục, kể cả kiểm chung. Bằng chứng thật: chuẩn SASTECO v1.0 dặn dùng `--profile none` cho loại B, nên lề 15/15/20/15 của loại B hiện không được kiểm. | Cao: báo nhầm ở báo cáo nội bộ, và bỏ sót ở biểu mẫu công ty. | V2: tách ba việc như §3. | Sửa trước khi thử B; đo A ngay được |
| 3. UNKNOWN | Checker không có trạng thái UNKNOWN. Các trạng thái gần tương đương: exit 2 (không kiểm được file), "LƯU Ý" (exit 1, không chặn), và UNVERIFIED (exit 2) ở `check_quotes.py`. Dùng hợp lý: nguồn trích thiếu loại nguồn thì báo UNVERIFIED. Che lỗi: F07 hiện ra PASS, còn tệ hơn UNKNOWN. Bảng tràn hoàn toàn không được kiểm, và kết quả có thể khác giữa hai host. | Trung bình | Cách đếm ở §5. Không in PASS cho phần chưa kiểm. Đáp án F12 gắn với từng host. | Sửa cách đếm trước khi thử |
| 4. Ai khóa đáp án | Thể thức Nghị định 30: kho có 30/2020/NĐ-CP id 158605, có toàn văn; văn bản hợp nhất 01/VBHN-BNV chưa có toàn văn, nên phải xác định bản áp dụng. Mẫu công ty: chuẩn SASTECO v1.0, duyệt 01/12. Nội dung: văn bản trong kho, người dùng kiểm lại. Thử đưa câu đúng nguyên văn nhưng sai kỳ qua quy trình: `check_quotes.py` trả MATCH cho cả câu đúng lẫn câu sai, vì công cụ này không có tham số đối tượng hay kỳ (`tools/check_quotes.py` dòng 5 và 27). Cần bước kiểm áp dụng theo `legal-research-vn`. | Trung bình | Luồng S. | Đủ để thử, sau khi khóa đáp án S |
| 5. Xếp ca và ghép OPC | Xếp theo giá trị và chi phí: F07 (rẻ, kết quả xác định, không tranh chấp đáp án), F13 (giá trị cao, cần thống nhất định dạng), S07 (dùng chung với OPC S1), F12 (phụ thuộc host, đắt). Mở F07 riêng trong khi S07 chờ đáp án được, vì hai ca không phụ thuộc nhau. | — | Thứ tự ở §4. | — |

**Phát hiện thêm về VBHC R1:**
- Handoff của webagent chỉ ghi blob SHA, không có commit pin. Nếu chỉ học ý tưởng, ví dụ cách thử bằng đột biến của ND30, thì ghi là ý tưởng. Nếu lấy mã của upstream thì phải pin commit và kiểm giấy phép trước.
- File handoff VBHC được thêm vào thư mục hồ sơ lúc 19:58, sau khi `MANIFEST.sha256` đã lập, nên file này không có hash trong manifest.

## Phụ lục B · Khảo sát kho nguồn chính (09/12, chỉ đọc)

- **Kho:** `G:\My Drive\ttport-legal\ttport_legal.sqlite`, xuất bản 2026-10-31. Có 79.226 văn bản và 2.828 file gốc.
- **Công cụ:** nằm ở `D:\UNG DUNG AI\Dung_SATESCO\working\tai-van-ban-phap-luat\ttport\`.
  - `nhap_file_nguoi_dung.py` chỉ nhập văn bản mới và chưa từng chạy trên kho thật: chưa có id nào từ 900000000 trở lên.
  - `xuat_ttport.py --buoc xuat-ban` chép đè file SQLite trên Drive và không tự sao lưu bản cũ.
- **Dung_SATESCO `references/legal`:**
  - Có 480 file được so. 445 file đã có trong kho, cùng hash, kết quả "dat", file gốc tồn tại.
  - 35 file còn lại chia như sau:
    - 5 file: kho đã có bản gốc khác byte.
    - 13 file: kho chỉ có bản quét, còn bản ở Dung_SATESCO có lớp chữ.
    - 16 file: kho có hồ sơ nhưng chưa có bản gốc; một trong số này là file `.rtf`.
    - 1 file README.
    - 0 văn bản chưa có hồ sơ trong kho.
  - Bảng chi tiết: `C:\Users\DELL\AppData\Local\Temp\claude\s\628553913230\scratchpad\kho_absorb\35_files.csv`.
- **Sổ của Dung_SATESCO:** `references/_INDEX.xlsx` có 479 dòng trỏ vào `references/legal`. Xóa file local khi chưa trỏ sổ sang kho sẽ làm `library.py check` báo thiếu file.
- **Chưa kiểm:**
  - bản làm việc và bản Drive có còn trùng nhau không;
  - cổng chất lượng với đúng số hiệu của ba văn bản hợp nhất và Nghị quyết 253;
  - nội dung bản quét trong kho so với bản có lớp chữ.
