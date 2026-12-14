# IDB Lab 6 — execution evidence and closeout

**Checkpoint:** 2026-12-13 (EST) | **Activity:** 3.5, Week 3 | **Due:** 2026-12-14 23:59 EST | **Course weight:** 10% | **Status:** Graded 95/100 (owner-supplied LMS feedback, December 14); Q5 return-interface defect; historical execution evidence preserved.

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
| Q5 | Procedure displayed five fields in a result set; independent counts 1, 7, 1 matched | Numeric sample passed; required OUT-parameter interface failed (instructor feedback) |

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

**Historical delivery:** private completed worksheet prepared; subsequent submission and grade are recorded below. No database dump required. GET GPT and unrelated projects remain untouched.

## 2026-12-14 — actual instructor feedback and originating-cause analysis

Owner supplied LMS completion timestamp December 13, 2026 at 21:11 EST, final file IDBLab6_Completed.doc (displayed 17 KB), overall grade 95/100. LMS lists each of five rubric rows as 100/Exemplary, but instructor explicitly deducted five points for Q5: “need out parameters, your stored procedure will display but won’t return (-5)”. Preserve that discrepancy rather than rewriting the displayed rubric. Prior predicted grade 100/100; absolute prediction error 5 percentage points. Course contribution 9.5/10 points (0.5 course percentage point lost).

Reexamined actual original worksheet and submitted document through the private source retrieval tool: Q5 asks for one user ID input and five returned values; submitted routine declares only one IN parameter and emits a SELECT result set. The numerical results and independent aggregate comparisons were correct for the tested user. The instructor's required mechanism was five OUT parameters, with SELECT ... INTO or equivalent assignment and caller-visible values. A SELECT result set is a legitimate MySQL procedure output, but it does not satisfy this specified OUT interface. The worksheet did not explicitly spell out OUT; the ambiguity should have been resolved before execution. The originating verification defect was accepting value equivalence as interface equivalence. The prior sample test could not detect the missing OUT contract.

**Corrective design (not executed):** one IN user ID, five OUT parameters for full name (VARCHAR sized for concatenated names), occupation (VARCHAR matching column), and three counts (BIGINT). Keep existing independent counts and joins; assign the five selected expressions into the five OUT parameters. Inspect INFORMATION_SCHEMA.PARAMETERS for ordinal position, name, mode and data type; then CALL with caller variables and separately SELECT those variables to verify caller-visible values against independent reference queries. Include representative existing/zero-related-record cases when feasible; explicitly define missing-user behavior. No DROP, replacement, replay, resubmission or database mutation authorized. MySQL references: https://dev.mysql.com/doc/refman/8.4/en/create-procedure.html and https://dev.mysql.com/doc/refman/8.4/en/call.html.

**Transferable lesson:** recognition of the desired result is not reconstruction of the required mechanism. Test the complete input → processing → output interface → consuming caller, independently of displayed values. Update existing ADR-0003 rather than adding another workflow. This is one observed defect and corrective design, not evidence that the new gate has already been validated on future assignments.
