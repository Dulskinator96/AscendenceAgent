# IDB Day 8 — final exam study insights

**Status: STUDY / PREPARATION ONLY — no exam activation, SQL execution, import, answer generation, submission or grade.** Reviewed December 13, 2026 (EST). Source: privately supplied `final exam.pdf`, 25 PDF pages visually examined (including ending slide), SHA-256 `83aacce936088dee6dff791688cf71884138a0d20fd8572872861a5da51b67cb`. Slides carry March 2015 dates. Current LMS and instructor rules supersede this historical deck; verify actual calendar deadline, late policy and permitted assistance. Open-book does not itself establish permission to use AI during assessment. Do not upload original slides, exam questions, actual answers, raw database or student information to Git.

## Critical source-derived facts

| Topic | Study note | Slide |
|---|---|---|
| Course navigation | Activities 4.3 (discussion) and 4.4 (final); both reference IDB_Day8.pdf | 2–4 |
| Package | IDB_Final.zip contains final_weblog_SQL_DUMP.sql, final-weblog.txt, final-weblog-ERDiagram.pdf | 5 |
| Format and timing | Open-book; two days (Day 8 and following day), submit plain final-weblog.txt, not ZIP; no extensions or resubmission after grading according to slides | 6, 22 |
| Scope and scoring | Q1–5: 7 each (35); Q6–12: 8 each (56); Q13: 9; total 100 | 7, 19 |
| Answer requirements | Q1–5 execute table-building SQL and retain statements; Q6–13 execute SQL, include statements and explicitly enter result(s) within or beside supplied brackets | 8, 20 |
| Format penalty | Missing bracket answer in Q6–13 costs 3 points per question; eight omissions could cost 24 points (derived arithmetic) | 8, 20 |
| Database | Separate schema naming pattern dbsyymmf; latin1 charset, latin1_swedish_ci collation; select schema before executing dump | 10–13 |
| Import | Seven initial tables; only log_all and numbers1000 initially populated | 13–16 |
| Baseline | log_all: 5,946 rows; numbers1000: 10 rows (100 through 1000 by 100), not needed for exam | 15–16 |
| Relationships | Separate ER diagram identifies foreign-key relationships among tables/views; actual diagram not provided yet | 17–18 |
| IP conversion | INET_ATON(ip_client) used in an INSERT...SELECT DISTINCT hint; actual target columns and filters must come from source question and ER diagram | 21 |
| Late policy | Historical slide describes no deduction before 01:00 on Day 8+2 and 10-point deduction after that time; course ends Friday of week 4. Exact current dates/threshold boundary not verified. Aim for official deadline, not grace period. | 22 |

Initial tables: `log_all`, `log_areas`, `log_clients`, `log_hits`, `log_pages`, `log_referers` (spelling matters), `numbers1000`. The separate exam database must not overwrite the prior lab schema `example1512o`. Do not infer the concrete schema suffix from the example screenshot or current month without verifying the naming rule.

## Study priorities (derived from slides and prior labs, not a claim of actual exam questions)

1. Normalization: identify repeating attributes and candidate/primary keys, map source data to lookup entities and dependent rows, practice INSERT INTO ... SELECT DISTINCT; validate uniqueness before inserting.
2. ER diagrams: identify PK/FK pairs, cardinality and parent-before-child insertion order; prevent orphaned references; inspect real column definitions before writing joins.
3. IPv4 conversion: practice MySQL INET_ATON and INET_NTOA; IPv4 numeric range 0–4294967295 fits INT UNSIGNED, not signed INT; check invalid/NULL inputs, and do not assume all source IPs are valid. Example unrelated to exam data: INET_ATON('192.0.2.1') = 3221225985. DISTINCT applies to entire selected row, not automatically a single key; detect duplicate key values with differing attributes. This is general SQL study knowledge.
4. Query accuracy: rehearse WHERE/IN, joins, GROUP BY, HAVING, COUNT(*) versus COUNT(column) versus COUNT(DISTINCT column), AVG, SUM, ordering, subqueries and views from prior labs; not all are explicitly listed as exam topics in this deck.
5. Verify counts and grain before aggregation. Do not count multiplied rows after joining several one-to-many tables; use independent aggregation as appropriate. Check NULL behavior and ties where the actual question specifies them. A client preview limit is not total row count.
6. Preserve source and answer format: use a working copy of the original TXT; retain question numbers/order, bracket locations and filename. SQL and measured scalar/list results are separate obligations. Use plain text, no Word conversion, zip, QA labels or unrelated diagnostics in the submission.

## Readiness and self-check (study only)

- Explain why the final database is separate and why matching charset/collation matters.
- Practice on a disposable non-exam dataset: populate a dimension using distinct source values, insert dependent rows, then verify primary-key uniqueness, foreign-key integrity and counts.
- Explain how IP conversion works and check round-trip conversion on example addresses.
- Given a sample join, explain how to detect duplicated counts and choose the correct aggregate.
- Rehearse the verification workflow from [Lab 6](../Lab6/IDB_Lab6_Key_Insights.md), [MySQL ADR-0003](../../docs/adr/0003-mysql-execution-and-verification.md), and [format ADR-0004](../../docs/adr/0004-document-format-preservation.md). Do not replay destructive lab SQL.

When authorized by course policy and owner, inspect the actual package and current LMS requirements before any import or execution. Preserve original files; examine dump for USE/CREATE/DROP statements and target schema; confirm seven tables, two populated sources and stated baseline counts if the current package matches these slides. Discrepancies require examination, not force-fitting. The deck is orientation/setup guidance, not the actual 13-question exam or its full schema. Package, ERD, actual prompts, permitted AI use, precise calendar deadline and current late rules remain unverified.
