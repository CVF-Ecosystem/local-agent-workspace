# Brief cho Codex: G6 Cargo 3D, phần trình bày (tô màu theo thuộc tính, thẻ thông tin, bộ ảnh báo cáo)

**Ngày:** 08/12/2026.
**Người giao:** Claude, orchestrator và reviewer.
**Người làm:** Codex. Codex viết SPEC và WO, sau đó BUILD.
**Căn cứ:** ngày 08/12/2026 chủ dự án chọn "làm G6 gồm 1, 2, 3". Ba mục này nằm trong đề xuất LAW `roadmap/DE_XUAT_CLAUDE_3D_TIEP_THEO_2026-12-08.md`, commit `3748e25`. Quyền làm theo B1 của Cargo.
**Nền:** Cargo `main` tại `0c2fe02`, gồm G1–G5 đã gộp và đã push.
**Nhánh:** tạo nhánh mới `codex/g6-3d-presentation` từ `0c2fe02`.
**Trần công:** 180 phút, gồm SPEC, BUILD, kiểm và sửa sau review. Hết trần thì dừng và bàn giao phần đã có.

## Mục tiêu

Ba thay đổi dưới đây giúp người không kỹ thuật đọc phương án nhanh hơn và có ảnh chuẩn để đưa vào báo cáo dự án. Mỗi thay đổi phải có ở cả **ứng dụng** và **file HTML offline**, và chạy được trên cả hai cách hiển thị là **WebGL** và **mặt bằng SVG**.

### G6-01. Tô màu theo thuộc tính

- Thêm một ô chọn **"Tô theo"**, đặt cùng nhóm với bộ lọc tầng và các nút góc nhìn. Ô chọn có bốn cách tô:
  1. **Loại hàng.** Đây là màu mặc định hiện nay, giữ nguyên.
  2. **Khối lượng.** Dùng thang một sắc từ nhạt đến đậm, theo `mass_g`. Chú giải ghi khối lượng nhỏ nhất và lớn nhất, tính bằng tấn, theo cách định dạng số đang dùng trong ứng dụng.
  3. **Thứ tự xếp.** Dùng thang một sắc từ bước sớm đến bước muộn, theo trình tự đầy đủ. Chú giải ghi "Bước 1" và "Bước N". Nếu trình tự không hợp lệ, cách tô này bị tắt và hiện lý do bằng chữ.
  4. **Nhóm nguồn Excel.** Tô theo `source_ref.group_id`. Phần lớn người đọc chỉ phân biệt được khoảng 8 màu, nên:
     - bảy nhóm có nhiều bó nhất mỗi nhóm một màu;
     - các nhóm còn lại gộp thành "Nhóm khác", màu xám trung tính;
     - bó không có nguồn Excel, ví dụ bó thép thanh, ghi "Không có nguồn Excel".
- **Thứ tự ưu tiên màu.** Giữ đúng bài học từ G5-S4:
  - Khi có bó đang chọn, quy tắc của G5 áp dụng trước: màu đang chọn, màu đỡ trực tiếp, màu cần nhấc trước và màu làm mờ.
  - **Bó có lỗi Cargo hoặc cảnh báo khối bao phải luôn còn nhận ra được, ở mọi cách tô và mọi renderer.** WebGL offline không có viền, nên tại đó màu lỗi hoặc cảnh báo được ưu tiên.
  - Nếu xử lý luôn được G5-N9 (bó liên quan có cảnh báo bị màu quan hệ che) trong trần công thì làm. Nếu không, ghi lại là còn tồn.
- **Màu của thang và bảng màu theo nhóm** phải phân biệt rõ với:
  - màu lỗi `#c76b5a`, `#cf8275`, `#b9503e`;
  - màu cảnh báo `#e07a1f`, `#b27a22`;
  - ba màu quan hệ `#0057d9`, `#cf1680`, `#23212e`;
  - màu làm mờ `#b9c1c5`.

  Ghi bảng màu đã chọn kèm lý do vào SPEC.
- Chú giải luôn khớp với cách tô đang chọn.
- Đổi cách tô không làm đổi bước phát lại, bộ lọc tầng, bó đang chọn hay góc camera.

### G6-02. Thẻ thông tin khi rê chuột, chạm hoặc focus

- **Nội dung thẻ:**
  - mã bó và tên;
  - loại hàng;
  - khối lượng tính bằng tấn;
  - kích thước dài × rộng × cao, cùng đơn vị với bảng;
  - **tầng đếm từ 1**, như bảng báo cáo;
  - các bó đỡ trực tiếp;
  - nhóm nguồn Excel, nếu có;
  - mã và chữ của lỗi hoặc cảnh báo, nếu có.
- **Cách gọi thẻ:**
  - Có chuột thì rê chuột lên bó.
  - Màn hình cảm ứng thì chạm vào bó. Chạm vẫn chọn bó như hiện nay, và thẻ hiện cùng lúc với lựa chọn.
  - Trong mặt bằng SVG, focus vào bó bằng bàn phím cũng hiện thẻ.
- **Hiệu năng:** trong WebGL, việc dò bó theo vị trí chuột phải được giới hạn tần suất. Ca biên 2.000 bó không được chậm đi rõ rệt. Ghi số đo vào bằng chứng.
- **An toàn:** mọi chữ gán bằng `textContent`. Phải có bài kiểm với tên bó và thông điệp độc hại. Lần này đóng luôn G4-N1, vì thông điệp `notices` cũng chưa có bài kiểm chuỗi độc hại.
- Thẻ không được tràn khỏi màn hình 390 px, và không được che nút điều khiển.

### G6-03. Bộ ảnh chuẩn cho báo cáo

- **Ứng dụng.** Trang báo cáo hiện có nút "Chụp ảnh 3D", chụp một ảnh.
  - Giữ nguyên hành vi của nút này. Đây là bài kiểm hồi quy.
  - Thêm nút **"Chụp bộ ảnh"**. Nút này tạo một ảnh PNG ghép 2 × 2 gồm bốn góc: trên, mạn, đầu hầm, và bó đang chọn hoặc vừa khung nếu chưa chọn bó nào.
  - Đầu ảnh ghi tên phương án, mã ảnh chụp, thời điểm chụp theo giờ +07, cách tô và bộ lọc tầng đang dùng.
  - Chân ảnh có chú giải khớp với cách tô, kèm dòng miễn trừ hiện có: "Chưa kiểm thao tác xếp dỡ thực tế…".
  - Người dùng xem được ảnh ghép ngay trong trang báo cáo và tải được thành file PNG.
- **File HTML offline.**
  - Thêm nút **"Tải ảnh PNG"** để tạo cùng ảnh ghép đó ngay trong máy.
  - Ở chế độ SVG, xuất ảnh từ mặt bằng. CSP hiện cho phép `img-src data:`. Nếu không tạo được PNG mà vẫn giữ CSP, thì xuất SVG và ghi rõ lý do.
  - Không được nới CSP. Không truy cập mạng. Không ghi vào bộ nhớ trình duyệt.
- **Đọc ảnh từ WebGL:** vẽ rồi đọc ngay trong cùng một tác vụ, như `Scene.tsx:778-781` đang làm. Không bật `preserveDrawingBuffer` cho toàn cảnh.
- Chụp bộ ảnh không được làm đổi góc camera, cách tô hay lựa chọn mà người dùng đang xem.

## Ràng buộc chung, giữ như G1–G5

- **Chỉ sửa** `apps/frontend/src`, `tests/browser` và hồ sơ G6.
  - Không đổi backend, dependency hay lockfile.
  - Không đổi `vite.config.ts` hay plugin đóng gói, trừ khi thật cần. Nếu phải đổi thì ghi lý do vào WO.
- **File HTML offline phải giữ:**
  - CSP có hash đúng của script duy nhất;
  - nguyên văn giấy phép MIT của three;
  - dung lượng tối đa 5 MB;
  - 0 yêu cầu ra mạng, 0 lần ghi vào bộ nhớ trình duyệt;
  - 0 `innerHTML`.
- **Dữ liệu:**
  - Chỉ dùng DB tạm, qua SCST_DATA_DIR. Không mở DB của chủ dự án. Mốc đối chiếu là `7797da30…`.
  - **Remote GitHub đang công khai.** Mọi ảnh và HTML trong bằng chứng chỉ được dùng dữ liệu tổng hợp. Không dùng dữ liệu Baltimore hay VINAFCO thật.
  - Fixture 15 bó của G5 chưa đủ đa dạng về khối lượng và nhóm Excel. Hãy mở rộng hoặc thêm fixture tổng hợp, và ghi SHA-256 của fixture.
- **Bài học kiểm từ G5, áp dụng luôn:**
  - Mọi phép kiểm "không có màu X" phải có mốc dương trước. Ví dụ chờ bó đang chọn có đúng màu rồi mới kiểm vắng màu khác.
  - Đọc trạng thái cảnh bằng `expect.poll`, không đọc một lần.
  - Phải có ca kiểm bó lỗi hoặc cảnh báo khi ở từng cách tô, trên cả bốn nơi: 3D và SVG của ứng dụng, WebGL và SVG của file tải thật.
  - Khi bàn giao, ghi **commit mã cuối cùng** tách riêng với commit bàn giao hồ sơ.

## Bằng chứng cần nộp

Nộp tại `docs/reviews/SCST_3D_G6_EVIDENCE/`.

- **Hồi quy:** `pytest -q`, `npm run build`, Playwright đầy đủ, ghi số ca đạt và trượt. Nếu ca `sup03` budget quá giờ vì máy tải nặng, ghi lại kèm lần chạy riêng. Không sửa ca đó trong G6.
- **Ảnh chụp:**
  - Bốn cách tô trên ứng dụng và trên WebGL offline, khổ desktop. Mỗi cách tô thêm một ảnh khổ 390 px.
  - Mặt bằng SVG ở cách tô khối lượng.
  - Thẻ thông tin trên desktop và trên 390 px.
- **File đầu ra:**
  - Ảnh PNG ghép do chính ứng dụng tạo.
  - Ảnh ghép do file offline tạo.
  - Một file HTML tải thật.
  - `OUTPUTS.sha256` cho toàn bộ các file trên.
- **Ca biên 2.000 bó:** dung lượng file, thời gian tới khi cảnh sẵn sàng, và thời gian phản hồi của thẻ thông tin.
- **`worker-return.md`:**
  - phần hướng dẫn ngắn cho chủ dự án, viết tiếng Việt, cho người không kỹ thuật;
  - bảng đối chiếu G6-01 đến G6-03;
  - thời gian đã dùng.

## Quy trình

1. Viết SPEC `docs/specs/SCST_3D_G6.md` và WO `docs/work_orders/SCST_3D_G6.md`, rồi chạy pre-dispatch của Cargo.
2. BUILD và tự kiểm.
3. Bàn giao REVIEW.
4. Claude review một lần ở cuối: chạy lại hồi quy, xem ảnh, quét HTML, kiểm mã băm DB và nhờ một reviewer mã độc lập.
5. Nếu đạt thì FREEZE.

**Không merge vào `main`, không push.** Hai việc này làm khi chủ dự án quyết sau review.

Doctor vẫn lệch 26/29. Đây là độ lệch S3 đã ghi, thuộc làn bảo trì workspace, nên kế thừa như WO G5.
