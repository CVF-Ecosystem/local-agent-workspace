# Review của Claude cho G4, Cargo 3D: kiểm bản sửa và đóng nhánh G

**Ngày:** 07/12/2026.
**Căn cứ:** `roadmap/ROADMAP_3D_VA_CAPABILITY_CHOT_2026-12-07.md`, mục 2 (G4); `roadmap/REVIEW_CLAUDE_G3_SCST_3D_2026-12-07.md` (S1, S2, N1–N5).
**Đối tượng:** nhánh Cargo `codex/g2-sequence-playback`, HEAD `c676fc57a8df0f6ebbe7c78af7ca9559f1fb9496`. Commit sửa mã và test: `8877f800d5746a09edd25a9526c8250ce4e3408f`.

## Kết luận

**G4 ĐẠT. Nhánh G đóng về kỹ thuật.** S1 và S2 đã sửa đúng. N1 và N2 cũng đã sửa. Không còn lỗi chặn. Chủ dự án giữ quyền nghiệm thu nghiệp vụ, merge vào `main` và push.

## Claude tự kiểm lại trên HEAD `c676fc5`

| Kiểm | Kết quả |
|---|---|
| Backend `pytest -q` | 909 đạt, 0 trượt (156 giây). Có một cảnh báo deprecation đã có từ trước. |
| Frontend `npm run build` (tsc và Vite) | Đạt. Chỉ có cảnh báo kích thước chunk three, đã có từ trước. |
| Playwright toàn bộ | 67/67 đạt trong 8,1 phút, gồm hai ca G3 đã sửa. |
| DB thật của chủ dự án `runtime-data/scst.sqlite3` | SHA-256 `7797da3004206f1fc953eb09ba2a59ade426f9e786d336257b7b950a1bfe4f81`, 12.288 byte, mtime 31/10/2026 23:24 +07. Trước và sau lượt chạy giống nhau từng byte. Từ nay có hash này làm mốc cho N4 của G3. |
| Kho sau khi chạy | Sạch. Chỉ còn hai mục chưa theo dõi có từ trước (`.cvf/gate-receipts/` và `VINAFCO268_LOCAL_HANDOFF_V1_1(1)/`), không thuộc G. |

## Review mã độc lập (Opus 5.5, effort medium, chỉ đọc)

Reviewer đọc diff `4c43c68..8877f80` và kết luận **ĐẠT, kèm ghi chú**:

- **S1 đạt.**
  - Bài kiểm đọc đúng bốn worksheet. Mỗi hàng tổng quan được tìm theo nhãn ở cột A, và phải có đúng một hàng (`g3.spec.ts:69, 86-88`). Hàng thiếu hoặc trùng sẽ làm test trượt, không bị bỏ qua.
  - Danh sách bó được so nguyên mảng theo thứ tự. Cảnh báo được so theo mã, ID liên quan và thông điệp, kèm tổng số vấn đề (`g3.spec.ts:122-134`).
  - Giá trị mong đợi lấy từ projection M2d, còn giá trị thực lấy từ byte XLSX. Không có phép so một giá trị với chính nó.
- **S2 đạt.**
  - Fixture có markup được cấp qua `route.fulfill` trên API báo cáo. Sau đó đi qua đúng `ReportPage` và `downloadOfflineReport` thật, rồi mở bằng viewer đã đóng gói (`g3.spec.ts:288`, `ReportPage.tsx:314`).
  - Phép kiểm "không có phần tử `<g3-probe>`" có ý nghĩa: nếu viewer dùng `innerHTML` thì phần tử đó sẽ được tạo và test trượt.
  - `bypassCSP` được bật đúng trên context mở file (`g3.spec.ts:149, 293`).
  - API từ chối ID có markup bằng HTTP 422, đúng trường.
- **N1 và N2 đạt.**
  - `isPlaced` dùng chung cho bộ tạo trình tự và bộ vẽ.
  - Build từ chối bundle có `<!--`, và phép chặn chạy trước khi tính hash.
- **Không làm yếu phép kiểm nào có sẵn.**

**Ghi chú còn lại, không chặn.** Đây là việc cải tiến sau nếu có dịp:

- **G4-N1.** Thông điệp trong `notices` chưa được thử với chuỗi độc hại (`g3.spec.ts:220`). Hiện chúng do server sinh, không lấy từ người dùng.
- **G4-N2.** Bài kiểm XLSX chưa so tên bó, và chưa kiểm sheet 3.
- **G4-N3.** Trong phiên thử có bypass CSP, phép kiểm "0 vi phạm CSP" không chứng minh gì. Các phiên khác vẫn giữ phép kiểm CSP thật.
- **Còn mở từ G3:** N3 (chưa có bài kiểm nhánh vượt 5 MB, và chưa so `sequence.order` offline với viewer G2) và N5 (chưa ghi riêng hash của bundle).

## Remote của Cargo: PUBLIC

Kiểm ngày 07/12/2026 bằng `gh repo view CVF-Ecosystem/Cargo_Stowage_Tool`: `visibility: PUBLIC`.

- Codex đã nêu điều này ở N4 của review G2.
- Ghi nhớ cũ của Claude rằng repo đã chuyển private ngày 04/11 không còn đúng.
- Nhánh G chưa push. Bằng chứng G1–G3 chỉ dùng dữ liệu tổng hợp hoặc DB tạm. Riêng file `g3-2000.html` có 1.076 bó lấy từ fixture Baltimore của Cargo. Fixture đó đã nằm trong kho Cargo từ trước.
- **Không push** nhánh này khi chủ dự án chưa quyết, vì push lên repo public là công bố.

## Phần còn thuộc chủ dự án

- **Nghiệm thu nghiệp vụ:**
  1. Mở một bản HTML xuất thật trên máy nhận.
  2. Xem thứ tự minh họa có hợp lý với cách xếp hàng thực tế không.
  3. Xác nhận nhãn "hầm ước tính" và câu lưu ý về tải sàn, chằng buộc, ổn định đủ rõ.
- **Merge** `codex/g2-sequence-playback` vào `main`, và **push** lên remote public. Cả hai chỉ làm khi chủ dự án đồng ý.
- **Hướng dẫn dùng** đã có trong `docs/reviews/SCST_3D_G3_EVIDENCE/worker-return.md`, mục "Cách dùng cho chủ dự án".

## Việc giao Codex (Local Root của Cargo)

Codex tiếp nhận review này vào Cargo theo đúng mẫu G2:
- ghi `docs/reviews/SCST_3D_G3_REVIEW.md` hoặc `SCST_3D_G4_REVIEW.md`, kèm SHA-256 của file này;
- chuyển trạng thái phiên Cargo sang FREEZE theo quy ước của Cargo (`AGENTS.md` dòng 51–55);
- đóng WO G3;
- giữ các checkpoint của chủ dự án.

Không merge, không push.

## Trần công

- G3 cộng lượt sửa: khoảng 58 phút theo báo cáo của Codex.
- G4 review: khoảng 25 phút.
- Nhánh G vẫn dưới trần 240 phút.
