# Đánh giá độc lập: phần LAW cần hoàn thiện ngoài roadmap hiện hành (03/12/2026)

**Người đánh giá:** Claude (Main), theo yêu cầu của operator ngày 03/12/2026. Gửi Codex.

**Baseline:** HEAD `1a0f884` ("Absorb four reviewed skill supplements from Dung_SATESCO round one"). Roadmap đối chiếu: `roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md` r8. Đã đọc đủ §1–§3; các phần sau và `roadmap/ROADMAP_HOAN_THIEN.md` chỉ tra bằng grep. Vì vậy, kết luận "nằm ngoài roadmap" dựa trên grep. Nếu roadmap đã có hàng tương ứng thì gộp vào hàng đó, không mở việc trùng.

**Tính chất:** đây là đề xuất, không phải brief đã giao. Văn bản này không cấp quyền, không đổi baseline, mốc hay trạng thái nào. Muốn thi công mục nào, Codex lập brief theo quy tắc 10 và §8.3 như bình thường. Những mục cần operator quyết được ghi rõ ở từng mục.

## Quyết định của operator đưa vào đánh giá

Operator, ngày 03/12/2026: việc chưa có người dùng thật trong vòng phản hồi **không phải vấn đề ở giai đoạn này**, vì LAW chưa xong MVP và chưa phát hành chính thức. Mục đó đã được bỏ khỏi đánh giá. Mốc 4.6 giữ nguyên theo roadmap.

Bổ sung cùng ngày, sau khi file này được lập:

- **Mục C:** operator đồng ý đổi tên release, sau đó đồng ý sửa trọn gói tải và thân bài. Claude đã làm xong ngày 03/12 (xem mục C).
- **Mục E:** operator chọn phương án 1.
- **Absorb Đợt 1:** operator báo roadmap absorb skills Đợt 1 của Dung_SATESCO đã xong. Không đổi đề xuất nào ở A–F.

## Đính chính so với bản trao đổi trong hội thoại

- **"Chuẩn tiếp nhận chưa có ví dụ đi đến chữ 'có'":** không còn đúng. Commit `1a0f884` đã tích hợp 4 skill theo `ADD_MISSING_PART`. Mục này đã bỏ.
- **"Hai bộ tên vai":** bỏ. Terra, Sol, Astra là model phía Codex; Opus, Sonnet, Haiku là model phía Claude. Đây không phải hai bộ tên mâu thuẫn nhau.
- **"README lỗi thời":** sửa lại. README mô tả đúng RC4, mà RC4 vẫn là prerelease công khai mới nhất. Vấn đề thật là README đang viết cho đối tượng nào (xem mục D), không phải README sai.

## Tổng hợp

| Mục | Vấn đề | Ưu tiên | Mốc liên quan | Cần operator |
|---|---|---|---|---|
| A | `AGENTS.md` bản phát hành chứa phần chỉ dành cho người bảo trì; chưa có ngân sách dung lượng cho file hướng dẫn | Cao | 4.1 (hành vi Main trong phiên người dùng), 4.5 (nội dung gói) | Không, trừ khi đổi nội dung luật |
| B | HANDOFF 1,4 MB, STATE vượt tinh thần giới hạn; chi phí đọc trạng thái mỗi lượt bảo trì | Cao | Không phải mốc sản phẩm; thuộc quy trình bảo trì (§8.3) | Không |
| C | Release "Latest" trên GitHub có tên v1.9.0 nhưng gắn tag v1.8.0 | Trung bình, sửa nhanh | 4.5 / V7 (bề mặt công khai) | **Đã sửa xong 03/12**: tên, asset (ZIP 1.8.0 + gate.json, gỡ rc2), thân bài, RELEASING.md và README VI/EN. Còn bước checklist phòng lặp lại |
| D | README đặt bảng kỹ thuật trước phần "Bắt đầu" và dùng thuật ngữ khó với người không lập trình | Thấp, gộp vào bước đóng gói | 4.5 (đồng bộ tài liệu theo candidate, §2 dòng 98) | Không |
| E | Cài Python thủ công là rào cản với người không lập trình | Thấp | 4.5 (lifecycle, support matrix) | Đã chọn phương án 1 (03/12) |
| F | CI chạy 42–59 phút mỗi lần push, kể cả khi chỉ đổi hồ sơ | Thấp | Không phải mốc sản phẩm | Không |

Thứ tự đề nghị: A và B trước, vì chúng ảnh hưởng mọi phiên làm việc. C làm ngay khi operator đồng ý. D và E gộp vào bước đóng gói 4.5. F là tùy chọn.

---

## A. Tách phần bảo trì khỏi AGENTS.md bản phát hành

### Hiện trạng

- **Kích thước:** `AGENTS.md` 26.978 byte; `en/AGENTS.md` 23.426 byte.
- **Phần chỉ dành cho kho nguồn:**
  - "## Bảo trì bộ khung LAW (chỉ kho nguồn)": 4.435 byte, khoảng 16% file.
  - "## Maintaining LAW itself (source repository only)": 3.851 byte.
- **Phần này có trong gói phát hành:** ZIP rc5 có `AGENTS.md` 26.599 byte, và grep thấy cả hai tiêu đề "Bảo trì bộ khung LAW" và "Kiểm soát bắt buộc khi điều phối bảo trì".
- **Phiên người dùng phải nạp phần này:** `CLAUDE.md` import `@AGENTS.md`, nên mỗi phiên Claude của người dùng đều nạp nó. Codex và Gemini cũng đọc `AGENTS.md` khi vào project.
- **Chưa có giới hạn dung lượng:** `roles/office/MAIN.md` tăng từ 54.089 byte (rc5) lên 63.586 byte và không có ngân sách. File này chỉ đọc khi có việc giao vai, nên ít cấp bách hơn `AGENTS.md`.

Hệ quả là người dùng văn phòng trả chi phí context cho luật mà họ không bao giờ dùng: brief, owner tích hợp, revision, Worker, Reviewer, tranche. Luật dành cho họ cũng bị loãng. Ghi chú ngày 31/10 trong `CLAUDE.md` (agent chọn native trước khi xem skill của project) **có thể** là một triệu chứng, nhưng chưa được kiểm. Không dùng ghi chú đó làm bằng chứng.

### Giải pháp đề nghị: chuyển sang file chỉ có ở kho nguồn, AGENTS.md giữ một dòng trỏ

Có hai cách:
1. Lọc bằng marker khi build.
2. Chuyển hẳn nội dung ra file riêng.

Đề nghị cách 2. Cách 1 làm `AGENTS.md` ở kho nguồn khác bytes với bản giao. Điều đó trái thiết kế "cùng file, cùng bytes với new/adopt" của projection trong `tools/build_release.py` (dòng 40) và làm phức tạp các pin trong `tools/check_package.py`.

**Các bước:**

1. **Tạo file đích** ở `roadmap/` (thư mục này đã nằm trong `ROOT_ONLY_SKIP`, không vào gói, xem `tools/check_package.py:22`):
   - `roadmap/QUY_TAC_BAO_TRI_LAW.md`: chép nguyên văn mục "Bảo trì bộ khung LAW (chỉ kho nguồn)" của `AGENTS.md`.
   - `roadmap/MAINTAINING_LAW.en.md`: chép nguyên văn mục tương ứng của `en/AGENTS.md`.

   Không sửa câu chữ trong lượt này. Mục tiêu là di chuyển, không biên tập luật.
2. **Thay mục trong `AGENTS.md`** bằng một mục ngắn, giữ tiêu đề để agent bảo trì vẫn thấy:

   ```text
   ## Bảo trì bộ khung LAW (chỉ kho nguồn)

   Khi operator giao sửa code, schema, hướng dẫn khung hoặc bản phát hành của chính LAW trong kho nguồn
   (có thư mục roadmap/), đọc đủ roadmap/QUY_TAC_BAO_TRI_LAW.md trước tác động ghi đầu tiên; các quy tắc ở đó
   bắt buộc như mục này. Bản phân phối cho người dùng không có file đó và mục này không áp dụng cho việc văn phòng.
   ```

   Làm tương tự cho `en/AGENTS.md`. Không đặt đường dẫn trong backtick hay link Markdown. Lý do: `check_package` từng báo lỗi đường dẫn chỉ có ở kho nguồn (lần sửa `1b3b168` với bản tiếng Anh của PROJECT). Cách viết hiện tại "roadmap/ROADMAP_HOAN_THIEN.md" không có backtick và đã qua gate; giữ đúng kiểu đó.
3. **Rà các chỗ đang dẫn tới mục cũ:** grep "mục Bảo trì", "Bảo trì bộ khung", "Maintaining LAW itself" trong `roadmap/`, `roles/`, `skills/README.md`, `tools/`, `tests/`. Chỗ nào trích nội dung cụ thể của mục thì trỏ sang file mới.
4. **Đặt ngân sách dung lượng, dạng cảnh báo, không chặn:**
   - Thêm vào `check_package.py` một WARN khi `AGENTS.md` hoặc `en/AGENTS.md` vượt mức ngân sách.
   - Mức ngân sách là kích thước sau khi tách cộng 10%, ghi thành hằng số có chú thích nguồn gốc.
   - Áp tương tự cho `roles/office/MAIN.md` theo kích thước hiện tại cộng 10%.
   - Mục đích là buộc lần tăng sau phải có lý do, không phải để cắt ngay.

   Nếu Codex thấy thêm WARN vào `check_package` vượt phạm vi tranche, tách bước 4 thành hàng riêng. Bước 1–3 vẫn làm được độc lập.

### Ràng buộc phải giữ

- `PAIRS` trong `check_package.py:49` kiểm cặp VI/EN `AGENTS.md`. Hai bản phải đổi cùng lượt và giữ tương ứng mục.
- `check_package.py:306–307` pin số lần tham chiếu `_P_RULES`, `_P_POLICY`, `_P_CONTRACTS` trong `AGENTS.md`. Kiểm xem mục bị chuyển có chứa tham chiếu nào trong số này không. Nếu có, giữ đúng một lần trong `AGENTS.md`.
- `AGENTS.md` là file lõi được thay khi người dùng nâng cấp project. Cần kiểm `upgrade_package.py` và `test_upgrade_lifecycle.py` vẫn đạt với bytes mới, kể cả nhánh ghim hash theo thứ tự (`GHIM_THEO_THU_TU`, `bce52f1`). Nếu bộ ghim cần thêm tuple cho bytes mới, xử lý theo đúng cơ chế đã review, không nới guard.
- **Đây là thay đổi luật đọc bởi agent.** Không đổi câu nào ngoài phần di chuyển và dòng trỏ. Nội dung mười quy tắc bắt buộc và các mục áp cho người dùng giữ nguyên bytes.

### Điều kiện nghiệm thu đề nghị

1. **Bytes trong gói:** `AGENTS.md` và `en/AGENTS.md` trong cây giao (projection hoặc ZIP build) không còn nội dung của mục bảo trì, chỉ còn dòng trỏ. Ghi kích thước trước và sau.
2. **Di chuyển nguyên văn:** đoạn chuyển sang `roadmap/` khớp từng byte với đoạn cũ. Ghi SHA-256 của đoạn cũ và của file mới (trừ phần tiêu đề nếu có thêm).
3. **Gate và test:** `python tools/check_package.py`, `python tools/check_package.py --release` (nếu áp dụng) và toàn bộ test đều exit 0. Phải chạy cả `test_upgrade_lifecycle` và `test_package_v3`.
4. **File mới không vào gói:** `roadmap/QUY_TAC_BAO_TRI_LAW.md` không có trong danh sách file của gói.
5. **Agent bảo trì vẫn thấy luật:** một phiên Codex mới ở kho nguồn, khi được giao một sửa nhỏ, vẫn mở file quy tắc bảo trì trước khi ghi. Kiểm nhẹ bằng một lần quan sát, ghi là "quan sát một phiên", không suy rộng.
6. **Review độc lập:** cần review vì đây là thay đổi hướng dẫn khung có tác động tới host. Phạm vi review hẹp: diff, hai SHA, kết quả gate. Không chạy lại toàn bộ.

**Không đề nghị trong lượt này:** rút gọn các mục khác của `AGENTS.md` hay của `MAIN.md`. Rút gọn luật cần ca đối chứng hành vi (bản gọn so với bản dài trên cùng ca), tốn lượt chạy, nên chỉ mở khi operator cấp lượt. Lượt này chỉ chuyển phần không áp cho người dùng, nên không cần ca đối chứng hành vi.

---

## B. Giảm chi phí đọc HANDOFF và STATE của kho nguồn

### Hiện trạng

- **HANDOFF:** `.agent/HANDOFF.md` 1.397.165 byte, 4.783 dòng, 175 mục `##`. Theo tháng: 10/2026 có 20 mục, 11/2026 có 124 mục, 12/2026 có 19 mục (khoảng 67 KB), 12 mục không có ngày. Không agent nào đọc hết được, nên mỗi lượt phải grep, dễ bỏ sót brief đang mở.
- **STATE:** 24.835 byte, 65 dòng. Dòng có thể dài hàng nghìn ký tự, nên giới hạn `STATE_MAX_LINES = 60` (`tools/context_update.py:40`) không còn tác dụng.
  - Mục "## Next milestone" chiếm 13.106 byte, hơn một nửa file. Trong đó có lịch sử 27–30/11 ("Ghi chú cũ", "Lịch sử các ca trước"), trái quy tắc "ghi đè, không cộng dồn" của `AGENTS.md`.
  - Mục "## Open items" 5.545 byte.
- **Tỷ lệ commit:** từ 01/11 có 63/85 commit với tiêu đề hồ sơ, brief hoặc docs (lọc theo tiêu đề, có thể lệch vài commit). Con số này chỉ là bối cảnh, không phải chỉ tiêu cần giảm.
- **Đã có cơ chế lưu trữ:** `archive/maintainer/` có 404 file đã track, gồm các bản chụp HANDOFF cũ. Nên dùng tiếp cơ chế này, không dựng cơ chế mới.

### Kiểm an toàn đã làm

- **Bản giao dùng mẫu sạch:** gói phát hành lấy HANDOFF và STATE từ `release_templates/` (`check_package.py:291,297`; `check_package.py:1111–1113` buộc mẫu ở dạng "None"). Lưu trữ HANDOFF của kho nguồn không ảnh hưởng gói.
- **Test dùng fixture:** grep `tests/` thấy các test chạm HANDOFF đều dùng fixture hoặc mẫu (`test_package_v3.py:255–294`, `test_workflows.py:526–556`, `test_skill_intake.py:695`), không đọc HANDOFF thật của kho nguồn. Codex cần xác nhận lại bằng lần chạy đủ bộ test sau khi chuyển.
- **work_status chỉ trỏ đường dẫn:** `work_status.py:246` chỉ đưa đường dẫn HANDOFF vào reopen prompt, không parse nội dung.

### Giải pháp đề nghị

**B1. Lưu trữ HANDOFF theo tháng, chuyển nguyên văn.**

1. **Phân loại từng mục `##`:**
   - **Giữ lại**, nếu thỏa một trong các điều kiện:
     - Tiêu đề hoặc dòng trạng thái chứa `READY_TO_ASSIGN`, `DONE_PENDING_REVIEW`, `CHỜ`, `PENDING`, `OPEN`, `HOLD`, hoặc thuộc brief đang giao.
     - Mục được STATE (Open items, Current artifact), roadmap hoặc catalog nhắc tên như việc còn mở.
     - Mục có ngày trong 14 ngày gần nhất.
   - **Lưu trữ:** các mục còn lại.
   - Mục không có ngày thì giữ lại và để Main phân loại tay. Không tự đoán.
2. **Ghi phần lưu trữ:** chuyển các mục cần lưu trữ sang `archive/maintainer/HANDOFF_ARCHIVE_2026-10.md` và `..._2026-11.md`, giữ nguyên bytes và thứ tự. Kho dùng LF (`.gitattributes: * text=auto eol=lf`), nên ghi ở chế độ nhị phân, không đổi EOL.
3. **Thêm mục chỉ dẫn:** đầu HANDOFF có một mục "## Chỉ mục lưu trữ", liệt kê file lưu trữ, số mục và SHA-256 của từng file. Liệt kê thêm tiêu đề các mục đã chuyển, để chỗ nào đang ghi "xem mục X trong HANDOFF" vẫn tìm được bằng grep trên `archive/maintainer/`.
4. **Quy tắc duy trì:** sau mỗi tranche, hoặc tối thiểu mỗi tuần, Main chuyển các mục đã đóng quá 14 ngày theo cùng cách. Ghi quy tắc này vào file quy tắc bảo trì ở mục A (hoặc vào §8.3 nếu A chưa làm). Không áp quy tắc này cho project của người dùng.

Kiểm bảo toàn khi chuyển: tách HANDOFF cũ thành danh sách mục (theo `^## `) và tính SHA-256 từng mục. Sau khi chuyển, hợp các mục ở HANDOFF mới và ở các file lưu trữ phải ra đúng tập SHA đó, không thiếu, không thừa. Mục chỉ dẫn mới không tính vào tập này. Ghi kết quả kiểm vào HANDOFF.

**B2. Viết lại STATE đúng khung.**

- Viết lại "## Next milestone" còn tối đa khoảng 10 dòng ngắn: việc kế tiếp, ai làm, chờ gì.
- Phần "Ghi chú cũ (từ 30/11)" và "Lịch sử các ca trước" chuyển vào HANDOFF trước khi lưu trữ (hoặc thẳng vào file lưu trữ tháng 11), giữ nguyên văn.
- "## Open items" giữ một dòng cho mỗi mốc 4.x: trạng thái và con trỏ tới mục HANDOFF, không chép chi tiết ca.
- Mục tiêu đề nghị: STATE dưới 8.000 byte. Không áp bằng tool trong lượt này.
- Đây là bản chụp của Main. Sửa trong phạm vi quyền bảo trì sẵn có và ghi lại trong HANDOFF.

**B3 (tùy chọn). Thêm giới hạn byte cho STATE.**

- `context_update.py` là tool giao cho người dùng. Nếu thêm giới hạn byte thì chỉ ở dạng cảnh báo, không chặn, vì STATE của người dùng có thể dài hợp lệ.
- Ngưỡng đề nghị là 12.000 byte. Cần thêm test.
- Nếu không muốn đổi tool giao cho người dùng, bỏ B3 và giữ kỷ luật B2 bằng quy tắc bảo trì.

**B4 (tùy chọn). Áp cùng cách cho roadmap.**

- `ROADMAP_VAN_PHONG_NGHIEP_VU.md` 693 dòng, quá dài để đọc một lần. Đoạn trạng thái ở dòng 6 dài hàng nghìn ký tự.
- Chỉ các mục tự ghi là lịch sử mới được chuyển sang `archive/maintainer/`, kèm một dòng trỏ. Ví dụ: "## Snapshot công khai — 01/11/2026 (bằng chứng lịch sử)", "## Biên nhận và kế hoạch lịch sử đến 24/10/2026".
- **Không** chuyển V0–V7 hay bất kỳ tiêu chí nào còn hiệu lực.

### Điều kiện nghiệm thu đề nghị

- **HANDOFF:** dưới khoảng 150 KB sau B1, có mục chỉ dẫn và SHA của các file lưu trữ.
- **Bảo toàn:** kiểm tập SHA từng mục đạt, không mất hay thừa mục nào.
- **STATE:** dưới 8.000 byte, đủ 8 tiêu đề chuẩn. `python tools/context_update.py` (chế độ kiểm, nếu có) đạt.
- **Test:** toàn bộ test đạt.
- **Review:** hẹp, chỉ kiểm phép kiểm bảo toàn và mục chỉ dẫn. Không cần review nội dung từng mục.

---

## C. Tên release "Latest" trên GitHub sai phiên bản

### Hiện trạng

`gh release view v1.8.0` cho kết quả:
- Tên: "Local Agent Workspace v1.9.0".
- Tag: `v1.8.0`.
- Thân bài: "Bản stable 1.8.0… Stable/latest vẫn là 1.8.0".

Người tải từ trang Releases thấy "v1.9.0 Latest" nhưng nhận ZIP 1.8.0, trong khi `VERSION` của kho là 1.9.0 và các bản 1.9.0 đều là prerelease.

### Giải pháp đề nghị

- **Lệnh sửa:** `gh release edit v1.8.0 --title "Local Agent Workspace v1.8.0"`. Lệnh này không đổi tag, asset hay thân bài.
- **Kiểm sau sửa:** `gh release view v1.8.0 --json name,tagName,isLatest`.
- **Cần operator:** đây là thay đổi công khai, Codex **chỉ chạy khi operator xác nhận** trong hội thoại. Ghi lệnh và kết quả vào HANDOFF.
- **Phòng lặp lại:** nếu `.github/RELEASING.md` chưa có bước kiểm tên release khớp tag, thêm một dòng vào checklist phát hành.

### Đã làm và phát hiện thêm (03/12/2026)

- **Đổi tên release.** Operator đồng ý trong hội thoại. Claude chạy `gh release edit v1.8.0 --title "Local Agent Workspace v1.8.0"`, lệnh trả exit 0.
  - Kiểm lại bằng `gh release view`: tên "Local Agent Workspace v1.8.0", tag `v1.8.0`, không phải prerelease.
  - `gh release list` hiện "Local Agent Workspace v1.8.0 Latest v1.8.0".
  - Nếu cần hoàn tác: `gh release edit v1.8.0 --title "Local Agent Workspace v1.9.0"`.
- **Phát hiện: tên mới vẫn chưa đủ, vì gói tải về không phải 1.8.0.** Khi đề xuất mục C, Claude chưa đọc `.github/RELEASING.md` dòng 200, nơi ghi điều này từ 04/11.
  - Release `v1.8.0` chỉ có **một** asset là `local-agent-workspace-v1.9.0-rc2.zip`, 1.178.991 byte, tải lên 21/10/2026. Kích thước trùng với asset của release `v1.9.0-rc2`, nhưng chưa so SHA.
  - Thân bài mở đầu bằng "Bản stable 1.8.0", sau đó lại là mục "Local Agent Workspace v1.9.0 (2026-10-16)" với các điểm nổi bật của 1.9.0. Thân bài còn ghi "Đính kèm file nén chuẩn `local-agent-workspace-v1.8.0.zip`", nhưng file này không có trên release.
  - Hệ quả: người dùng bấm "Latest", thấy chữ stable 1.8.0, nhưng tải về bản prerelease rc2.
- **Bản 1.8.0 đang có trên máy:**
  - `dist/local-agent-workspace-v1.8.0.zip`: 768.948 byte, SHA-256 `a27eb50e1b93cf65cbfb1489412e3d14b5ca228c734c24038e042204cc924bc7`.
  - Báo cáo cổng `dist/local-agent-workspace-v1.8.0.zip.gate.json`: `kind: official`, `version: 1.8.0`, `skip_check: false`, `archive_sha256` khớp SHA ở trên. `VERSION` trong ZIP và tại tag `v1.8.0` đều là 1.8.0.
  - Đối chiếu thêm: tag `v1.8.0` trỏ đúng commit `b887fc0`, cũng là `git.commit` trong báo cáo cổng (`dirty: false`). SHA `a27eb50e…` đã được HANDOFF ghi ba lần (dòng 311, 537, 569) và các roadmap lưu trữ tháng 10 dùng làm "ZIP 1.8.0 thật". Không có bản ghi SHA nào từ GitHub cho asset gốc ngày 16/10, nên đây là bản dựng chính thức từ tag, không chứng minh được đúng bytes của lần tải lên đầu tiên.
- **Operator đồng ý (03/12) và Claude đã làm.** Phương án đã thực hiện:
  1. Tải `local-agent-workspace-v1.8.0.zip` và `.gate.json` lên release `v1.8.0`.
  2. Gỡ asset rc2 khỏi release `v1.8.0`. Asset này vẫn còn trên release `v1.9.0-rc2`, nên không mất link tải rc2.
  3. Viết lại thân bài theo mục 1.8.0 của `CHANGELOG.md`, giữ dòng trỏ sang prerelease.
  4. Cập nhật `.github/RELEASING.md` dòng 200 thành trạng thái sau sửa.

  Đã đối chiếu SHA trước bước 1 (xem trên). Kết quả kiểm sau sửa:

  - Bước 1: `gh release upload` exit 0. Digest GitHub: ZIP `sha256:a27eb50e1b93cf65cbfb1489412e3d14b5ca228c734c24038e042204cc924bc7` (768.948 byte), gate.json `sha256:ae9a3ef9dd52280243b682a3aaea2954f4f44db2fee57e03d8b323e6beb07eb7` (1.171 byte), khớp file trong `dist/`. Tải lại ZIP bằng `gh release download v1.8.0` cho đúng SHA `a27eb50e…`.
  - Bước 2: trước khi gỡ, release `v1.9.0-rc2` có ZIP rc2 cùng digest `sha256:53a85eac42982cdb0a422fac4d7b59a644fbc2305d4c677094024120dfa9b323` với asset nằm sai. `gh release delete-asset` exit 0. Sau đó v1.8.0 chỉ còn hai file 1.8.0; rc2 còn đủ ba file (zip, gate.json, sha256).
  - Bước 3: thân bài mới viết theo mục `v1.8.0` của CHANGELOG. Có bảng SHA hai file, tóm tắt báo cáo cổng và ghi chú sửa release 03/12 (VI/EN): ai tải trước ngày này thực chất nhận bản rc2. Thân bài cũ lưu tạm ở scratchpad của phiên Claude, không đưa vào kho. Endpoint `releases/latest` giờ trả `v1.8.0 | Local Agent Workspace v1.8.0 | local-agent-workspace-v1.8.0.zip, local-agent-workspace-v1.8.0.zip.gate.json`.
  - Bước 4: sửa cả hai bản trong `.github/RELEASING.md` (dòng 99 bản VI và dòng 200 bản EN). Grep còn thấy `README.md` dòng 7 và `en/README.md` dòng 8 ghi "Latest đính kèm rc2.zip", nay đã sai, nên sửa cùng lượt thành "Latest là stable 1.8.0, đính kèm ZIP 1.8.0 (từ 03/12/2026; trước đó mang nhầm ZIP rc2)". Không test nào ghim các câu này. `python -X utf8 -B tools/check_package.py`: ĐẠT, 0 lỗi, 1 cảnh báo CRLF có sẵn ở `tools/source_response.py`. Ba file giữ LF.
  - **Chưa làm:** thêm bước "tên release, tag, asset và VERSION khớp nhau" vào checklist phát hành (mục Phòng lặp lại ở trên), giao Codex làm cùng docs sync 4.5. Ba file sửa trong kho chưa commit; commit và push khi operator giao. Chưa kiểm README bên trong các ZIP prerelease đã công bố có câu về Latest hay không; nếu có, câu đó chỉ đổi khi phát hành bản sau.

---

## D. README chưa viết cho người dùng không lập trình

### Hiện trạng

- **Bảng kỹ thuật đứng trước phần "Bắt đầu":** `README.md` đặt mục "## Phạm vi RC4 và phần còn lại" (bảng 7 hàng) trước "## Bắt đầu". Bảng chứa các chi tiết như "447 skip", "file-symlink", "TOCTOU", "4/4 gate", link CI.
- **Nội dung vẫn đúng:** README mô tả đúng RC4, bản công khai mới nhất, nên không phải sai.

### Giải pháp đề nghị (gộp vào bước đồng bộ tài liệu của 4.5, §2 dòng 98)

- **Đầu README:** giữ 2–3 câu trạng thái bằng lời thường, ví dụ: "Bản thử nghiệm, dùng dữ liệu mẫu, chạy trên Windows; chưa phải bản chính thức".
- **Đưa "Bắt đầu" lên ngay sau phần trạng thái.**
- **Chuyển bảng kỹ thuật** sang `.github/RELEASING.md` hoặc ghi chú release của candidate, và trỏ tới đó từ README.
- **Cập nhật cùng lượt với `en/README`** (nếu có cặp), `START_HERE.html` và `START_HERE.en.html` khi build lại hướng dẫn HTML (`python tools/build_guides_html.py`).
- **Thời điểm:** không làm riêng trước khi có candidate mới, để khỏi viết lại hai lần.

---

## E. Rào cản cài Python

### Hiện trạng

- **Cài tay:** `SETUP.bat` dòng 6–9 dừng và yêu cầu người dùng tự cài Python 3.8+ và tick "Add python.exe to PATH".
- **Hỗ trợ thực tế hẹp hơn mức tối thiểu:** README dòng 46 ghi Windows/Python 3.8 còn lỗi. Như vậy mức tối thiểu ghi trong `SETUP.bat` (3.8+) rộng hơn mức đã kiểm (3.11.9 và 3.12.10).

### Phương án — operator đã chọn phương án 1 (03/12/2026)

**Quyết định:** chỉ sửa thông điệp. Codex thi công trong bước đóng gói 4.5.

- **Phạm vi sửa:** thông điệp ở cả `SETUP.bat` (dòng 8–9) và `SETUP.command` (dòng 6–7), vì `SETUP.command` cũng ghi "Python 3.8+".
- **Nội dung thông điệp:** ghi đúng mức có trong support matrix tại thời điểm đóng gói (hiện là Python 3.11 hoặc 3.12 trên Windows; macOS chưa được nhận hỗ trợ), và trỏ tới hướng dẫn cài.
- **Giữ nguyên:** logic dò Python không đổi; không cài gì thay người dùng.
- **Đồng bộ:** README, hướng dẫn HTML và bản EN phải dùng cùng con số.
- Phương án 2 và 3 không làm cho MVP.

1. **Chỉ sửa thông điệp (đã chọn):** `SETUP.bat` ghi mức đã kiểm (Python 3.11 hoặc 3.12) thay vì 3.8+, kèm link hướng dẫn có ảnh. Rẻ nhất và khớp support matrix.
2. **Gợi ý winget:** nếu máy có `winget`, `SETUP.bat` hỏi người dùng có muốn chạy `winget install Python.Python.3.12` không, và chỉ chạy khi người dùng đồng ý. Phải ghi rõ đây là cài phần mềm lên máy người dùng. Cần thử trên máy sạch và vào support matrix.
3. **Python nhúng trong gói:** loại bỏ rào cản hẳn, nhưng ZIP tăng khoảng 10–25 MB, có thêm vấn đề license và cập nhật bảo mật. Không đề nghị cho MVP.

---

## F (tùy chọn). CI cho các push chỉ đổi hồ sơ

### Hiện trạng

- **Thời gian:** 6 lượt CI gần nhất đều đạt, mỗi lượt 42–59 phút.
- **Bỏ qua CI bằng tay:** từ 01/11 có 12/85 commit dùng `[skip ci]`. Các commit chỉ đổi hồ sơ còn lại vẫn chạy đủ ma trận.

### Giải pháp đề nghị

- Thêm `paths-ignore` cho `push` trong `.github/workflows/ci.yml`, chỉ với các đường dẫn không vào gói và không được gate đọc: `roadmap/**`, `archive/maintainer/**`, `.agent/HANDOFF.md`, `.agent/STATE.md`, `working/**`.
- **Không** đưa vào `paths-ignore` các file khác trong `.agent/`, như `SKILL_INDEX.md`, `INDEX.md`, `EXECUTION_PROFILE*`, vì chúng vào gói hoặc được kiểm.
- **Trước khi thêm:**
  - Grep `tests/` và `tools/check_package.py` để xác nhận không test hay gate nào đọc nội dung các đường dẫn trên ở kho nguồn. `check_package.py:22` đã bỏ qua `roadmap`; với `working/`, kiểm `audit_scripts` và test liên quan.
  - Giữ `workflow_dispatch` để chạy tay khi cần.
- **Rủi ro:** một commit vừa đổi hồ sơ vừa đổi code vẫn chạy CI, vì `paths-ignore` chỉ bỏ qua khi *mọi* file đổi đều khớp. Rủi ro thấp.

---

## Phần đánh giá này đóng và phần còn lại

- **Đóng:** danh sách đề xuất ngoài roadmap kèm bằng chứng, cách làm, ràng buộc và điều kiện nghiệm thu đề nghị cho A–F.
- **Chưa đóng:** ngoài phần release đã sửa ở mục C, chưa có mục nào được thi công. Mỗi mục cần brief theo quy tắc 10, nêu rõ owner, revision và review. Mục C đã sửa xong phần công khai trên GitHub (còn checklist phòng lặp lại và commit ba file sửa); mục E đã có quyết định. Các mốc 4.1b–4.6 của roadmap, cùng mọi điều kiện đã ghi ở §3 roadmap, giữ nguyên. Đề xuất này không thêm hay bớt điều kiện của mốc nào.
- **Chưa kiểm trong đánh giá này:**
  - ZIP `bce52f1`: không có trên máy, nên kích thước `AGENTS.md` trong gói lấy theo rc5.
  - Chưa chạy test hay gate nào.
  - Chưa đo token thực của `AGENTS.md` trên từng host.
  - Giả thuyết "hướng dẫn dài làm loãng luật" chưa có ca đối chứng.
