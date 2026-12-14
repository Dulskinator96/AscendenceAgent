# ADR-0004 — Document formatting and template preservation

- Date: 2026-11-30 (operator local date)
- Status: ACTIVE branch-local decision; enforcement is procedural, not an automated validator.
- Scope: all instructor-supplied documents and derived academic deliverables in FSO-assignment, including future labs.
- Authority: owner explicitly requires consistent formatting and no unsolicited changes to source documents. Current explicit instructor formatting requirements take precedence.
- Related: [MySQL ADR-0003](0003-mysql-execution-and-verification.md), [FSO coordination](../../FSO/FSO-COORDINATION.md).

## Context

Correct answers alone do not establish deliverable fidelity. Reconstructing a worksheet can change its typography, spacing, pagination, answer regions or native file format. Prior Lab 1 evidence records a difference between source and draft presentation; no formatting-specific grade deduction has been established. The owner now requires template preservation as an independent acceptance gate.

## Decision — source formatting is immutable by default

1. Preserve the instructor's original file unchanged. Record source identity, native format, and, where practical, hash and page count. Work only on a separate copy of that exact source version. Do not rebuild the worksheet from extracted text or a generic template when the original is available.
2. Edit only designated answer areas, student-name field, and other fields explicitly required by the instructor. Preserve original question wording, numbering, order, headers/footers, existing tables/answer boxes, graphics, fonts, sizes, weights, colors, styles, paragraph spacing, alignment, indentation, tabs, margins, page size/orientation, section structure and existing page breaks. Never globally normalize or redesign the document. Do not add title pages, commentary, answer summaries, decorative styles or evidence appendices unless required.
3. Match adjacent source formatting when inserting answers. Preserve SQL literal text, straight quotes, indentation necessary for readability, and exact requested statement counts. Use existing answer space and local styles; never shrink fonts or change global layout to force a fit. If additional answer length necessarily changes natural pagination, preserve original layout settings and explain the deviation; seek owner approval before intentional changes to source formatting, structure or page breaks. Never silently clip an answer or allow overlap.
4. Retain the required native file type. A genuine legacy .doc is not a renamed .docx. Use a compatible native editing/save workflow; if conversion is unavoidable, treat it as a risk, preserve the source, round-trip and independently inspect the actual final format. If fidelity cannot be verified or a compatible editor is unavailable, report the blocker rather than claiming preservation. Use a separate output filename; do not overwrite the original. Deliver the corrected final artifact under its normal assignment submission filename (for example, IDBLab6_Completed.doc); do not append formatting, correction, review, or revision labels solely because QA was performed. Keep intermediate names and QA evidence internal; preserve any explicit instructor filename requirement.
5. Review content and formatting independently. Before editing, inspect all original pages and, where feasible, capture local renderings and structural settings. After editing, reopen the actual final file, inspect/render every page in a compatible application, compare source and final unchanged regions, and verify exact prompts and complete answers. Compare styles, layout settings, tables, section/page breaks and file type as applicable. A change in natural pagination due only to necessary answer content is not automatically a template failure; document it separately. A valid file signature, page count, or extracted text alone is not proof of visual fidelity.
6. Acceptance requires independent CONTENT, FORMAT, and PRESERVATION results. All required answers must be present and readable; source prompts and layout outside authorized edits must remain unchanged, or explicitly approved exceptions must be recorded. Mark each gate VERIFIED, UNVERIFIED, or FAILED based on actual evidence. No blanket 100% claim based on rendering alone. If a formatting regression is detected, correct the working copy and repeat inspection before recommending submission.
7. Keep the original and working artifacts private; repository records contain only public-safe findings, tool limitations, approved exceptions and verification status. Do not publish course templates or student records. Do not modify previously submitted documents retroactively without explicit owner authorization.

## Consolidation

This is the single canonical document-formatting ADR for this branch. MySQL ADR-0003 links here for its deliverable gate. Coordination routes future agents here; lab-specific evidence belongs in each existing lab record. No duplicate formatting policies, new branches, or changes to other repositories. This decision does not grant additional permissions, begin Lab 3, or authorize any academic execution.

## Acceptance evidence for future work

Record source file identity, target native format, authorized edit regions, source/final comparison result, any approved or unavoidable layout deviation, and actual final-file inspection status. Document whether the original remained unchanged. A missing original, unsupported editor, or missing comparison evidence leaves the formatting gate open. No automated enforcement, grade improvement or reliability rate has been demonstrated by writing this ADR.
