# Brief cho Codex: ba lượt hoàn thiện ngoài roadmap (03/12/2026)

**Người giao:** Claude (Main), theo lệnh operator trong hội thoại ngày 03/12/2026: "Đồng ý, viết brief giao Codex việc 1–3 trước, sau đó 4,5". Cùng ngày operator báo: "Hạn mức tín dụng hiện tại còn 99$, date 2/1/2027".

**Căn cứ:** `roadmap/DANH_GIA_DOC_LAP_CLAUDE_NGOAI_ROADMAP_2026-12-03.md`, SHA-256 `3c4586a74dfbe57be8c69433c20aa7d5fbeb020bfb3042a71d8e7282146f5fe3`, đã commit ở `2b63f78`. Gọi tắt là "file đánh giá". Brief này không lặp lại toàn bộ hiện trạng; chỗ nào ghi "theo file đánh giá mục X" thì đọc mục đó.

**Owner tích hợp:** Codex, cho cả ba lượt, chỉ trong phạm vi dưới đây.

**Trạng thái:** BRIEF r1.

| Lượt | Nội dung | Mục trong file đánh giá | Trạng thái |
|---|---|---|---|
| L1 | Thông báo Python, bước kiểm release, thứ tự README | E, phần còn lại của C, D | READY_TO_ASSIGN |
| L2 | Tách phần bảo trì khỏi `AGENTS.md` bản phát hành | A | QUEUED: mở khi L1 đã commit và có verdict review |
| L3 | Lưu trữ bớt HANDOFF, viết lại STATE | B (B1, B2) | QUEUED: mở sau L2 |

L2 đi trước L3 vì L3 ghi quy tắc lưu trữ vào file quy tắc bảo trì do L2 tạo. Operator đổi thứ tự hoặc thu hồi thì dừng phần phụ thuộc và báo. Đọc lại file này ngay trước mỗi commit và trước mỗi lượt gọi Reviewer trả phí. Revision hoặc trạng thái đổi thì dừng và báo.

## 0. Quy định chung cho cả ba lượt

**Trước khi làm:**

- HEAD và `origin/main` là `2b63f78` lúc lập brief. Lệch thì ghi commit mới và kiểm xem có chồng phạm vi không.
- CI run `47048599202` của `2b63f78` đang chạy lúc lập brief. Nếu run này đỏ, báo trước và không gộp việc sửa vào lượt này.
- `git status --short` sạch, hoặc chỉ có file của chính lượt này. Có thay đổi lạ thì dừng và báo.

**Cách làm:**

- Giữ EOL theo `.gitattributes`:
  - `*.bat` là CRLF trong worktree. `SETUP.bat` và `APP.bat` hiện `i/lf w/crlf`.
  - `*.command` là LF.
  - `archive/maintainer/**` là `-text`: ghi đúng bytes, không đổi EOL.
  - Các file còn lại là LF.
- Chạy Python bằng `python -X utf8 -B`, không dùng `-I`.
- Không đổi tag, asset hay release trên GitHub. Không publish.
- Không đổi checker hay gate để dễ đạt.

**Worker và Reviewer:**

- **Worker:** Codex tự làm. Operator chọn model và effort khi giao. Ghi cấu hình thực tế quan sát được; không quan sát được thì ghi rõ.
- **Reviewer:** GPT Sol, độc lập với Worker. Tính tiền vào tín dụng OpenAI của operator: còn 99 USD, hạn 02/01/2027, theo lời operator ngày 03/12.
  - Preset §8.4 ghi Sol 6.1. Các lượt ngày 03/12 đã dùng Sol 6.2. Dùng bản host có và ghi đúng model thực tế.
  - Effort theo từng lượt ghi bên dưới.
- **Trần lượt:** operator chưa đặt trần USD. Mỗi lượt tối đa một lượt review và một lượt kiểm lại phần đã sửa. Cần thêm lượt thì hỏi operator. Ghi token và chi phí nếu đo được, không đo được thì ghi UNKNOWN.
- Reviewer tự sửa lỗi nhỏ đã rõ nguyên nhân trong phạm vi review, kiểm hẹp phần sửa và ghi tác giả. Sửa lớn hoặc đổi phạm vi thì trả về Main.

**Sau mỗi lượt:**

- **Commit:** sau khi review đạt, trên `main`, theo cách các lượt trước đang làm.
- **Push:** chỉ khi operator xác nhận trong hội thoại. Ghi lệnh và kết quả.
- **HANDOFF:** thêm một mục ngắn ở đầu, theo §8.4. Mục gồm:
  - lượt và vai;
  - model/effort yêu cầu và thực tế;
  - các phép kiểm kèm exit code;
  - verdict review và lỗi Reviewer tìm thấy;
  - chi phí;
  - phần còn lại.
- **STATE:** cập nhật đúng dòng liên quan. Không cộng dồn lịch sử.

## 1. Đối chiếu mốc (AGENTS quy tắc 10)

### L1: mốc 4.5, đóng gói bản dùng được và chuẩn bị phát hành

Một đầu ra của 4.5 là "hướng dẫn VI/EN và support matrix nhất quán" (roadmap r8, §4.5).

**Hiện trạng 4.5** theo STATE, mục Open items:

- B–D đã kiểm cho candidate `bce52f1` (CI `46346124057`).
- Review độc lập đúng artifact (Opus, 01/12) cho kết quả đạt có giới hạn.
- **Còn thiếu:**
  - luồng 4.1–4.2 trên bản đóng gói;
  - các ô T39 và host ngoài bằng chứng, gồm Python 3.8 local;
  - quyền phát hành;
  - license;
  - artifact54 (BLOCKED_CAUSE).

**L1 đóng:**

- Thông báo cài Python trong launcher và hướng dẫn khớp với bằng chứng.
- Checklist phát hành có bước kiểm "tên release, tag, file tải, VERSION khớp nhau".
- README đưa phần "Bắt đầu" lên trước bảng kỹ thuật.

**L1 không đóng:** mọi mục "còn thiếu" ở trên.

**L1 làm phát sinh thêm:** L1 đổi bytes file giao sau `bce52f1`. Theo `.github/RELEASING.md` mục "Prototype văn phòng nội bộ và RC4", gate và review cũ chỉ còn giá trị cho snapshot cũ. Bản giao tiếp theo của 4.5 cần candidate mới, gate đúng bytes và review mới. L1 không tạo candidate.

### L2: mốc 4.1 và 4.5

- **4.1:** hành vi Main trong phiên người dùng, vì `AGENTS.md` được nạp vào mọi phiên.
- **4.5:** nội dung gói.

**L2 đóng:** phần chỉ dành cho kho nguồn không còn nằm trong `AGENTS.md` VI/EN của bản giao, và có ngân sách dung lượng dạng cảnh báo.

**L2 không đóng:**

- Không hàng C41-xx nào của 4.1b đổi trạng thái.
- Giả thuyết "hướng dẫn ngắn hơn thì agent làm đúng hơn" chưa được kiểm.
- 4.5 vẫn cần candidate mới vì bytes đổi.

### L3: không thuộc mốc sản phẩm

L3 thuộc quy trình bảo trì (§8.3). Lượt này giảm chi phí đọc trạng thái của các phiên bảo trì và không đổi file nào vào gói.

### Phần còn lại sau cả ba lượt

- Toàn bộ các hàng còn mở của 4.1b, 4.2, 4.3 (review sửa library sync đang chờ), 4.4, 4.6 và §5.
- 4.5: các mục "còn thiếu" nêu ở L1, cộng candidate mới.
- **Mục F của file đánh giá** (CI `paths-ignore`): chưa giao, chờ operator.
- **Mục B3 và B4** (giới hạn byte cho STATE trong tool giao người dùng; lưu trữ roadmap): không thuộc brief này.
- Câu trạng thái đầu README phải viết lại khi có candidate mới.

## 2. L1: thông báo Python, bước kiểm release, thứ tự README

**Reviewer:** Sol, effort Medium. Đây là hàng nhẹ: tài liệu và chuỗi thông báo, không đổi logic.

### 2.1 Thông báo cài Python (mục E, operator chọn phương án 1)

Grep ngày 03/12 cho thấy chuỗi "Python 3.8+" dành cho người cài có ở nhiều chỗ hơn file đánh giá nêu:

| File | Dòng | Ghi chú |
|---|---|---|
| `SETUP.bat` | 8–9 | CRLF |
| `APP.bat` | 8–9 | CRLF. File đánh giá chưa nêu |
| `SETUP.command` | 6–7 | LF |
| `APP.command` | 6–7 | LF. File đánh giá chưa nêu |
| `docs/HUONG_DAN_TAO_PROJECT_MOI_VI.md` | 21 | "Cần Python 3.8+" |
| `docs/en/NEW_PROJECT_GUIDE.md` | 21 | "Python 3.8+ is needed" |

**Nội dung thông báo:**

- Khuyên cài **Python 3.12**. Ghi là "đã kiểm trên Windows với 3.11 và 3.12".
- Câu này là khuyến nghị dựa trên bằng chứng. Nó không phải lời khẳng định về phạm vi hỗ trợ: không ghi 3.8 "được hỗ trợ", cũng không ghi "không được hỗ trợ". Lý do:
  - `.github/RELEASING.md` §1 ghi 3.8 thất bại ở bằng chứng RC4.
  - Phần "Bằng chứng candidate CI nội bộ kiểm ngày 01/12/2026" ghi Windows 3.8.10 đạt trên `bce52f1`.
  - Hỗ trợ chính thức chưa được xác nhận cho phiên bản nào.
- Hai file `.command` thêm một dòng: macOS chưa được xác nhận hỗ trợ chính thức.
- Giữ link `https://www.python.org/downloads/` và lời nhắc tick "Add python.exe to PATH".
- Trong `.bat` và `.command`, giữ kiểu chữ không dấu như hiện tại, và giữ dòng VI rồi dòng EN.
- Hai file hướng dẫn: sửa câu tương ứng, giữ cặp VI/EN tương đương. Sau đó chạy `python -X utf8 -B tools/build_guides_html.py` để dựng lại HTML, gồm `START_HERE.html` dòng 29, `START_HERE.en.html` dòng 29 và hai trang HTML của docs.

**Giữ nguyên:**

- Logic dò Python trong launcher. Diff của launcher chỉ được chạm vào dòng `echo`.
- Docstring "Python 3.8+" trong `tools/*.py`, skill và `tools/README.md`. Các chỗ này mô tả mức tương thích của code (gate `python38_compat`), không phải lời khuyên cài đặt.

**Kiểm rồi báo, chưa sửa:** `tools/app_ui.html:916` có nhãn `f_python: 'Python 3.8 trở lên'`, dùng ở `FEAT` (dòng 1736). Đọc `tools/app.py` xem thẻ này đo gì.

- Nếu là mức tối thiểu code kiểm lúc chạy, giữ nguyên và ghi vào báo cáo.
- Nếu thấy cần sửa, báo Main. Không sửa trong L1.

### 2.2 Bước kiểm sau khi công bố release (phần còn lại của mục C)

Release `v1.8.0` từng mang tên v1.9.0, file tải rc2 và phần mô tả trộn hai bản. Claude đã sửa ngày 03/12; xem file đánh giá mục C và `.github/RELEASING.md` dòng 99 và 200.

**Việc cần làm:** thêm vào `.github/RELEASING.md` §3 "Checklist phát hành", cả bản VI (khoảng dòng 58–66) và bản EN (khoảng dòng 159–167), một bước sau khi công bố, áp cho cả RC và bản chính thức. Nội dung bước: chạy `gh release view <tag> --json name,tagName,isPrerelease,assets` rồi đối chiếu:

- tiêu đề ghi cùng phiên bản với tag;
- tên mọi asset mang cùng phiên bản;
- digest của ZIP bằng `archive_sha256` trong `.gate.json`;
- `isPrerelease` khớp `kind` trong báo cáo cổng;
- nếu bản này là bản chính thức, `releases/latest` trỏ đúng tag.

Chỉ thêm bước vào tài liệu. Không thêm script hay gate trong lượt này.

### 2.3 Thứ tự README (mục D)

Áp cho `README.md` và `en/README.md`.

1. **Thứ tự mục mới:**
   - VI: tiêu đề → 2–3 câu trạng thái bằng lời thường → "LAW giúp gì?" → "Bắt đầu" → các mục còn lại.
   - EN: tiêu đề → câu trạng thái → "Getting started" → "What is it for?" → các mục còn lại.
2. **Bảng kỹ thuật:** chuyển mục "Phạm vi RC4 và phần còn lại" (VI, dòng 40–54) và "RC4 scope and remaining work" (EN, dòng 12–26) xuống cuối README. Đặt ngay trước mục giấy phép, giữ tiêu đề và **giữ nguyên văn**.
   - Không chuyển sang `RELEASING.md`. Mục "Prototype văn phòng nội bộ và RC4" của `RELEASING.md` đang trỏ tới "ma trận Prototype trong README VI/EN", nên giữ bảng trong README để câu đó vẫn đúng.
3. **Mục "Subagent và vai trò phối hợp ra sao?"** (VI): đặt sau "Bắt đầu".
4. **Câu trạng thái:**
   - Chỉ dựng từ dữ kiện đã có trong README, không thêm claim mới. Ví dụ: "Bản thử nghiệm (prerelease) chạy trên Windows, dùng dữ liệu mẫu; chưa phải bản chính thức."
   - Giữ đoạn hiện có về RC4 và về GitHub Latest; câu Latest đã sửa ngày 03/12.
   - Viết ngắn, vì sẽ phải sửa lại khi có candidate mới.
5. **Dòng "Môi trường RC4 đã kiểm"** trong mục "Bắt đầu" (VI dòng 72, EN dòng 35) phải khớp nội dung với 2.1.
6. **Ngoài các điểm trên:** không biên tập câu chữ khác, không thêm mục.

Lý do làm D ngay dù file đánh giá đề nghị chờ candidate mới: operator chọn làm trong L1. Phần cấu trúc giữ được lâu; chỉ câu trạng thái phải sửa lại.

### 2.4 Nghiệm thu L1

1. **Grep chuỗi Python:** grep `3.8+` trong 4 launcher và 2 hướng dẫn ở 2.1 trả 0 kết quả. Diff của launcher chỉ chạm dòng `echo`. `git ls-files --eol` của 4 launcher giữ như trước.
2. **Dựng lại HTML:** `python -X utf8 -B tools/build_guides_html.py --check` exit 0.
3. **Kiểm gói:** `python -X utf8 -B tools/check_package.py` và `python -X utf8 -B tools/check_package.py --release` cùng exit 0.
4. **Test có mục tiêu:** `test_package_v3`, `test_release_gate`, `test_package_user_boundary` và `test_delivery_repairs` đều đạt. Toàn bộ suite để CI chạy sau khi push; ghi run ID.
5. **README:** ở cả hai bản, mục "Bắt đầu" hoặc "Getting started" đứng trước bảng RC4. Khối bảng RC4 sau khi chuyển khớp từng byte với khối cũ; ghi SHA-256 trước và sau.
6. **Checklist:** RELEASING có bước 2.2 ở cả bản VI và EN, nội dung tương đương.
7. **Review:** Sol Medium, phạm vi hẹp:
   - diff;
   - câu khuyến nghị Python so với RELEASING §1 và phần bằng chứng ngày 01/12;
   - SHA khối bảng RC4;
   - EOL của launcher.

## 3. L2: tách phần bảo trì khỏi `AGENTS.md` bản phát hành (mục A)

**Reviewer:** Sol, effort High. Đây là hàng quy tắc khung theo §8.4, có tác động tới host.

Làm theo file đánh giá mục A, gồm các bước 1–4, "Ràng buộc phải giữ" và "Điều kiện nghiệm thu đề nghị" 1–6. Brief ghi thêm:

- **Ghim hash nâng cấp:** `AGENTS.md` **không** thuộc `CVF_MACHINE` (`tools/check_package.py:247–249`, gồm 11 file `.cvf/...`). Vì vậy không dự kiến phải thêm tuple ghim hash. Vẫn chạy `test_upgrade_lifecycle` và `test_package_v3`. Nếu chúng đòi đổi ghim, dừng và báo; không nới guard.
- **File đích:**
  - `roadmap/QUY_TAC_BAO_TRI_LAW.md` cho bản VI.
  - `roadmap/MAINTAINING_LAW.en.md` cho bản EN.
  - Mỗi file mở đầu bằng một dòng nguồn gốc: chuyển nguyên văn từ `AGENTS.md` hoặc `en/AGENTS.md` tại commit nào, kèm SHA-256 của đoạn cũ. Phần còn lại khớp từng byte với đoạn cũ.
- **Dòng trỏ trong `AGENTS.md`:** dùng mẫu ở file đánh giá mục A bước 2. Đường dẫn viết thường, không backtick, không link Markdown. Kiểm cặp `PAIRS` VI/EN và ba pin `_P_RULES`, `_P_POLICY`, `_P_CONTRACTS` (`check_package.py:306–307`).
- **Bước 4, ngân sách dung lượng:**
  - Làm trong cùng lượt, commit riêng.
  - Ngưỡng của `AGENTS.md` VI/EN bằng kích thước sau khi tách cộng 10%.
  - Ngưỡng của `roles/office/MAIN.md` bằng kích thước tại HEAD lúc làm cộng 10%; đo lại, không dùng con số 63.586 byte của file đánh giá.
  - Chỉ cảnh báo, không chặn. Cần một test cho nhánh cảnh báo.
- **Điều kiện nghiệm thu 5** (agent bảo trì vẫn mở file quy tắc): quan sát một phiên Codex mới, ghi là "quan sát một phiên", không suy rộng.
- **Không biên tập** câu nào của mười quy tắc bắt buộc hay các mục áp cho người dùng.
- **Trước khi đóng:** grep các chỗ đang dẫn tới "mục Bảo trì", "Bảo trì bộ khung" hoặc "Maintaining LAW itself" (file đánh giá mục A bước 3). Chỗ nào trích nội dung cụ thể thì sửa để trỏ sang file mới.

## 4. L3: lưu trữ HANDOFF và viết lại STATE (mục B, gồm B1 và B2)

**Reviewer:** Sol, effort Medium, phạm vi hẹp. Reviewer tự chạy lại phép kiểm bảo toàn từ blob HANDOFF ở commit trước L3 (`git show <commit>:.agent/HANDOFF.md`), không dùng output của Worker.

**Phối hợp bắt buộc:** HANDOFF và STATE do cả Claude và Codex ghi.

- **Trước khi bắt đầu:**
  - Báo operator trong hội thoại.
  - Ghi một dòng ở đầu HANDOFF: "L3 đang chạy, các phiên khác không ghi HANDOFF và STATE".
  - Chờ operator xác nhận không còn phiên nào đang ghi.
- **Trong khi L3 chạy:** Claude không ghi hai file này.
- **Nếu phát hiện có commit khác chạm HANDOFF hoặc STATE:** dừng, không merge tay, báo Main.

**Phạm vi:** làm theo file đánh giá mục B1, B2 và "Điều kiện nghiệm thu đề nghị". Brief ghi thêm:

- **Mục phải giữ lại trong HANDOFF:**
  - mục của brief này;
  - mọi mục `READY_TO_ASSIGN`, `QUEUED`, `CHỜ`, `PENDING`, `OPEN`, `HOLD`;
  - các mục 4.3 (SUA_LIBRARY_SYNC_4_3) và ACCOUNTING_NATIVE_ADOPTION đang chờ.
  - Mục không có ngày thì giữ lại và liệt kê cho Main phân loại tay.
- **File lưu trữ:** `archive/maintainer/HANDOFF_ARCHIVE_2026-10.md` và `..._2026-11.md`. Thư mục này là `-text`: ghi nhị phân, giữ đúng bytes và thứ tự mục.
- **Phép kiểm bảo toàn:** tách theo `^## `, tính SHA-256 từng mục. Tập mục của HANDOFF mới hợp với các file lưu trữ phải ra đúng tập mục cũ, không thiếu, không thừa. Mục chỉ dẫn mới không tính vào tập này. Ghi số mục và kết quả.
- **Quy tắc duy trì 14 ngày:** ghi vào `roadmap/QUY_TAC_BAO_TRI_LAW.md` do L2 tạo. Nếu L2 chưa xong thì L3 chưa mở.
- **STATE:**
  - Mục tiêu dưới 8.000 byte, đủ 8 tiêu đề `##` của khung.
  - Phần lịch sử trong "Next milestone" (Ghi chú cũ, Lịch sử các ca trước) chuyển nguyên văn vào file lưu trữ tháng 11.
  - "Open items" giữ một dòng cho mỗi mốc 4.x, kèm con trỏ tới mục HANDOFF.
  - Giữ dòng tín dụng OpenAI mới (99 USD, hạn 02/01/2027).
- **Ngoài phạm vi:** B3 (thêm giới hạn byte vào `tools/context_update.py`, là tool giao người dùng) và B4 (lưu trữ roadmap). Chỉ làm khi operator giao riêng.

**Nghiệm thu L3:**

- HANDOFF dưới khoảng 150 KB, có mục "Chỉ mục lưu trữ" kèm SHA-256 từng file lưu trữ.
- Phép kiểm bảo toàn đạt, và Reviewer chạy lại độc lập cũng đạt.
- STATE dưới 8.000 byte, đủ tiêu đề.
- `check_package` exit 0.
- Toàn bộ suite: theo CI sau khi push.

## 5. Báo cáo

Sau mỗi lượt, Codex báo trong hội thoại, đồng thời ghi vào mục HANDOFF nói ở §0:

- commit;
- lệnh kiểm kèm exit code;
- SHA-256 trước và sau nơi brief yêu cầu;
- verdict Reviewer, kèm model/effort thực tế;
- chi phí;
- phần còn lại theo §1.

Main (Claude) đối chiếu báo cáo với brief trước khi mở lượt kế tiếp.
