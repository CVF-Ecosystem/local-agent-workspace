# Claude kiểm lại G6, Cargo 3D: ĐẠT, cho phép FREEZE

**Ngày:** 09/12/2026.
**Căn cứ:** review có điều kiện LAW `roadmap/REVIEW_CLAUDE_G6_SCST_3D_2026-12-09.md`, commit `807f172`.
**Đối tượng:** nhánh Cargo `codex/g6-3d-presentation`.
- Bàn giao: `8607b864b3c2ee893fa0dae717c266c7a0d6b46b`.
- Commit mã cuối: `1dc54028318376c641eb2bd61bb30c4bad15c13f`.
- Mốc mở lại WO: `2f25a50`.

## Kết luận

**G6 ĐẠT. Cho phép FREEZE.**
- S1–S6 và N1 đã sửa đủ.
- Reviewer tìm thêm một điểm mới. Claude xếp điểm đó là ghi chú (R-N1), vì nó không làm sai màu hay số liệu.
- Theo quyết định của chủ dự án ngày 09/12, mảng 3D Cargo **park** sau khi FREEZE. Các ghi chú còn tồn chỉ xử lý khi dùng với sản phẩm thật.

## Claude tự kiểm lại trên `8607b86`

| Kiểm | Kết quả |
|---|---|
| Backend `pytest -q` (dữ liệu tạm) | 909 đạt, 0 trượt. |
| Frontend `npm run build` | Đạt. Chỉ có cảnh báo kích thước chunk như các lượt trước. |
| Playwright toàn bộ | 77/77 đạt trong 8,5 phút. Bài `sup03` budget cũng đạt. |
| DB của chủ dự án | SHA-256 `7797da30…`, mtime 31/10/2026 23:24:03. Không đổi. |
| `OUTPUTS.sha256` | Khớp 51/51 file. |
| Quét 5 file HTML (`g6-synthetic`, `g6-2000` 1.441.289 byte, `g6-literal-markup`, `capture-fixture`, `overweight`) | Đều dưới 5 MB. Script thực thi duy nhất có hash trong CSP. CSP giống bản G5, chỉ khác hash. Còn giấy phép MIT của three. URL chỉ có hai namespace. 0 `innerHTML`, storage, `fetch`, XHR, WebSocket, `sendBeacon` và `preserveDrawingBuffer: true`. |
| Cây làm việc Cargo | Sạch. Hai mục untracked là mục cũ. |

## Xem ảnh

- **S1:** `app-report-composite.png` tô theo khối lượng và đang chọn U20. Ba khung tổng quan hiện thang xanh lá từ nhạt đến đậm. U20 có màu đang chọn, bó đỡ màu xanh dương. `offline-svg-report-composite.png` tô theo nhóm và cũng giữ màu nhóm khi đang chọn bó.
- **S2:** `offline-webgl-report-partial.png` ghi "Lọc tầng: Tầng 1 (sàn) · Bước 1/20". Ba khung tổng quan nay thấy toàn hầm, với U01 đúng vị trí, thay vì một khối đen phủ kín như trước.
- **S3:** thẻ U20 trong ứng dụng ghi `ENVELOPE_ONLY · Chỉ khối bao · SOURCE_WARNING · Kích thước nguồn cần xác minh.`, giống thẻ offline.
- **S6:** nhóm DEMO-E đổi sang `#39c9c4` (xanh ngọc), dễ phân biệt với màu cảnh báo cam.

## Review mã độc lập (Opus 5.5, chỉ đọc, diff `c657b34..1dc5402`)

Claude đã tự đối chiếu các dòng mã reviewer dẫn cho điểm mới, và chúng đúng.

| Điểm | Kết quả |
|---|---|
| S1 | **Đã sửa.** Khung tổng quan chỉ bỏ màu làm mờ. Màu chọn, màu quan hệ và dấu lỗi hoặc cảnh báo vẫn giữ. WebGL đổi màu để chụp rồi khôi phục trong cùng tác vụ, trong `finally`. Camera chụp là một camera riêng. |
| S2 | **Đã sửa.** Khung lấy theo toàn bộ bó đã đặt; nếu phương án rỗng thì lấy theo hầm. Dòng đầu ảnh dùng chung cho các nơi (`reportSheet.ts:11`). "Bước k/N" đúng, không lệch một đơn vị. |
| S3 | **Đã sửa.** Chữ cảnh báo dùng chung `packingWarningText` (`presentation.ts:81-91`). Có bài kiểm so thẻ ứng dụng với thẻ offline. |
| S4 | **Đã sửa, có lưu ý.** Đã kiểm lỗi OVERWEIGHT khi tô theo thứ tự trên 4 renderer, có và không có bó đang chọn. Lưu ý: dịch vụ thật báo OVERWEIGHT cho cả phương án (`unit_ids: []`), còn fixture gắn lỗi vào U19. Bài kiểm chứng minh renderer đúng, chưa chứng minh đường dữ liệu thật. |
| S5 | **Đã sửa.** Một `LineSegments` duy nhất được tạo một lần, rồi di chuyển hoặc ẩn theo lựa chọn. Có giải phóng khi hủy. Bài kiểm G5 xác nhận viền biến mất khi bỏ chọn. |
| S6 | **Đã sửa.** `#39c9c4` cách màu cảnh báo ΔE2000 44–50 và màu lỗi 48–58. Màu cũ `#a58252` chỉ cách 8,0. Gần nhất là màu làm mờ, ΔE 21,6. |
| N1 | **Đã sửa.** Có `aria-describedby` tới thẻ. Nhãn chú giải chuyển sang `role="group"`. |

## Ghi chú còn tồn, mang theo khi park

- **R-N1.** Ảnh ghép của ứng dụng dùng lại chú giải trên màn hình (`Viewer.tsx:220-233`, truyền vào ở `:277`).
  - Khi có bó đang chọn, chú giải luôn thêm "Bó đỡ trực tiếp", "Bó phía trên cần nhấc trước" và "Bó khác", kể cả khi không khung nào có màu đó. Ví dụ: SVG ứng dụng không bao giờ vẽ màu làm mờ trong ảnh ghép.
  - Offline đã lọc đúng (`viewer.ts:856-862`), nên hai bản ảnh ghép lệch nhau ở chú giải.
  - Màu "Tô theo" vẫn đúng, chỉ dư mục chú giải. Khi mở lại thì dùng chung bộ lọc của offline.
- **R-N2.** Bài kiểm chưa thật sự kiểm việc khôi phục màu instance sau khi chụp ở WebGL offline. `data-unit-colors` chỉ được ghi trong `draw`. Mã hiện đúng. Có thể bổ sung bằng cách đọc pixel canvas trước và sau khi chụp.
- **R-N3.** Mã packing lạ, không có trong bảng `presentation.ts:72-79`, nay chỉ hiện mã mà mất câu từ API. Trước đây ứng dụng hiện `reason.message`.
- **R-N4.** Trong WebGL offline, bó đỡ hoặc bó phía trên mà có cảnh báo thì hiện màu cảnh báo, không hiện màu quan hệ. Chú giải nhất quán với điều này. Viền chọn chỉ dày 1 px, nên khó thấy trong khung toàn phương án 720 × 420.
- **R-N5.** Mục S4 ở trên: bài kiểm OVERWEIGHT gắn lỗi vào bó bằng fixture.
- **Còn từ review trước:**
  - N2: WebGL offline không có SVG dự phòng khi PNG lỗi.
  - N3: `mass_g` không hữu hạn.
  - N4: thẻ và bảng làm tròn kích thước khác nhau.
  - N5: bài đo hover còn lỏng.
  - N8 và N9.
  - Màu ống cũ `#927f59`.
  - Cặp màu nhóm `#8172ad` và `#866782`, ΔE 12. Hai màu này có từ trước, khá gần nhau nhưng không trùng màu cảnh báo.
- **Đã đóng:** G4-N1 và G5-N9.

## Bước tiếp

1. Codex tiếp nhận biên bản này, FREEZE G6 và đồng bộ session Cargo. Ghi rõ mảng 3D **PARKED**, kèm danh sách ghi chú tồn ở trên.
2. **Chủ dự án quyết:** merge `codex/g6-3d-presentation` vào `main`, và push lên remote GitHub công khai.
3. Mở lại khi dùng Cargo với sản phẩm thật. Lúc đó bắt đầu từ nhóm 2, mục 5 và 6 trong `roadmap/DE_XUAT_CLAUDE_3D_TIEP_THEO_2026-12-08.md`, và xử lý R-N1 trước.
4. Bài học quy trình đã ghi tại `roadmap/BAI_HOC_3D_CARGO_UNG_VIEN_HAP_THU_CVF_2026-12-09.md` (commit `df3f0e7`). Chưa hấp thụ lên CVF.

Phiên Claude: Local orchestrator và reviewer. Không merge, không push, không mở DB của chủ dự án.
