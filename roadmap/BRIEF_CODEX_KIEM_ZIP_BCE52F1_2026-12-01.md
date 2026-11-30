# Brief cho Codex: kiểm đúng ZIP candidate `bce52f1` (01/12/2026)

**Người giao:** Claude (Main, orchestrator). Ngày 01/12/2026, operator bảo: "Tiếp tục prompt giao việc dang dở cho codex làm". Phần còn dở là việc kiểm 4.5 trên artifact mới, sau lượt GHIM_THEO_THU_TU.

**Owner:** khi được giao, Codex là owner tích hợp duy nhất, chỉ trong phạm vi dưới đây.

**Trạng thái:** BRIEF r1 / READY_TO_ASSIGN.

## 1. Mốc và đối chiếu (AGENTS quy tắc 10)

- **Mốc:** 4.5 (roadmap `ROADMAP_VAN_PHONG_NGHIEP_VU.md` §4.5). Điều kiện đạt mốc: có candidate cố định, đạt ZIP/gate/checksum; tạo mới VI/EN; adopt/upgrade/downgrade/recovery theo T39; mở được APP; chạy được luồng 4.1–4.2 trên bản giao; hướng dẫn và ma trận hỗ trợ khớp; review độc lập đúng artifact; có quyền phát hành.
- **Đã đạt, có bằng chứng:**
  - `9a7ac44` + `66302d6` (HOAN_TAT_4_5) có CI `46288251252` 5/5. Đã kiểm trên ZIP: tạo mới VI/EN, adopt, nâng thật rc2/rc4/rc5, recovery rc4, từ chối hạ cấp và APP. Review độc lập đạt có giới hạn.
  - `bce52f1` (GHIM_THEO_THU_TU): guard ghim theo thứ tự. CI `46346124057` 5/5. Đã nâng giữa hai bộ đã ghim trên cây `materialize` và fixture lai. Review Sol 6.2 Medium đạt có giới hạn. **Chưa kiểm trên ZIP của chính CI này.**
- **Lần giao này đóng:**
  - B. kiểm 5 ZIP của CI `46346124057`;
  - C. dùng bản giao trên ZIP Windows của run đó;
  - D. cập nhật bằng chứng candidate trong RELEASING VI/EN.
- **Còn lại sau lần giao, kể cả khi đạt:**
  - review độc lập exact artifact (Claude Main gọi Opus 5.5 Medium);
  - luồng 4.1–4.2 trên bản đóng gói (4.1b và 4.2 còn mở);
  - các ô T39 và host/OS chưa có bằng chứng; Python 3.8 local;
  - phản hồi người dùng 4.6;
  - artifact54 (`BLOCKED_CAUSE`, không chạy lại);
  - quyền phát hành, tag, publish và license (operator).
- Xong brief này chưa có nghĩa là đạt mốc 4.5.

## 2. Trạng thái phải kiểm trước khi làm

- `git fetch`; `git status --short` sạch; HEAD trùng `origin/main` (từ `b42bd8f` trở lên). Đọc lại brief này và mục KIEM_ZIP_BCE52F1 trong HANDOFF ngay trước khi ghi. Revision đổi hoặc brief bị thu hồi thì dừng và báo.
- Candidate là `bce52f18b53dfa31d1fbfb6b44651f0216837edd`. Các commit sau đó chỉ đổi `.agent/` hoặc `roadmap/` thì không build lại; ghi rõ ZIP không chứa các commit đó. Có commit đổi payload thì dừng và báo Main.
- `git ls-files -v .agent/SKILL_INDEX.md` phải in `S`. Giữ nguyên cờ này.
- Giữ LF. Chạy Python bằng `python -X utf8 -B` (không dùng `-I`). Clone Windows cần `core.longpaths=true`.

## 3. Việc

**B. ZIP của CI `46346124057`** (artifact hết hạn 28/02/2027)

- `gh run download 46346124057 -D <thư mục tạm ngoài kho>`, tải đủ 5 artifact. Ghi tên, kích thước, SHA-256 của ZIP và của báo cáo cổng.
- Kiểm như phần B của HOAN_TAT_4_5:
  - báo cáo cổng 4/4 gate passed, đúng SHA commit, không bỏ gate; ghi số ca, skip và thời gian của từng job;
  - MANIFEST; danh sách và SHA byte thô của mọi file khớp nhau trên 5 ZIP;
  - `check_package.py --verify` và `--release` trên cây giải nén;
  - không có file chỉ thuộc kho nguồn (`tests/`, `roadmap/`, `.github/`, `release_templates/`, `.git/`, `working/`, `.agent/` live);
  - gói học thuật cùng LICENSE/NOTICE: chỉ ghi lại, không gỡ.
- **So với ZIP `9a7ac44`:**
  - liệt kê file khác byte;
  - kỳ vọng chỉ `tools/check_package.py` và `CHANGELOG.md` khác (RELEASING nằm ngoài ZIP);
  - 11 file máy `.cvf` phải trùng byte với `9a7ac44`.
  - Lệch kỳ vọng thì ghi đúng danh sách và báo, không tự sửa.
- Không chạy lại toàn bộ test trên máy này: CI 5/5 trên checkout sạch thay cho bước đó. Không chạy `build_release.py --rc`.

**C. Dùng bản giao trên ZIP Windows/Python 3.12 của run này**

Làm trong thư mục tạm ngoài kho, chỉ dùng dữ liệu giả.

- Tạo project mới VI và EN bằng đường người dùng (`new_project.py`). Kiểm PACKAGE_INFO, MANIFEST và profile sạch không grant.
- Adopt một fixture chưa có package, theo thứ tự preview, apply, verify.
- **Nâng thật lên ZIP này từ:**
  - rc4 và rc5: ZIP chỉ đọc, SHA đã ghi ở HANDOFF GHIM_THEO_THU_TU;
  - rc2 nếu còn thời gian;
  - ZIP candidate `9a7ac44` (run `46288251252`; tải lại nếu thư mục tạm cũ không còn). Kỳ vọng đi qua, không đổi file máy.
- Mỗi đường nâng chạy preview, apply, verify và kiểm:
  - byte PROJECT, STATE, profile (kèm một grant giả hợp lệ), nguồn, output và sổ giả giữ nguyên;
  - 11/11 file máy khớp ZIP đến; không có `.new` trong closure;
  - finding `info` về file quyền chỉ xuất hiện khi policy đổi.
- **Recovery trên đường rc4:** ngắt bằng điểm thử sẵn có (`kill:1`), rồi kiểm resume và rollback.
- **Từ chối hạ cấp:**
  - về rc4 cùng VERSION;
  - về ZIP 1.8.0 thật.
  - Cả hai phải exit 1 và không ghi file nào.
- **APP** (`tools/app.py --no-browser` + trình duyệt headless có sẵn), trên project mới VI/EN và project vừa nâng rc4. Chỉ kiểm khởi động, trang chính, "Gói lĩnh vực" và "Cập nhật bộ công cụ". Không apply qua APP.
- Máy không có Python 3.8 thì ghi là chưa kiểm local.

**D. Tài liệu**

- `.github/RELEASING.md` VI/EN: cập nhật mục "Bằng chứng candidate CI nội bộ" và ma trận sang `bce52f1` / run `46346124057`, theo kết quả B–C. Giữ bảng lịch sử RC4.
- Kiểm `CHANGELOG.md`, README và START_HERE VI/EN trong ZIP khớp source.
- `build_guides_html.py --check` phải exit 0.
- Không đổi VERSION, câu license, tag.

## 4. Ràng buộc

- **Không sửa mã.** Gặp lỗi mã ở B–C thì dừng phần phụ thuộc, ghi bằng chứng và cách tái hiện, đặt `STOPPED_<lý do>` và báo Main. Sửa mã cần lần giao riêng.
- Không nới guard, test, timeout hay checker. Không `--force` để vượt chặn, trừ khi chính phép thử cần chứng minh chặn vẫn giữ. Không đổi `ROUTING_POLICY.json`, hợp đồng hay schema `.cvf/`, `release_templates/`, `PROJECT.md`.
- Không tag, không release, không publish, không đổi tag hay asset cũ.
- Mỗi phép kiểm hỏng chạy lại tối đa một lần, và chỉ khi có lý do cụ thể.
- Không gọi model trả phí. Agent native của Codex chỉ được dùng nếu operator giao kèm trong lượt này; không có chỉ định thì Codex tự làm.
- **Không đụng:**
  - `working/office41b-run*`, `working/openai-datamock-20261130/`, `working/office-route-grant-20261129/`;
  - `working/accounting-*`, `D:\UNG DUNG AI\TOOL AI 2026\LAW-accounting-trial-20261129\`;
  - project thật của operator, `Nha tre Maika`.
- **Ghi HANDOFF/STATE:**
  - checkpoint sau mỗi phần B, C, D, vì quota có thể dừng phiên;
  - trước khi ghi, chạy `git pull --ff-only`; giữ nguyên mục mới của Main;
  - push bị từ chối thì `git pull --rebase` chỉ khi không có xung đột; có xung đột thì dừng và báo. Không force.
- Trần khoảng 3 giờ thời gian thực. Chạm trần thì dừng, ghi phần đã xong và phần còn lại.
- Xóa thư mục tạm của mình. Chính sách chặn xóa thì ghi lại đường dẫn. Hai thư mục cũ `law-hoan45-dbd41efe50ac` và `law-ghim-cvf-00a3b04165` được đọc lại nếu cần, không phải dọn.

## 5. Bàn giao lại

- **`.agent/HANDOFF.md`:** thay mục READY_TO_ASSIGN bằng mục `01/12/2026 — KIEM_ZIP_BCE52F1 / BRIEF r1 / <trạng thái>` ở đầu file, gồm:
  - artifact: tên, kích thước, SHA;
  - kết quả B–D theo từng mục (đạt, lỗi hoặc chưa kiểm, kèm lý do);
  - diff payload so với `9a7ac44`;
  - phần còn lại so với mục 1.
- **Trạng thái kết thúc:**
  - `DONE_PENDING_REVIEW`: Claude Main gọi review độc lập exact artifact;
  - hoặc `STOPPED_<lý do>`.
- **`.agent/STATE.md`:** chỉ cập nhật dòng 4.5 và một câu ở "Next milestone".
- Commit tài liệu (RELEASING, HANDOFF, STATE) và push. Không commit file tạm hay ZIP.
- Trả lời operator bằng lời thường, kèm khối "Khai báo thực hiện".
