# IDB Lab 3 — intake and continuity checkpoint

- Status: **QUEUED / NOT STARTED — owner-directed hold.**
- Source: owner-supplied LMS overview and rubric, received 2026-11-30. No direct LMS access or independent instructor confirmation.
- Course: COD3622-O, C202612, Section 01; Week 2 (30%); Activity 2.2.
- Due: Wednesday, 2026-12-02 at 11:59 PM EST.
- Assignment weight: 10% of course grade.
- Worksheet: IDBLab3.doc, listed as 39 KB in LMS. Actual file not located in the current file search; contents, version and exact deliverables unverified.
- No research, SQL generation, execution, worksheet completion, upload or database mutation authorized at this checkpoint.

## 5Ws

| W | Intake |
|---|---|
| Who | Student/operator controls the local database and submission; instructor/rubric controls acceptance; AI will coordinate only after explicit activation. |
| What | Lab 3: aggregate functions including GROUP BY, relational database normalization, and INSERT INTO ... SELECT FROM statements. |
| When | Due December 2 at 23:59 EST; held until owner explicitly resumes. |
| Where | Full Sail COD3622-O; this Quasar-derived FSO-assignment branch; actual local MySQL target must be confirmed on resumption. |
| Why | Establish the next assignment's starting point, maintain continuity, and avoid speculative work or repeating prior mistakes. |

## Scope and effort

LMS estimate: 2–3 hours; research 0.5 hr, prep 0.15 hr (9 minutes), work 1.5 hr. Listed components sum to 2.15 hr (2 hours 9 minutes). Instructor advises contacting instructor or lab specialist if substantially exceeding the estimate. These are source estimates, not a promise of completion time.

Ten graded questions, each worth 10% of the lab rubric. Full correctness is the exemplary criterion; minor/serious errors affect rubric bands. The actual ten question prompts are not available, so all ten remain NOT STARTED / REQUIREMENTS UNKNOWN. Do not infer question-specific requirements from the listed objectives or from prior labs.

## Continuity and key insights

- Canonical operating rules: [MySQL execution and independent acceptance ADR-0003](../../docs/adr/0003-mysql-execution-and-verification.md). Do not create another generic MySQL ADR for this lab.
- Prior case: [Lab 2 evidence](../Lab2/IDB_Lab2_Key_Insights.md) and [case ADR](../Lab2/ADR_IDB_Lab2_Requirement_Fidelity.md). Prior successful SQL and recovery history are useful evidence, not reusable answer constants or proof of the present machine state.
- Lab 1 demonstrated that valid SQL can violate an exact required literal. Lab 2 exposed duplicate execution, client result caps, and evidence gaps. Preserve the actual source constraints and separate Code, Pattern and Preservation gates.
- Lab 2 used the example schema; verify whether Lab 3 requires it or a different schema before operating. Preserve earlier backups and unrelated data. Do not assume a post-Lab-2 backup exists or restore over a working schema.
- Objectives are scope signals only: aggregation, normalization, and set-based insert-select. No assumptions yet about keys, normal forms, grouping columns, row counts, required tables, or file formats.
- The LMS provides an upload interface; it does not establish which files must be submitted. Do not carry forward Lab 1 or Lab 2 submission rules without the actual Lab 3 worksheet.

## Activation / next AI

When the owner explicitly says to start Lab 3, first obtain and inspect the original IDBLab3.doc and applicable current instructor instructions; confirm the actual deliverables and map each question against the source. Then follow ADR-0003 and inspect the relevant live schema before any writes. No execution is authorized by reading this record. Do not mark completed or submit without evidence.

**Current checkpoint:** intake recorded only. Research, preparation, execution, deliverable production, verification and submission remain NOT STARTED. Record subsequent case-specific findings and 5Ws here, with dated evidence, rather than scattering new logs. Next course activity shown: 2.4 — Second Normalization and Sub-Queries (not part of this lab intake).


## Source received — intake addendum (owner hold remains in effect)

Original worksheet IDBLab3.doc received and read (3 pages, 39,424 bytes, SHA-256 f61231d884a63390d759b14a4860ae701b94cf41ea57dc074aa0aba024d97b71). This supersedes only the earlier missing-source and unknown-deliverable statements. Original stays private and unchanged; no worksheet binary or verbatim course text is published.

All ten numbered prompts are now available in the authorized worksheet. Scope in brief: Q1–Q2 baseline vehicle selection and grouped aggregation; Q3–Q5 four lookup tables, distinct population and unique name indexes; Q6–Q8 bridge-table structure, source indexes and joined population; Q9–Q10 normalized and source-based retrieval, with record-count comparison to Q1. Submission instruction: fill in the name and upload the completed original-format document. No SQL dump or diagram submission is specified in this worksheet; local preservation remains governed by ADR-0003.

On activation, re-read the actual worksheet for exact identifiers, projections, constraints, counts and any ambiguous aggregate wording; the synopsis is not an answer specification. All ten questions remain NOT STARTED. No solution design, technical research, SQL, schema inspection, database changes or assignment execution performed. Await explicit owner instruction to start.


## 2026-12-02 — activation / baseline gate

Owner explicitly directs continuation into Lab 3 following reported full credit on Lab 2. Hold lifted for this assignment only. Actual worksheet received previously; use exact source rather than historical answers. Apply ADR-0003 and ADR-0004, preserving the native source template. Current status: ACTIVE, initial read-only target/baseline verification pending. First action: inspect selected schema, server version, SQL mode, vehicle definition, existing normalization tables and baseline vehicle count. Q1 uses the required six original columns in source order, sorted by vehicle ID; verify live fuel-type spelling and complete retrieval without client cap. Do not invent counts or execute schema writes yet. Q2 wording about model counts and grouping needs reconciliation against the instructor's required make/model grouping and HAVING before finalizing. For later stages inspect nulls, distinct values, type conversion and mapping completeness; compare Q1/Q9/Q10 counts and actual projected data independently, not just counts. No prior grade or historical row count is a reusable expected constant. Original file stays private; no submission or execution success established at activation.
