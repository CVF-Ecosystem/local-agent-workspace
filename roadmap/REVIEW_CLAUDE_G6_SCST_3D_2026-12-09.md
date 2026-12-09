# Review của Claude cho G6, Cargo 3D: tô màu theo thuộc tính, thẻ thông tin và bộ ảnh báo cáo

**Ngày:** 09/12/2026.
**Căn cứ:** brief LAW `roadmap/BRIEF_CODEX_G6_SCST_3D_TRINH_BAY_2026-12-08.md` (commit `bb1baf6`). Chủ dự án chọn "làm G6 gồm 1, 2, 3" ngày 08/12.
**Đối tượng:** nhánh Cargo `codex/g6-3d-presentation`, tính từ `main@0c2fe02`.
- Bàn giao: `66152c141f4edb94965014ece7b40b0e9b2417a0`.
- Commit mã cuối: `c657b3406d2c280641ac8a843f9bdda6650baa2c`.
- Mã gồm hai commit `6567cf7` và `c657b34`. SPEC và WO ở `c5fcd47`.

## Kết luận

**G6 ĐẠT CÓ ĐIỀU KIỆN. Chưa FREEZE.**
- Không có lỗi chặn. Hồi quy xanh, file HTML offline sạch, DB của chủ dự án không đổi.
- Ba chức năng đều có ở ứng dụng và ở file offline, trên cả WebGL lẫn mặt bằng SVG.
- Có 6 điểm cần sửa (S1–S6). Hai điểm nặng nhất là S1 và S2, cùng thuộc bộ ảnh báo cáo, tức giá trị chính của G6 với chủ dự án:
  - Khi đang chọn một bó, ảnh ghép không còn hiện màu "Tô theo".
  - Ảnh ghép offline có thể chỉ chứa một phần phương án mà không báo cho người đọc.
- Codex mới dùng khoảng 33/180 phút, nên còn đủ trần để sửa. Codex sửa xong thì Claude kiểm lại một lần, sau đó mới FREEZE.

## Claude tự kiểm lại trên `66152c1`

| Kiểm | Kết quả |
|---|---|
| Backend `pytest -q` (dữ liệu tạm) | 909 đạt, 0 trượt. |
| Frontend `npm run build` | Đạt. Chỉ còn cảnh báo kích thước chunk như các lượt trước. |
| Playwright toàn bộ | 75/75 đạt trong 7,5 phút. Lần này bài `sup03` budget không bị quá giờ. |
| DB của chủ dự án | SHA-256 `7797da30…`, mtime 31/10/2026 23:24:03. Không đổi trước và sau lượt chạy. |
| `OUTPUTS.sha256` | Khớp 33/33 file. |
| Quét 3 file HTML (`g6-synthetic` 601.155 byte, `g6-2000` 1.440.060 byte, `g6-literal-markup` 601.465 byte) | Đều dưới 5 MB. Script thực thi duy nhất có hash nằm trong CSP. Khối dữ liệu là `application/json` nên không chạy. CSP giống hệt bản G5, chỉ khác hash. Còn nguyên giấy phép MIT của three. URL chỉ có hai namespace XHTML và SVG. 0 `innerHTML`, `outerHTML`, `insertAdjacentHTML`. 0 storage hay cookie. 0 `fetch`, XHR, WebSocket hay `sendBeacon`. 0 `preserveDrawingBuffer: true`. Chuỗi thử độc hại không làm vỡ thẻ `<script>`. |
| Phạm vi | Mã chỉ đụng `apps/frontend/src` và `tests/browser`. Không đổi backend, dependency, lockfile hay `vite.config.ts`. |
| Cây làm việc Cargo | Sạch sau lượt chạy. Hai mục untracked `.cvf/gate-receipts/` và `VINAFCO268_LOCAL_HANDOFF_V1_1(1)/` đã có từ trước. |

## Xem ảnh bằng chứng

Claude đã xem cả 3 ảnh ghép, ảnh thẻ trên desktop và trên 390 px, cùng ảnh tô theo nhóm của WebGL offline.
- Màu nhóm dễ phân biệt. Chú giải khớp với cách tô. Thẻ 390 px không tràn màn hình.
- Đầu ảnh ghép có tên phương án, mã ảnh chụp, giờ +07, cách tô và bộ lọc tầng. Chân ảnh có chú giải và dòng miễn trừ.
- Hình chiếu mạn và đầu hầm của SVG cùng hướng với camera WebGL. Claude đã đối chiếu `cargoCamera.ts` với `reportProjection.ts`, nên ảnh không bị lật gương.

## Review mã độc lập (Opus 5.5, chỉ đọc)

Kết luận của reviewer: không có lỗi chặn, 4 điểm nên sửa và 7 ghi chú. Claude đã tự grep lại mọi dòng được dẫn, và tất cả đều đúng ở `c657b34`. Reviewer xác nhận các phần sau đúng:
- **Thứ tự ưu tiên màu:** quan hệ, rồi lỗi, rồi bảng màu ở ứng dụng. Viền cảnh báo còn trong mọi cách tô.
- **Xếp hạng nhóm:** lấy 7 nhóm đầu. Khi bằng số bó thì xếp theo mã tăng dần. Có "Nhóm khác" và "Không có nguồn Excel".
- **Thang màu:** có chặn trường hợp min = max và N = 1.
- **Tắt cách tô thứ tự** khi trình tự lỗi, kèm lý do có `aria-describedby`.
- **Đổi cách tô** giữ nguyên bước phát, bộ lọc tầng, bó đang chọn và camera.
- **Thẻ:** tầng đếm từ 1, mọi chữ gán bằng `textContent`. Có bài kiểm chuỗi độc hại cho tên, lỗi và `notices`, nên **đóng G4-N1**.
- **Throttle hover** giữ vị trí chuột cuối và được dọn khi rời chuột, nhấn hoặc cuộn.
- **Đọc ảnh WebGL** vẽ rồi sao chép trong cùng tác vụ. Kích thước và pixel ratio được khôi phục trong `finally`.
- **SVG của ảnh ghép** dựng bằng DOM và `XMLSerializer`, nên chữ được thoát đúng.
- **Object URL** đều được thu hồi.

## Các điểm cần sửa trước FREEZE

### S1. Ảnh ghép mất màu "Tô theo" khi đang chọn bó

Claude tự phát hiện từ ảnh bằng chứng. Ảnh `app-report-composite.png` (tô theo khối lượng), `app-svg-report-composite.png` và `offline-svg-report-composite.png` (tô theo nhóm) đều chụp khi đang chọn U20:
- Mọi bó khác bị làm mờ về `#b9c1c5`, theo quy tắc G5.
- Vì vậy không khung nào hiện màu khối lượng hay màu nhóm.
- Đầu ảnh vẫn ghi "Tô theo: Khối lượng" và chú giải vẫn liệt kê 0,5 tấn / 2,88 tấn hoặc DEMO-A…G, nhưng các màu đó không có trong ảnh.

Ảnh báo cáo là thứ chủ dự án đưa cho người khác đọc, nên ảnh phải khớp với chú giải.

**Sửa:** trong ba khung tổng quan (trên, mạn, đầu hầm), bó không liên quan giữ màu theo cách tô và không bị làm mờ.
- Bó đang chọn, bó đỡ trực tiếp và bó cần nhấc trước vẫn dùng màu G5.
- Màu lỗi và cảnh báo vẫn phải nhận ra được.
- Khung thứ tư (bó đang chọn) có thể giữ quy tắc làm mờ của G5.
- Làm ở cả 4 đường chụp: WebGL và SVG của ứng dụng, WebGL và SVG offline.
- Ở WebGL, đổi màu instance để chụp rồi khôi phục ngay trong cùng tác vụ. Màn hình người dùng không được đổi.
- **Bài kiểm:** đang chọn một bó, ở cách tô khối lượng và cách tô nhóm. Khung tổng quan phải chứa ít nhất một màu của bảng màu thuộc tính đó, làm mốc dương. Sau khi chụp, trạng thái giữ nguyên.

### S2. Ảnh ghép offline chỉ khung các bó đang hiện và không báo đang ở bước nào

Ảnh `offline-webgl-report-composite.png` được chụp ở bước phát lại 1/20, lọc tầng 1, chọn U01 (`g6.spec.ts:381-383`, rồi `:563-565`).
- Ở `viewer.ts:393`, `boundsForBoxes(current)` chỉ lấy các bó đang hiện. Vì vậy cả ba khung tổng quan chỉ là một khối đen phủ kín, không thấy hầm hay màu nhóm.
- Đầu ảnh không ghi bước phát lại, nên người đọc tưởng đó là toàn bộ phương án.
- Ứng dụng thì khung theo mọi bó (`Scene.tsx:395`). Hai nơi đang theo hai quy tắc khác nhau.

**Sửa:**
1. Dùng một quy tắc khung chung cho ứng dụng và offline. Khung tổng quan lấy theo toàn bộ phương án, hoặc theo hầm. Bó đang ẩn thì không vẽ.
2. Khi chưa ở trạng thái toàn bộ phương án, đầu ảnh ghi rõ "Bước k/N" cạnh dòng "Lọc tầng".

**Bài kiểm:** chụp ở bước 1/N. Đầu ảnh (kiểm qua bản SVG hoặc qua chữ trên sheet) phải có "Bước 1/N". Khung tổng quan WebGL không được là một khối một màu phủ kín.

### S3. Thẻ trong ứng dụng bỏ mất `ENVELOPE_ONLY`

Ở `Viewer.tsx:192`, dòng cảnh báo khối bao chỉ được thêm khi `!packingReasons.length`. Bó U20 có lý do packing `SOURCE_WARNING`:
- Trong ứng dụng, thẻ chỉ ghi `SOURCE_WARNING · Kích thước bó mẫu cần xác minh.`, dù bó có viền cam "Chỉ khối bao (cảnh báo)" (`app-webgl-card-desktop.png`).
- Thẻ offline cho cùng bó ghi `ENVELOPE_ONLY · Chỉ khối bao · SOURCE_WARNING · Kích thước nguồn cần xác minh.`.
- Câu chữ cũng lệch nhau. Offline viết cứng câu cho `SOURCE_WARNING` ở `viewer.ts:815-816`.

**Sửa:** bó nào có viền hoặc màu cảnh báo khối bao thì thẻ phải nêu mã và chữ của trạng thái đó. Mã và câu của cùng một bó phải giống nhau ở ứng dụng và offline.

**Bài kiểm:** so chữ cảnh báo trong thẻ của U20 giữa ứng dụng và offline.

### S4. Chưa kiểm màu lỗi ở cách tô "Thứ tự xếp"

Theo reviewer. Ở `g6.spec.ts:607` và `:612`, vòng kiểm chỉ chạy `kind`, `mass` và `group`, vì fixture dùng `OUT_OF_BOUNDS` và lỗi này tắt cách tô thứ tự. Nhưng `sequence.ts:21-23` chỉ tắt cách tô đó với lỗi hình học. Một lỗi Cargo không thuộc hình học vẫn để cách tô thứ tự bật.

Brief yêu cầu kiểm ở mọi cách tô trên cả bốn nơi. **Sửa:** thêm biến thể fixture có lỗi Cargo không phải hình học. Kiểm màu hoặc dấu lỗi ở cách tô thứ tự, trên 4 renderer, có và không có bó đang chọn.

### S5. WebGL offline mất dấu bó đang chọn khi bó đó có lỗi hoặc cảnh báo (hồi quy so với G5)

Theo reviewer, Claude đánh giá lại.
- Ở `viewer.ts:419`, `warning ?? highlight…` làm màu cảnh báo thắng cả màu "đang chọn".
- Bài G5 đã bị đổi để chấp nhận điều đó (`g5.spec.ts:323-324`: B02 đang chọn mang `#b9503e` thay vì `#23212e`).
- Nút "Định vị" nằm trong danh sách lỗi, nên bó người dùng hay định vị nhất lại là bó không bao giờ hiện màu đang chọn. Chỉ còn camera cho biết đang chọn bó nào.

Brief yêu cầu giữ màu cảnh báo, và yêu cầu đó vẫn giữ.

**Sửa:** chỉ riêng instance đang chọn trong WebGL offline thì vẽ thêm viền cạnh (`EdgesGeometry`/`LineSegments`) màu `#23212e`. Viền gỡ khi bỏ chọn và phải được dọn đúng cách. Không nới CSP, không thêm dependency.

**Bài kiểm:** B02 đang chọn vẫn có fill `#b9503e`, đồng thời có dấu đang chọn, đọc được qua `data-*` chẩn đoán.

### S6. Màu nhóm số 5 quá gần màu cảnh báo

Theo reviewer, Claude nâng mức.
- Màu nhóm `#a58252` (`presentation.ts:12`) cùng sắc (khoảng 75–77°) với màu cảnh báo khối bao `#b27a22`, ΔE76 khoảng 23.
- WebGL offline chỉ báo cảnh báo bằng màu fill, và ánh sáng làm hai màu này càng khó phân biệt.
- Như vậy trái yêu cầu brief "phân biệt rõ với màu cảnh báo".

**Sửa:** thay `#a58252` bằng một sắc xa vùng cam, đỏ và hồng (`#cf1680`), rồi ghi lại lý do trong SPEC. Màu ống cũ `#927f59` (`viewer.ts:98`) có từ trước G6, nên chỉ ghi là còn tồn.

## Ghi chú, không chặn

- **N1.** Ở ứng dụng, thẻ trong mặt bằng SVG có focus bằng phím nhưng trình đọc màn hình không đọc ra. Nút bó (`Viewer.tsx:390-402`) không có `aria-describedby` tới thẻ, còn offline thì có (`viewer.ts:179`). Ngoài ra `aria-label` đang gắn trên một `div` có `display: contents` (`Viewer.tsx:631`). Nên làm cùng S3 vì rẻ.
- **N2.** Ở chế độ WebGL offline, nếu mã hóa PNG lỗi thì không có bản SVG dự phòng, và `catch {}` bỏ mất lý do (`viewer.ts:859-868`). Brief chỉ đòi dự phòng ở chế độ SVG, và trường hợp này hiếm.
- **N3.** Chỉ một `mass_g` không hữu hạn là cả thang thành `#NaNNaNNaN` (`presentation.ts:63-64`). Schema là số nguyên, nên rủi ro thấp.
- **N4.** Thẻ làm tròn kích thước tới cm, còn bảng offline hiện tới 4 chữ số thập phân. Cùng đơn vị nhưng giá trị có thể lệch.
- **N5.** Bài đo tốc độ hover lỏng (`g6.spec.ts:476-480`: dưới 3000 ms). Phép kiểm "150 sự kiện thì tối đa 10 raycast" thì có ý nghĩa. Số đo 2.000 bó của Codex: thẻ hiện sau 61,9 ms ở ứng dụng, 102,6 ms ở offline; trung vị G5 413,1 ms so với G6 414,8 ms. Như vậy không chậm đi rõ rệt.
- **N6.** Bài kiểm ảnh ghép chỉ đếm số màu trong từng khung. Chưa kiểm khung thứ tư đúng là bó đang chọn. Chữ trên đầu ảnh PNG cũng chưa được kiểm, chỉ bản SVG dự phòng được kiểm. Bài kiểm của S1 và S2 sẽ bù một phần.
- **N7.** Khung "Nhìn trên" của WebGL khung theo hàng nên cắt mất một phần vách hầm. Đây là chủ ý ("fit crops to the visible cargo"), chấp nhận được.
- **N8.** Chú giải ảnh ghép offline luôn liệt kê đủ màu chọn và màu quan hệ, kể cả khi không chọn bó nào (`viewer.ts:834`).
- **N9.** Thẻ trong ứng dụng có thể còn hiện bó vừa rê qua sau khi phát lại sang bước khác mà chuột đứng yên. Lỗi nhỏ.
- **G5-N9 đã đóng.** Màu lỗi và cảnh báo nay thắng màu quan hệ trên bó liên quan. S5 bổ sung dấu đang chọn để không mất thông tin lựa chọn.
- **G4-N1 đóng.** Đã có bài kiểm chuỗi độc hại cho `notices`.

## Bước tiếp

1. Codex sửa S1–S6 trên nhánh `codex/g6-3d-presentation`, nên làm cả N1. Phải cập nhật lại bằng chứng: ảnh ghép, `OUTPUTS.sha256` và `worker-return.md`. Ghi commit mã cuối tách riêng với commit hồ sơ. Không sửa bài `sup03` budget.
2. Claude kiểm lại một lần: hồi quy, xem ảnh, quét HTML, mã băm DB, và soát diff sửa.
3. Đạt thì FREEZE. Merge vào `main` và push lên remote PUBLIC là việc chủ dự án quyết.

Phiên Claude: Local orchestrator và reviewer. Không merge, không push, không mở DB của chủ dự án.
