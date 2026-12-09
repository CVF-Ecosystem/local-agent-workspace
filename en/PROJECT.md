# PROJECT CONTEXT & WORKING GUIDANCE

This file holds the stable context of the project. Shared operating rules are in `AGENTS.md`.

## Project details

Fill in only what is useful and stable. Current progress belongs in STATE.

- Project name: [Name]
- Purpose and audience: [What this work is for; who will use it]
- Expected outputs: [Documents, SOPs, forms, reports, other]
- Language and house style: [For example: Vietnamese; use the existing company template]
- Main sources / approved templates: [Paths or entries in the source index]
- Important constraints: [Confirmed business constraints or data-handling limits]
- Data sensitivity: [Public / Internal / Contains personal or confidential data; state how to handle it]
- Standing scope for sub-agents: See .agent/EXECUTION_PROFILE.json (sub-agent authority is held by the profile; no grant means no permission)
- Existing source-folder exceptions: [None / folders inside the project, several separated by ; for example: Old-docs; Files-2023]
- Shared source store: [None / logical name and root on this machine, for example ttport-legal at <Google Drive folder>\ttport-legal]

## Purpose of this workspace

This is a file-based workspace for office and operational work: reading documents,
writing procedures and forms, analyzing spreadsheets, and occasional HTML reports.
The local project keeps the working record across agents and sessions.
This does not imply that model processing is offline or that files sync automatically.
It is not a software-development project.

## A useful default

Understand the request, use relevant context, deliver the requested result, then stop.
Choose the approach using your judgment, within the work limits in `AGENTS.md`. The guidance in `AGENTS.md` is shared
across providers and complements, rather than replaces, available native capabilities.

There are no required work modes. Ask only for information that is missing and material to the outcome.

## Sources and outputs

Start from the source the user names. If more context is needed, use the index or
read the relevant part of another source. Reuse already available information when
appropriate; revisit a passage if it may have changed or a conclusion depends on it.

Use the user's template when suitable. Examples bundled with a skill are starting
points, not approved business policy. Keep facts from sources distinct from proposals.

For content review, a draft in the conversation may be enough. When the user asks for
a file, create the file using suitable tools and check the aspects needed for use.
Keep drafts in `working/`, current deliverables in `output/`, and older versions in
`archive/` when retaining them is useful. Existing project paths can also be kept.
Preserve original sources; avoid creating extra versions or outputs without a reason.

## Continuity

STATE is a current snapshot: goal, current output, confirmed decisions, open points,
and next useful action. Overwrite it and keep it to about 60 lines.
Checkpoint when the next session would otherwise miss a meaningful change.

HANDOFF helps another session continue with the necessary files and next action.
It is optional and normally contains `None`. PENDING_LESSONS is also optional:
record a reusable insight only when it is worth keeping. Stable examples or tips
may later become a skill with the user's agreement, not automatically after an error.

## Skills

The skill index is a discovery aid, not a fixed router or a list to load every session.
Select by suitability, including the option of direct work or native capabilities.
A familiar skill does not need to be inventoried again each time it is used.

The user manages additions, removals, and significant rewrites of the library.
`skills/inbox/` remains optional. Provider-specific capability can be noted when
useful, without copying it or assuming it is available to a different provider.

## Completion

A result is done when it satisfies the requested scope and format with the needed
accuracy and usability. A concrete problem is a reason to revisit the relevant part;
spare capacity or the possibility of further polishing is not.

## Operator decision on fixing bugs while maintaining LAW — 04/11/2026

This applies to LAW development and maintenance in the source repository. It adds no
procedure to ordinary office work.

- If a bug remains after a repair tranche, focus the audit on identifying its exact cause. Fix it and verify the result before moving on. Do not skip to other work to avoid the bug or turn each technical error into a new tranche.
- Audit the entire relevant flow. Check the actual API, environment and data against the failure evidence. If the code falls short, rewrite the part that needs it. Static review or correcting a command does not replace evidence from running the full flow and checking its outputs.
- Preserve failure history, original data, permissions and agreed criteria. Do not retry blindly or increase timeouts in place of finding the cause. If permissions or conditions outside the scope are needed, report the specific blocker. Do not claim the bug is fixed or hand QA and debugging to the user.

### LAW product goal reaffirmed by the operator — 06/11/2026

This section provides context for source-repository development. LAW is a **central virtual office**. Main receives and assesses the user's work, selects specialist AI agents by role or subagent, assigns the work, receives and checks the results, accepts them against the criteria, and integrates the report or result before handing it to the user. Specialists handle the details within their assigned scope, tools, permissions and standards. Main is responsible for coordination and the quality of the delivered work.

CVF supports checkpoints for requirements, scope and permissions, source and revision, evidence, and acceptance based on risk. It does not replace the agent's reasoning or direct every action. The user chooses the provider and model. Wording, detail and methods may differ, but the standards for goals, evidence, accuracy, preservation, permissions and usability must not be lowered for a model. Fix any result that falls short or keep it on hold for the appropriate reason before presenting it as accepted.

Integrate skills, tools and specialist capabilities through accepted packages. Use native capabilities that are actually available and avoid duplicating them when they already meet the need. Fill only demonstrated gaps. Do not activate REVIEW or DEFER packages without authorization. DEV owns the code, test cases, expected results, QA and review. When a test needs a real host, DEV prepares the inputs, actions, expected results, evidence and stopping conditions for the operator to relay. The roadmap centers on completing the full office workflow and continuing work across sessions. Fixing a tool or checker, or producing a file, only supports part of that workflow.

The operator agreed to baseline r7. Revision r8 (27/11/2026) only splits milestone 4.1 into 4.1a and 4.1b, as recorded in roadmap §1.1. The five outcomes are that Main organizes the work, specialists complete it, Main accepts and delivers it, work can be revised and resumed, and the installed package is usable. Roadmap §1.1–1.3 retains the scope, five LAW behaviors and criteria. Section 6 applies roadmap/CVF_ROADMAP_PROGRESS_FORM.md in the existing record. Each assignment must connect the intended outcome, the actual gap, the native capability or existing owner to reuse, and the acceptance and stopping conditions. The reviewer checks both necessity and correctness. Changes to scope or standards require a decision by the appropriate authority. Passing tests alone do not close a milestone. LAW adopted the common CVF form version 1.4 on 27/11/2026, copied from the local CVF repository at commit `5dc7cab8d`. Version 1.2 correction 1 was the prior version. Keep the form unchanged, add LAW-specific completion guidance as needed in roadmap §6, and use the existing owners and professional standards. LAW-specific provisions do not carry over to other projects. Adopting the form does not establish runtime behavior, rollout or product acceptance.
