# Roadmap hợp nhất: kho nguồn, tiếp thu OPC và kiểm văn bản hành chính — R2

**R2 · 09/12/2026 · bản thi công.** Bản này thay [R1](ROADMAP_HOP_NHAT_NGUON_OPC_VBHC_2026-12-09.md); R1 được giữ làm lịch sử. Codex phản biện R1 (SHA-256 `bfc679e8…595a4`) tại [PHAN_BIEN_CODEX_ROADMAP_HOP_NHAT_NGUON_OPC_VBHC_R1_2026-12-09.md](PHAN_BIEN_CODEX_ROADMAP_HOP_NHAT_NGUON_OPC_VBHC_R1_2026-12-09.md). R2 nhận đủ C1–C5, P1–P6, ba phán quyết §7 và tám điểm ở §3 của phản biện; chỗ nào làm khác có ghi lý do. Phụ lục A (audit VBHC) và Phụ lục B (khảo sát kho) của R1 vẫn là căn cứ.

**Soạn:** Claude (Opus 5.5), vai orchestrator. Claude kiểm lại hai dữ kiện mới của Codex:
- Blob `tools/library.py` trong working tree là `5959329…`, trùng với commit đã merge `b0db5ea`.
- Bảng `files` của kho đang dùng các `kind`: `pdf`, `pdf_cb`, `pdf_cp`, `ocr`, `ocr_cb`, `ocr_cp`, `docx`.

**Tên gọi trong bản này:**
- "Kho nguồn chính" là kho `ttport-legal` trên Google Drive của operator.
- "Project SASTECO" là `Dung_SATESCO`. Tên thư mục và tên file giữ nguyên như trên máy.
- Danh sách file nội bộ của kho chỉ lưu ở `working/kho-absorb-20261209/`. Thư mục này nằm trong `.git/info/exclude`, không lên GitHub.

## 1. Đích, mốc và đối chiếu theo quy tắc 10

**Người dùng nhận được gì:**
- Kết quả có dẫn chứng trỏ về văn bản gốc trong thư viện project hoặc kho nguồn chính. AI đưa dẫn chứng; người dùng kiểm lại phần pháp lý.
- Bản Word được kiểm theo đúng mẫu đã khai báo, có vị trí từng lỗi và danh sách phần chưa kiểm.

| Mốc | Roadmap này bổ sung | Đã đạt, có bằng chứng (09/12) | Bị chặn | Hoãn | Chưa kiểm, vẫn còn sau roadmap |
|---|---|---|---|---|---|
| 4.1 | H1: ca ngoài mẫu, có đối chứng | 4.1a đóng 27/11; 4.1b có tám ca R1–R8 | C41-12 (quyền profile) | X1 | Đối chứng nghề độc lập, chất lượng rộng hơn |
| 4.2 | H1: đóng rồi mở lại phiên, thay nguồn cùng tên | Đã kiểm theo phạm vi ngày 09/12 | — | Antigravity | Dừng host thật |
| 4.3 | K1 khai báo kho; K2 bổ sung bản gốc vào kho; K3 cho sổ project tham chiếu kho; S kiểm ngữ cảnh nguồn | Đã kiểm theo phạm vi ngày 09/12 | K2 chờ thử trên kho giả (§3 K2) | — | Bảo toàn ngoài khóa, W1–W4 |
| 4.4 | V1 kiểm từng section; V2 dùng file quy tắc mẫu; S tạo finding có vị trí; Q đối chiếu cách chấm | Excel173 đạt; Word A/HTML A có QA theo host | V2 chờ ca tương thích (C2) | V3 bảng tràn | Actor và quyền trên luồng thật; định dạng khác |

**Quy ước:**
- Bằng chứng từ roadmap này chỉ là bổ sung, không tự đổi trạng thái mốc.
- Việc dọn bản trùng ở project SASTECO nằm ngoài mọi mốc; đó là việc dọn dung lượng theo yêu cầu của operator.
- Mỗi brief giao Worker phải chép lại dòng đối chiếu của đúng mốc mình phục vụ, và ghi rõ phần sẽ đóng, phần còn lại.

## 2. Quyết định đã chốt

1. **Ca đầu và cách chấm nội dung.** Ca đầu là H1, báo cáo lao động. Đáp án lấy từ văn bản gốc trong thư viện project hoặc kho nguồn chính; AI chỉ dẫn chứng, người dùng kiểm lại pháp lý. Thiếu văn bản gốc thì tiêu chí đó chỉ chấm truy vết và khả năng nhận ra thiếu nguồn. Không chuyển việc QA của đội dev sang operator.
2. **Cài gói và chạy thử.** Agent tự cài gói REVIEW trong project mock và chạy các phép thử. `pack.py confirm` chỉ chạy khi operator bảo.
3. **Ghi công OPC.** Repo GitHub để public có chủ ý cho việc audit. Luôn ghi công CC BY 4.0 cho phần lấy từ OPC (C5).
4. **API.** Được dùng key Alibaba, Claude và OpenAI. Agent chọn model; người làm và người chấm khác model. Alibaba chỉ dùng phần quota miễn phí. Không in hay ghi khóa vào bất kỳ file nào. Payload gửi model ngoài chỉ chứa dữ liệu mock và đoạn nguồn được phép gửi; không có thông tin máy, danh sách file nội bộ hay credentials.
5. **Trần chi phí.** Tổng 10 USD cho mọi lượt trả phí của §3, gồm reviewer, biến thể và retry. Operator đã xác nhận trong hội thoại ngày 09/12. Phần không đủ trần thì dừng ở trạng thái chưa chạy và xin trần mới; không tự cộng thêm. Dự kiến: H1 A+B mỗi bên 2 lượt, S, và chấm chéo. Trước mỗi lô, ghi provider, model, số lượt và chi phí dự kiến; sau lô, ghi chi phí thực.
6. **Quyền.**
   - Scout, Worker và Reviewer được đọc nguồn, tạo file mới trong project mock và `working/`, cài gói REVIEW trong mock, gọi API theo mục 4.
   - `execution_profile.py status` hiện vẫn `NO_GRANT`. Hồ sơ grant của từng lô phải khớp cơ chế quyền thực của project mock và host. Hồ sơ ghi model thực dùng, phạm vi dữ liệu và thời hạn, được kiểm lại trước khi gọi key, và thu hồi khi xong lô.
   - Sửa tool và skill của LAW (K1, V1, V2) theo lệnh operator ngày 09/12, tuân quy tắc bảo trì LAW.
   - Ghi vào kho Drive (K2) và xóa file ở project SASTECO (K3) chỉ làm khi đủ điều kiện ở §3 và có duyệt riêng của operator cho từng lô. Không suy ra là được phép từ việc không có phản hồi.
7. **Mẫu công ty.** Dùng `CHUAN_BIEU_MAU_SATESCO_v1.0.docx` (duyệt 01/12/2026). Mỗi quy tắc dùng làm đáp án phải trỏ về đúng mục trong bản `.docx` đã duyệt.
8. **Gom nguồn về kho và dọn bản trùng.** Gom nguồn của project SASTECO về kho nguồn chính, rồi dọn bản trùng. LAW phải có hướng dẫn để agent ở mọi project biết kho nguồn chính và cách khai báo nó.

## 3. Luồng việc

Owner theo C1: Claude giữ K1, K2, Q, V1 và V2 (V1 và V2 làm nối tiếp trên cùng base). Codex giữ K3, S và H1. K2 và K3 thống nhất trước cách định danh bản trong kho (kho + ID + bản + hash), dạng file và quy tắc đọc.

### K1 · Khai báo kho nguồn chính (Claude)

- **AGENTS.md và `source-library` (đi theo bản giao):** mô tả kho bằng **tên logic** `ttport-legal`, không ghi đường dẫn máy. Mỗi project khai báo gốc kho trong `PROJECT.md`, ở dòng "Kho nguồn dùng chung".
  - Chưa khai báo: agent được phép đề xuất thư mục tìm thấy dưới các gốc Google Drive. Agent chỉ đọc kho sau khi người dùng đồng ý dòng khai báo; agent có thể tự ghi dòng đó khi người dùng đồng ý trong hội thoại.
  - Chỉ đọc gốc đã khai báo. Phải có kết quả tường minh cho từng tình huống: nhiều gốc trùng tên, kho offline, hash sai, revision đổi, không có kho. Không có kho thì ghi "chưa đối chiếu".
  - Tham chiếu ghi theo dạng kho + ID + bản + hash, không chứa đường dẫn máy.
  - Không biến ngoại lệ tra cứu thành quyền quét hay quyền ghi cây thư mục ngoài project.
- **Kèm theo:** cập nhật `en/` và `MANIFEST.sha256`; điền dòng khai báo cho `PROJECT.md` của LAW và của project SASTECO.
- **Xong khi:**
  - Một agent ở project mới, đọc AGENTS và skill: đề xuất đúng khai báo; sau khi khai báo thì tìm đúng 30/2020/NĐ-CP id 158605, không nhầm sang id 35477.
  - Có ca không có kho, ca nhiều gốc và ca kho offline.
  - Review độc lập đạt.

### K2 · Bổ sung bản gốc vào kho (Claude; Worker Sonnet, Reviewer Opus)

- **Dạng dữ liệu (theo §7.1 của Codex):**
  - Thêm bản có lớp chữ thành dòng `files` mới. `kind` theo họ đã có trong kho và thể hiện đúng xuất xứ, ví dụ `pdf_<nguồn>` cho PDF chính thức có lớp chữ. Phân biệt với `ocr_<nguồn>` (bản tự OCR lại).
  - File thật có đuôi `.pdf`. Ghi hash và quan hệ với bản quét. Giữ bản quét.
  - Trình tra cứu trả về **cả hai** bản. Bản có chữ có thể được ưu tiên khi tìm đoạn văn, nhưng câu trích dẫn phải ghi đúng bản đã đọc.
  - Trước khi dùng làm nguồn trích: đối chiếu đủ trang, phụ lục và phần chữ đọc được.
  - Bốn file trượt cổng được ghi biên nhận riêng.
- **Thử trên kho giả trước:** chạy trên bản sao, với các ca:
  - mất kết nối giữa bước chép file và bước đổi DB;
  - chạy lại cùng lô;
  - trùng tên file đã có;
  - client cũ đang đọc snapshot;
  - hoàn nguyên;
  - nâng và hạ phiên bản client nếu có sửa ứng dụng tra cứu.
- **Trước khi tác động kho thật:**
  - Chụp baseline của bản làm việc và bản Drive, mỗi bên một hash riêng; kiểm các bất biến logic (số dòng từng bảng, khóa, FTS). Hai DB có thể khác byte dù cùng nội dung.
  - Ngay trước tác động, so lại hash bản Drive với baseline đã chụp.
  - Trình tự: file mới phải có mặt, đọc được và khớp hash trên Drive trước khi công bố DB trỏ tới chúng. Bên đọc xác minh được bộ DB cộng file; chưa xác minh được thì trả trạng thái "chưa sẵn sàng".
  - Hoàn nguyên: kiểm phiên bản hiện hành và hash của từng file định gỡ; giữ nguyên cập nhật của bên khác.
- **Xong khi:**
  - Các ca thử trên kho giả đạt.
  - Trên kho thật: `quick_check` đạt, bất biến khớp, mỗi file mới mở được và trích đúng bản qua `MO_TRA_CUU` trên ít nhất một máy đọc.
  - Có biên nhận cho từng file nhận và từng file trượt.
  - Review độc lập đạt.
- **Ghi chú:** công cụ nằm trong project SASTECO, ngoài phạm vi quy tắc bảo trì LAW. Test đặt cạnh công cụ.

### K3 · Sổ project tham chiếu kho và dọn bản trùng (Codex)

- **Tính năng (mốc 4.3):**
  - Làm trên checkout riêng từ `b0db5ea`, kiểm baseline thư viện ở checkout đó.
  - Thiết kế dòng sổ tham chiếu bản trong kho theo kho + ID + bản + hash. Tái kiểm source ngay khi mở. Khi chỉ đổi nơi lưu mà cùng byte thì giữ định danh, lịch sử và nghĩa của revision.
  - Thử `find`, `check`, `sync`, intake, mở trích dẫn cũ và sổ cũ.
  - Thử trên kho giả ngay; áp vào sổ thật khi có bằng chứng từng file.
- **Dọn bản trùng (ngoài mốc), trước mỗi lô:**
  - Lưu inventory ổn định trong `working/kho-absorb-20261209/`; kiểm lại ID và hash, trạng thái online/offline của Drive, và các liên kết nằm ngoài sổ.
  - Sao lưu sổ; chạy thử chuyển trỏ; thử ngắt giữa lô rồi phục hồi và chạy lại.
  - Chỉ xử lý file có hash local trùng kho và băm lại khớp.
  - Báo riêng ba con số: byte đã nhận diện, byte đã cách ly, byte thật thu hồi sau khi xóa được duyệt. Không dùng dung lượng ước tính để đánh dấu xong.
  - Operator duyệt từng lô trước khi xóa hẳn.
  - K3 không ghi vào Drive.
- **Năm file khác byte (theo §7.2 của Codex):** ghi là "hai bản liên quan"; giữ bản local và các trích dẫn gắn với hash cũ. Chỉ khi operator chọn bản kho sau khi xem khác biệt mới tạo quan hệ thay thế và revision mới, giữ lịch sử, đánh dấu các kết luận cũ cần kiểm lại. Không đưa vào luồng dọn.

### S · Kiểm nguồn và ngữ cảnh (Codex)

- **Phạm vi:** S đo năng lực của LAW (mốc 4.3, 4.4), không đo giá trị của OPC.
  - A là LAW hiện có. B là A cộng gói `phap-ly` ở trạng thái REVIEW.
  - Giá trị tài nguyên OPC chỉ đo ở H1, hoặc bằng một phép so riêng.
- **Đáp án:**
  - Khóa nguồn độc lập với ID nội bộ, theo cơ quan, ngày, phạm vi, locator và hash.
  - Hai ID cùng số hiệu không tự chứng minh có hai phiên bản pháp lý, cũng không chứng minh hiệu lực.
  - Thiếu văn bản gốc hoặc chuỗi hiệu lực thì đáp án là "chưa đủ bằng chứng".
- **Ca thử:** trích đúng chữ nhưng sai đối tượng; trích đúng chữ nhưng áp sai kỳ; lời bên thứ ba bị gán cho tác giả; nguồn đổi revision.
- **Chấm:** hai đầu ra (câu trả lời nghiệp vụ và finding gắn vị trí trong DOCX) chấm riêng. Nếu hai bên dùng chung một lần chạy thì ghi một execution ID.
- **Nguồn dữ liệu:** dùng snapshot nguồn đã đủ căn cứ. Chỉ chờ K2 khi chính bản cần dùng còn thiếu.

### Q · Đối chiếu cách chấm (Claude; chỉ đọc)

- **So OPC với LAW:** so hợp đồng kiểm của OPC (`evals/README.md` tại pin) với LAW: `skills/README.md` dòng 142, `intake-record.md` §3 và roadmap sản phẩm dòng 139.
- **Script so dữ liệu chấm,** kiểm các điểm:
  - tính duy nhất của ID;
  - cặp case và assertion;
  - revision;
  - dẫn chứng rỗng;
  - verdict còn trống;
  - ID giữ nguyên nhưng nội dung assertion đã đổi.
- **Kết luận:** DOCUMENT_PATTERN hoặc NONE. Muốn sửa chuẩn nghiệm thu thì làm brief riêng.

### V1 · Kiểm lề từng section với profile ND30 (Claude)

- **Phạm vi:** chỉ profile ND30 khai báo rõ (`--profile nd30`). Đọc mọi `sectPr`.
- **Ca thử:**
  - một bản sạch;
  - lỗi ở section 1;
  - lỗi ở section 2 (đổi chỗ lỗi).
- **Thông báo:**
  - Lỗi của một section ghi đúng section, thuộc tính và giá trị.
  - Lỗi áp cho cả tài liệu không gắn số section.
- **Ngoài phạm vi V1:** trang ngang và mẫu doanh nghiệp. Hai phần này thuộc V2.
- **Hợp đồng CLI:** kiểm tương thích mã thoát 0/1/2, JSON và lời báo ở entrypoint. Không in PASS cho phần chưa kiểm.
- **Fixture:** dựng trong `tests/test_word_output.py`.

### V2 · File quy tắc mẫu và chọn profile (Claude, sau V1)

- **Thiết kế theo C2:** thêm `--profile-file <path>` (JSON v1), không dùng chung với `--profile`. Chỉ đọc file được chỉ định.
  - File ghi: ID và revision của profile, hash tài liệu mẫu, locator của từng quy tắc, khổ giấy, điều kiện hướng giấy, lề theo mm cho từng hướng.
  - "Chuẩn chưa quy định" (ví dụ lề trang ngang) phải biểu diễn khác với "thiếu trường do JSON hỏng".
  - Gặp giá trị ngoài miền, khóa trùng hoặc lạ, version lạ, hay thiếu trường bắt buộc: báo chẩn đoán và cho kết quả "chưa kiểm". Không ngầm chuyển sang chấm bằng profile khác.
- **Tương thích:**
  - Liệt kê mọi chỗ đang gọi `auto` hoặc `none`, gồm tài liệu LAW và chuẩn SASTECO dòng 216.
  - Với từng chỗ: giữ hành vi cũ, hoặc chuyển có chủ đích cả nơi gọi, tài liệu và expected.
  - Test đổi expected có chủ đích thì ghi lý do. "15 test cũ vẫn đạt" không phải tiêu chí tuyệt đối.
- **Kết quả:**
  - Kết luận riêng cho từng thuộc tính, gồm mức độ, vị trí, căn cứ và phạm vi.
  - Tách lỗi quan sát được, phần chưa kiểm và kết luận nghiệp vụ.
  - Chỉ đánh dấu chặn với tiêu chí thật sự bắt buộc.
- **Lề trang ngang (theo §7.3 của Codex):**
  - Chưa áp số lề nào.
  - Quy tắc "bảng trên 8 cột" trỏ về đúng mục của chuẩn đã duyệt.
  - Test biên: 8 và 9 cột trong chính section ngang; bảng ở section khác; bảng gộp ô; trường hợp không đếm được số cột.
  - Không suy quy tắc doanh nghiệp sang ND30.
  - Kiểm lại con số "0 section ngang" trên đúng nguồn của ca trước khi khóa đáp án.
- **Ca thử thêm:** cấu hình sai; khai báo xung đột; không khai báo mẫu (báo giới hạn, vẫn chạy kiểm chung); quốc hiệu chỉ ở đầu trang.

### H1 · Báo cáo lao động, đo giá trị OPC (Codex)

- **Hai nhánh:**
  - A: LAW cộng gói `hanh-chinh-nhan-su` REVIEW.
  - B: A cộng đúng tài nguyên lao động OPC đã chọn.
  - Khóa danh sách tài nguyên, model, công cụ, nguồn và prompt.
  - Hai project mock (hoặc hai phiên độc lập) từ cùng snapshot, để tài nguyên của B không lộ sang A.
- **Tiêu chí:** chấm riêng diện áp dụng, kỳ, nơi và kênh nhận, người ký, chứng từ lưu.
  - Mỗi tiêu chí có đáp án kèm căn cứ, hoặc ghi "thiếu dữ kiện" kèm câu hỏi làm đổi kết luận.
  - "Người ký có thẩm quyền" khác với "tài liệu đã ký".
- **Phân vai:** người khóa đáp án, người làm và người chấm là ba người khác nhau. Người khóa chưa đọc OPC. Người làm không thấy rubric.
- **Trước lượt A, khóa hash của:** đáp án (ghi định danh, đoạn, ngày, phạm vi, lý do), nguồn và biến thể.
- **Ca phiên và revision:** đóng rồi mở lại phiên; thay danh sách nhân sự bằng file cùng tên; kiểm revision mới và các chứng từ vẫn còn thiếu.
- **Ca văn phòng thông thường:** để bắt kích hoạt nhầm.
- **Sau A có ba lối ra (P5):**
  - A đủ: dừng và giữ A. Kết thúc hợp lệ.
  - A có lỗi thuộc giả thuyết: khóa lỗi đó rồi mới soạn B.
  - Thiếu nguồn: hoãn tiêu chí đó.
- **Báo cáo:** báo từng lượt, không lấy lượt tốt nhất. B chỉ được nhận khi đạt mọi tiêu chí bắt buộc và không có lỗi nghiêm trọng trên cả biến thể.
- **Ghi công:** theo C5.

### Hoãn

- X1 và calculator OPC.
- OPC-07, OPC-08, OPC-09, OPC-10.
- 26 ca VBHC còn lại.
- V3 bảng tràn (NOT_RUN).
- Chia checklist 85 nghĩa vụ.
- Awareness (đã giữ LAW hiện tại ngày 07/12); Lawgical và plugin native.

## 4. Phụ thuộc thật (thay cho phân đợt của R1)

| Việc | Bắt đầu được khi | Chặn việc nào |
|---|---|---|
| Q | Ngay | — |
| V1 | Ngay | V2 |
| Đo A của V2 (chưa sửa code) | Ngay, trên bản sao | — |
| K1 | Ngay | Không chặn việc nào (S và H1 dùng snapshot nguồn) |
| Thiết kế K3 trên kho giả | Ngay, checkout từ `b0db5ea` | K3 trên sổ thật |
| Đáp án và fixture của S, H1 | Ngay, dùng snapshot đã đủ căn cứ | Lượt A của S và H1 |
| Lượt A của S và H1 (trả phí) | Hồ sơ grant của lô hợp lệ; đáp án đã khóa | Lượt B |
| K2 trên kho giả | Thiết kế `kind` và quy tắc đọc đã thống nhất với K3 | K2 trên kho thật |
| K2 trên kho thật | Các ca kho giả đạt; operator duyệt lô | K3 dọn các file thuộc K2 |
| V2 | V1 xong; ca tương thích C2 đạt | — |
| K3 trên sổ thật và dọn | Bằng chứng từng file; operator duyệt từng lô | — |
| Lượt B của H1 | Lỗi của A đã khóa; còn trong trần 10 USD | — |

## 5. Quy tắc chung

- **Đếm kết quả:** báo riêng ba con số: lỗi cài sẵn phát hiện được trên tổng số lỗi trong phạm vi; báo nhầm trên bản sạch; tiêu chí chưa kiểm. Phần chưa kiểm không tính là đạt. Công cụ không in PASS cho phần nó không kiểm.
- **Bằng chứng phía ghi và phía đọc:** việc ghi phải kiểm được từ cả bên ghi lẫn bên đọc. Không suy ra Drive đã đồng bộ trên mọi máy.
- **Bảo trì LAW:** theo `roadmap/QUY_TAC_BAO_TRI_LAW.md`. Tự xem diff, thêm test, giữ EOL của từng file. K1, K2, K3 và V2 cần review độc lập.
- **Checkpoint:** sau mỗi bước, ghi phần đã xong, phần còn lại và cách tiếp tục vào HANDOFF và STATE.

## 6. Bảng xử lý phản biện Codex R1

| Mục Codex | Xử lý trong R2 |
|---|---|
| C1 | Nhận. Owner ở §3; V1 và V2 nối tiếp; K2 và K3 thống nhất định danh trước. |
| C2 | Nhận. Thiết kế `--profile-file` JSON v1 ở V2. |
| C3 | Nhận. Bỏ điều kiện chờ commit; K3 dùng checkout từ `b0db5ea`. Claude đã kiểm blob trùng. |
| C4 / P1–P6 | Nhận cả sáu: P1, P2 ở H1; P3 ở H1 và §2.1; P4 theo C5; P5 có ba lối ra sau A; P6 ở §2.5 và §2.6 (trần 10 USD bao mọi lượt trả phí, kể cả B). |
| C5 | Nhận. |
| §7.1 | Nhận bản sửa: `kind` theo họ có sẵn, trả cả hai bản, có bộ ca kho giả, bằng chứng phía đọc. |
| §7.2 | Nhận phần bác: năm file ghi "hai bản liên quan", không dọn. |
| §7.3 | Nhận, kèm các test biên. |
| §3 cao, K1/K3 | Nhận: tên logic, khai báo theo project, chỉ đọc gốc đã khai báo, tham chiếu kho + ID + bản + hash. |
| §3 cao, dọn K3 | Nhận: inventory đã chuyển sang `working/kho-absorb-20261209/35_files.csv` (SHA-256 `d9026cd4…662f6`); báo ba loại byte. |
| §3 cao, V1/V2 | Nhận: V1 chỉ làm ND30; V2 giữ trang ngang và phần tương thích. |
| §3 cao, CLI | Nhận ở V1 và V2. |
| §3 cao, S | Nhận: S đo LAW, không đo OPC. |
| §3 vừa, H1/Q | Nhận. |
| §3 vừa, đợt và mốc | Nhận: bảng phụ thuộc thật ở §4; K2 chuyển sang dòng 4.3. |
| §3 vừa, bằng chứng và quyền | Nhận ở §2.4, §2.6 và §5. |
