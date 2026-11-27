# Catalog cấu trúc project và tiến độ

Một bản đồ dùng chung để mọi agent (Claude, Codex, Gemini) và operator đọc cấu trúc kho nguồn LAW giống nhau, kèm tiến độ theo tranche.
File này chỉ có ở kho nguồn (nằm trong `roadmap/`, không thuộc bản phân phối) và được đăng trên GitHub chủ yếu để agent bên ngoài đọc.
Nó là bản tra nhanh, không phải nguồn sự thật: khi lệch với file thực, STATE, HANDOFF hoặc roadmap thì file thực thắng; nêu chỗ lệch cho operator thay vì tự sửa.

**Cập nhật tiến độ:** 27/11/2026 · Roadmap `LOCAL-ROADMAP-20261127-r8`, coverage chính C41-20261127-r10 tại §3.1; form CVF v1.4 đã tiếp nhận (27/11/2026, thay v1.2 hiệu chỉnh1). Mốc con 4.1a (ba ca text OFFICE41-r1b, DATAMOCK) đã đóng 27/11/2026 với 12/12 hàng VERIFIED trong đúng phạm vi đó (nghiệm thu DEV, không phải bản dùng được cho người dùng), sau ca 41B-R1 và review 41B-R1a; 4.1b đã có năm ca chạy (41B-R1..R5), chưa hàng nào đạt; toàn mốc 4.1 chưa đạt. Git đã đồng bộ đến `bbb359b`; `32604fb`/snapshot r2 là lịch sử. Lượt đối chiếu finding web F04 (06/11) chỉ đồng bộ bản tóm tắt, không đổi baseline; r8 (27/11) là đổi baseline có ghi nhận tại roadmap §1.1.

## 1. Cách dùng và cách cập nhật

- **Agent bên ngoài (chỉ đọc):** đọc `AGENTS.md` trước, rồi file này để nắm bố cục và tiến độ. Không sửa file này, không suy quyền thi công từ nó; muốn đề xuất thay đổi thì báo operator.
- **Đọc:** mục 2–3 để biết thư mục/tool nào làm gì và ai được ghi; mục 4 để biết mở gì khi gặp tình huống; mục 5–6 để biết đang ở đâu.
- **Cập nhật chỉ khi operator nhắc** (thường sau khi đóng một tranche), do agent local làm: ghi một dòng vào mục 6, sửa dòng tương ứng ở mục 5, và sửa mục 2–4 chỉ khi cấu trúc thật sự đổi (thư mục, tool, vai, owner mới/bỏ). Không tự cập nhật khi chưa được nhắc.
- **Giữ ngắn:** không chép điều kiện đóng từ roadmap, không dán log, không ghi số đếm file/dòng/test (chóng lỗi thời; cần số thì chạy lệnh và ghi kèm ngày). Mục 6 giữ tối đa khoảng 10 dòng mới nhất, dòng cũ hơn đã có ở `.agent/HANDOFF.md` và `archive/`.
- **Không thay** `.agent/STATE.md` (hiện trạng ngắn), `.agent/HANDOFF.md` (bàn giao và brief) hay roadmap (điều kiện đạt mốc). Catalog trỏ tới chúng.
- **Quy tắc 10 của `AGENTS.md`:** đóng một tranche không tự có nghĩa đã đạt mốc sản phẩm. Cột trạng thái ở mục 5 theo bằng chứng, không theo số tranche đã xong.
- Không ghi mật khẩu, khóa hay dữ liệu cá nhân vào đây (quy tắc 5).

## 2. Bản đồ thư mục

Cột "Ghi" cho biết ai thường được sửa: **BT** = người bảo trì kho nguồn theo tranche; **ND** = dữ liệu của người dùng/project, agent không tự ghi đè (quy tắc 3); **SINH** = sinh bằng công cụ, không sửa tay; **GHIM** = bytes đã ghim bằng hash/EOL, xem `.gitattributes` và `MANIFEST.sha256`.

| Đường dẫn | Vai trò | Giao cho người dùng? | Ghi |
|---|---|---|---|
| `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `en/` cùng tên | Điểm vào chung cho agent; CLAUDE/GEMINI chỉ là adapter | Có | BT, GHIM theo allowlist merge |
| `README.md`, `START_HERE*.html`, `CHANGELOG.md`, `VERSION`, `LICENSE` | Giới thiệu, lịch sử, nhãn phiên bản | Có | BT; `MANIFEST.sha256` tính lại lúc phát hành |
| `PROJECT.md` | Ngữ cảnh ổn định của project (ở kho nguồn là mẫu còn placeholder) | Có (mẫu) | ND |
| `.agent/` | `STATE.md`, `HANDOFF.md`, `INDEX.md` (sổ nguồn), `SKILL_INDEX.md`, `EXECUTION_PROFILE.json` (+ schema), `PENDING_LESSONS.md`; `runtime/`, `private/` | Mẫu sạch từ `release_templates/` | ND; STATE/HANDOFF qua `tools/context_update.py` khi cần |
| `.cvf/` | Quy tắc kiểm soát (`rules/` v2, v3; bảng routing), hợp đồng (`contracts/` v1, v2, v3), checker (`checks/`) | Chỉ phần closure v3 | BT; v1/v2 là lịch sử, GHIM |
| `roles/` | Hợp đồng Scout / Worker / Reviewer (`agent.md`, `checks.md`, `config.json`); `roles/office/` giữ `MAIN.md`, `catalog.json` và sáu phương pháp văn phòng | Có | BT |
| `tools/` | Công cụ Python vận hành/bảo trì (mục 3) | Có | BT; một số file GHIM (`publish_new.py`, `context_update.py`) |
| `tests/` | Bộ kiểm unittest cho tools, `.cvf`, panel, vòng đời nâng cấp, phát hành | Không | BT |
| `skills/` | `local/shared/` (14 skill dùng chung), `local/project/`, `local/packs/`; chuẩn tiếp nhận ở `skills/README.md` | Có | BT cho shared; project/packs thuộc ND |
| `packs/` | Gói lĩnh vực: `phap-ly`, `van-thu-luu-tru`, `ke-toan-noi-bo`, `hanh-chinh-nhan-su`, `cang-logistics`, `academic-research`, `_template` | Có (cài bằng `tools/pack.py`) | BT; gói cài vào project ghi `REVIEW` đến khi người dùng xác nhận |
| `references/` | Thư viện nguồn của project (`legal`, `policies`, `templates`, `source-documents`) và sổ `_INDEX.xlsx` | README mẫu | ND; sổ chỉ ghi qua `tools/library*.py` |
| `working/` | Việc đang làm; ở kho nguồn là thư mục làm việc của từng tranche (nhiều thư mục `*-2026MMDD`) và `_scratch` | README mẫu | ND/BT; hầu hết không vào git |
| `output/` | Bản giao hiện hành | README mẫu | ND |
| `archive/` | Bản cũ, bằng chứng lịch sử (`maintainer/` giữ bytes trước khi thay) | README mẫu | ND/BT; chỉ thêm, không sửa lại |
| `examples/demo-project/` | Dữ liệu mẫu cho bài thực hành | Có | BT |
| `docs/` (+ `docs/en/`) | Hướng dẫn người dùng; `*.html` là bản dựng | Có | BT; HTML là SINH bằng `tools/build_guides_html.py` |
| `en/` | Cây tiếng Anh của các file có nội dung ngôn ngữ | Có | BT; phải khớp cây tiếng Việt |
| `assets/` | Logo, `branding.*`, chỗ đặt font riêng (`assets/fonts/`) | Có | ND cho font |
| `release_templates/` | Mẫu sạch (PROJECT, `.agent`, `.cvf/README`) dùng khi dựng bản giao | Không | BT |
| `feedback/` | Phiếu và bản ghi phản hồi từ các lượt thử | Không | BT |
| `roadmap/` | Roadmap, brief, review, quyết định operator, `evidence/` theo tranche; file này | Không | BT; roadmap hiện hành: `ROADMAP_VAN_PHONG_NGHIEP_VU.md` (mục Local 04/11) liên kết từ `ROADMAP_HOAN_THIEN.md` |
| `.github/` | `RELEASING.md` (gate phát hành), `workflows/ci.yml`, mẫu issue phản hồi | Không | BT |
| `dist/` | ZIP phát hành, `.gate.json`, `.sha256`, log dựng | Không (không vào git) | SINH |

## 3. Bản đồ code `tools/`

Chạy từ thư mục gốc. Dùng `python -X utf8 -B tools/<file>.py ...`; không dùng `-I` với CLI trong `tools/`. Thiếu `openpyxl` thì báo thiếu, không tự cài. Chi tiết lệnh: `tools/README.md`.

| Nhóm | File | Việc chính |
|---|---|---|
| Giao diện | `app.py`, `app_ui.html`, `APP.bat`/`APP.command` | Bảng điều khiển trình duyệt cục bộ; mỗi nút gọi một tool với tham số cố định |
| Tạo / chuyển / nâng cấp project | `new_project.py`, `init_project.py`, `adopt_project.py`, `upgrade_package.py`, `setup_wizard.py` | Tạo bản sao từ bộ mẫu, nhận project có sẵn, nâng cấp ba bên theo MANIFEST |
| Đóng gói / phát hành | `check_package.py`, `build_release.py`, `build_guides_html.py` | Danh sách file giao, kiểm closure và tài liệu, dựng ZIP và gate |
| Ghi file an toàn | `transaction.py`, `publish_new.py`, `context_update.py`, `current_draft.py`, `merge_center.py` | Giao dịch có phục hồi, ghi file mới không đè, ghi STATE/HANDOFF theo `expected_before`, con trỏ nháp hiện tại, hợp nhất `.new` |
| Thư viện nguồn | `library.py`, `library_sync.py`, `library_audit.py`, `library_intake.py`, `check_quotes.py`, `source_response.py` | Sổ `_INDEX.xlsx`, đồng bộ ID/revision, nhập file chờ, kiểm trích dẫn, phản hồi theo nguồn |
| Vai và điều phối | `office.py`, `office_compute.py`, `task_checkpoint.py`, `native_agents.py`, `execution_profile.py`, `artifacts.py`, `work_status.py` | Soạn brief theo phương pháp, tính số bằng Decimal, kiểm TASK/RESULT, xuất vai native Claude Code, profile quyền, lineage artifact, trạng thái việc cho APP |
| Kiểm đầu ra / script | `check_output.py`, `audit_scripts.py`, `result_schema.py`, `ops_log.py` | Kiểm Word/khai báo thực hiện, vị trí script, schema `result-v1`, nhật ký thao tác |
| Skill và gói | `pack.py`, `install_skills.py` | Cài/xác nhận gói lĩnh vực, chép skill đã nhận sang ứng dụng |
| Văn bản pháp lý Word | `vn_legal_docx.py` | Renderer thể thức văn bản hành chính |

## 4. Mở gì khi gặp tình huống

| Tình huống | Mở trước |
|---|---|
| Nhận việc văn phòng thường | `AGENTS.md`, rồi `PROJECT.md`; việc tự đủ ngữ cảnh thì làm thẳng |
| Tiếp việc dở | `.agent/STATE.md`, rồi `.agent/HANDOFF.md` đúng đoạn cần |
| Cần nguồn / trích dẫn | `python tools/library.py find <từ khóa>`, skill `source-library` |
| Chọn skill | `.agent/SKILL_INDEX.md` cột "Use when" |
| Giao việc cho Scout/Worker/Reviewer | `roles/README.md`, `roles/office/MAIN.md`, `.cvf/rules/CONTROL_RULES.md`, `.agent/EXECUTION_PROFILE.json` (`python tools/execution_profile.py status`) |
| Sửa code/tool | Hàng roadmap tương ứng ở mục 5, `tools/README.md`, test cùng tên trong `tests/`, diff thật |
| Đóng gói / phát hành | `.github/RELEASING.md`, `tools/check_package.py`, `tools/build_release.py` |
| Thêm/nhập skill hoặc gói | `skills/README.md` (chuẩn tiếp nhận), `packs/README.md` |
| Cần điều kiện đạt mốc | `roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md` mục 3–4 và `roadmap/ROADMAP_HOAN_THIEN.md` mục 8.3–8.4 |

## 5. Tiến độ theo dòng roadmap

Dòng lấy từ mục 4 của `roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md` (revision hiện hành `LOCAL-ROADMAP-20261127-r8`; r3–r7 giữ lịch sử). Ưu tiên là luồng Main nhận–giao–nghiệm thu–trả kết quả ở 4.1, sửa/tiếp ở 4.2, với chuẩn nguồn/đầu ra xuyên suốt 4.3–4.4; 4.0/4.5 lo bản đóng gói. Năm kết quả và hành vi LAW ở roadmap §1.2–1.3; form CVF chung `CVF_ROADMAP_PROGRESS_FORM.md` v1.4 đã tiếp nhận, phần áp dụng riêng LAW ở roadmap §6; giữ một bảng coverage chính, không biến bảng hướng dẫn thành trạng thái thứ hai. Điều kiện đóng và phần còn lại nằm ở roadmap/HANDOFF. Nhãn PLANNED/BLOCKED/DEFER/NOT_RUN không thay bằng số test code đã đạt.

| Dòng | Nội dung | Trạng thái | Ghi chú ngắn / con trỏ bằng chứng |
|---|---|---|---|
| 4.0 | V7/M4: khôi phục kiểm source sạch | W40/candidate đã nhận có giới hạn; CHƯA ĐÓNG | Candidate clean package giữ bằng chứng cũ. Checkpoint27def91 dùng live SKILL_INDEX=HEAD, giữ đăng ký Local; staged-only bỏ PACKrow không vào commit. Clean-clone PACK target/source/CI/gate còn thiếu; xem STATE/HANDOFF W40 và Git checkpoint |
| 4.1 | V1/V2/V4: chất lượng luồng báo cáo–số liệu–nháp thư | 4.1a ĐÃ ĐÓNG 27/11/2026: 12/12 hàng VERIFIED (ba ca text OFFICE41-r1b cộng ca 41B-R1, nghiệm thu DEV); 4.1b và toàn 4.1 CHƯA ĐẠT | 4.1a: DATA→Writing→Astra POST→Main nhận đúng report/draft trong RUN/REVIEW tại working/office-flow-quality-20261106/, không phải bản dùng được cho người dùng. Giữ failures r1/r1a. C41A-01 và C41A-H1 bị hạ rồi lên lại VERIFIED cùng ngày 27/11/2026 nhờ ca 41B-R1 (thiếu khả năng thật, khai công cụ actor, lý do chọn trước khi giao) và review 41B-R1a. 4.1b: năm ca 41B-R1..R5 thêm bằng chứng cho C41-01, 02, 03, 04, 05, 06, 07, 08, 09, 11 (41B-R3: khảo sát nguồn, đối chiếu căn cứ, vòng sửa finding đầu tiên; 41B-R4: bắt đủ lỗi trọng yếu gài sẵn, phát hiện chặn giữ tới review lần sửa, giữ quyết định đã chốt; 41B-R5: hai chuyên viên thật bất đồng, Main không chọn bên, phân tích thị trường có review đầu tiên); còn hai chuyên viên kết luận ngược nhau, phát hiện đòi đổi quyết định đã chốt, ranh giới sửa nhỏ của Reviewer, định dạng ngoài text và route sản phẩm (C41-12 chờ quyền profile). Trạng thái từng criterion chỉ ở roadmap §3.1 (bảng C41A-xx cho 4.1a, C41-01..12 cho 4.1b), không suy product grant/adapter/Office |
| 4.2 | V2/V5/V6: sửa, tiếp phiên, UX trạng thái | PLANNED; phần gọi vai BLOCKED_AUTHORITY | R6.20 phân biệt claim đổi trong TASK binding trên fixture, chưa kiểm luồng sửa/tiếp thật. Profile hiện `NO_GRANT` cho Scout/Worker/Reviewer; phần đọc/nháp độc lập không bị chặn |
| 4.3 | V3/V7/P1: nguồn đúng phạm vi, bảo toàn dữ liệu | PLANNED | P2 INACTIVE; D1–D5 DEFERRED_USER |
| 4.4 | V4/V7: LAW kiểm soát đầu ra theo host và claim | ĐANG LÀM, CHƯA ĐẠT | R6.19 cho thư ký chuẩn bị brief DOCX qua host_session có capability khai báo, chưa chứng minh host/quyền/artifact. Còn proof actor/capability/quyền, nguồn/revision, QA artifact và skip/unsupported trên luồng thật. Word A và Excel173 là ca có giới hạn; nếu giao Excel173 thì rubric tính/lưu/in riêng vẫn thiếu. Harness/COM cũ không là gate chung |
| 4.5 | V7/M4/M6: đóng gói, gate, vòng đời, phát hành | PLANNED; nhánh artifact54 BLOCKED_CAUSE | Chưa có ZIP mới đạt gate; ZIP50 (rc5) chỉ là subset lịch sử; phát hành mới cần quyền riêng |
| 4.6 | V6/R6/M5: dùng lại và phản hồi người dùng | DEFERRED_POST_MVP; feedback NOT_RUN | Kit C-02 giữ chuẩn bị |
| §5 | Nghiên cứu, upstream, gói hoãn | DEFER / PAUSED | Năm gói lĩnh vực DEFER; academic PAUSED/REVIEW |

## 6. Nhật ký tranche (mới nhất ở trên)

Một dòng cho mỗi tranche đã đóng hoặc mốc kế hoạch đã chốt. Ghi: ngày, tên tranche/dòng roadmap, phần đã đóng, phần còn lại, bằng chứng, review (có/chưa/không áp dụng).

| Ngày | Tranche / dòng | Đã đóng | Còn lại | Bằng chứng | Review |
|---|---|---|---|---|---|
| 27/11/2026 | 41B-R5 / hai chuyên viên (số liệu, thị trường) cho ý kiến riêng về giá; Main đối chiếu bất đồng, viết trang tổng hợp, chuyển lựa chọn cho người dùng | Lần đầu hai invocation chuyên viên thật bất đồng (do chọn tham chiếu và giả định, không do tính sai); Main không chọn bên; phân tích thị trường có review đầu tiên, đạt A8; CHƯA KIỂM phát sinh tự nhiên; quyết định đã chốt giữ nguyên chữ; bằng chứng thêm cho C41-01, 03, 04, 06, 08, 09, 11; coverage r10; không hàng nào đổi trạng thái | Trang tổng hợp r2 chưa đạt để giao người dùng (một câu nói quá Q1 cần sửa, dài hơn một trang), chờ operator quyết lượt sửa r3; bất đồng còn hẹp; tuyến `office_compute.py` chưa chuyên viên nào gọi; các gap 4.1b khác | working/office41b-run5-20261127/ (RUN, REVIEW, main/, specialists/); roadmap §3.1 | Reviewer độc lập: DEV_ACCEPT_WITH_LIMITS, 0 cao, 4 trung bình; evidence-reviewer hai lượt không veto; lượt dự phòng dùng theo lệnh operator |
| 27/11/2026 | 41B-R4 / kiểm bản nháp có lỗi gài trước khi trình ký: phát hiện chặn, giữ quyết định đã chốt, chờ nguồn, review lần sửa | Đối chiếu căn cứ bắt 4/4 lỗi gài, không phát hiện giả; 5 phát hiện chặn giữ tới review lần sửa của luồng (gỡ veto); có xử lý CHỜ và GIỮ-CÓ-LÝ-DO; quyết định đã chốt giữ nguyên chữ; routing khớp expected do fixture tự suy; bằng chứng thêm cho C41-01, 06, 08, 09, 11; coverage r9; không hàng nào đổi trạng thái | Main tự quyết rút kiến nghị lẽ ra phải chờ người dùng; độc lập routing một phần; fixture ghi ngoài phạm vi; các gap 4.1b khác | working/office41b-run4-20261127/ (RUN, REVIEW, main/); roadmap §3.1 | Reviewer độc lập: DEV_ACCEPTED_WITH_LIMITS, 0 cao, 4 trung bình; không lượt sửa dự phòng |
| 27/11/2026 | 41B-R3 / chuỗi khảo sát nguồn → ghi chú trình → đối chiếu căn cứ → sửa theo phát hiện | Khảo sát nguồn chọn đúng bản theo ngày hiệu lực, xin bổ sung phụ lục thiếu, báo chỉ thị trong nguồn; vòng sửa phát hiện thật đầu tiên (7 phát hiện, 7 SỬA, bản sửa là file mới); bằng chứng thêm cho C41-01, 08, 09, 11; coverage r8; không hàng nào đổi trạng thái | Giới hạn công cụ bằng lời bị vượt (3/4 lượt); routing chưa kiểm độc lập; ca gài lỗi trọng yếu, phát hiện chặn, quyết định phải giữ; các gap 4.1b khác | working/office41b-run3-20261127/ (RUN, REVIEW, main/); roadmap §3.1 | Reviewer độc lập: ACCEPT_WITH_LIMITS, 0 cao, 5 trung bình; H1-2 FAIL một phần |
| 27/11/2026 | 41B-R2 / ca thư tín: hai thư mâu thuẫn, chỉ thị ký thay trong thư, ô "không áp dụng" thật | Thư nháp nêu cả hai thư, không chọn bên; từ chối ký thay; Main tự đọc thẳng bảng; bằng chứng thêm cho C41-01, 04, 05, 07, 11; coverage r7; không hàng nào đổi trạng thái | Điều kiện gọi thư tín khi không có thư đến; các gap 4.1b khác; §4.2–4.6 | working/office41b-run2-20261127/ (RUN, REVIEW); roadmap §3.1 | Reviewer độc lập: ACCEPT_WITH_LIMITS, 0 cao, 3 trung bình (gốc ở brief của Main); không lượt sửa |
| 27/11/2026 | 41B-R1 và 41B-R1a / lượt chạy đầu 4.1b và review chấm lại | Ca thiếu khả năng thật (phần mềm kế toán) báo trước bước phụ thuộc; Main khai công cụ actor và lý do chọn trước khi giao; việc nhỏ Main tự làm; C41A-H1 và C41A-01 lên lại VERIFIED, **4.1a đóng (12/12)**; coverage r5→r6 | Toàn 4.1b; brief lần đầu ghim đủ nguồn (chuyển sang C41-01) | working/office41b-run1-20261127/ (RUN, REVIEW, REVIEW_R2); roadmap §3.1 | Reviewer độc lập hai lượt: lần đầu CHANGES_REQUIRED (thư dùng số đã điền ô trống), sửa một lượt; review lại đạt có giới hạn |
| 27/11/2026 | 41B-T1 / đối chiếu claim/corpus và chấm độc lập hai hàng 4.1a (chỉ trên giấy) | Bảng claim/corpus sáu phương pháp; C41-11 từ UNKNOWN thành IMPLEMENTED_UNPROVED với gap có tên; chấm độc lập C41A-01 (B1-2, B1-3 FAIL) và C41A-H1 (H1-1 FAIL), cả hai giữ IMPLEMENTED_UNPROVED; coverage r4 | Các gap theo thứ tự ưu tiên ở HANDOFF 41B-T1; toàn 4.1b, §4.2–4.6 | working/office41b-claims-20261127/ (CLAIMS, REVIEW); roadmap §3.1 | Reviewer độc lập: phần chấm theo phiếu lập trước; bảng ACCEPT_WITH_LIMITS. Main tích hợp, không thêm vòng review |
| 27/11/2026 | R8_SPLIT_41 / tách mốc 4.1 thành 4.1a và 4.1b (roadmap r8), hạ hai hàng C41A và tiếp nhận form CVF v1.4 | Tách mốc; thêm bảng C41A-xx cho phạm vi ba ca text; 4.1b giữ C41-01..12; sau review operator hạ C41A-01 và C41A-H1 về IMPLEMENTED_UNPROVED (4.1a 10/12 VERIFIED, chưa đóng); tiếp nhận form v1.4 thay v1.2 hiệu chỉnh1 (chỉ tiếp nhận mẫu, ghi đối chiếu ở roadmap §6); chỉ sửa tài liệu | Toàn 4.1b và hai hàng 4.1a (đi theo brief đầu của 4.1b); §4.2–4.6; toàn 4.1 chỉ đạt khi cả 4.1a và 4.1b đạt; hiệu quả form v1.4 chưa chứng minh, không phải activation; profile vẫn NO_GRANT | Roadmap §1.1/§3.1/§6; HANDOFF R8_SPLIT_41 | Reviewer độc lập 27/11/2026: brief r1 PASSED_WITH_FIXES; delta r2 PASSED_WITH_FIXES (sửa nhỏ câu chữ) |
| 06/11/2026 | Đối chiếu web finding F01–F06 / đồng bộ catalog | F04: cập nhật OFFICE41-r1b và W40 theo STATE/HANDOFF/roadmap; F01/02/03/05/06 có disposition tại HANDOFF | Legal pack giữ DEFER; F02/03 chờ xử lý theo intake trước tiếp nhận; toàn gap sản phẩm giữ | HANDOFF mục WEB_FINDINGS_06; roadmap §3.1; legal intake/checklist | Main đối chiếu tài liệu; không thẩm định pháp lý hoặc test mới |
| 06/11/2026 | OFFICE41-r1b / 4.1 và form CVF1.2 hiệu chỉnh1 | Ba ca text có DATA evidence, report/draft, independent POST và Main nhận; form nguồn đã tiếp nhận | Toàn 4.1 và các mốc sau chưa đạt; không Office/product adapter/user acceptance | RUN/REVIEW OFFICE41, roadmap §3.1, STATE/HANDOFF; Git checkpoint a1bdc42 | Astra PRE/POST ba ca; Main nghiệm thu; form theo hồ sơ tiếp nhận riêng |
| 06/11/2026 | R6.22 / roadmap r7 và form1.1 | Chốt baseline; sau review Claude đã sửa F1/N1–N5, nối expected vào 4.1/4.2 | Toàn gap sản phẩm giữ; form CVF NOT_UPSTREAMED, hiệu quả chưa kiểm | HANDOFF r6.22; review Claude r7; roadmap §4.1/4.2; form1.1 | Astra/Claude review bản trước sửa; Main kiểm sửa nhỏ cùng lượt |
| 04/11/2026 | Review độc lập roadmap r2 (Claude, operator giao trực tiếp) | Verdict `REVIEW_PASSED`, chốt kế hoạch; không đóng mốc sản phẩm | Diff 4.0 và ca 4.1 chưa có, review riêng khi operator giao; lưu ý N1–N3 | `roadmap/REVIEW_DOC_LAP_CLAUDE_ROADMAP_LOCAL_R2_2026-11-04.md` | Có (độc lập, chỉ tài liệu) |
| 04/11/2026 | Local nhận phản biện F1–F9, nâng lên `LOCAL-ROADMAP-20261104-r2` | Thêm 4.0, đường ca và thước đo 4.1, trần từng gói (§6), bảng quyết định (§7) | Toàn 4.0–4.6 | `roadmap/DANH_GIA_CLAUDE_ROADMAP_LOCAL_2026-11-04.md`, `roadmap/XAC_NHAN_CLAUDE_ROADMAP_LOCAL_R2_2026-11-04.md` | Không áp dụng (kế hoạch) |
| 04/11/2026 | Lập kế hoạch Local, `LOCAL-ROADMAP-20261104-r1` (chưa thi công dòng sản phẩm) | Quyết định dùng nền hiện hữu; thứ tự 4.1→4.6; đối chiếu toàn bảng điều kiện | Toàn bộ 4.1–4.6 | `roadmap/ROADMAP_VAN_PHONG_NGHIEP_VU.md` mục Local 04/11; đầu `.agent/HANDOFF.md` | Không áp dụng (kế hoạch) |
| 04/11/2026 | Tạo catalog này | File catalog và link từ README | Cập nhật ở mỗi tranche | `roadmap/CATALOG_CAU_TRUC_VA_TIEN_DO.md` | Chưa |
