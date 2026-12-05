<div align="center">

<img src="docs/assets/readme/logo.png" alt="CSG Saigon Port logo" height="104">

# LAW · Local Assistant Workspace

A local workspace for office work with Claude, Codex, Gemini or another assistant. LAW connects source documents, skills, AI roles and project context so work can continue across sessions; you keep the right to assign work and approve results.

[<img src="docs/assets/readme/badge-version.svg" alt="trial: 1.9.0-rc4 · prerelease">](https://github.com/CVF-Ecosystem/local-agent-workspace/releases/tag/v1.9.0-rc4)
[<img src="docs/assets/readme/badge-stable.svg" alt="stable: 1.8.0">](https://github.com/CVF-Ecosystem/local-agent-workspace/releases/latest)
<img src="docs/assets/readme/badge-platform.svg" alt="platform: Windows · Python 3.12">
[<img src="docs/assets/readme/badge-license.svg" alt="license: MIT + exceptions">](#license-and-credits)

[**Download Prototype 1.9.0-rc4 for Windows**](https://github.com/CVF-Ecosystem/local-agent-workspace/releases/tag/v1.9.0-rc4) · [Guides](docs/README.md) · [Try it with sample data](examples/demo-project/README.md) · [Send feedback](https://github.com/CVF-Ecosystem/local-agent-workspace/issues/new?template=phan-hoi.md) · [Tiếng Việt](../README.md)

</div>

> [!IMPORTANT]
> **Current trial: 1.9.0-rc4 — Windows DATAMOCK office Prototype (prerelease).** This Windows trial was checked with sample office data (DATAMOCK); stable/final acceptance remains open. The current stable release is 1.8.0. See [checked scope and remaining work](#rc4-scope-and-remaining-work).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/law-overview-dark.svg">
  <img alt="Diagram: you assign work and add sources for Main. When needed, Main uses documents in references, 14 shared skills and domain packs, the built-in tools of the AI app you use, and the helper roles Scout, Worker and Reviewer when useful and granted. Results move from working to output; you review, request changes and approve. Project memory in PROJECT.md, STATE and HANDOFF lets unfinished work continue in the next session." src="docs/assets/readme/law-overview-light.svg">
</picture>

## What is it for?

A starter folder for every office-work project you do with an AI assistant, built to one standard. It helps the AI remember the
context between sessions (no explaining again), keeps files tidy and sets clear working rules (no invented figures, no
overwriting originals), with fourteen skills for common tasks; unzip it on any computer and get the same standard. The full
introduction is at the top of `START_HERE.en.html`.

<details>
<summary><b>What it covers, and what it is not</b></summary>

Reading documents, drafting procedures, forms and reports; handling spreadsheets when needed; continuing
work across sessions; producing lightweight HTML reports. The workspace holds the documents and the project
context, and the assistant picks the way of working that fits the request.

The guides are working suggestions, not a mandatory process for every task. Small jobs can be done directly;
jobs that need a source or a template open only the useful part. This is not an application, an assistant
framework or a software development kit.

Consult only the sources and skills that help. Update STATE only when the next session needs to know something.
Keep the original documents; do not reorganize folders or create extra products beyond the request.
A standard copy in a local project does not mean all AI processing happens offline.

For a project already in use, keep its STATE, sources, skills and own guides; compare same-named
files when upgrading, and do not overwrite everything with the new template.

</details>

<details>
<summary><b>Development target: a central virtual office</b> (target, not current capability)</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/law-target-dark.svg">
  <img alt="Target diagram: the user gives goals to the host's Main and gets checked results back; Main directs the work, also as secretary and coordinator, and uses the source library and project memory; Main assigns work along two axes, who does it (Scout, Worker, Reviewer with their methods) and which domain (seven target domains, most packs still deferred); both axes use the session's real capabilities." src="docs/assets/readme/law-target-light.svg">
</picture>

Each "department" is the intersection of a role (Scout, Worker, Reviewer with their methods) and a domain (accepted packs and skills), not a separate agent by default. Domain statuses in the picture are a snapshot of 5 December 2026: most domain packs are still deferred, so this is the development target, not a list of current capabilities. Details, anti-drift boundaries and achievement conditions (Vietnamese): [target document](https://github.com/CVF-Ecosystem/local-agent-workspace/blob/main/roadmap/DINH_VI_DICH_VAN_PHONG_AO_LAW.md) (on GitHub).

</details>

## Getting started

1. **Keep one template:** download the ZIP from [Releases](https://github.com/CVF-Ecosystem/local-agent-workspace/releases/tag/v1.9.0-rc4) and unzip it once into its own folder. That folder is the template: keep it as is and do not work in it (nor inside the ZIP).
2. **Make a project for each piece of work:** double-click `APP.bat` on Windows in the template and type a task name on the "New project" page, press "Preview project creation", then "Apply". A copy is created next to the template, already set up; the template does not change.
3. **Add sources and give the task:** copy documents into the project's `references/`, open the project folder in your AI app (Claude, Codex, Gemini) and send the message copied from the project's control panel (fill in the part in square brackets first). Results go to `output/`.
4. **Continue next time:** open `APP` in the project folder; the "Continue the work" box shows where things stand; the "Review unfinished work" message has the AI assistant summarise before carrying on.

<img src="docs/assets/readme/panel.png" alt="Control panel of the sample project &quot;Báo cáo tuần&quot;, The work page: Continue the work, Current draft and the three steps to give the AI assistant a task, with 4 source documents. The organisation logo and name at the top left come from the assets folder.">

<sub>The control panel of a project created from the template, with 4 illustrative documents in `references/`. The organisation logo and name at the top left come from the `assets/` folder (see `assets/README.md`).</sub>

**Open `START_HERE.en.html` to read the handbook in English (or `START_HERE.html` for the Vietnamese version; every page has a language switch button).** The page opens directly
in a browser, with no installation, server, online font or network connection.

> [!NOTE]
> We recommend Python 3.12. RC4 was tested on Windows with Python 3.11.9 and 3.12.10. Without Python: copy the whole template folder (including the hidden `.agent/` folder), rename it and open it in your AI app; see `docs/en/NEW_PROJECT_GUIDE.md`. Excel checking and the source library also need `openpyxl` (`python -m pip install openpyxl`); tools never install it. To try it first with synthetic data: `examples/demo-project/README.md`, in a trial project.

**Main and the roles.** Main is the main assistant you talk to. When splitting the work helps, Main hands a clearly scoped part to **Scout** (finds sources, states the basis), **Worker** (does the work, produces a draft) and **Reviewer** (checks independently), takes the results back and consolidates them for you to approve; a review does not replace your approval of the content. Main can do small jobs directly; it does not have to call all three roles. Shared sources, the areas that may be written and the acceptance criteria must be set when the work is assigned.

## Guides

| You want to… | Guide (`.md`, or the `.html` file of the same name) |
|---|---|
| Create a new project | `docs/en/NEW_PROJECT_GUIDE.md` |
| Bring in an existing project or upgrade the package | `docs/en/EXISTING_PROJECT_UPGRADE_GUIDE.md` |
| Use it day to day | `docs/en/DAILY_USE_GUIDE.md` |
| Choose and use skills | `docs/en/SKILLS_GUIDE.md` |

The Markdown and HTML versions have the same guide content. The assistant can read Markdown and
does not need the HTML version as well. HTML is for users, not default context.

<details>
<summary><b>Fourteen skills in the package</b></summary>

| Resource | Useful when |
|---|---|
| `office-documents` | Drafting/editing business documents; reference templates for SOPs, forms, internal updates. |
| `html-reports` | Producing a periodic report or indicator overview page as one HTML file. |
| `vietnamese-editing` | Editing Vietnamese text when the style really needs adjusting; not run after every document. |
| `document-comparison` | Comparing two versions of a regulation/process/form into a change table. |
| `spreadsheet-check` | A quick check of Excel/CSV before taking figures for a report; does not edit the original file. |
| `meeting-minutes` | Meeting minutes: decisions, action items, open issues. |
| `process-mapping` | Step tables, RACI and flow diagrams for a process. |
| `internal-comms` | Progress reports, announcements, newsletters, FAQs, incident reports. |
| `doc-coauthoring` | Co-authoring a large document step by step; use only when you want to work through it in depth. |
| `data-charts` | Drawing charts from a data table into offline HTML (SVG), with templates and a chart selection guide. |
| `vn-admin-documents` | Vietnamese administrative documents in the proper format: official letter, submission, report, notice. |
| `excel-workbooks` | Building tracking workbooks, data-entry forms, self-summarising reports and calculation appendices in Excel. |
| `excel-html-viewer` | A single-file offline HTML tool that reads Excel files to show figures visually. |
| `source-library` | The source library in `references/` (legal documents, company rules, templates) with an Excel index; look up before quoting. |

The fourteen skills are in `skills/local/shared/` and are recorded as `AVAILABLE` in
`.agent/SKILL_INDEX.md`. The assistant uses its own capabilities and native skills; the package skills
only add what is missing (templates, sources, business rules). Not using a skill is also a valid choice.
Adding or importing skills and packs follows the intake standard in `skills/README.md`.

The HTML templates were written specifically for the package, with clearly labeled illustrative data.
No upstream template, script, font or skill was copied as a whole.
Sources of ideas and the scope of what was consulted are in `docs/en/SOURCES_AND_REFERENCES.md`.

</details>

<details>
<summary><b>Optional setup: SETUP.bat, the command line and the control panel</b></summary>

Besides the control panel there are two other ways to the same result. `SETUP.bat` on Windows asks questions in a command window; run in the template, it asks whether to make a copy (recommended) or set up this folder itself. Or use the command in the template (uses the Windows/Python environment above; nothing else to install):

```text
python tools/new_project.py --name "Task name" --apply
```

Add `--dest` to choose the location and `--lang en` for the English assistant instructions, skills and READMEs; leave out `--apply` to only preview. If you copied the folder yourself, set it up inside the copy with `python tools/init_project.py --name "Project name" --lang en`. The package version is in `VERSION`.

The control panel (`APP`) has one main job in the template: create a new project. In a project, **The work** page holds: continue the work (read from `.agent/STATE.md`), give your AI assistant a task (message to copy), source documents and results. Managing skills and domain packs, copying skills into apps, updating the package, pending merges, maintenance and app status sit in the "Manage and maintain" group. The panel is only an interface for the tools in `tools/`; it runs on your computer (no network) and stops when the page is closed. If a write was interrupted, the **App status** page lets you resume or roll it back (see `docs/en/EXISTING_PROJECT_UPGRADE_GUIDE.md`, section 9).

</details>

<details>
<summary><b>Files worth knowing</b></summary>

```text
project/
├── START_HERE.html          Guide for users (Vietnamese)
├── START_HERE.en.html       Guide for users (English)
├── SETUP.bat / SETUP.command  Double-click to create or set up a project (question-and-answer wizard)
├── APP.bat / APP.command      Control panel in the browser (optional)
├── README.md
├── AGENTS.md                General instructions for agents
├── PROJECT.md               Stable project context
├── CLAUDE.md / GEMINI.md     Thin adapters, depending on the environment
├── en/                      English tree, overlaid onto the root by init --lang en
├── tools/                   Initialization, upgrade, domain packs, output check, package check, packaging, HTML rebuild
├── CHANGELOG.md
├── LICENSE                  MIT license
├── VERSION                  Package version number (single source)
├── MANIFEST.sha256          Hashes of the package files, to check integrity
├── docs/                    Guides in Markdown + HTML, Vietnamese–English glossary
├── examples/demo-project/   Practice exercise (sample data) to try in 10 minutes
├── roles/                   Scout, Worker, Reviewer contracts; native integration pending
├── packs/                   Domain packs (installed on demand with tools/pack.py)
├── .agent/                  STATE, HANDOFF, INDEX, SKILL_INDEX, PENDING_LESSONS
├── skills/
│   ├── local/shared/        Fourteen skills and their templates
│   ├── local/project/       Project-specific guidance, if needed
│   ├── external/            Outside skills added by the user
│   └── inbox/               A temporary place, optional
├── references/              Your business sources and templates
├── working/                 Work in progress
├── output/                  Current deliverables
└── archive/                 Old versions worth keeping
```

</details>

<details>
<summary><b>Using it with an assistant</b></summary>

Open the project folder or grant access to it in the app you use. When the assistant does not yet
know the workspace, you can say:

> This folder uses Local Assistant Workspace. Refer to AGENTS.md and the relevant context in
> PROJECT.md. Use STATE if continuing unfinished work. Choose the tools and skills that best
> fit the request; work directly when there is enough information.

An adapter file name does not guarantee that every app loads it automatically. `skills/local/shared/` is a
file library for the assistant to consult; the package does not install these skills into the native catalog
of Claude, Codex or Antigravity. It does not change any app's global configuration.

</details>

<details>
<summary><b>Quick try, upgrading, extending and feedback</b></summary>

- Try it in 10 minutes with sample data: `examples/demo-project/README.md`.
- Feedback after use: `docs/FEEDBACK_FORM_VI_EN.md` (a mostly tick-box form) or GitHub Issues.
- A newer package version exists: `python tools/upgrade_package.py` (three-way comparison, never overwrites your work; see `docs/en/EXISTING_PROJECT_UPGRADE_GUIDE.md`).
- Knowledge specific to one domain: a domain pack in `packs/`, installed with `python tools/pack.py add <name>`.
- Before handing over a deliverable: `python tools/check_output.py <file>` and the checklist in `office-documents`.

[Send feedback on GitHub](https://github.com/CVF-Ecosystem/local-agent-workspace/issues/new?template=phan-hoi.md) or use the [included feedback form](../docs/FEEDBACK_FORM_VI_EN.md). Include the RC tag, OS, Python version, AI app and steps to reproduce; remove names, figures and confidential information before sending.

</details>

<details>
<summary><b>The English tree and maintenance tools</b></summary>

The `en/` folder mirrors the Vietnamese files at the root: the assistant files (`AGENTS.md`, `CLAUDE.md`,
`GEMINI.md`, `PROJECT.md`), the `.agent/` notes, all fourteen skills with their references, templates and
script, the folder READMEs and this README. File and folder names are the same in both trees, so
`python tools/init_project.py --lang en` simply overlays `en/` onto the root (except
`en/PROJECT_INSTRUCTIONS_SNIPPET.md`, which you paste into the Project instructions). Keep the `en/` folder
in place: the English `CLAUDE.md`, `GEMINI.md` and `AGENTS.md` refer to `en/PROJECT_INSTRUCTIONS_SNIPPET.md`.

The English handbook is in `docs/en/` and `START_HERE.en.html`.

`tools/build_guides_html.py` rebuilds the HTML pages (both languages) from Markdown when you edit the guides
in `docs/` or `docs/en/` (see `tools/README.md`). It is not needed in everyday office work.
When you change a rule in one language, change it in the other too; `tools/check_package.py` compares their structure.
The shared project-structure and progress catalog for agents is [roadmap/CATALOG_CAU_TRUC_VA_TIEN_DO.md](../roadmap/CATALOG_CAU_TRUC_VA_TIEN_DO.md) (Vietnamese, source repository only).

</details>

## RC4 scope and remaining work

- Tested on Windows with Python 3.11.9 and 3.12.10; Windows/Python 3.8 and macOS/Python 3.12 still fail and are not accepted as supported.
- [CI 39985758160](https://github.com/CVF-Ecosystem/local-agent-workspace/actions/runs/39985758160) has an overall FAILURE result: 3/5 jobs passed; each Ubuntu suite has 447 skips, which does not establish full office-work support on Linux.
- Representative flows were checked on DATAMOCK sample data; real-user acceptance remains outstanding and the pilot has not run.
- Roles and authority rest on cooperative rules; enforcement and sandboxing by AI apps remain unconfirmed.
- Stable/final release and whole-product acceptance remain open.

<details>
<summary><b>Version, verification and limits in detail</b></summary>

| Version | Details |
|---|---|
| **Current trial** | [1.9.0-rc4](https://github.com/CVF-Ecosystem/local-agent-workspace/releases/tag/v1.9.0-rc4), published 24 October 2026; stable/final acceptance remains open. RC1/RC2 remain available for reference. |
| **GitHub Latest** | [GitHub Latest](https://github.com/CVF-Ecosystem/local-agent-workspace/releases/latest) is stable 1.8.0 with `local-agent-workspace-v1.8.0.zip` attached (since 3 December 2026; before that it carried the rc2 ZIP by mistake). See the [CHANGELOG](../CHANGELOG.md) for the historical tag details. |
| **Verify the download** | Verify the ZIP against the gate report for the intended release. The RC package keeps `VERSION` at `1.9.0`; include the tag `v1.9.0-rc4` in feedback. |
| **Download** | RC4 is the published Windows office Prototype using DATAMOCK. The download contains the ZIP, its `.gate.json` report bound to source `2552d7d`, and a checksum file. Read the report for that exact ZIP to see which gates ran; passing tests does not approve its content. |

| Area | Checked scope and limits |
|---|---|
| **Windows environment** | Checked locally on Windows/NTFS/Python 3.11.9 and CI Windows Server 2025/Python 3.12.10. Windows/Python 3.8 and macOS/Python 3.12 still fail and are not accepted as supported Prototype environments. |
| **Gates and CI** | The clean RC4 package passed 4/4 gates; the behaviour suite ran 1,622 tests with 6 skips. [CI 39985758160](https://github.com/CVF-Ecosystem/local-agent-workspace/actions/runs/39985758160) has an overall FAILURE result: 3/5 jobs passed (Ubuntu/Python 3.8, Ubuntu/Python 3.12, Windows/Python 3.12). Each Ubuntu suite has 447 skips; these results do not establish full office-work support on Linux. |
| **Office work** | Reviewed mock cases cover reports, CSV/Decimal analysis, price comparison and reply drafts. These specific cases do not prove every trade or real-data workflow. Reply drafts never send or touch a mailbox. |
| **Work record** | Reads referenced assignments, results, decisions and waiting items; checks fresh-process reopening and holds after source/revision changes. The page is read-only, calls no AI and replaces no draft; continue/stop only copy a request for Main and do not stop a host. |
| **Reuse and preservation** | Method reuse in another project and new/adopt/upgrade on copies with private data have been checked: private data, choices and native configuration are kept, without carrying project A's data or authority to B. Mocks do not establish real-user usability. |
| **Hosts and authority** | Contracts, profiles and configuration exporters do not by themselves prove host registration or specialist invocation. Enforcement, sandboxing and support across AI apps remain unconfirmed; missing permission/capability holds the affected work. |
| **File links and limits** | Five real file-symlink cases skipped locally for lack of privileges were observed passing on CI Windows/Python 3.12 at the exact source 2552d7d. This does not establish support in every environment or remove TOCTOU and cooperative-control limits. |

**Role maturity**

- Main has methods for source surveys, secretarial consolidation, correspondence, market work, figures and reconciliation.
- Representative flows have been checked with DATAMOCK, including assigning work, checking results, requesting changes, continuing a session and reuse in another project.
- Role contracts, a host/model selection profile and a native configuration exporter exist; evidence of role calls in the lab is limited by host.
- Roles grant themselves no authority, and a review does not replace your approval of the content; real-user usability and support for every AI app have not been accepted. See the [role contracts](../roles/README.md) and [native integration](../tools/README.md#native_agentspy).

Technical checks of representative workflows and reuse have been accepted with limits. RC4 publication is complete; real-user experience and acceptance remain outstanding, and the pilot has not run. Stable/final release and whole-product acceptance remain open; RC4 or a partly passing CI run does not complete the entire roadmap.

</details>

## License and credits

The parts written for LAW (guides, tools, skills, templates) are under the [MIT](../LICENSE) license. LAW is shared free of charge and is not distributed commercially. The `academic-research` pack is under CC BY-NC 4.0, **not** MIT; some skills were rewritten from ideas in outside sources. To use or distribute LAW commercially, remove the `academic-research` pack or obtain the author's permission, and check the terms of the sources not yet confirmed. Details per source (Vietnamese): [reference sources](../docs/NGUON_THAM_KHAO_VI.md). This is a credit list, not legal advice.

<details>
<summary><b>Credits per source</b></summary>

LAW makes use of some outside repositories; to respect their authors, each source is credited below and keeps its original license:

| Part of LAW | Source | License of the source | How it is used |
|---|---|---|---|
| Pack `packs/academic-research` (skill `law-academic-research`) | [academic-research-skills](https://github.com/Imbad0202/academic-research-skills/tree/77e77e871aeccf5b5740a3086903f914e58c4204) by Cheng-I Wu (Imbad0202), commit `77e77e8` | [CC BY-NC 4.0](../packs/academic-research/skills/law-academic-research/references/licenses/ARS-LICENSE.txt): non-commercial use only, attribution required | Adapted from the source; the verbatim LICENSE and NOTICE ship in the pack (`packs/academic-research/skills/law-academic-research/references/licenses/`), changes are listed in `packs/academic-research/skills/law-academic-research/references/upstream-notice.md` and `packs/academic-research/skills/law-academic-research/references/integration-map.md`. This part is **not** under MIT. |
| Skills `office-documents`, `internal-comms`, `doc-coauthoring`, `vietnamese-editing`, `data-charts`, `html-reports`, and the general skill-writing approach (ideas from skill-creator) | [everything-everywhere-for-antigravity](https://github.com/sharkrebel/everything-everywhere-for-antigravity/tree/68a4398e3dd32c83831bc4720024ed95a91c6757) by sharkrebel, commit `68a4398` | LAW's records note only lieflat-charts: [PolyForm Noncommercial 1.0.0](https://github.com/sharkrebel/everything-everywhere-for-antigravity/blob/68a4398e3dd32c83831bc4720024ed95a91c6757/skills/lieflat-charts/LICENSE); other components not recorded | Ideas only, rewritten in Vietnamese; no code, templates or layouts copied. |
| Pack `packs/phap-ly` | Skill `tu-van-phap-luat` version 1.0 by Nguyễn Duy Tùng | Terms of the original not yet confirmed | Rewritten from ideas; no lists or examples copied. |
| Skills `vn-admin-documents`, `office-documents`, `html-reports` (in part) | Skill `xu-ly-van-phong` version 2.0 by Nguyễn Duy Tùng | Terms of the original not yet confirmed | Rewritten from ideas; settings adjusted to Decree 30/2020/ND-CP. |

</details>
