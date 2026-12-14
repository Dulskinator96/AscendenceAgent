# IDB Lab 6 — execution evidence and closeout

**Checkpoint:** 2026-12-13 (EST) | **Activity:** 3.5, Week 3 | **Due:** 2026-12-14 23:59 EST | **Course weight:** 10% | **Status:** SQL execution evidenced; final private worksheet prepared; LMS submission and grade unverified.

## 5 Ws

- Who: student/operator ran the SQL in MySQL Workbench; GPT prepared and examined SQL, correlated the returned results, and prepared the private submission.
- What: five equally weighted requirements covering aggregate retrieval, dependency-ordered deletion, two functions and a stored procedure.
- Where: existing MySQL schema `example1512o`; documentation remains scoped to FSO-assignment.
- When: December 13, 2026, execution evidence from 20:58–21:00 EST for Q1–Q2, followed by routine tests in the same session.
- Why: demonstrate assignment-specific functionality and preserve the instructor's exact template and prior lab state outside authorized changes.

## Execution evidence

Evidence is owner-supplied Workbench Action Output and result grids in the authorized conversation, not direct database access by the documenting AI.

| Question | Observed result | Assessment |
|---|---|---|
| Q1 | 12 fuel-type groups, descending average highway MPG; execution 0.281 s | Required query executed; observed output matches requested grouping and ordering |
| Q2 | 31,368 starting vehicles; 90,867 dependent records deleted (15.375 s); 11,605 four-cylinder vehicles deleted (1.265 s); 19,763 vehicles remain and zero four-cylinder vehicles remain; expected and actual counts match; COMMIT succeeded at 21:00:33 | Required deletion order and transaction completion evidenced |
| Q3 | Lab 5 stock column confirmed as INT; 48 items tested, 48 matches, zero failures | Function matches stock values on all tested existing items |
| Q4 | Five existing orders tested, all five computed totals exactly matched reference aggregates | Function passes supplied sample; exhaustive order coverage not established |
| Q5 | Procedure returned five required fields; independent counts 1, 7, 1 matched procedure result | Pass for one existing user; wider edge cases untested |

**Rubric:** all five questions have execution evidence (100% requirement coverage, not an instructor grade). Q2 post-commit queries executed; their separate result grids were not supplied. Counts alone are not byte-level proof that all unrelated records were preserved. No further deletion or routine recreation authorized.

## Engineering insights

- Use live column definitions and actual foreign-key relationships before mutations. A referenced vehicle requires dependent records to be deleted first; use the requested IN predicate. Preview expected counts, preserve session safe-update setting, verify counts before committing, and never replay a completed deletion.
- Use the existing Lab 5 schema rather than guessing column names or recreating stock data.
- Match routine parameter and return types to real columns; qualify identifiers and use distinct parameter names. Use exact decimal arithmetic for order totals.
- Count independent one-to-many relationships separately to avoid cross-product inflation. Test the procedure against independent aggregates.
- Distinguish exhaustive existing-item tests from sampled order and user tests. Neither is a general reliability estimate or a grade.

## Private deliverable and formatting

Canonical policy: [ADR-0004](../../docs/adr/0004-document-format-preservation.md). Source: original instructor-supplied two-page legacy Word worksheet, retained separately. Final private artifact: `IDBLab6_Completed.doc` (genuine legacy DOC, not renamed DOCX). Source SHA-256: `1a895a9802f4d0299c3af29d25ddcde4e27c27064531933fff505d2c74ab8594`; final SHA-256: `4c4eec05923f3f43357bdd990755c79e1b03edec940aa45612e8572eda4fb31b`. Final name standardized without editing content; copy hash matched the inspected corrected artifact.

Prior document review reported original prompts, Cambria 12-point formatting, five answer boxes, margins, and natural two-page layout retained in the corrected deliverable. The actual legacy file was reopened and rendered with LibreOffice in that review; Microsoft Word-specific rendering and exact pixel-level unchanged-region equality were not established. Only authorized answer/name content and necessary natural answer-box expansion are intended. No diagnostic SQL or QA commentary belongs in the submission. Keep intermediate revisions, source worksheet, answers and personal data private.

**Next:** student reviews and submits the private completed worksheet through FSO. Preserve receipt and later instructor feedback separately. No database dump required by the supplied worksheet; no submission or grade claimed. GET GPT and unrelated projects remain untouched.
