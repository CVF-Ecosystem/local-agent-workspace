# Review của Claude cho G3, Cargo 3D: báo cáo HTML tương tác offline

**Ngày:** 07/12/2026.
**Căn cứ:** `roadmap/ROADMAP_3D_VA_CAPABILITY_CHOT_2026-12-07.md`, mục 2 (G3, G4).
**Đối tượng review:** nhánh Cargo `codex/g2-sequence-playback`, HEAD `4c43c682c1fe0c87417f97566d02d7dd20584e8f`. Commit mã là `c8bf448`.

## Kết luận

**G3 ĐẠT, kèm hai sửa nên làm (S1, S2) trước khi đóng G4.** Không có lỗi chặn.

## Claude tự kiểm lại

- **Chạy lại bộ kiểm trên HEAD `4c43c68`.** Backend `pytest -q`: 909 đạt. Build đạt; chỉ có cảnh báo chunk three, vốn đã có từ trước. Playwright: 67/67 đạt (65 ca cũ cộng 2 ca G3). Sau khi chạy, kho vẫn sạch.
- **Quét ba file HTML bằng chứng** (`g3-small`, `g3-warning`, `g3-2000`):
  - Chỉ có hai URL, đều là namespace XHTML và SVG.
  - Không gọi `localStorage`, `sessionStorage`, `indexedDB` hay `cookie`.
  - Kích thước lần lượt là 578.242 byte, 578.310 byte và 1.752.359 byte. Cả ba dưới trần 5.000.000 byte.
- **Dữ liệu thật của chủ dự án.** Ứng dụng mặc định lưu dữ liệu ở `runtime-data/scst.sqlite3`. File này vẫn có kích thước 12.288 byte và mtime 31/10/2026 23:24 +07. Thư mục `runtime-data/` không có file nào mới hay vừa sửa trong ngày 07/12. Lượt quét toàn kho theo mtime chạy quá lâu nên đã dừng; phần kết luận về dữ liệu chỉ dựa trên `runtime-data/`.

## Review mã độc lập

Một reviewer Opus 5.5 effort medium đọc diff `7c8ccf5..4c43c68`, chỉ đọc. Kết luận: **ĐẠT CÓ SỬA**.

- **Nhúng dữ liệu an toàn.**
  - JSON nằm trong thẻ `application/json` riêng. Các ký tự `<`, `>`, `&`, U+2028 và U+2029 được escape (`download.ts:12-14, 22-23`).
  - Mọi chuỗi người dùng nhập đều vào DOM qua `textContent`. SVG dựng bằng `createElementNS`. Không có `innerHTML` hay `document.write`.
- **Không dùng mạng.**
  - CSP đặt `default-src 'none'`, `connect-src 'none'` và chỉ cho chạy script có hash khớp.
  - Không import loader nào. Bundle chỉ có một chunk, không có import ngoài.
- **Không lưu trữ trên trình duyệt.** Mã không gọi API lưu trữ nào, và bài kiểm có móc vào Storage, IndexedDB, caches để xác nhận.
- **Đúng SPEC.**
  - Nhúng nguyên projection M2d. Bài kiểm so toàn bộ, chỉ bỏ `generated_utc`.
  - Dùng lại `deriveSequence` của G2. Thay đổi ở `sequence.ts` chỉ nới kiểu dữ liệu, không đổi hành vi.
  - Có dự phòng SVG khi thiếu WebGL hoặc mất context. Chỉ vẽ khối bao.
  - Trần 5 MB được chặn trước khi tải. Có nhúng license MIT của three.
- **Phạm vi.** Không đổi phụ thuộc hay lockfile. Commit mã chỉ đụng `apps/frontend/src/**`, `vite.config.ts` và `tests/browser/g3.spec.ts`.

## Hai sửa nên làm trước khi đóng G4

- **S1. Đối chiếu XLSX chặt hơn** (`g3.spec.ts:75-78`).
  - Hiện tại các phép kiểm như `toContain(">0<")` khớp với bất kỳ ô nào trong file.
  - Cần so theo nhãn hàng hoặc theo ô cụ thể, và kiểm thêm mã cảnh báo (ví dụ `OUT_OF_BOUNDS`) cùng các tổng.
- **S2. Mở rộng kiểm nhãn độc hại.**
  - Hiện chuỗi độc hại chỉ nằm ở `plan_name`.
  - Cần thêm chuỗi độc hại vào tên bó, ID bó (nếu model cho phép) và thông điệp cảnh báo.
  - Cần kiểm rằng chuỗi hiện nguyên văn và không sinh phần tử HTML. Kiểm cả khi tắt CSP trong test, để tách tác dụng của `textContent` khỏi tác dụng của CSP.

## Ghi chú, không chặn

- **N1.** `download.ts:7` lấy mọi bó có `placement`, còn `bundleBox` lọc thêm `status === "PLACED"`. Nên dùng cùng một điều kiện ở cả hai chỗ. Cách hiện tại vẫn an toàn vì khi lệch thì trang hiện toàn cảnh.
- **N2.** Plugin chặn chuỗi `</script` trong bundle. Nên chặn thêm `<!--` đi cùng `<script`. Hiện grep cho 0 kết quả.
- **N3.** Chưa có bài kiểm cho nhánh vượt 5 MB. Chưa có bài so `sequence.order` của bản offline với thứ tự của viewer G2 trên cùng snapshot.
- **N4. Sự cố Uvicorn chạy thiếu `SCST_DATA_DIR`.** Codex đã tự khai sự cố này. Không có hash trước sự cố, nên không chứng minh được nguyên byte của DB không đổi. Bằng chứng metadata là kích thước và mtime giữ nguyên, và không có file mới. Ghi vào hồ sơ đóng để chủ dự án biết.
- **N5.** Bàn giao chưa ghi riêng SHA-256 của bundle script. Hash này hiện chỉ có trong CSP của từng file.

## Trần công

Codex báo G3 dùng khoảng 29/80 phút. Tổng G1–G3 vẫn dưới trần 240 phút của nhánh G.

## G4

Codex sửa S1 và S2, chạy lại toàn bộ hồi quy rồi bàn giao. Claude chạy lại bộ kiểm, sau đó đóng nhánh G:
- ghi phần nghiệm thu nghiệp vụ còn thuộc chủ dự án;
- đồng bộ FREEZE theo quy trình Cargo;
- kiểm chế độ hiển thị của remote trước khi push (theo N4 của review G2);
- việc merge vào `main` chỉ làm khi chủ dự án đồng ý, theo quy ước của Cargo.
