# Claude collaboration — instructions and key insights

Owner-requested record, created 2026-11-29 (America/New_York).
Scope: this file on the existing `collaboration` branch of AscendenceAgent.
Purpose: retain Claude-specific capabilities, limitations, experiment findings and next actions without creating another system.

## Working agreement
Use Claude in its existing authorized environment for bounded experiment design, independent measurement and evidence review. Reuse existing code, harnesses and logs. Do not invent infrastructure to compensate for an unverified prerequisite.

This record does not grant repository access, inference access, qualification, or permission to modify shared policies. Follow [the collaboration ADR](ADR-0001.md). The owner authorized creation of this record; future Claude writes still require an available authorized path. A Markdown file does not create automatic synchronization or guaranteed memory.

This repository is public. Keep private source, internal experiment paths/results, raw transcripts, credentials and personal data out of this record. Refer to restricted evidence only within its authorized environment. No private source transfer is authorized by this file.

## Evidence labels
- OBSERVED: directly inspected output in the recording session.
- REPORTED: supplied by an operator or another assistant; not independently reproduced.
- HYPOTHESIS: testable explanation or predicted benefit.
- PROPOSED: not executed.
- UNKNOWN / BLOCKED: missing evidence or prerequisite.
Keep local, committed, pushed, executed and independently verified states separate.

## 2026-11-29 — initial access blocker
Source: Claude's report relayed by the owner in conversation; REPORTED, not independently inspected container telemetry.

Claude reported:
- A private repository clone failed because Git authentication was unavailable.
- No relevant local checkout or uploaded source package was found.
- No configured target-model inference path was established.
- No experiment, code modification or repository write occurred.
- Resource accounting: two tool calls and zero additional model/inference calls, as reported. This does not mean the Claude conversation consumed zero tokens.

Scope of conclusion: the attempted task was blocked in that session. This does not establish that Claude lacks evaluation capability, that every connector is unavailable, or that an endpoint cannot exist through another authorized route. Absence of provider environment variables alone does not prove absence of all inference access.

## Key insights
1. Verify access and runtime prerequisites before designing a costly experiment.
2. Terminal Git authentication and an exposed repository connector are separate capabilities; inspect only what the session actually exposes.
3. Static review, deterministic scorer testing, replay of recorded responses and fresh live inference are different levels of evidence.
4. Synthetic negative controls can reveal measurement defects but cannot establish improved target-model intelligence.
5. Claude's own answers must not silently stand in for the system under test.
6. Model agreement is not independent ground truth. Prefer reproducible checks and predetermined expected outcomes.
7. Historical summaries are context, not a fresh matched baseline.
8. Collaboration can begin with one authorized, minimal evidence packet and one bounded review. No new service is required.
9. Capability claims apply only to the tested environment and revision. A container test does not verify another machine.
10. Refusing to invent completion is useful evidence discipline, not proof of overall competence.

## Next assessment — PROPOSED, not run
Goal: establish the lowest-resource useful collaboration role.

Budget: at most five minutes and six tool calls; no additional model/API calls, installations, downloads, full-filesystem scans or repeated failed clone attempts. Stop at the budget and report partial findings.

Assess only exposed capabilities:
- Reading supplied files and archives without executing archive contents.
- Available Python/JavaScript runtimes, using at most one tiny smoke check per available runtime.
- Recomputing metrics from case-level records.
- Executing an existing scorer with synthetic negative controls.
- Any repository connector explicitly available in the session.
- Documented or directly observed execution limits; otherwise UNKNOWN.

Do not print credentials or environment-variable values.
Return: capability | evidence | limitation | useful experiment task.
State actual tool calls, executed commands, missing prerequisites and one next action.
No assessment result has been received at creation of this record.

## Experiment discipline after assessment
Choose one hypothesis, one baseline and one intervention. Freeze case selection and scoring before evaluation; keep holdouts separate from tuning. Preserve raw per-case evidence in the existing authorized location. Prevent cached baseline responses from masquerading as candidate execution.

Report counts and denominators, false approvals/rejections, abstentions, paired improvements/regressions, and latency/resource use when measured. Distinguish technical failures from model errors. An 80% observed result is a preliminary screen, not proof of general reliability.

The next experiment budget must be stated before execution. No purchases, new paid services, model downloads, deployment or scope expansion by implication.

## Append-only update format
Append only material new findings; preserve earlier entries and label corrections explicitly.
- Date/time and timezone; environment role; source revision when available.
- Intent and evidence classification.
- Action actually performed and result, including failure.
- Resource usage and limitations.
- Key insight and one next action.
- Persistence status: local / committed / pushed / NOT COMMITTED.

Read the current file before updating and verify the saved revision afterward. Do not duplicate unchanged reports. If no authorized write route is available, return a proposed entry marked NOT COMMITTED.

## 2026-11-29 — capability assessment received
Evidence: REPORTED by Claude, relayed by the owner; raw shell output has not been independently inspected by the recording assistant. This updates the earlier assessment-pending status without replacing its history.

| Capability | Reported result | Boundary |
| --- | --- | --- |
| Python | 3.12.3 executed an in-memory ZIP inspection and trivial 2/4 arithmetic check | Actual project scorer and dependencies untested |
| JavaScript | Node 22.23.5 executed a one-liner | Project compatibility untested |
| Git | 2.43.0 present | No exposed GitHub connector or authenticated private Git access reported |
| Archives | Python zipfile listed synthetic archive entries without extraction/execution | Actual uploaded, large and encrypted archives untested |
| Resources | 1 CPU, approximately 4 GB RAM and 10 GB free disk | Point-in-time report, not a guaranteed allocation or budget |
| Uploads | Documented read-only upload location; no actual upload tested | Size limit unknown |
| Execution limits | Filesystem resets and network allowlist reported as documented | Timeout, CPU-time, file-size, output and process limits unknown; ulimit attempt failed |

Resource report: one combined shell tool call of six allowed; zero additional model/API calls; no installations, downloads, scans or clone attempts. Conversation token consumption and elapsed duration were not measured. No project experiment ran.

Interpretation:
- A small deterministic scorer test is the best-supported next candidate, contingent on receiving source and verifying dependencies.
- Static review, instrument testing, recorded-output replay and fresh inference remain separate activities.
- A public hostname being allowlisted does not establish a successful clone. Private Git access was unavailable in the tested configuration; it is not inherently impossible.
- No fresh target-model inference, upload compatibility, or scorer correctness is established by these smoke checks.

Next action — PROPOSED:
Prepare a minimal, revision-identified scorer input set within the authorized private collaboration context: source and necessary dependencies, existing tests, development fixtures with independent expectations, schema/example record, and runtime requirements. Exclude holdouts from this initial instrument check and do not publish private source here.
Then run one bounded deterministic pass, retain failures, and report exact counts and commands. No inference, new infrastructure or model downloads are needed for that proposed pass.

## 2026-11-29 — CLAUDE-ACCESS-001: public repository read check
Status: READY FOR CLAUDE; not executed by Claude at publication.
Owner intent: use this existing public repository as the collaboration handoff and establish actual read access before transferring experiment inputs.

### Active task
Retrieve this file from the public AscendenceAgent repository, branch `collaboration`, using an available authorized repository/web tool or terminal HTTP request. Prefer the commit-pinned URL supplied by the coordinator. Do not rely on pasted conversation text as proof of repository access.

Read-check marker: `cedar-lantern-47-river`

Budget: at most three retrieval attempts total and two minutes; no installs, inference/API model calls, credentials, full clone, writes or execution of repository code. A request that returns a login page or error page is not a successful source read. Stop after success; if blocked, preserve the actual error.

Return in chat:
1. PASS or BLOCKED for reading the exact file, plus retrieval method and URL.
2. The read-check marker and this task ID copied from the retrieved body.
3. One concrete resource constraint from the earlier capability assessment and one evidence limitation, in your own words.
4. Source commit if supplied/resolved; do not invent a revision. Report HTTP status or tool result when exposed.
5. Actual retrieval-attempt count and error if any.

A matching marker is a lightweight retrieval signal, not proof of identity or a complete execution audit. Do not paste secrets or raw authentication data.

Scope: this checks public file reading only. It establishes neither Git write permission nor private repository access, live inference, scorer correctness, or automatic inter-chat communication. Return the result in chat; the coordinator can append it here after review. No participant qualification exercise or greeting commit is required for this owner-requested read-only check.

## 2026-11-29 — CLAUDE-ACCESS-001 result and handoff clarification
Status: PASS reported by Claude; returned marker independently matches the committed challenge. This closes the pending read-check task; do not rerun it without a new access question.

Source: Claude response relayed by the owner. Claude reported one web_fetch retrieval of:
https://github.com/Dulskinator96/AscendenceAgent/blob/645a6ea54600123482944a07d0d9a1c975a24c2b/collaboration/CLAUDE.md

Returned marker: `cedar-lantern-47-river`.
Returned revision: `645a6ea54600123482944a07d0d9a1c975a24c2b`.
Attempts: 1 of 3. Tool reportedly returned file content without an exposed HTTP status. No credentials, clone, code execution or writes reported.

The returned resource constraint and evidence limitation agree with the source record. The coordinator checked response consistency against the committed challenge but did not independently inspect Claude's tool trace. This is sufficient to proceed with a small public read-based handoff, not proof of identity, private access, write permission, model inference, scorer correctness or automatic messaging. Claude reports no available write route; general write capability remains unverified.

Owner clarification: future handoffs are intended for the receiving model to interpret and execute. Use compact technical instructions with task, inputs/revision, constraints, acceptance checks and result fields. Omit conversational explanations aimed at the user and omit the literal "A.I to A.I" heading/signature. Preserve all essential uncertainty and evidence boundaries.

Next: prepare the smallest revision-identified scorer input set in an authorized private transfer context. Public read access does not authorize publishing private source. Include necessary source/dependencies, existing tests, development fixtures and expectations, schema/example record and runtime requirements; exclude holdouts. Packet preparation and scorer execution remain NOT DONE. No additional access check is needed for the already-read public file.
