<div align="center">

<img src="docs/assets/readme/logo.png" alt="Logo CSG Saigon Port" height="104">

# LAW · Local Assistant Workspace

Workspace local cho công việc văn phòng với Claude, Codex, Gemini hoặc trợ lý AI bạn đang dùng. LAW kết nối tài liệu nguồn, kỹ năng, vai trò AI và bối cảnh dự án để làm việc qua nhiều phiên; bạn giữ quyền giao việc và duyệt kết quả.

[<img src="docs/assets/readme/badge-version.svg" alt="bản thử: 1.9.0-rc4 · prerelease">](https://github.com/CVF-Ecosystem/local-agent-workspace/releases/tag/v1.9.0-rc4)
[<img src="docs/assets/readme/badge-stable.svg" alt="bản ổn định: 1.8.0">](https://github.com/CVF-Ecosystem/local-agent-workspace/releases/latest)
<img src="docs/assets/readme/badge-platform.svg" alt="nền tảng: Windows · Python 3.12">
[<img src="docs/assets/readme/badge-license.svg" alt="giấy phép: MIT + ngoại lệ">](#giấy-phép-và-ghi-nhận-nguồn)

[**Tải Prototype 1.9.0-rc4 cho Windows**](https://github.com/CVF-Ecosystem/local-agent-workspace/releases/tag/v1.9.0-rc4) · [Hướng dẫn](docs/README.md) · [Thử với dữ liệu mẫu](examples/demo-project/README.md) · [Gửi phản hồi](https://github.com/CVF-Ecosystem/local-agent-workspace/issues/new?template=phan-hoi.md) · [English](en/README.md)

</div>

> [!IMPORTANT]
> **Bản dùng thử 1.9.0-rc4 — Prototype văn phòng Windows/DATAMOCK (prerelease).** Đã kiểm với dữ liệu văn phòng mẫu (DATAMOCK), chưa phải bản chính thức (stable/final). Bản stable hiện là 1.8.0. Xem [phạm vi đã kiểm và phần còn lại](#phạm-vi-rc4-và-phần-còn-lại).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/law-overview-dark.svg">
  <img alt="Sơ đồ: Bạn giao việc và đưa nguồn cho Main. Main dùng khi cần tài liệu trong references, 14 kỹ năng dùng chung và gói lĩnh vực, công cụ sẵn có của ứng dụng AI bạn dùng, và vai phụ Scout, Worker, Reviewer khi hữu ích và được cấp quyền. Kết quả đi từ working sang output; bạn xem, yêu cầu sửa và duyệt. Bộ nhớ dự án gồm PROJECT.md, STATE và HANDOFF giúp tiếp tục việc dở ở phiên sau." src="docs/assets/readme/law-overview-light.svg">
</picture>

## LAW giúp gì?

| Hỗ trợ | Lợi ích cho bạn |
|---|---|
| **Tài liệu và bảng tính** | Soạn quy trình, biểu mẫu, biên bản, báo cáo; xử lý Excel và báo cáo HTML bằng công cụ phù hợp. |
| **Thư viện nguồn** | Tra cứu, chọn và mở tài liệu; ghi nhận ID, revision và thay đổi của file nguồn. |
| **Vai trò AI** | Phân việc tìm nguồn, thực hiện và kiểm độc lập cho Scout, Worker, Reviewer khi hữu ích và đã được cấp quyền. |
| **Bối cảnh nhiều phiên** | Giữ mục tiêu, quyết định và việc đang dở để tiếp tục mà không phải dựng lại toàn bộ bối cảnh. |
| **Kỹ năng và gói lĩnh vực** | Bổ sung mẫu, quy tắc nghiệp vụ và nguồn theo nhu cầu; gói thử cần được tiếp nhận trước khi dùng chính thức. |
| **Quản lý dự án** | Tạo dự án riêng từ bộ mẫu; xem trước thay đổi, nâng cấp và xử lý xung đột qua các công cụ đi kèm. |

Trợ lý AI dùng công cụ và kỹ năng phù hợp; LAW bổ sung hướng dẫn, mẫu và quy tắc giữ nguồn gốc, không bịa dữ kiện.

<details>
<summary><b>Định hướng phát triển: văn phòng ảo trung tâm</b> (đích, chưa phải năng lực hiện có)</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/law-target-dark.svg">
  <img alt="Sơ đồ đích: người dùng giao mục tiêu cho Main của host và nhận kết quả đã kiểm; Main điều hành, kiêm thư ký điều phối, dùng thư viện nguồn và bộ nhớ dự án; Main giao việc theo hai trục, ai làm (Scout, Worker, Reviewer với các phương pháp) và lĩnh vực nào (bảy lĩnh vực đích, phần lớn gói còn hoãn); hai trục dùng năng lực thực của phiên." src="docs/assets/readme/law-target-light.svg">
</picture>

Mỗi "phòng ban" là giao điểm của vai (Scout, Worker, Reviewer cùng phương pháp) và lĩnh vực (gói, skill đã tiếp nhận), không mặc định là một agent riêng. Trạng thái lĩnh vực trong hình là ảnh chụp ngày 05/12/2026: phần lớn gói lĩnh vực còn hoãn, nên đây là đích phát triển, không phải danh sách năng lực đã có. Chi tiết, ranh giới chống lệch hướng và điều kiện đạt: [tài liệu đích](https://github.com/CVF-Ecosystem/local-agent-workspace/blob/main/roadmap/DINH_VI_DICH_VAN_PHONG_AO_LAW.md) (trên GitHub).

</details>

## Bắt đầu trong ba bước

1. **Tải ZIP và giải nén** vào một thư mục làm bộ mẫu; giữ bộ mẫu để tạo các dự án sau.
2. **Mở `APP.bat` trên Windows.** Nhập tên công việc → xem trước → tạo dự án riêng.
3. **Trong dự án mới,** đặt tài liệu vào `references/`, mở thư mục bằng ứng dụng AI và giao việc. Xem, sửa và duyệt kết quả trước khi sử dụng.

<img src="docs/assets/readme/panel.png" alt="Bảng điều khiển của dự án mẫu &quot;Báo cáo tuần&quot;, trang Công việc: ô Tiếp tục công việc, Nháp hiện tại và ba bước Giao việc cho trợ lý AI, đang có 4 tài liệu nguồn. Góc trái là logo và tên đơn vị lấy từ thư mục assets.">

<sub>Bảng điều khiển của một dự án tạo từ bộ mẫu, với 4 tài liệu minh họa trong `references/`. Logo và tên đơn vị ở góc trái lấy từ thư mục `assets/` (xem `assets/README.md`).</sub>

Phiên sau, mở APP trong **dự án** và dùng mục **Tiếp tục công việc**. Muốn đọc cẩm nang trên máy, mở `START_HERE.html` hoặc `START_HERE.en.html` sau khi giải nén.

> [!NOTE]
> **Môi trường RC4 đã kiểm:** Windows với Python 3.11.9 và 3.12.10. Khuyên dùng Python 3.12. Công cụ Excel và thư viện nguồn cần thêm `openpyxl`. Không có Python vẫn có thể sao chép bộ mẫu và làm việc trực tiếp với AI — xem [hướng dẫn tạo dự án](docs/HUONG_DAN_TAO_PROJECT_MOI_VI.md).

**Main và các vai.** Main là trợ lý chính bạn trao đổi. Khi cần phân vai, Main giao phần việc có phạm vi rõ cho **Scout** (tìm nguồn, nêu căn cứ), **Worker** (thực hiện, tạo bản nháp) và **Reviewer** (kiểm tra độc lập), nhận kết quả và tổng hợp để bạn duyệt; review không thay việc bạn duyệt nội dung. Việc nhỏ Main có thể làm trực tiếp, không bắt gọi đủ ba vai. Nguồn dùng chung, vùng được ghi và tiêu chí nhận kết quả phải được xác định khi giao việc.

## File nằm ở đâu?

| Nơi lưu | Nội dung |
|---|---|
| `references/` | Tài liệu nguồn và mẫu nghiệp vụ |
| `working/` | Bản nháp, phần việc đang làm |
| `output/` | Bản giao hiện hành |
| `archive/` | Bản cũ cần giữ |
| `PROJECT.md` · `.agent/STATE.md` | Bối cảnh ổn định · tiến độ để tiếp tục |

## Hướng dẫn theo nhu cầu

| Bạn muốn… | Xem tại |
|---|---|
| Tạo dự án đầu tiên | [Tạo dự án mới](docs/HUONG_DAN_TAO_PROJECT_MOI_VI.md) |
| Giao việc, dùng nguồn và tiếp tục phiên sau | [Sử dụng hằng ngày](docs/HUONG_DAN_SU_DUNG_VI.md) |
| Đưa công việc có sẵn vào LAW hoặc nâng cấp | [Chuyển đổi và nâng cấp](docs/HUONG_DAN_CHUYEN_DOI_PROJECT_CO_SAN_VI.md) |
| Chọn kỹ năng, mẫu hoặc gói lĩnh vực | [Kỹ năng](docs/HUONG_DAN_SKILLS_VI.md) · [Gói lĩnh vực](packs/README.md) |
| Thử trước khi dùng tài liệu thật | [Bài thực hành với dữ liệu mẫu](examples/demo-project/README.md) |
| Gửi phản hồi | [Phiếu góp ý](docs/FEEDBACK_FORM_VI_EN.md) · [GitHub Issues](https://github.com/CVF-Ecosystem/local-agent-workspace/issues) |

Khi gửi phản hồi trên GitHub hoặc qua phiếu góp ý, ghi tag RC, hệ điều hành, phiên bản Python, ứng dụng AI và các bước tái hiện; che tên người, số liệu và thông tin nội bộ trước khi gửi.

<details>
<summary><b>14 kỹ năng dùng chung</b></summary>

- **Tài liệu và phối hợp:** `office-documents`, `vn-admin-documents`, `vietnamese-editing`, `document-comparison`, `meeting-minutes`, `process-mapping`, `internal-comms`, `doc-coauthoring`.
- **Số liệu và trình bày:** `spreadsheet-check`, `excel-workbooks`, `excel-html-viewer`, `data-charts`, `html-reports`.
- **Nguồn:** `source-library` giúp tra thư viện nguồn trước khi trích dẫn.

Xem [danh mục kỹ năng](skills/local/shared/README.md) và [hướng dẫn chọn, sử dụng kỹ năng](docs/HUONG_DAN_SKILLS_VI.md); chỉ mở kỹ năng phù hợp với việc cần làm.

</details>

**Mở rộng và bảo trì:** [Kỹ năng và chuẩn tiếp nhận](skills/README.md) · [Vai Scout / Worker / Reviewer và trạng thái tích hợp](roles/README.md) · [Công cụ bảo trì](tools/README.md) · [Lịch sử thay đổi](CHANGELOG.md) · [Nguồn tham khảo](docs/NGUON_THAM_KHAO_VI.md) · [Catalog cấu trúc và tiến độ](roadmap/CATALOG_CAU_TRUC_VA_TIEN_DO.md) (chỉ có ở kho nguồn)

> [!NOTE]
> Tài liệu lưu local không có nghĩa mô hình AI chạy offline. Khả năng đọc file, dùng công cụ và gọi vai phụ thuộc ứng dụng AI cùng quyền bạn đã cấp.

## Phạm vi RC4 và phần còn lại

- Đã kiểm trên Windows với Python 3.11.9 và 3.12.10; Windows/Python 3.8 và macOS/Python 3.12 còn lỗi, chưa được nhận hỗ trợ.
- [CI 39985758160](https://github.com/CVF-Ecosystem/local-agent-workspace/actions/runs/39985758160) toàn run FAILURE: 3/5 job đạt; hai job Ubuntu có 447 skip mỗi lượt, không chứng minh đầy đủ nghiệp vụ văn phòng trên Linux.
- Các luồng đại diện được kiểm trên dữ liệu mẫu DATAMOCK; chưa nghiệm thu với người dùng thật, pilot chưa chạy.
- Vai trò và quyền dựa trên quy tắc hợp tác; chưa xác nhận enforcement hay sandbox của ứng dụng AI.
- Phát hành stable/final và nghiệm thu toàn sản phẩm vẫn còn mở.

<details>
<summary><b>Chi tiết phiên bản, kiểm chứng và giới hạn</b></summary>

| Phiên bản | Chi tiết |
|---|---|
| **Bản dùng thử hiện hành** | 1.9.0-rc4, đã công bố ngày 24/10/2026, chưa phải stable/final. RC1/RC2 vẫn được giữ để tra cứu. |
| **GitHub Latest** | Trang [GitHub Latest](https://github.com/CVF-Ecosystem/local-agent-workspace/releases/latest) là bản stable 1.8.0, đính kèm `local-agent-workspace-v1.8.0.zip` (từ 03/12/2026; trước đó trang này mang nhầm ZIP rc2). Xem chi tiết tag lịch sử trong [CHANGELOG](CHANGELOG.md). |
| **Đối chiếu khi tải** | Đối chiếu ZIP với báo cáo cổng của đúng bản cần dùng. File `VERSION` trong gói RC ghi `1.9.0`; khi phản hồi hãy ghi tag `v1.9.0-rc4`. |
| **Gói tải** | RC4 là Prototype văn phòng dùng DATAMOCK đã phát hành. Gói tải có ZIP, báo cáo `.gate.json` gắn nguồn `2552d7d` và file checksum; đọc báo cáo đi kèm đúng ZIP để biết các cổng đã chạy. Test đạt không thay việc duyệt nội dung. |

| Phần | Phạm vi đã kiểm và giới hạn |
|---|---|
| **Môi trường Windows** | Đã kiểm cục bộ trên Windows/NTFS/Python 3.11.9 và CI Windows Server 2025/Python 3.12.10. Windows/Python 3.8 và macOS/Python 3.12 còn lỗi, chưa được nhận hỗ trợ cho Prototype. |
| **Gate và CI** | Gói RC4 sạch đạt 4/4 gate; bộ kiểm hành vi chạy 1.622 test, 6 skip. [CI 39985758160](https://github.com/CVF-Ecosystem/local-agent-workspace/actions/runs/39985758160) toàn run FAILURE: 3/5 job đạt (Ubuntu/Python 3.8, Ubuntu/Python 3.12, Windows/Python 3.12). Hai job Ubuntu có 447 skip mỗi lượt; không chứng minh đầy đủ nghiệp vụ văn phòng trên Linux. |
| **Công việc nghiệp vụ** | Có ca DATAMOCK báo cáo, số liệu CSV/Decimal, so sánh giá và nháp thư được kiểm. Đây là các ca cụ thể; không chứng minh mọi nghiệp vụ hoặc dữ liệu thật. Nháp thư không gửi hay thao tác hộp thư. |
| **Hồ sơ công việc** | Xem phần việc, kết quả, quyết định và phần chờ từ hồ sơ được dẫn; tiếp process mới và giữ chờ khi nguồn/revision đổi. Trang chỉ đọc, không gọi AI hoặc đổi nháp; nút tiếp/dừng chỉ sao chép yêu cầu Main, chưa dừng host. |
| **Dùng lại và bảo toàn** | Đã thử phương pháp ở project khác và new/adopt/upgrade trên bản sao có dữ liệu riêng: giữ dữ liệu/lựa chọn/native riêng, không mang dữ liệu hoặc quyền project A sang B. Mock không chứng minh trải nghiệm người dùng thật. |
| **Host và quyền** | Hợp đồng/profile/công cụ xuất cấu hình không tự chứng minh host đã đăng ký hoặc gọi đúng chuyên viên. Chưa xác nhận enforcement, sandbox hay hỗ trợ mọi ứng dụng AI; thiếu quyền/capability phải giữ chờ. |
| **Liên kết tệp và giới hạn** | Năm ca file-symlink bị skip do thiếu quyền trên máy local đã được quan sát đạt trên CI Windows/Python 3.12 của đúng nguồn 2552d7d. Kết quả này không chứng minh mọi môi trường hoặc loại bỏ TOCTOU và giới hạn hợp tác. |

**Mức hoàn thiện của vai**

- Main có bộ phương pháp cho khảo sát nguồn, thư ký tổng hợp, thư tín, thị trường, số liệu và đối chiếu.
- Các luồng đại diện đã được kiểm với DATAMOCK, gồm giao việc, kiểm kết quả, yêu cầu sửa, tiếp phiên và dùng lại ở project khác.
- Đã có hợp đồng vai, profile chọn host/model và công cụ xuất cấu hình native; bằng chứng gọi vai trong lab có giới hạn theo host.
- Vai trò không tự cấp quyền, review không thay việc bạn duyệt nội dung; chưa nghiệm thu usability của người thật hoặc hỗ trợ mọi ứng dụng AI. Xem [hợp đồng vai](roles/README.md) và [tích hợp native](tools/README.md#native_agentspy).

Phần kỹ thuật của các luồng đại diện và tái dùng đã được nhận có giới hạn. RC4 đã công bố; phần còn lại là trải nghiệm/nghiệm thu người thật, hiện pilot chưa chạy. Việc phát hành stable/final và nghiệm thu toàn sản phẩm vẫn còn mở; không coi RC4 hoặc CI đạt một phần là toàn roadmap đã hoàn tất.

</details>

## Giấy phép và ghi nhận nguồn

Phần do LAW biên soạn (hướng dẫn, công cụ, skill, mẫu) theo giấy phép [MIT](LICENSE). LAW được chia sẻ miễn phí, không phân phối thương mại. Gói `academic-research` theo CC BY-NC 4.0, **không** theo MIT; một số skill viết lại từ ý tưởng của nguồn bên ngoài. Muốn dùng hay phân phối LAW cho mục đích thương mại thì phải bỏ gói `academic-research` hoặc xin phép tác giả, và tự kiểm điều khoản của các nguồn chưa xác nhận. Chi tiết từng nguồn: [Nguồn tham khảo](docs/NGUON_THAM_KHAO_VI.md). Đây là ghi nhận nguồn, không phải ý kiến pháp lý.

<details>
<summary><b>Bảng ghi nhận từng nguồn</b></summary>

LAW tận dụng một số repo bên ngoài; để tôn trọng bản quyền, mỗi nguồn được ghi nhận dưới đây và giữ giấy phép của tác giả gốc:

| Thành phần trong LAW | Nguồn | Giấy phép của nguồn | Cách dùng |
|---|---|---|---|
| Gói `packs/academic-research` (skill `law-academic-research`) | [academic-research-skills](https://github.com/Imbad0202/academic-research-skills/tree/77e77e871aeccf5b5740a3086903f914e58c4204) của Cheng-I Wu (Imbad0202), commit `77e77e8` | [CC BY-NC 4.0](packs/academic-research/skills/law-academic-research/references/licenses/ARS-LICENSE.txt): chỉ dùng phi thương mại, phải ghi nguồn | Điều chỉnh từ nguồn; LICENSE và NOTICE nguyên văn kèm trong gói (`packs/academic-research/skills/law-academic-research/references/licenses/`), phần thay đổi ghi ở `packs/academic-research/skills/law-academic-research/references/upstream-notice.md` và `packs/academic-research/skills/law-academic-research/references/integration-map.md`. Phần này **không** theo MIT. |
| Skill `office-documents`, `internal-comms`, `doc-coauthoring`, `vietnamese-editing`, `data-charts`, `html-reports`, và cách viết skill chung (ý tưởng từ skill-creator) | [everything-everywhere-for-antigravity](https://github.com/sharkrebel/everything-everywhere-for-antigravity/tree/68a4398e3dd32c83831bc4720024ed95a91c6757) của sharkrebel, commit `68a4398` | Hồ sơ LAW chỉ ghi giấy phép của lieflat-charts: [PolyForm Noncommercial 1.0.0](https://github.com/sharkrebel/everything-everywhere-for-antigravity/blob/68a4398e3dd32c83831bc4720024ed95a91c6757/skills/lieflat-charts/LICENSE); thành phần khác chưa ghi nhận | Chỉ tham khảo ý tưởng, viết mới bằng tiếng Việt; không chép mã, mẫu hay bố cục. |
| Gói `packs/phap-ly` | Skill `tu-van-phap-luat` bản 1.0 của Nguyễn Duy Tùng | Chưa xác nhận điều khoản của bản gốc | Viết lại từ ý tưởng, không chép danh mục hay ví dụ. |
| Skill `vn-admin-documents`, `office-documents`, `html-reports` (một phần) | Skill `xu-ly-van-phong` bản 2.0 của Nguyễn Duy Tùng | Chưa xác nhận điều khoản của bản gốc | Viết lại từ ý tưởng; thông số chỉnh theo Nghị định 30/2020/NĐ-CP. |

</details>
