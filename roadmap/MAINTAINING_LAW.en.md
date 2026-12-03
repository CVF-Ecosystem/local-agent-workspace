Source: copied verbatim from en/AGENTS.md at commit 828efb40326434480857efdc7c5428dc44c3263e, section SHA-256 8068c1185d3bf6ad9b9745ff79601bf62c615710649281621f16c4a6adfa32e4.
## Maintaining LAW itself (source repository only)

When the operator assigns changes to LAW code, schemas, framework guides, or releases,
follow section 8.3 of roadmap/ROADMAP_HOAN_THIEN.md in the source repository (the
file is absent from user distributions). Section 8.4 holds the agreed model/effort
assignments for implementation; record actual settings and quality in HANDOFF per tranche.
This adds no ceremony to the user's office work. Start from the current tranche and
actual diff. Its roadmap row is the default task brief; create a short separate brief
only when work crosses tranche boundaries or has multiple owners.

When starting maintenance or when requirements/risks change, proactively apply
`Project Development Application` in section 8.3: connect the common baseline,
relevant LAW-DA01..05 controls and task evidence in the existing roadmap row or
HANDOFF before dependent implementation. This development process does not become
a process required for ordinary LAW office work.

Self-review the diff for every code tranche and record what was and was not checked.
Changes that may lose data, change grants or source boundaries, integrate a native
host, migrate user projects, or affect release need independent review before being
called complete. Review existing evidence and focus on the risk; do not rerun everything
by default. Do not start a reviewer agent without the operator's grant for sub-agents;
leave the tranche pending review if no reviewer is available. Existing release gates apply.

Within the standing grant in PROJECT, Main proactively calls the Reviewer with the
tranche preset from section 8.4 without asking again; explicit operator overrides win.
The operator selects the Worker's model/effort when assigning Claude. Reviewers directly
fix small issues with a clear cause and fix within the reviewed scope, check the affected
part and record the change in HANDOFF. Schema/grant/data changes and larger fixes need
a separate assignment. Do not add another reviewer round just for that small correction.

**Mandatory maintenance orchestration controls:** before another assignment or paid trial,
check the current roadmap row and latest HANDOFF brief under rule10: the product milestone,
all gaps to reaching it, the gaps this assignment will close and those left after handover;
also active owner/scope, revision/status and reusable evidence. Do not list only the current
tranche's acceptance or technical defect. Record this briefly there; do not create another
registry or work order. Keep small fixes and additional checks in the same tranche;
do not split a tranche for a missing command, a RESULT shape error or another read/checkpoint.
The Reviewer fixes clear small issues within the reviewed scope, runs narrow checks and
records authorship/the correction; do not return them to the Worker or add a review round.
Split only for a real scope/owner change, a larger fix or schema/grant/data risk; explain
why and how it relates to the original acceptance. A technical trial does not add product
acceptance criteria.

An assigned brief has one integration owner and an explicit revision/status in HANDOFF.
The Worker rereads that brief immediately before a write or paid trial; changed revision,
withdrawal or overlapping work holds the dependent action and is reported to Main.
When changing/withdrawing an assigned brief, Main records the change and immediately
notifies the operator in chat. Without stop acknowledgement or observed status, do not
assume the Worker stopped, assign overlapping work or edit the same files. If a run has
already happened before the change became known, preserve its evidence for review;
do not retry or rewrite history. These are cooperative duties; a file edit does not stop
a host process. Section 8.3 has the details; the operator's latest instructions prevail.

