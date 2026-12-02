# IDB Lab 2 key insights and requirement audit

Prepared for Daniel Dulsky on November 30, 2026. Activity 1.4, Term C202612, Section 01; instructor shown in the supplied LMS text: Jenn-Luen Chu. Due November 30, 2026, 11:59 PM EST. Weight: 5% of course. Status: source analysis and execution plan complete; live Lab 2 SQL, measurements, EER export and submission NOT VERIFIED.

## Main finding

Our earlier Lab 1 work substituted an invented user ID for an explicitly required literal. The original worksheet requires `XXXXX`; two inspected drafts instead use `FSO20261124DULSKY` and `LAB1_DEMO_1125`. This is a confirmed requirement mismatch, not merely an instructor preference. Prior conversation reports a three-point deduction, but the original grading comment/receipt was not recovered in this review; the deduction remains REPORTED. Lab 2 explicitly requires lowercase `yyyyy`. Do not substitute the student name, a sample identity, or the Lab 1 literal.

A SQL statement can execute successfully and still fail the assignment. Validate the exact prompt separately from execution and preservation.

## Evidence and provenance

- Current attachment: `IDBLab2.doc`, 39,936 bytes as verified locally; SHA-256 `f6c707bc9ff105e1a60f205ffe329947de970bf922e90a7c2280c8d00ea7578b`. Full text extracted with LibreOffice from the unchanged legacy Word document. No final Word submission was created during this analysis.
- Current LMS instructions/rubric: pasted by the user in this conversation. The displayed rubric totals 100 points: Q1 12 + eleven questions at 8 each. Q0 is ungraded but required backup preparation.
- Original Lab 1 worksheet (private source inspected in the authorized session): Q2/Q3 specify `XXXXX`; Q5 uses lowercase `xxxxx`. That old inconsistency does not authorize inventing a different identifier.
- Early Lab 1 draft (private source inspected in the authorized session) and later Lab 1 draft (private source inspected in the authorized session): read in full; evidence of what was written, not proof these exact versions were submitted.
- Correct repository: `Dulskinator96/AscendenceAgent`, branch `FSO-assignment`, derived from `Quasar`. Inspected tree revision `1845fc592a88b2b6570a115c16b2e66b2a4e5a6f`.
- [Coordination history](https://github.com/Dulskinator96/AscendenceAgent/blob/1845fc592a88b2b6570a115c16b2e66b2a4e5a6f/FSO/FSO-COORDINATION.md), blob `11b3f910180cf30824e50befb20b3e5737a97750`; [report](https://github.com/Dulskinator96/AscendenceAgent/blob/1845fc592a88b2b6570a115c16b2e66b2a4e5a6f/FSO/FSO-REPORT.md), blob `375fb04fb073f292bd8e4c18ed816b88ec0572ef`; [handoff](https://github.com/Dulskinator96/AscendenceAgent/blob/1845fc592a88b2b6570a115c16b2e66b2a4e5a6f/FSO/FSO-ASSIGNMENT-HANDOFF.md), blob `95ee7bd16ef8f1a659ff89ba63fa4e9735987656`.
- Historical notes describe Quasar/AURORA. This cloud workspace is not that Windows host. Current MySQL version, schema state, transaction state and actual grading receipt remain unknown.

## Prior errors and practical corrections

| Finding | Evidence classification | Correction for Lab 2 |
|---|---|---|
| Required literal treated as replaceable sample data | CONFIRMED by original worksheet versus both drafts and D-005/D-009 | Freeze `yyyyy` in the requirement checklist and use it consistently in parent/child records. |
| Early draft said the SQL dump was submitted, while also saying it was an unexecuted derived script | CONFIRMED document contradiction; no receipt inspected | Do not claim export, execution or submission from a generated file. |
| Source dump plus appended statements was offered as a backup artifact | CONFIRMED draft description; restore not demonstrated | Q0 must be an actual pre-change database dump. Keep the database dump local. |
| Import selected a directory instead of the SQL file; existing-schema error 1007 | Recorded in R-001; original screenshot not re-inspected | Reuse existing import if valid. Do not reinstall or re-import to start Lab 2. |
| `deleted_rows=-1` blocked occupation update despite expected phone postconditions | Recorded D-007/D-008 observations; historical root cause UNKNOWN | Capture Action Output and direct postconditions. MySQL documents -1 after result-set SELECT; do not assert an unproven Workbench bug. |
| Complex recovery guards and repeated context retrieval delayed basic work | Recorded coordinator corrections and context-exhaustion note | Keep execution in small question batches; isolate verification SQL from submitted answers. |
| Older handoff status lagged behind later coordination evidence | CONFIRMED record discrepancy | Use dated evidence, never replay obsolete active-dispatch headings. D-009 is historical for this Lab 2 task. |
| Drafts changed worksheet presentation and used DOCX instead of requested DOC | CONFIRMED artifact difference; no grading deduction established | Preserve a copy of the supplied worksheet and its numbering; deliver real `.doc` unless instructor allows another format. Never just rename DOCX. |
| Live occupation ID 187 carried into answers | Historical lookup verification exists | Not inherently an error once verified; do not reuse IDs in a different schema without lookup evidence. |

## Current assignment acceptance matrix

All execution statuses below are NOT RUN / NOT VERIFIED in this review.

| Item | Points | Required answer or action | Acceptance check and main pitfall |
|---|---:|---|---|
| Q0 | 0 | Create a SQL dump before changes; do not upload it | Actual successful export, nonzero file; original data preserved. Lab 1 packaging instructions do not carry over. |
| Q1 | 12 | Use MySQL Workbench to create an EER diagram; export PDF | Database reverse engineered, all required tables/relationships readable, PDF opens; no ZIP. Capture baseline at this question. Final-versus-baseline diagram is unspecified; retain baseline and label any later refresh. |
| Q2 | 8 | Insert new `users` record with literal `yyyyy`; populate ALL columns except `created` | Inspect actual full column list and keys first. Supply valid explicit values for every writable column except `created`; verify generated value. Do not reuse Lab 1's eight-column subset. |
| Q3 | 8 | Exactly four statements: one order INSERT, generated-ID lookup, two separate orderItem INSERTs | Omit auto-increment orderId; one new order belongs to `yyyyy`; exactly two intended item rows reference it and valid existing items. |
| Q4 | 8 | Four-table join returning orderId, orderDate, userId, firstName, lastName, itemName, quantity | Exactly seven projected columns; join users → orders → orderItem → item on actual keys. No unrequested filter to only `yyyyy`, no DISTINCT hiding incorrect joins. |
| Q5 | 8 | Users with no orders, using a join; output userId, firstName, lastName, orderId | LEFT JOIN from users, then `WHERE orders.orderId IS NULL`; exactly four columns and all matching users. |
| Q6 | 8 | Exactly two statements: add destinationState VARCHAR(2); UPDATE all orders to a valid state abbreviation | Verify abbreviation exists in state first; all rows populated, not only the new order. Check NULL and unmatched states, not just affected-row count. |
| Q7 | 8 | ALTER TABLE FK from orders.destinationState to state.state | Compatible engine/type/character set/collation; confirm referenced primary key and actual FK metadata. Keep FK checks enabled. |
| Q8 | 8 | Four columns firstName, lastName, fullName, DOB for firstName Austin; use CONCAT; actual execution time | Space between names; query and actual duration preserved before creating the index. |
| Q9 | 8 | Regular, nonunique index on users.firstName | Named lab index; `Non_unique=1`; inspect existing indexes, preserve unrelated ones. |
| Q10 | 8 | Identical Q8 SELECT and measured execution time after index | Same SQL and comparison conditions. No invented faster result, altered predicate or forced index. |
| Q11 | 8 | Drop the index created in Q9 | Drop by that index's name; confirm absent and firstName column still present. |
| Q12 | 8 | Four columns userId, firstName, lastName, dob; names with at least two leading letters and suffix ing; actual count | Resolve character-versus-letter semantics below; complete result count, not a client display cap. |

## Two wording issues requiring care

### State update numbering

The pasted LMS note says question 10 should update all destinationState rows, with FL as its example. The attached worksheet puts that operation in Q6; Q10 repeats the timed Q8 SELECT. Likely explanation: stale numbering, but this is an INFERENCE. Practical approach: perform the required all-row UPDATE in Q6 and still answer the timed query in Q10. Do not overwrite Q10 with unrelated SQL. Keep a private annotation tying the LMS note to Q6. Clarify with the instructor only if an updated worksheet conflicts substantively.

Use straight SQL quotes: `UPDATE orders SET destinationState = 'FL';`, only after confirming `FL` exists. This broad update is explicitly requested for the lab database. Do not add a filter limiting it to the lab user's order. If safe-update mode blocks it, handle that specific error with a temporary session-scoped setting, preserving/restoring the previous value; never change global settings or disable FK checks.

### Q12 letters versus characters

`LIKE '__%ing'` means at least two characters before the suffix, because each underscore matches one character and percent matches zero or more. It does not enforce letters. It matches `Going` and `Spring`, but excludes `King`, `Bing`, `Sing`, `ring`, and `ing`; it also matches a non-name such as `12ing`.

Candidate likely introductory-course intent: `WHERE lastName LIKE '__%ing'`. Strict literal interpretation: `WHERE lastName REGEXP '^[[:alpha:]]{2}.*ing$'`. The latter requires two leading alphabetic characters; it does not unnecessarily require every middle character to be alphabetic. Case/accent and regex behavior must be checked against the actual server version and collation.

Compare both on the actual data and inspect only mismatches. If results agree, record the agreement and use the course-taught approach. If they differ, resolve the wording before selecting the final predicate and count. Do not silently call underscores letters or invent the returned count.

## Practical execution sequence

1. In the existing Workbench connection, run the minimal read-only preflight below. Do not import again or execute historical Lab 1 commands.
2. Export the actual pre-change database for Q0. Reverse engineer the selected database via Database → Reverse Engineer. Open/arrange the EER diagram, save the working model locally, then File → Export → PDF. Inspect every PDF page; do not reuse the instructor's sample PDF as a newly generated diagram. [M1, M2]
3. Build Q2 from the actual complete users definition, including all required lookup values. Check whether `yyyyy` already exists; inspect rather than duplicate or replace it.
4. Execute Q2/Q3 and verify the new user, order and two items. For Q3, the second statement can be `SELECT LAST_INSERT_ID() AS orderId;`; use the returned order ID literally in both subsequent INSERTs. This preserves four statements. Alternatively capture a session variable in that second statement and document its observed value separately. Do not call LAST_INSERT_ID() afresh in each item insert: an auto-increment item row may change it. Never use MAX(orderId). [M3]
5. Run Q4/Q5 and capture exact columns and complete results. Keep diagnostic counts outside the submitted answer statements.
6. Finish pending DML explicitly before Q6/Q7 schema changes. ALTER TABLE, CREATE INDEX and DROP INDEX cause implicit commits; one outer transaction cannot make the whole lab reversible. [M4]
7. Verify Q6 all-row state population and Q7 FK through metadata and zero unmatched records. Record actual state abbreviation, constraint name and pre/post row totals. [M5]
8. Run Q8 and preserve measured duration. Create Q9 index, run identical Q10, then drop only that index in Q11. Inspect EXPLAIN separately if timing is surprising. Indexes can help but do not guarantee a faster single measurement; existing indexes, caching, selectivity and measurement resolution matter. Do not cherry-pick or fabricate times. If necessary, record equal repeated trials in each state and summarize honestly. [M6]
9. Run chosen Q12 and a separate COUNT(*) with precisely the same predicate. Set Workbench to retrieve all rows for required all-row results. Keep the setting identical for Q8/Q10. [M7]
10. Fill the original worksheet copy with Daniel Dulsky, exact successful SQL and real numeric observations. Open the final `.doc` and EER PDF to check layout, completeness and readability. Submit only the completed Word worksheet and unzipped EER PDF. No naming convention is stated in the current source; do not invent one as an instructor requirement. The database backup, raw logs and model file are local working evidence; these research notes are repository documentation, not submission files.

## Minimal next read-only step

Run in MySQL Workbench SQL editor, with the intended lab schema selected. `example1512O` is historical, not automatically the current target. This block makes no data changes; stop if DATABASE() is NULL or wrong. Do not send passwords or raw personal rows.

```sql
SELECT DATABASE() AS selected_schema, VERSION() AS mysql_version,
       @@SESSION.autocommit AS autocommit_mode,
       @@SESSION.sql_safe_updates AS safe_updates,
       @@SESSION.foreign_key_checks AS foreign_key_checks;
SHOW CREATE TABLE users;
SHOW CREATE TABLE orders;
SHOW CREATE TABLE orderItem;
SHOW CREATE TABLE item;
SHOW CREATE TABLE state;
SHOW INDEX FROM users;
SHOW TRIGGERS WHERE `Table` = 'users';
SELECT COUNT(*) AS existing_lab_user FROM users WHERE userid = 'yyyyy';
SELECT COUNT(*) AS valid_fl_state FROM state WHERE state = 'FL';
```

Exact table spelling comes from the worksheet and must match the current schema. If a table is missing, use SHOW TABLES to resolve it; do not create an invented replacement. The live definitions are the missing prerequisite for a trustworthy complete Q2/Q3 script.

## Verification status and measures

- Requirement coverage: 13/13 numbered items (Q0–Q12) mapped; not a runtime success rate.
- Graded items executed in this review: 0/12. Actual timing and Q12 row count: UNKNOWN.
- First-attempt correctness, reliability, runtime efficiency and improvement: NOT MEASURED; no 80% reliability claim.
- For the next run, record first-attempt rubric checks passed / attempted, failed SQL statements / attempted, and elapsed hands-on time. Keep SQL execution success separate from requirement compliance. Compare only against a genuinely observed baseline.
- Code review: query designs researched; full schema-specific INSERTs pending. Pattern review: exact literals/counts/columns and ambiguity checks mapped. Preservation review: original attachment unchanged; no live database mutation performed. Overall execution readiness remains BLOCKED on live schema evidence.

## Official research references

Checked November 30, 2026. MySQL 8.0 documentation supports the concepts, but the installed version must be observed before applying version-specific syntax.

- M1 [Workbench reverse engineering](https://dev.mysql.com/doc/workbench/en/wb-reverse-engineer-live.html)
- M2 [Workbench modeling menus and PDF export](https://dev.mysql.com/doc/workbench/en/wb-data-modeling-menus.html)
- M3 [LAST_INSERT_ID and ROW_COUNT](https://dev.mysql.com/doc/refman/8.0/en/information-functions.html)
- M4 [Statements causing implicit commits](https://dev.mysql.com/doc/refman/8.0/en/implicit-commit.html)
- M5 [Foreign key requirements](https://dev.mysql.com/doc/refman/8.0/en/create-table-foreign-keys.html)
- M6 [How MySQL uses indexes](https://dev.mysql.com/doc/refman/8.0/en/mysql-indexes.html)
- M7 [Workbench SQL toolbar and row limits](https://dev.mysql.com/doc/workbench/en/wb-sql-editor-toolbar.html)
- M8 [LIKE pattern semantics](https://dev.mysql.com/doc/refman/8.0/en/string-comparison-functions.html)
- M9 [Pattern matching and regular expressions](https://dev.mysql.com/doc/refman/8.4/en/pattern-matching.html)
- M10 [JOIN semantics](https://dev.mysql.com/doc/refman/8.0/en/join.html)
- M11 [CONCAT](https://dev.mysql.com/doc/refman/8.0/en/string-functions.html)
- M12 [CREATE INDEX](https://dev.mysql.com/doc/refman/8.0/en/create-index.html) and [DROP INDEX](https://dev.mysql.com/doc/refman/8.0/en/drop-index.html)

No message was sent to the instructor and no LMS submission was attempted.

## Owner-directed repository storage

The owner subsequently explicitly requested both analysis Markdown files be stored in this repository. This version records that direction and omits private download links. It does not authorize publishing database dumps, credentials or raw student data. The current cloud desktop has no MySQL Workbench installation or connection to the historical Windows lab database; execution requires the existing Windows Workbench session and its returned evidence.


---

## 2026-11-30 — Lab 2 execution closeout and next-AI handoff (supersedes preparation-only statuses)

**Status:** Workbench Q2–Q12 execution evidenced by operator-supplied Action Output/result screenshots, with two recovered execution errors. Completed legacy Word artifact inspected. Q0 backup and Q1 PDF still require artifact confirmation; submission and grade UNKNOWN. No repeat lab execution authorized. Times below are local EST (screenshots); exact current server version and workstation hostname were not recorded. The assistant is a coordinator, not a direct Windows/MySQL executor.

### 5Ws

| W | Record |
|---|---|
| Who | Student/operator ran MySQL Workbench on Windows; AI coordinator interpreted the instructor requirements, prepared bounded SQL and checked returned runtime evidence. Instructor/rubric is the acceptance authority, not the AI. |
| What | IDB Activity 1.4 / Lab 2: backup, EER modeling, relational CRUD/joins, whole-table state update, referential integrity, indexing/timing, and suffix-pattern selection; prepare original-format Word and EER PDF. |
| When | November 30, 2026; due 23:59 EST per supplied LMS text. Workbench action sequence observed roughly 20:05–20:27 EST; export/submission times not verified. |
| Where | Repository AscendenceAgent, Quasar-derived FSO-assignment, FSO/Lab2. Local MySQL Workbench connection labeled Local instance MySQL80; selected lab schema example1512o. The operator reported a fresh workstation and restored the previous lab backup; do not infer it is the historical Quasar host. |
| Why | Satisfy current academic requirements while preserving the prior database checkpoint and correcting the earlier exact-literal failure; retain evidence and reusable process improvements for later assignments. |

### Observed runtime and requirement coverage

Evidence labels: SCREEN_OBSERVED = operator-supplied screenshot or pasted grid inspected; ARTIFACT_INSPECTED = local document bytes/text inspected; USER_REPORTED = operator report; UNKNOWN = not independently established. An Action Output success is not automatically a complete rubric pass.

| Item | Result and evidence | Remaining qualification |
|---|---|---|
| Q0 | Private pre-change SQL dump required; document asserts created. | Actual export completion, file bytes and restore not observed. A new post-change export does not retroactively establish Q0. |
| Q1 | Workbench model/EER tabs visible; earlier conversation reports diagram/PDF exported. | Actual PDF existence, content, readability and submission not independently checked. |
| Q2 | SCREEN_OBSERVED: one INSERT affected; lookup for exact lowercase required lab ID returned one row. ARTIFACT_INSPECTED: final answer lists 11 explicit writable fields, excluding created. | Full live column-by-column result and generated created timestamp unavailable in this closeout; no claim of exact value or independent full-field verification. |
| Q3 | SCREEN_OBSERVED: generated IDs 21275 and 21276; duplicate execution produced two orders with two items each. Recovery deleted two child rows and one duplicate parent (21276); final join returned retained order 21275 with item IDs 1,2, quantity 1 each, under required lab user. | Four original answer statements preserved in Word, not recovery deletes. Earlier zero-order preflight plus removal and final join support one retained order. No replay. |
| Q4 | SCREEN_OBSERVED: seven-column four-table INNER JOIN returned 77,719 rows after client limit removed. | Repeated reads consistent; no result-row data published. |
| Q5 | SCREEN_OBSERVED: four-column LEFT JOIN anti-join returned 157,351 rows, with NULL order IDs in displayed sample. | Full result set not copied to Git. |
| Q6 | SCREEN_OBSERVED: target column previously absent; FL exists; 19,055 matched and changed by UPDATE. Session safe-updates initially 1, temporarily set 0 then restored to 1; COMMIT success. Both state columns VARCHAR(2), latin1_swedish_ci, referenced state is PRI. | Aggregate total/count result tab not shown; UPDATE matched/changed count observed. Worksheet two statements exclude execution scaffolding. |
| Q7 | SCREEN_OBSERVED: ALTER TABLE add FK succeeded, 19,055 records, 0 duplicates/warnings; metadata query returned one matching row. | Exact metadata cell values not shown; successful constraint DDL observed. |
| Q8 | SCREEN_OBSERVED: 260 rows; execution 0.062 s, fetch 0.000 s; no firstName index in five existing indexes. | One observed baseline, not a controlled benchmark. |
| Q9 | SCREEN_OBSERVED: CREATE INDEX succeeded (8.875 s); index idx_users_firstName, Non_unique=1, BTREE, visible, firstName. | Repeat CREATE rejected with 1061, not a second index. |
| Q10 | SCREEN_OBSERVED: identical SELECT returned 260 rows; displayed execution/fetch 0.000/0.000 s. | Below display precision, not literal zero; no exact speedup, percent, or generalized performance claim. |
| Q11 | SCREEN_OBSERVED: DROP INDEX successful, no warnings; targeted SHOW INDEX result grid empty. | Temporary index removed; existing unrelated indexes not targeted; full post-index inventory not recaptured. |
| Q12 | SCREEN_OBSERVED: 1,800 rows returned with no client limit; alphabetic regex chosen for literal letters requirement. | Separate COUNT result grid not shown; LIKE-vs-REGEXP equivalence not tested. Final Word records 1,800, consistent with observed Action Output. |

### Execution errors and process refinement

| Event | Evidence and resolution | Preventive control |
|---|---|---|
| Lab 1 literal mismatch | Earlier source/drafts proved substitution; reported -3. Lab 2 document and lookup preserve required lowercase literal. | Extract exact requirement atoms, check both answer and live state, never personalize fixed identifiers. |
| Lab 2 Q3 replay | Action Output and four-row join proved two identical newly created orders. Scoped child-first cleanup retained first order; two rows verified. Root cause of repeated invocation not established. | Explicit one-click instructions alone were insufficient. Before each mutating batch check actual state; use one selected statement/batch and wait for completion, stop on error; if uncertain do read-only postcondition checks, never blindly retry. Prefer transaction + bounded verified DML when possible. |
| Client row cap | Q4/Q5 initially returned 1,000 each; toolbar changed to Don't Limit; counts 77,719 and 157,351. | Check result-limit configuration before ALL-row queries and keep it consistent for comparisons; distinguish client cap from SQL correctness. |
| Q9 replay / 1061 | First CREATE succeeded; next attempt rejected duplicate key name, original index preserved. Q10 measured after first successful CREATE. | Separate writes from verification; inspect index existence before retry, drop only the lab-created index after capturing timing. |
| Evidence gaps in completion statement | Final worksheet states Q0 dump and Q1 export done; this review has not inspected either file. Earlier AI declared 100% questions addressed, not 100% verified or awarded. | Treat submission-ready as a separate gate; correct unsupported assertions if export/PDF not actually completed, and retain receipts. |
| Initial repo lookup | AscendenceAgent007 academic archive was mistakenly inspected before exact Quasar context recovered. Correct active branch is AscendenceAgent/FSO-assignment. | Resolve repository and branch first, verify live refs and preserve separation; no cross-repo merge. |

### Key insights / next iteration

- Pattern fidelity, SQL validity and preservation are independent tests. Exact literal and four-statement Q3 were preserved in the document; successful execution alone would not have caught the duplicate.
- Postcondition-first recovery prevents replay. Read-only queries may be repeated; DML/DDL may not be blindly replayed. Capture generated ID once within the same session; the historical ID is evidence, not a constant for new assignments.
- Whole-table UPDATE is legitimate only within this explicitly authorized lab scope; validate state lookup, compatible columns/collation and referenced key, restore session setting, commit. Do not globally disable safeguards or FK checks.
- Timing: matching 260-row output and reduced displayed duration support this specific observation. The 0.000 s display does not establish an exact duration, speedup ratio, controlled repeatability or general benchmark.
- Keep diagnostic SQL, corrections and safety settings outside the graded answer count. Preserve original source and past checkpoint; final worksheet should correspond to retained state, not duplicate attempt.
- Q12 used an alphabetic regex rather than wildcard-only LIKE; exact match count observed, but pedagogical preference and alternative predicate equivalence are unverified. Do not manufacture agreement.
- Measurement: 13/13 numbered requirements mapped; Q2–Q12 have SQL execution evidence (11/12 graded questions, not full rubric verification). Q3 and Q9 replay failures explicitly recorded; Q4/Q5 client truncation corrected. No unbiased first-attempt rate, comparative efficiency study, or >=80% demonstrated general reliability established.

### Artifact and completion boundary

Local legacy Word document named Dulsky_IDBLab2_Completed.doc (23,040 bytes; SHA-256 cca9b20b3bed2d613136f3b32bf83729941cd6e9de6f97a4c51aeb23ec1ad9af) inspected using file signature and text extraction in this closeout. All numbered prompts and answer sections present; Q2 exact literal, Q3 four statements/retained ID, Q6 two statements, Q8/Q10 identical SELECT/times, Q12 count match the observed evidence within stated limits. Prior assistant reported visual inspection; not repeated here. The file itself, raw database records, password values, instructor worksheet, PDF, SQL exports and private attachment links are excluded from this public branch.

Only the completed Word worksheet and unzipped EER PDF are submitted to LMS. Keep the Lab 1 backup unchanged. If not already done, create a separate actual post-Lab-2 self-contained SQL dump (suggested name Dulsky_IDBLab2_Final.sql) with structure/data, schema and needed routines/triggers per available settings; verify export success and file size, optionally test restore in isolation, never overwrite working database. Confirm original pre-change backup separately. No dump is submitted for Lab 2.

**Next AI/operator:** Do not restart Lab 2, recreate the order, recreate the FK or recreate the dropped index. Check the EER PDF and actual backup files; reconcile document claims if Q0/Q1 are not done, then student reviews and submits only the two required files and records receipt/feedback. For the next lab, inspect actual restored database/schema first; previous observed numbers are not expected constants. No LMS upload, backup completion, restore validation or grade has been verified by this closeout.

See the companion [ADR](ADR_IDB_Lab2_Requirement_Fidelity.md) for the updated execution decision. This dated entry supersedes the preparation-only status above without deleting historical evidence.


## 2026-11-30 — independent closeout audit

Operator-provided Workbench screenshot, Action Output rows 83–88 (local 20:39:50–51): SHOW COLUMNS FROM users returned 12 rows; case-sensitive required-ID lookup returned one row; predicate comparison query executed successfully and returned one aggregate row (values not visible); final aggregate grid explicitly shows 19,055 total orders and 19,055 updated orders with the required state. Q6 full-table population is now independently confirmed. This supersedes the earlier Q6 qualification.

Final Word Q2 was re-read: 11 explicitly supplied columns, excluding created. Combined with 12 live columns and one exact-ID row, this is strong evidence; the actual full column names and created timestamp/non-null status have not been seen in the current screenshot, so complete name-by-name and value verification is open. Do not claim a verified timestamp from the row count. Q12 remains 1,800 observed regex matches; the comparison result cells are not visible. Equal counts alone would not establish identical membership unless set difference is also checked. Q0 backup, Q1 PDF inspection, post-change export, submission and grade remain unverified. Word assertions about Q0/Q1 require actual artifact confirmation or correction. No SQL mutations authorized or performed in this audit. No guaranteed score or statistical probability is established.

Canonical reusable MySQL operating rules: [ADR-0003](../../docs/adr/0003-mysql-execution-and-verification.md). This case file remains the single location for detailed Lab 2 observations and 5Ws. Next: inspect the existing local backup/PDF and complete narrow read-only Q2/Q12 verification; no replay of lab writes.


## 2026-12-02 — grading outcome

Owner reports full credit (100%) on Lab 2. Evidence class USER_REPORTED; original LMS grade receipt not independently inspected. This supersedes the prior grade-unknown status only. It supports the case-specific effectiveness of exact requirement preservation, runtime checks and deliverable review; it does not erase the recovered execution failures, prove first-attempt accuracy, verify backup/restore, or establish a general reliability rate. Carry forward the controls in [MySQL ADR-0003](../../docs/adr/0003-mysql-execution-and-verification.md) and [format ADR-0004](../../docs/adr/0004-document-format-preservation.md). No replay or retroactive changes to graded files.
