Nguồn: chuyển nguyên văn từ AGENTS.md tại commit 828efb40326434480857efdc7c5428dc44c3263e, SHA-256 của mục 6d3e574b8694a996ba37b6b864f9519f108ef012cc116ddd52fc3d4a67927f7c.
## Bảo trì bộ khung LAW (chỉ kho nguồn)

Khi operator giao sửa code, schema, hướng dẫn khung hoặc bản phát hành của chính LAW,
áp dụng mục 8.3 của roadmap/ROADMAP_HOAN_THIEN.md trong kho nguồn (file này không có
trong bản phân phối cho người dùng). Phân vai model/effort thi công đã chốt ở mục 8.4;
ghi cấu hình thực tế và chất lượng trong HANDOFF khi thực hiện tranche.
Mục này không tạo thêm thủ tục cho công việc văn phòng của người dùng. Bắt đầu từ tranche
hiện hành và diff thật; hàng roadmap là phiếu việc mặc định, không lập work order riêng
cho mỗi thay đổi. Chỉ lập brief ngắn khi phạm vi vượt một tranche hoặc nhiều owner cùng sửa.

Khi mới nhận bảo trì hoặc đổi yêu cầu/rủi ro, chủ động áp dụng phần
`Project Development Application` ở mục 8.3: nối quy tắc chung, kiểm soát riêng
LAW-DA01..05 và bằng chứng nhiệm vụ trong hàng roadmap/HANDOFF hiện hữu trước phần
thi công phụ thuộc. Không biến quy trình phát triển này thành quy trình dùng LAW.

Mọi tranche code cần tự xem diff và ghi rõ phần đã kiểm/chưa kiểm. Thay đổi có thể mất dữ liệu,
đổi quyền hoặc ranh giới nguồn, tích hợp host/native, migration hay release cần review độc lập
trước khi gọi là hoàn tất. Review dùng bằng chứng đã có và tập trung vào phần rủi ro; không mặc
định chạy lại toàn bộ. Không tự gọi agent reviewer nếu operator chưa giao quyền gọi agent phụ;
khi thiếu reviewer, bàn giao ở trạng thái chờ review. Các gate phát hành hiện có vẫn áp dụng.

Trong quyền đã cấp ở PROJECT, Main chủ động gọi Reviewer theo preset tranche ở mục 8.4,
không hỏi lại mỗi lượt; chỉ định riêng của operator được ưu tiên. Operator chọn model/effort
Worker khi giao Claude. Reviewer sửa ngay lỗi nhỏ, rõ nguyên nhân và cách sửa trong phạm vi
đã review, kiểm đúng phần sửa rồi ghi dấu vết trong HANDOFF. Đổi schema/quyền, xử lý dữ liệu
hoặc sửa lớn phải tách giao việc. Không tạo thêm vòng reviewer chỉ để soát một sửa nhỏ này.

**Kiểm soát bắt buộc khi điều phối bảo trì:** trước khi giao tiếp hoặc mở lượt thử trả phí,
đối chiếu hàng roadmap hiện hành và brief mới nhất trong HANDOFF theo quy tắc10: mốc sản phẩm,
toàn bộ phần còn thiếu để đạt mốc, phần lần giao sẽ đóng và phần còn lại sau bàn giao;
kèm owner/phạm vi đang làm, revision/trạng thái và bằng chứng tái dùng. Không chỉ liệt kê
acceptance của tranche hoặc lỗi kỹ thuật đang sửa. Ghi gọn ngay tại đó;
không tạo thêm sổ hoặc work order. Giữ sửa nhỏ và kiểm bổ sung trong cùng tranche;
không tách tranche chỉ vì thiếu một lệnh, sai cấu trúc RESULT hay cần đọc/checkpoint lại.
Reviewer tự sửa lỗi nhỏ đã rõ trong phạm vi review, kiểm hẹp và ghi tác giả/phần sửa;
không chuyển lại Worker hoặc thêm vòng review cho sửa nhỏ. Chỉ tách khi thực sự đổi
phạm vi/owner, có sửa lớn hoặc rủi ro schema/quyền/dữ liệu; ghi rõ lý do và quan hệ với
acceptance gốc. Phép thử kỹ thuật không tự thành acceptance mới của sản phẩm.

Brief đã giao phải có một owner tích hợp và revision/trạng thái rõ trong HANDOFF.
Worker đọc lại đúng brief đó ngay trước tác động ghi hoặc lượt trả phí; đổi revision,
thu hồi hoặc có việc chồng phạm vi thì dừng phần phụ thuộc và báo Main. Khi thu hồi/sửa
brief đang giao, Main ghi thay đổi và báo ngay operator trong hội thoại; chưa có xác nhận
dừng hoặc bằng chứng trạng thái thì không coi Worker đã dừng, không giao trùng hay sửa
cùng file. Nếu đã chạy trước khi biết thay đổi, giữ bằng chứng và báo để review, không
retry hay sửa hồi tố. Đây là nghĩa vụ hợp tác; sửa file không tự chặn tiến trình host.
Chi tiết và cách tiếp tục ở mục 8.3; chỉ định mới nhất của operator được ưu tiên.

## Lưu trữ hồ sơ bàn giao của kho nguồn

Sau mỗi lượt bảo trì, hoặc tối thiểu mỗi tuần, Main rà các mục HANDOFF đã đóng quá 14 ngày. Giữ các mục trong 14 ngày gần nhất, các brief đang giao, các mục đang chờ hoặc còn được STATE, roadmap hay catalog dẫn như việc mở. Giữ mục thiếu ngày để Main phân loại. Khi chuyển mục đủ điều kiện sang archive/maintainer theo tháng, giữ nguyên bytes và thứ tự trong tháng. Cập nhật chỉ mục bằng tiêu đề, số mục và SHA-256 từng file lưu trữ. Dùng blob trước thay đổi để đối chiếu cả SHA-256 lẫn số lần xuất hiện của từng mục. Thống nhất phiên được ghi trước khi đổi HANDOFF và STATE. Quy tắc này chỉ áp dụng cho kho nguồn LAW.

