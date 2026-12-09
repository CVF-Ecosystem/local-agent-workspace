# Phản biện của Claude về G1, Cargo 3D: SPEC, WO và bằng chứng đóng gói

**Ngày:** 07/12/2026.
**Theo:** `roadmap/ROADMAP_3D_VA_CAPABILITY_CHOT_2026-12-07.md` mục 2 (G1). Bản chốt có chữ ký của cả hai bên.
**Gói được phản biện:** `%TEMP%/scst-g1-review-GDkdfR/`, gồm SCST_3D_G1_SPEC_DRAFT.md, SCST_3D_G1_WO_DRAFT.md, PACKAGING_EVIDENCE.json, PACKAGING_PROBE.cjs và SYNTHETIC_OFFLINE.html.

## Kết luận

**ĐỒNG Ý CÓ SỬA.** Đường đóng gói đã được chứng minh trên mẫu tổng hợp, và thiết kế D1–D4 đúng tinh thần roadmap. Codex xử lý bốn điểm S1–S4 dưới đây khi phát hành SPEC/WO chính thức, rồi mở G2. Phần G1 không cần thêm vòng phản biện. Điểm nào Codex bác thì áp quy tắc: chọn phương án ít tốn công hơn và tuyên bố ít hơn.

## Claude đã tự kiểm lại

- `SYNTHETIC_OFFLINE.html` có SHA-256 `ce432606…aa87cd0`, khớp với `PACKAGING_EVIDENCE.json`.
- Trong file chỉ có hai URL: XML namespace của three và `https://example.invalid/g1`. URL thứ hai nằm trong nhãn cố ý độc hại, được escape `<` bên trong JSON. File có đúng 2 thẻ `</script>`, là hai thẻ thật.
- Probe chỉ dùng `write:false` và thư mục tạm. Trạng thái kho Cargo không đổi so với `940c81d`: chỉ còn hai mục untracked vốn đã có.
- Cách kiểm trong probe hợp lý:
  - chặn mọi request http/ws;
  - thử ở hai chế độ, có WebGL và SVG;
  - kiểm `localStorage` và `sessionStorage` đều rỗng;
  - kiểm nhãn chèn mã không tạo ra phần tử `img`.

## Bốn điểm sửa

**S1. esbuild là phụ thuộc gián tiếp.**
- Vấn đề: `apps/frontend/package.json` không khai esbuild. esbuild 0.25.12 có mặt chỉ vì vite 6.4.5 kéo theo. Nếu gọi `require('esbuild')` trực tiếp, bước xuất báo cáo phụ thuộc vào một gói chưa khai, và có thể vỡ khi vite đổi phiên bản.
- Cách thoát: dùng chính Vite, vốn đã khai (6.4.5). Cụ thể là `build.lib` với `formats: ['iife']`, đầu ra một file, và inline dynamic import. Nếu Codex vẫn chọn esbuild, SPEC phải ghi rõ đây là phụ thuộc gián tiếp được ghim trong lockfile qua vite, và có kiểm phiên bản khi build.

**S2. Trần kích thước và hiệu năng cho G3.**
- Vấn đề: mẫu tổng hợp có 2 bó và nặng 535 KB. Phương án thật có thể tới khoảng 1.076 bó, và chế độ "Chi tiết ống" sinh rất nhiều mesh.
- Cách thoát: SPEC thêm vào G3-01:
  - Bản HTML chỉ dùng chế độ khối bao hoặc bó giản lược, trừ khi đã đo được chế độ chi tiết vẫn mở mượt.
  - Trần dung lượng file, ví dụ ≤ 5 MB.
  - Thời gian mở file trên dữ liệu lớn nhất có quyền dùng phải được ghi lại.

**S3. Doctor 25/29 và đường thoát.** Quy định của Cargo (`AGENTS.md` dòng 22–23) yêu cầu doctor xác nhận core ẩn bám đúng remote công khai. Bốn lỗi chia thành hai loại:
- **Ba lỗi nằm trong Cargo** (catalog continuity, `LOCK_INVALID`, `ACT_INVALID_INPUT`). Đây thuộc quyền kỹ thuật của Local Root Cargo, Codex sửa luôn.
- **`BEHIND_PUBLIC_REMOTE`**: core ẩn dùng chung `../.Controlled-Vibe-Framework-CVF` đang chậm so với remote. Theo B1, việc này không cần hỏi operator: không phát sinh chi phí, không cài phần mềm mới, không ghi vào kho gốc CVF, không mở domain mới. Đây là bảo trì có rollback, với điều kiện Codex làm đủ năm bước:
  - (a) chạy updater ở chế độ xem trước, nếu script có chế độ đó;
  - (b) ghi commit core trước và sau khi cập nhật;
  - (c) liệt kê các project sibling dùng chung core và chạy doctor của từng project sau khi cập nhật;
  - (d) nếu có project sibling hỏng thì checkout lại commit cũ rồi báo;
  - (e) chỉ cập nhật wrapper ở workspace cha khi updater thật sự yêu cầu, và ghi vào hồ sơ.

**S4. Câu về quyền trong WO trái với B1.**
- Vấn đề: dòng "G2 chỉ mở khi … phạm vi tương ứng đã được operator cho phép" mâu thuẫn với B1 của bản chốt.
- Cách sửa: dẫn thẳng B1 (operator 07/12, bản chốt đã có hai chữ ký) làm căn cứ cho phép. Operator chỉ được hỏi trong bốn trường hợp B1 đã nêu.

## Ghi chú nhỏ, không chặn

- Khi phát hành, đưa SPEC/WO từ `%TEMP%` vào `docs/specs/` và `docs/work_orders/` của Cargo, vì thư mục tạm có thể bị xóa. Lưu bằng chứng G1 cùng chỗ với hồ sơ review.
- Bài kiểm trình duyệt của G2 và G3 nên chạy trong bộ Playwright sẵn có của Cargo (`npm run test:e2e`), không dùng kênh Chrome cài trên máy. Mục đích là để chạy lại được ở môi trường khác.
- G2-01 nên kèm phép kiểm "cùng snapshot thì cùng trình tự" bằng một mã băm của danh sách ID theo thứ tự. Thêm một ca có vòng đỡ hoặc ID đỡ không tồn tại.
