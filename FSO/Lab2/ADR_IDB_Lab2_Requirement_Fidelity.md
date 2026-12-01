# ADR IDB Lab 2 requirement fidelity and evidence

Date: November 30, 2026

Status: Selected approach for preparation; live execution pending. This record does not change repository governance or establish instructor approval.

## Context

The owner requested research and analysis before completing Activity 1.4 / IDB Lab 2, including lessons from Lab 1. Direct comparison of the original Lab 1 worksheet with two drafts proves that the required user ID was replaced. Historical coordination also records an unreliable row-count capture that blocked a subsequent update, repeated context loading, and evidence gaps between draft artifacts and real exports/submission. The reported three-point instructor deduction has not been independently confirmed from an original grading receipt.

The new attachment changes requirements: its literal user ID is `yyyyy`, all users columns except `created` must be populated, the initial dump is not submitted, and an EER PDF is required. The LMS state-update note and worksheet question numbers conflict. Two timing values and a result count require live execution. A complete current schema is not available in this session.

Full traceability, source links, exact requirement matrix and research are in [IDB_Lab2_Key_Insights.md](IDB_Lab2_Key_Insights.md).

## Decision

### 1. Freeze requirements before SQL

Treat quoted identifiers, filters, number of SQL statements, projected columns, data types, tool requirements and file formats as acceptance criteria. Preserve the supplied worksheet and use its numbering. Do not reinterpret required sample literals as invitations to personalize them. Personalize the name field with Daniel Dulsky; use `yyyyy` in the specified SQL records.

The source hierarchy is current explicit instructor clarification, current worksheet/rubric, actual schema, then historical notes. A schema constrains execution but does not silently rewrite an assignment requirement. If sources disagree, record the precise difference. Here the state-update instruction is retained under worksheet Q6 while Q10 retains its timed SELECT; stale numbering is an inference, not a verified instructor correction.

### 2. Separate three reviews

- Code: valid MySQL for the observed version/schema; keys, nullability, generated values and actual results verified.
- Pattern: exact rubric literals, statement counts, output columns, function choice, predicates and submission format satisfied.
- Preservation: original instructor files, prior lab data, unrelated indexes/constraints and other branches remain intact, except the explicitly required whole-orders state update in the confirmed lab schema.

Passing one review does not imply passing the others. No speculative reliability percentage is assigned.

### 3. Inspect narrowly and execute in question-sized batches

Observe selected database and version; inspect users/orders/orderItem/item/state definitions, indexes and relevant triggers. Resolve foreign keys and check for existing work before writes. No new imports, installations, VM setup, benchmark harness or model calls are required for this analysis.

Do not generate a runnable Q2 INSERT from an incomplete column list. Do not replay existing user/order/item inserts. Keep four Q3 answer statements and two Q6 answer statements separate from preparation and verification queries. Capture a generated order ID once in the same connection and reuse that observed ID; never use MAX(orderId).

### 4. Make transaction boundaries explicit

Export Q0 backup before mutation. Use transactions for bounded DML when the engine supports them and the current session is understood. Commit or roll back that work deliberately before DDL. ALTER TABLE, CREATE INDEX and DROP INDEX implicitly commit; an outer transaction is not a rollback plan for the entire lab. Preserve FK checks. For the explicitly required all-row UPDATE, inspect scope and validate every resulting value. A session-only safe-update adjustment is appropriate only if the actual client setting blocks the requested operation; save and restore its prior value.

### 5. Measure honestly

Capture Q8 before creating the Q9 index and Q10 afterward, with identical query text, connection and result-limit settings. Preserve the displayed timing units and distinguish execution duration from fetch duration where the client separates them. Inspect existing indexes and EXPLAIN without altering the graded SELECT. If improvement is absent or below timer resolution, retain the actual observation; diagnose and, if necessary, repeat both conditions comparably. No cherry-picked durations, invented speedup or forced query changes.

Compute Q12's full count with the same chosen predicate, independent of the grid display cap. Compare LIKE and alphabetic regex semantics before finalizing the letters-versus-characters interpretation. Do not fabricate a count from sample data.

### 6. Keep submission lean

The required outputs are the completed original-format Word worksheet and the unzipped EER PDF. The Q0 dump, .mwb working model, research notes and execution evidence remain working materials. Maintain question order and readable SQL. Preserve a baseline EER at Q1; if a final-state diagram is later requested, regenerate from actual schema and label its stage. Do not invent a filename convention or add mandatory screenshots absent an instructor instruction.

### 7. Store the requested analysis in the repository

The FSO branch is public and its guide excludes proprietary course text, student records and private artifact links. The owner subsequently explicitly requested this ADR and the assignment audit be stored on this repository branch. Store the two reviewed Markdown files under FSO/Lab2, omit private download links, and retain the distinction between inspected historical drafts and unverified grading reports. Preserve prior files and do not publish credentials, database dumps or raw student records. Do not merge histories across repositories or execute old dispatches as current orders.

## Alternatives considered

| Alternative | Decision and reason |
|---|---|
| Reuse the prior lab script with new values | Rejected: different column coverage, literal ID, joins, DDL and deliverables. |
| Generate the complete final worksheet now | Rejected: schema details, timings, count and EER output are not yet observed. |
| One large guarded SQL block for all questions | Rejected: prior guard failure hid progress; DDL breaks transaction assumptions; hard to map to required statement counts. |
| Treat the index as proof of faster execution | Rejected: optimizer choice, existing indexes and timing variability require observation. |
| Repository storage of the analysis and ADR | Selected following the owner's explicit follow-up; private download links omitted and raw database evidence excluded. |
| Require a full restore test before submission | Not mandatory: useful optional backup QA, but not an extra rubric requirement; never overwrite the working database. |

## Acceptance and outstanding evidence

Preparation accepted when all Q0–Q12 requirements are mapped, prior confirmed errors are separated from reported criticism, official sources are linked, and original files are unchanged. This review meets that analytical scope after artifact checks; it does not establish any executed Lab 2 answer.

Execution acceptance requires actual schema evidence; Q0 export; readable Workbench EER PDF; every graded SQL/result check; real Q8/Q10 times and Q12 count; exact worksheet reconciliation; and student review. Submission and grading remain separate states needing their own receipts.

Next action: run the read-only preflight in the key-insights file in the existing lab Workbench connection. Use those definitions to prepare Q2/Q3, then proceed sequentially. If a required field or lookup differs, stop only that dependent step and resolve it without inventing schema.

## Consequences

This approach adds a short preflight but avoids repeated setup and speculative commands. It reduces the chance that successful SQL conceals a literal requirement mismatch. Actual time saved, first-attempt accuracy, and reliability improvement are unmeasured until an observed run supplies a baseline and comparable results.

## Execution access checkpoint

The available desktop is a Linux cloud workspace. Its application inventory contains no MySQL Workbench, and no mysql or mysql-workbench executable was found. It does not expose the historical Windows lab connection. No SQL has been run on the student database. Next step: the operator runs the minimal read-only preflight in the existing Windows Workbench SQL editor; actual table definitions then unblock complete Q2/Q3 SQL and final worksheet answers.


---

## 2026-11-30 — execution evidence amendment

Status: Q2–Q12 SQL execution observed via returned Workbench evidence; closeout remains conditional on backup/PDF/submission evidence. This supersedes the prior live-execution-pending status but preserves the original decision and preparation history. See [execution evidence, 5Ws and key insights](IDB_Lab2_Key_Insights.md#2026-11-30--lab-2-execution-closeout-and-next-ai-handoff-supersedes-preparation-only-statuses) for actual outcomes.

### Accepted refinements

1. Add a mandatory **pre-write state → single execution → postcondition** checkpoint for every non-idempotent mutation. A successful first run followed by a repeat created a duplicate order; scoped child-first recovery removed only the duplicate and verified retained items. Another repeated CREATE INDEX returned 1061 after success. Do not retry on uncertain completion. Inspect state first. No claim that the precise UI cause of repeat invocation is established.
2. Keep the exact rubric answer separate from runtime guard and recovery statements. Four Q3 answer statements and two Q6 answer statements remain the written contract. Derive required literals from current source; neither a historical generated ID nor a previous lab value is a reusable default.
3. Check the Workbench client row-limit setting before all-row queries. Q4/Q5 were initially capped at 1,000 each; removal exposed their actual complete counts. Runtime success and result completeness must be evaluated separately.
4. Permit session-scoped safe-update adjustment only for the expressly required whole-table change, and restore the observed original value. Verify lookup, compatible FK columns and commit; preserve unrelated schema objects.
5. Preserve real timing display and identical query/row counts. Q8/Q10 displayed 0.062/0.000 seconds for 260 rows. The latter is a display-resolution observation, not an exact zero, calculable speedup or proof of repeatable performance.
6. Treat the backup, diagram, document, submission, and grade as separate acceptance gates. Local final Word file was signature/text inspected; actual pre-change backup and PDF not independently inspected. Do not promote unsupported statements in the document to evidence. Separate post-change backup is advisable but cannot prove Q0. Do not upload SQL dumps.
7. For Q12, literal letters interpretation selected alphabetic REGEXP, result 1,800 rows observed; equivalence with LIKE and instructor preference remain unknown. Record this choice instead of implying both approaches were tested.
8. Route future follow-up to the verified Quasar-derived FSO-assignment branch of AscendenceAgent, not the separate AscendenceAgent007 archive. Keep evidence public-safe; no raw data, credentials, private source files or LMS links. No merges.

### Next action

No replay of Q2–Q12. Verify local backup files and EER PDF, reconcile unsupported completion wording if needed, then student reviews and submits only required Word/PDF and captures receipt. For later labs, inspect current restored schema and source constraints before deriving commands. Actual general reliability, grade, and restore test remain unknown. Preserve this evidence as a historical case rather than an executable fixture.


## Canonical MySQL protocol

For subsequent execution and independent acceptance, use [ADR-0003](../../docs/adr/0003-mysql-execution-and-verification.md). Latest Lab 2 verification and open items are in the [case evidence](IDB_Lab2_Key_Insights.md#2026-11-30--independent-closeout-audit). This case-specific ADR retains historical decisions; no replay is authorized.
