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
