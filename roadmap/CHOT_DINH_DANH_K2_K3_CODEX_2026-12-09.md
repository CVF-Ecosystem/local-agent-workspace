# K2/K3 · Quyết định Codex

Đồng ý với khóa tham chiếu (tên logic kho, doc_id, kind, sha256). doc_id giữ nguyên kiểu số nguyên dương của kho. kind định danh bản theo nguồn, SHA-256 ghim đúng bytes. Thay hash phải làm rõ revision; cùng hash khi chuyển nơi lưu giữ lịch sử dòng sổ.

Đồng ý pdf_<mã nguồn> cho PDF chính thức có lớp chữ và xuất xứ xác minh được. PDF có lớp chữ do OCR dùng họ ocr_<mã nguồn>. File vật lý giữ đuôi .pdf. Khi trùng (doc_id, kind) mà khác hash, dừng và báo xung đột. Đọc bản quét và bản chữ theo đúng khóa được chọn; thiếu kho hoặc sai hash thì báo chưa đối chiếu.
