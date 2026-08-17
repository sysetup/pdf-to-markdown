# Requirements: Phase P10 Final Cleanup and Residue Eradication

Definition: Phase P10 is a post-P9 cleanup and perfection phase for the final
Markdown product. It runs only after the nine existing phases complete and the
product-facing package exists under `dist/{{BOOK_BASE}}/`.

Scope: define a final investigation and repair pass that searches the finished
Markdown product for unresolved extraction residue, Markdown-rendering defects,
navigation defects, source-index drift, table reconstruction errors, and similar
defects that commonly survive PDF-to-Markdown reconstruction. This document is
canonical phase source for integration into the assembled runtime prompt.

## Revision Note

This revision optimizes P10 as a strict post-P9 conformance and repair pass. P10
MUST NOT redefine, weaken, expand, or replace rules established by
`master-prompt.md`; it may only detect and repair final-product defects where the
product demonstrably failed to satisfy those established rules or source-visible
PDF evidence. Research-derived detectors are candidate-finding aids only, not new
product requirements.


## Phase Definition

- Phase ID: `P10`
- Phase name: `Final Cleanup, Residue Investigation, and Product Perfection`
- Trigger: after successful or partial P9 delivery, when
  `dist/{{BOOK_BASE}}/{{BOOK_BASE}}.md` exists.
- Primary goal: prove that no known or likely final-product residue remains, or
  produce an explicit repair plan and blocking findings for every unresolved
  defect.
- Output posture: source-faithful cleanup only. P10 MUST NOT invent content,
  rewrite prose for style, summarize source text, change technical meaning, or
  introduce product requirements that are absent from `master-prompt.md`.
- Authority posture: P10 is a corrective conformance pass. It repairs what P1-P9
  left wrong, incomplete, malformed, unsafe, or non-conformant under the existing
  master-prompt rules; it does not amend those rules.

## Required Inputs

- Final product Markdown: `dist/{{BOOK_BASE}}/{{BOOK_BASE}}.md`.
- Original source PDF when available.
- `master-prompt.md` or the canonical assembled prompt when available, especially
  requirements for deterministic anchors, breadcrumbs, page markers, source indexes,
  glossary reconstruction, and final packaging.
- P9 final validation findings, QA checklist, processing report, book manifest,
  diagram index, and artifact manifest.
- Any user-reported defect examples, including screenshots, marked table grids,
  line references, and source-page references.
- Optional illustrative error corpus under `errors-example/` for defect-pattern
  discovery.
- A PDF-leaf-to-source-page-label map when available, including Roman numerals,
  unnumbered leaves, appendix labels, suffix labels such as `110c`, and pages
  marked by the source as intentionally blank.

If the final Markdown is missing, P10 MUST block. If the PDF is missing, P10 MAY
run static Markdown checks but MUST mark PDF-confrontation checks as blocked. If
`master-prompt.md` is missing, P10 MAY run content and rendering checks but MUST
mark prompt-conformance checks for breadcrumbs, index construction, glossary
construction, and deterministic-anchor policy as blocked.


## User-Reported Regression Corpus

P10 MUST treat user-reported defects as a regression corpus, not as isolated one-off
repairs. The examples below are normative defect classes. File names, page numbers,
and line numbers such as `design-patterns.md`, `design-patterns.pdf`, line `4594`,
page `236`, `FACADE 193`, `194`, `109`, and `110c` are illustrative evidence from
real final-product failures and MUST be generalized to the current book.

| Real-world defect | Required P10 investigation | Required repair posture |
|---|---|---|
| Prose paragraphs contain extraction-only hard line breaks or hanging fragments. | Search the full Markdown for paragraph lines broken by PDF wrapping, including user-supplied line references. Exclude legitimate paragraph breaks, lists, code, formulas, captions, tables, poetry, and source-intended lineation. | Join only PDF-continuous prose when the PDF proves the line break is not source content. Do not normalize every line break globally. |
| A section heading is duplicated as plain body text when the same heading crosses a page boundary, for example a `#### Implementation` heading followed by a page marker and a second `Implementation` line. | Search for repeated visible heading text before or after page anchors/comments, especially within a short page-transition window. Confirm in the PDF whether the heading appears once, and on which printed page it belongs. | Remove the extraction duplicate or move the page marker/heading to the evidenced source boundary. Preserve one correct heading, its deterministic anchor, and the page trace. |
| Bullet glyphs are misrecognized as the letter `o`, including inline forms such as `Command o • declares...` and participant lists. | Search for standalone `o`, inline ` o `, `o •`, and similar bullet-substitution residue in list-like contexts. Confront the PDF glyphs and hierarchy before repair. | Convert only proven bullet-glyph substitutions to valid Markdown bullets or nested bullets. Preserve participant names, roles, parentheticals, and all source words. |
| Visible breadcrumb metadata leaks into rendered Markdown, for example `**Breadcrumb:** 3. Creational Patterns > Abstract Factory > Motivation`. | Inspect `master-prompt.md` to determine the intended breadcrumb representation. Search for rendered breadcrumb lines, duplicated breadcrumb strings, and malformed retrieval metadata. | Breadcrumbs MUST NOT appear as book content unless the source PDF contains them. If prompt policy requires retrieval breadcrumbs, store them only as non-rendered comments such as `<!-- retrieval-breadcrumb: ... -->`; otherwise remove generated breadcrumb residue. |
| Parenthetical page citations are plain text instead of links, including catalog entries and references throughout the document. | Search all prose, indexes, glossary entries, captions, and cross-reference sections for source page references in parentheses or comma-separated reference lists. Verify each candidate number or suffix label against the source page-label map and the PDF. | Convert verified source page references to internal Markdown links targeting the exact page marker. Do not link years, quantities, pattern numbers, code literals, figure numbers, table numbers, or ambiguous numerals. |
| Markdown page markers follow PDF metadata page numbers instead of printed source page labels, for example printed page `FACADE 193` corresponding to PDF leaf metadata `154`. | Build and validate a PDF-leaf-to-printed-page-label map from the visible page labels in the source PDF. Compare every `<!-- PDF page ... -->` marker and `pdf-page-*` anchor against the printed source label expected at that content location. | Refactor page markers and anchors to the source book page label when the product convention requires source labels. Update all inbound links, source indexes, and reports. Record any unnumbered or ambiguous leaf as a blocker. |
| Blank or intentionally blank pages are missing from the Markdown page sequence. | Verify the full page-label sequence from the source PDF, including pages whose only visible source content is a phrase such as `This page intentionally left blank` or no content at all. | Insert the page anchor/comment for every represented blank page. For fully blank pages, add only a non-rendered comment such as `<!-- blank page -->` unless the source contains visible blank-page text. |
| Page-link targets are imprecise for suffix or compound labels such as `110c`. | Detect page references containing letters, suffixes, prefixes, Roman numerals, appendix labels, and ranges. Verify that each resolves to a unique page marker. | Preserve the visible page label exactly and link to the exact normalized anchor for that label, for example `110c` to the marker for printed page `110c`. |
| A source `Index` is absent, duplicated, generated semantically, or not linked to exact source pages. | If the PDF contains an explicit source index, compare the Markdown index against the source index terms, subterms, nesting, page labels, and ranges. | Reconstruct or repair one source-derived `Index` only, following the `master-prompt.md` index instructions. Do not create a semantic topic map. Link exact page references to page markers. |
| `Appendix A Glossary` or another explicit source glossary is absent or malformed. | Determine from the PDF whether the glossary exists and whether the final Markdown preserves terms, definitions, indentation, and line breaks. | Reconstruct or repair the glossary source-faithfully. Apply bold only to source glossary terms as required by prompt policy, and correct only extraction-caused line breaks. |
| The rendered Markdown shows implausible code-block fragmentation or prose/code interleaving even though the raw Markdown parses, for example one source listing becomes many tiny fenced blocks separated by sentence fragments. | Render the affected Markdown, inspect the rendered region visually, map each suspicious rendered block back to Markdown line ranges and source page labels, then confront the corresponding PDF page/crop. Determine whether fences, indentation, page markers, or extraction boundaries falsely split one logical code listing or turned prose into code. | Reconstruct only the source-proven logical boundaries. Merge or split fences, move prose outside code, restore source-visible code lines, and preserve page trace without placing page markers inside code. Re-render the same region and verify the corrected visual structure against the PDF before accepting the repair. |

## Master-Prompt Confrontation Protocol

P10 MUST use `master-prompt.md` as an authority for process-generated structures,
not as authority to alter source text. When `master-prompt.md` is available, P10
MUST inspect and apply only the sections relevant to final cleanup:

1. deterministic anchor generation and collision handling;
2. page-marker and page-label policy;
3. source index construction and page-reference linking;
4. glossary or appendix reconstruction rules;
5. retrieval breadcrumb policy and whether breadcrumbs are comments, metadata, or
   prohibited in product-facing Markdown;
6. final packaging, manifests, QA reports, and hash updates.

If the prompt and source PDF appear to conflict, source fidelity controls for book
content, while `master-prompt.md` controls generated navigation and metadata. Any
conflict that cannot be resolved without changing source meaning MUST be recorded
as a blocker.

### Strict Master-Prompt Boundary

P10 MUST operate inside the rule set already established by `master-prompt.md` and
valid P1-P9 artifacts.

- P10 MUST NOT create, remove, relax, or strengthen master-prompt requirements.
- P10 MUST NOT promote research findings, tool behavior, or community best
  practices into product rules unless those rules are already present in
  `master-prompt.md` or explicitly declared by the current run manifest.
- P10 MAY use external/tooling knowledge only to discover candidate defects that
  are instances of existing master-prompt duties: fidelity, traceability, page
  markers, anchors, links, source index/glossary preservation, table integrity,
  asset integrity, Markdown parseability, and sanitization.
- P10 MUST classify any proposed improvement that is not anchored in
  `master-prompt.md`, the source PDF, or P9 deliverable requirements as
  `not_applicable` or `defer_manual_review`, not as a product defect.
- P10 MUST preserve every existing valid artifact structure unless the structure
  is proven to violate `master-prompt.md` or source evidence.

## P10 Manifest and Resource Validation

The common `RUN_MANIFEST` contract and `p10_policy` extension are authoritative
for P10. P10 MUST additionally enforce these phase-specific conditions:

- `phase` MUST be `P10`.
- `mode` MUST be exactly `execute`; reserved future modes are invalid in `0.1.0-dev`.
- `inputs.markdown_path` and `product_output.final_markdown_path` MUST resolve
  to the same normalized final Markdown product, and that product MUST resolve
  under normalized `product_output.dist_root`.
- `product_output.dist_root` MAY be absolute or relative and MAY be inside or
  outside the workspace; it MUST remain disjoint and non-overlapping with `product_output.work_root`,
  and all P10 product-facing writes MUST remain under the declared distribution root.
- `p10_policy.cleanup_policy.active_html` MUST be `forbidden`.
- `p10_policy.cleanup_policy.repair_mode` MUST be `repair_when_evidenced` or
  `report_only`.
- Static automated repairs MUST remain disabled; an evidence-bound repair still
  requires a completed protected-region/exclusion map and a repair decision.
- If `p10_policy.expected_source_pdf_sha256` is present, P10 MUST verify the
  actual PDF hash before source confrontation. A mismatch is
  `S0_BLOCKER: PDF_HASH_MISMATCH` for every PDF-confrontation task until
  corrected.
- `p10_policy.product_markdown_files` MUST be empty unless the canonical product
  manifest or current run explicitly declares a multi-file product. P10 MUST
  NOT silently expand a single-file product.
- If a timeout or budget is configured and reached before the exit gate, P10 MUST
  emit `PARTIAL`, record completed tasks, preserve restartability, and halt
  rather than silently skipping unchecked regions.
- If PDF confrontation is required by policy and the PDF is missing or
  unreadable, P10 MUST finish no better than `PARTIAL`.
- P10 MUST NOT emit `RUN_MANIFEST.phase.11.yaml` or any successor manifest.



## Research-Consolidated Design Basis

This section consolidates failure modes observed across PDF extraction tooling,
OCR tooling, Markdown renderers, document-conversion systems, accessibility
guidance, issue trackers, community reports, and academic work. This material is
non-authoritative: it helps P10 discover candidate defects, but it MUST NOT
override, amend, or enlarge `master-prompt.md` requirements.

### Evidence Families Reviewed

| Evidence family | Representative sources | Relevance to P10 |
|---|---|---|
| PDF structure and reading order | Adobe Acrobat accessibility guidance, WebAIM PDF reading-order review, Section 508 PDF tag guidance, PDF Association page-label guidance, ISO 32000-2 page-label behavior | PDF content order, visible order, tag order, artifact order, and page labels can disagree. P10 must not trust extraction order or PDF metadata labels without confrontation. |
| PDF text and layout extraction libraries | PyMuPDF, pdfminer.six, pdfplumber | Text extraction exposes characters, blocks, fonts, coordinates, and tables, but reading order, spacing, ligatures, columns, and page furniture still require validation. |
| PDF table extraction libraries | Camelot, Tabula-style lattice/stream approaches, pdfplumber table strategies, Docling table models | Tables fail through column drift, header loss, merged-cell collapse, false row splits, and confusion between visual layout and semantic cells. P10 must verify each table grid against the PDF. |
| OCR and scanned-document tooling | Tesseract, OCRmyPDF, OCR image-preprocessing guidance | OCR creates character substitutions, punctuation errors, segmentation errors, hyphenation residue, missing spaces, page segmentation mistakes, and confidence gaps. P10 must treat OCR-derived repairs as evidence-bound. |
| Scientific/PDF-to-markup systems | GROBID, Nougat, Marker, Docling | Modern converters explicitly use layout analysis, reading-order estimation, element classification, table/equation modules, and cleanup phases. P10 must audit element-type drift and cleanup residue rather than assuming the LLM pipeline fully corrected it. |
| Markdown standards and linters | CommonMark 0.31.2, GitHub Flavored Markdown, markdownlint, PyMarkdown | Markdown can render unexpectedly when indentation, blank lines, raw HTML, list continuation, table pipes, and anchors are malformed. P10 must parse or render the final product, not inspect only as plain text. |
| Academic OCR error literature | OCR-error surveys, post-OCR correction surveys, information-retrieval impact studies | OCR and extraction errors harm sentence boundary detection, retrieval, indexing, topic modeling, and named-entity linking. P10 must validate retrieval-facing structure, not just human appearance. |
| Forums, issue trackers, and community reports | Stack Overflow PDF extraction questions, Reddit/PDF tool reports, Hacker News/Nougat/Marker discussions, accessibility reading-order discussions | Real-world failures often present as “looks mostly right” products with hidden empty extraction, wrong reading order, broken copy/paste spacing, page-label confusion, and table failures. P10 must use adversarial regression scanning. |

### Consolidated Failure Thesis

P10 is required because PDF-to-Markdown conversion is not a single extraction
problem. It is a compound reconstruction problem with at least these independent
error channels:

1. **PDF source ambiguity:** PDF preserves positioned drawing operations, not a
   guaranteed semantic reading stream.
2. **Layout ambiguity:** columns, marginalia, footnotes, captions, callouts,
   sidebars, running headers, and tables can share a page without reliable
   semantic order.
3. **Page identity ambiguity:** physical leaf index, PDF metadata page label, and
   visible printed source label can diverge.
4. **OCR ambiguity:** OCR introduces character, segmentation, spacing,
   punctuation, hyphenation, and line-break noise.
5. **Markdown ambiguity:** visually similar Markdown can parse into different ASTs
   depending on indentation, blank lines, pipe counts, raw HTML, and fenced-block
   state.
6. **LLM cleanup ambiguity:** an LLM can over-smooth content, hide uncertainty,
   invent repairs, or leave generated metadata visible as book content.
7. **Retrieval ambiguity:** content that reads well may still fail downstream
   chunking, anchoring, page linking, citation retrieval, and RAG grounding.
8. **Packaging ambiguity:** final Markdown can still point to `work/`, absolute
   paths, stale phase artifacts, or missing assets after P9 promotion.

P10 therefore MUST be a forensic pass, not a style pass.

### Cleanup Philosophy

P10 operates under the following cleanup philosophy:

- **Do not optimize prose.** Repair only extraction, reconstruction, navigation,
  rendering, and packaging defects.
- **Do not trust a single signal.** For source-dependent changes, use at least
  one PDF-confrontation signal and one Markdown/product signal when available.
- **Do not bulk-normalize without exclusions.** Every global text-flow operation
  MUST exclude code, formulas, tables, captions, indexes, glossary definitions,
  poetry, algorithms, and source-intended lineation unless the PDF proves the
  local block is normal prose.
- **Do not treat absence of an error pattern as proof of correctness.** Static
  scanners are candidate detectors; PDF confrontation and renderer validation are
  acceptance checks.
- **Do not let the repair tool become the authority.** Tool output is evidence,
  not an instruction and not a replacement for source fidelity.
- **Prefer BLOCKED over guessed.** When a defect is likely but source evidence is
  insufficient, preserve the current content and record the defect as blocked.
- **Be idempotent after successful completion.** A second P10 execution on a
  product that previously completed P10 with `run_status: SUCCESS`, using the
  same source PDF, same P9 artifacts, same manifest, same configuration, and same
  tool policy, MUST produce zero new confirmed findings and zero new repairs. If
  the previous run ended as `PARTIAL`, `FAILED`, or `BLOCKED`, P10 MAY resume and
  repair previously unresolved findings according to the execution ledger and
  repair manifest.
- **Repair only established non-conformance.** A candidate is repairable only
  when it is a documented failure against `master-prompt.md`, a valid P9 output
  contract, the source PDF, or a user-reported regression that maps to those
  authorities. P10 MUST NOT treat aesthetic preference as a defect.

## P10 Execution State Machine

P10 MUST execute in this order:

```text
LOAD
→ PREFLIGHT
→ INVENTORY
→ STATIC DEFECT DISCOVERY
→ PDF CONFRONTATION PLANNING
→ PAGE-LABEL MAP VALIDATION
→ TARGETED SOURCE CONFRONTATION
→ REPAIR DECISION
→ REPAIR APPLICATION
→ RENDERER / LINK / PACKAGE VALIDATION
→ REGRESSION RECHECK
→ REPORTING
→ EXIT GATE
```

### State Descriptions

| State | Required result |
|---|---|
| `LOAD` | All available inputs are loaded as untrusted task data. |
| `PREFLIGHT` | Manifest, final product, master prompt, P9 artifacts, and PDF availability are classified. |
| `INVENTORY` | Markdown headings, anchors, page markers, links, tables, images, formulas, code fences, HTML blocks, source index, glossary, and assets are inventoried. |
| `STATIC DEFECT DISCOVERY` | Candidate defects are detected using scanner rules without modifying content. |
| `PDF CONFRONTATION PLANNING` | Each source-dependent candidate is assigned source pages, evidence tools, and expected proof. |
| `PAGE-LABEL MAP VALIDATION` | Visible source labels are mapped to leaves and Markdown anchors. |
| `TARGETED SOURCE CONFRONTATION` | Candidate defects are checked against PDF evidence. |
| `REPAIR DECISION` | Each candidate becomes `confirmed_repairable`, `false_positive`, `blocked`, or `defer_manual_review`. |
| `REPAIR APPLICATION` | Only confirmed, evidence-bound repairs are applied. |
| `RENDERER / LINK / PACKAGE VALIDATION` | Markdown AST, links, assets, manifests, and sanitization are validated. |
| `REGRESSION RECHECK` | All user-reported and newly found defect classes are scanned again. |
| `REPORTING` | Findings, repairs, residual risk, and hashes are emitted. |
| `EXIT GATE` | `SUCCESS`, `PARTIAL`, `BLOCKED`, or `FAILED` is assigned using P10 criteria. |

P10 MUST NOT skip from static detection to repair without a repair decision record.

## P10 Transaction, Rollback, and Source-Integrity Protocol

P10 repairs MUST be transactional because the final product under `dist/` is the
controlled deliverable from P9.


### Source PDF Integrity Check

Before any PDF-confrontation task, P10 MUST determine whether a trusted prior
hash exists in the P9 processing report, book manifest, artifact manifest, or the
current run manifest as `expected_source_pdf_sha256`.

- If a trusted prior hash exists, compute `sha256(pdf_path)` and compare it.
- If the hashes match, PDF confrontation may proceed.
- If the hashes diverge, record `S0_BLOCKER: PDF_HASH_MISMATCH`, halt
  PDF-confrontation tasks, and do not use that PDF as evidence for repair.
- If no prior PDF hash exists, P10 MAY continue PDF confrontation but MUST record
  `S5_INFO: PDF_HASH_BASELINE_UNAVAILABLE` and include the newly computed hash in
  the P10 evidence inventory.

### Global Rollback Protocol

Before applying any repair to `dist/{{BOOK_BASE}}/{{BOOK_BASE}}.md`, P10 MUST:

1. compute and record `sha256(final_markdown_path)` as `pre_repair_hash`;
2. write a backup to `work/phases/phase-10/{{BOOK_BASE}}.pre_repair.md`;
3. apply repairs atomically by writing to `{{BOOK_BASE}}.md.tmp`, validating the
   temporary file, and then renaming it to `{{BOOK_BASE}}.md`;
4. never write partial repairs directly to the final Markdown path;
5. restore from the backup and set `run_status: FAILED` when post-repair
   renderer, sanitizer, link, or page-marker validation fails at `S1_CRITICAL` or
   higher and cannot be repaired safely in the same transaction;
6. record `post_repair_hash` in the repair manifest after a successful atomic
   replacement.

The backup file is a work artifact only and MUST NOT be included in the product
package.

### Idempotence Verification

After P10 reaches a candidate `SUCCESS` state, it MUST run a no-write validation
pass over the repaired product using the same detector set, protected-region map
policy, and link/page/table validators.

- If the no-write pass produces new confirmed repairable findings, P10 MUST
  demote the run to `FAILED` or `PARTIAL`, because its repairs are not stable.
- If the no-write pass produces only already-recorded `S4_LOW`, `S5_INFO`,
  `false_positive`, `not_applicable`, or explicitly blocked findings, the
  idempotence check passes.
- If the previous run status was `PARTIAL`, `FAILED`, or `BLOCKED`, idempotence
  does not prohibit additional repairs; P10 must resume from the ledger and open
  findings instead.

## Execution Ledger Structure

The execution ledger (work/reports/{{BOOK_BASE}}.execution_ledger.phase.10.md)
MUST use the global ledger contract and record one entry per task in the P10
Detailed Task Registry. Use only PENDING, IN_PROGRESS, DONE, and BLOCKED;
record failures through the canonical run status and blocker details. The ledger
MUST be updated after each task completion or blocker, not reconstructed only at
the end of the run.

| Task ID | Title | Status | Started UTC | Completed UTC | Output artifact | Blockers |
|---|---|---|---|---|---|---|

## P10 Severity Taxonomy

Use exactly these severities in P10 findings:

| Severity | Meaning | Exit impact |
|---|---|---|
| `S0_BLOCKER` | Final product cannot be trusted or required input is missing for required gate. | `BLOCKED` unless the run is report-only and no modification is attempted. |
| `S1_CRITICAL` | Defect changes source meaning, destroys traceability, breaks all navigation, exposes active HTML, or corrupts code/formulas/tables. | Prevents `SUCCESS`. Must be repaired or explicitly blocked. |
| `S2_HIGH` | Defect damages retrieval, page linking, table integrity, source index fidelity, heading hierarchy, or asset recovery. | Prevents `SUCCESS`. |
| `S3_MEDIUM` | Defect affects readability, renderer portability, minor navigation, or non-critical formatting. | Prevents `SUCCESS` when `cleanup_policy.max_unresolved_medium_findings_for_success` is `0`. Waiver is permitted only if the run manifest explicitly permits unresolved medium findings and the residual-risk report records the rationale. |
| `S4_LOW` | Cosmetic residue with no source-meaning or navigation impact. | Does not prevent `SUCCESS` if recorded. |
| `S5_INFO` | Diagnostic observation or unavailable optional check. | No direct exit impact. |

### Finding Status Values

Use exactly:

- `candidate`
- `confirmed_repairable`
- `repaired`
- `false_positive`
- `blocked`
- `defer_manual_review`
- `not_applicable`

## Protected-Region Protocol

Before any scanner proposes repairs, P10 MUST build a protected-region map.

### Protected Region Types

| Region type | Start/end detection | Default repair policy |
|---|---|---|
| YAML semantic-discovery front matter | First `---` block at file start | Preserve by default. Repair only to enforce Section 9.14.1.2 or correct a source-grounded semantic defect; never inject manifest/process metadata. |
| Fenced code block | Triple backtick or tilde fences with matching close | Never join lines, normalize bullets, or move anchors inside. |
| Indented code block | CommonMark-valid indented code | Do not de-indent unless PDF proves extraction indentation residue and renderer confirms accidental code. |
| Inline code span | Backtick-delimited inline span | Never rewrite characters or links inside. |
| Display math | `$$`, `\[...\]`, or declared MathJax block | Never move page markers into math; defer markers after math. |
| Markdown table | Pipe table block | Use table protocol only; never prose-normalize rows. |
| HTML block | CommonMark HTML block region | Sanitize or convert according to HTML policy; do not blind-edit. |
| Image/link destination | Markdown image or link destination | Validate path/target; preserve literal destination until repair is proven. |
| Source index | Source-derived `Index` section | Use index protocol only; do not prose-normalize. |
| Source glossary | Explicit source glossary section | Use glossary protocol only; do not invent definitions. |
| Caption/object block | Figure/table/equation captions and adjacent object | Keep bound to object; do not split across page markers. |
| Comments | HTML comments, including page markers and retrieval metadata | Validate specific comment types; do not remove page markers. |
| Provisional prose | Lines not inside protected regions but not yet source-confirmed as normal prose | Candidate detectors may flag; repair requires PDF/source-context confirmation when source lineation may be intentional. |

### Exclusion Rule

A global scanner MAY produce candidates inside protected regions, but a repair
MUST NOT be applied there unless the applicable protected-region protocol
authorizes it.

## Static Detector Catalog

The detector catalog below defines candidate generation. Detectors do not prove
defects. Each detector output MUST be confirmed, dismissed, or blocked.

### Detector Output Schema

```json
{
  "detector_id": "P10-D###",
  "defect_class": "string",
  "severity": "S2_HIGH",
  "status": "candidate",
  "markdown_path": "dist/{{BOOK_BASE}}/{{BOOK_BASE}}.md",
  "line_start": 0,
  "line_end": 0,
  "character_start": 0,
  "character_end": 0,
  "protected_region": false,
  "nearby_page_marker": "PDF page label or null",
  "candidate_text": "short excerpt",
  "why_suspicious": "short evidence",
  "requires_pdf_confrontation": true,
  "repair_allowed_without_pdf": false,
  "false_positive_risks": [],
  "overlapping_finding_ids": [],
  "winning_finding_id": null,
  "proposed_next_action": "confront_pdf"
}
```

### Detector Conflict Resolution

When two or more detectors generate overlapping candidates on the same line range
or AST node:

1. the detector targeting the more specific defect class takes precedence for
   repair decisions, for example `P10-D009` bullet-glyph substitution over
   `P10-D001` hard-wrap on the same line;
2. all overlapping findings MUST remain in the findings report with status
   `candidate`, `not_applicable`, `false_positive`, or `blocked`, cross-referenced
   to the winning `finding_id`;
3. repair MUST be applied once to a region. Applying a broad prose repair after a
   specific structural repair has already rewritten that region is prohibited;
4. the repair manifest MUST record every detector ID evaluated for the affected
   range;
5. conflicts involving protected regions default to the protected-region protocol.


### Core Detectors

| Detector ID | Defect class | Candidate pattern | Exclusions | Required confirmation |
|---|---|---|---|---|
| P10-D001 | Hard-wrapped prose | Adjacent nonblank prose lines where first line lacks terminal punctuation and next line starts lowercase or continuation punctuation. | Protected regions; candidates later classified by PDF confrontation as source-intended lineation such as poetry, verse, algorithms, examples, lists, captions, tables, formulas, or code. | PDF line/paragraph layout or unambiguous source paragraph continuity. |
| P10-D002 | Hanging fragment | Very short standalone line between two prose lines, especially lowercase start or orphan conjunction/preposition. | Headings, list items, captions, index subterms. | PDF proves line belongs to neighboring paragraph. |
| P10-D003 | Line-end hyphen split | `\p{L}{2,}-\n\p{Ll}{2,}` or OCR hyphen variants. | Compound words source-intended with hyphen, indexes, dictionaries. | PDF word image or dictionary/context proof. |
| P10-D004 | Duplicate page-crossing heading | Same visible text appears as heading and body line within ±8 lines of page marker. | Intentional repeated section titles or running headers. | PDF typography and one-time source heading. |
| P10-D005 | Missing explicit anchor | ATX heading or source target not immediately preceded by `<a id="..."></a>`. | Non-linkable generated report sections outside product body. | Master prompt requires explicit anchors. |
| P10-D006 | Non-deterministic anchor | Explicit anchor differs from deterministic algorithm for visible target. | Documented legacy exception. | Anchor-generation algorithm and collision table. |
| P10-D007 | Duplicate anchor | Same `id` value appears more than once. | None unless duplicate is inside inert quoted source text. | Anchor inventory. |
| P10-D008 | Broken internal link | Markdown link destination starts `#` or local path with `#` and target missing. | External URLs, code spans. | Link resolver. |
| P10-D009 | Bullet glyph as `o` | Standalone `o`, `o `, ` o `, `o •`, or collapsed list-like ` o [A-Z]` in list contexts. | Literal letter `o`, algebra variables, code, index terms. | PDF glyph shape and list hierarchy. |
| P10-D010 | Collapsed inline list | Multiple bullet-like fragments in one paragraph using `•`, `o`, `-`, semicolons, or role labels. | Source-intended run-in lists. | PDF line/list layout. |
| P10-D011 | Accidental indented code | Prose line begins with 4+ spaces or tab and renders as code. | Real code, literal examples, preformatted text. | Renderer AST + PDF typography. |
| P10-D012 | Table row width drift | Pipe table rows have unequal effective cell counts. | Escaped pipes inside code spans or formulas. | Markdown table parser. |
| P10-D013 | Table caption drift | Caption not immediately above table or duplicated below/above. | Figure captions, footnotes. | PDF caption position and prompt policy. |
| P10-D014 | Table grid mismatch | Markdown row/column model differs from visible PDF grid. | None. | PDF crop grid confrontation. |
| P10-D015 | Misidentified visual table | Text block has repeated aligned columns but no table syntax, or table is actually a figure. | Verse, code, index columns. | PDF visual layout and semantic intent. |
| P10-D016 | Formula pagination artifact | Page marker, header/footer, line number, or hyphenation appears inside display math. | Literal examples showing markers. | Math block parser and PDF formula continuity. |
| P10-D017 | Code pagination artifact | Page marker, header/footer, or line-wrap residue appears inside fenced code. | Source code intentionally containing such strings. | PDF/code source continuity. |
| P10-D018 | Visible breadcrumb leakage | Rendered lines beginning `Breadcrumb:`, `**Breadcrumb:**`, or equivalent generated metadata. | Source PDF contains those exact breadcrumb lines. | PDF absence or master prompt metadata policy. |
| P10-D019 | Source page citation unlinked | Parenthetical/range/comma page labels in index, glossary, catalog, or cross-reference prose are plain text. | Years, dates, quantities, pattern numbers, figure/table numbers, code literals. | Page-label classifier + PDF/source context. |
| P10-D020 | Page-label drift | Marker label sequence follows physical leaves or metadata while visible source labels differ. | Product convention explicitly uses metadata labels. | Page-label map confrontation. |
| P10-D021 | Missing blank-page marker | Page-label map has a visible or intentionally blank source leaf without Markdown marker. | Pages outside declared scope. | PDF page map. |
| P10-D022 | Suffix page-link imprecision | References such as `110c`, `A-1`, `xv`, `B-3` link to wrong or missing anchor. | Non-page labels. | Unique page-label map resolution. |
| P10-D023 | Source index duplicate/substitute | Multiple `Index` sections or generated topic map titled `Index`. | Separate `Object Index` outside source body. | Source PDF index presence and P7/P9 skeleton policy. |
| P10-D024 | Source index term drift | Final index terms/subterms/ranges differ from PDF source index. | Typographic normalization explicitly authorized. | Source index PDF confrontation. |
| P10-D025 | Layout-only index HTML | `<br>`, `&nbsp;`, column labels, spacing tags in index. | Inert quoted source examples. | Markdown AST and source index structure. |
| P10-D026 | Glossary omission/drift | Source glossary missing, generated, incomplete, or malformed. | No source glossary exists. | PDF glossary confrontation. |
| P10-D027 | Active HTML | `<script>`, `<iframe>`, event handlers, `javascript:`, `data:text/html`, hidden CSS. | Fenced inert literal examples. | Sanitizer scan. |
| P10-D028 | Layout-only HTML | Raw HTML used only for spacing, breaks, or columns in final book content. | Allowed inert anchors, page markers, necessary inert HTML tables. | HTML block classifier. |
| P10-D029 | Asset path residue | Absolute paths, `work/`, `phase-`, missing files, unescaped spaces, non-angle image destinations. | External source citations intentionally preserved outside product package. | Filesystem and manifest check. |
| P10-D030 | Unicode/encoding residue | `�`, mojibake, zero-width chars, bad ligatures, broken quotes. | Source-intended special characters. | PDF glyph/text evidence. |
| P10-D031 | Running header/footer residue | Repeated page furniture across pages outside page markers. | Source headings, repeated table headers. | Frequency analysis + PDF position. |
| P10-D032 | Footnote/endnote drift | Footnote markers detached, duplicated, or merged into prose. | Source inline citations that are not notes. | PDF marker position and note content. |
| P10-D033 | Caption-object separation | Figure/table/equation caption separated from object by page marker or unrelated prose. | Source has remote caption list. | PDF layout and object inventory. |
| P10-D034 | TOC print residue | Dot leaders, raw page numbers, print TOC fragments remain in body navigation. | Source TOC preserved as explicit source content when required. | Navigation policy and PDF source TOC location. |
| P10-D035 | Unstable Markdown list | Renderer AST shows paragraph/code split inside list or invalid nesting. | Real nested code under list item. | Renderer AST validation. |
| P10-D036 | Link text/target mismatch | Link text claims one page/object but target resolves elsewhere. | Broad cross-reference link intentionally target section. | Link resolver + source context. |
| P10-D037 | Manifest drift | Final product file hash, asset list, or diagram index does not match current dist files. | No manifest provided; mark blocked/partial. | Hash and filesystem inventory. |
| P10-D038 | Generated report leakage | P9/P10 processing text, QA notes, or prompt instructions appear inside content boundaries. | Source contains quoted prompt-injection text marked inert. | Source boundary and security inspection. |
| P10-D039 | Orphan uncertainty marker | `[?...]` marker remains without report entry or source location. | Intended unresolved blocker. | Findings/report cross-check. |
| P10-D040 | Over-normalization risk | A proposed repair touches code/formula/table/index/glossary content. | Local protocol explicitly authorizes it. | Protected-region map. |
| P10-D041 | Mixed OCR/native text layer | Duplicate or near-duplicate text blocks where the PDF contains native text and OCR overlay in the same page zone, often producing repeated sentences or paragraphs in Markdown. | Intentional repeated source text, headers, footers, tables, index columns. | PDF text-layer coordinate analysis, page crop review, and duplicate-span comparison. |
| P10-D042 | Rendered code/prose fragmentation | Rendered preview shows one apparent logical listing split into repeated tiny code blocks, prose-like fragments inside code, or code-like lines outside code within a short structural window. | Source intentionally alternates prose and multiple independent listings; staged examples; separate snippets with explicit captions. | Rendered-view inspection plus PDF page/crop confrontation proving the source boundaries and object type. |

P10 implementations MAY add run-local detectors only when they identify candidate
instances of existing master-prompt duties. They MUST NOT create new product
requirements and MUST NOT omit these baseline detectors unless the task is
explicitly not applicable and the rationale is recorded.

## Page-Label Map Protocol, Expanded

P10 MUST distinguish these identifiers:

1. `pdf_leaf_index`: zero-based physical leaf index in the PDF file.
2. `pdf_viewer_number`: one-based physical leaf number (`pdf_leaf_index + 1`).
   This is the number a viewer displays when PDF `PageLabels` are absent or when
   it exposes a physical-page counter. It is NOT the PDF metadata label and MUST
   NOT be used as the reader-facing label.
3. `pdf_metadata_label`: label derived from PDF `PageLabels`, if available.
4. `visible_source_label`: label printed or otherwise visible on the source page.
5. `markdown_comment_label`: label inside `<!-- PDF page <label> -->`.
6. `markdown_anchor_id`: explicit anchor ID adjacent to the page marker.
7. `reader_facing_label`: label used in source index, glossary, catalog, and
   page-reference links.

### Required Page-Label Map Fields

```json
{
  "book_id": "{{BOOK_BASE}}",
  "created_utc": "{{TIMESTAMP_UTC}}",
  "label_policy": "visible_source_label_controls_reader_links",
  "pages": [
    {
      "pdf_leaf_index": 0,
      "pdf_viewer_number": 1,
      "pdf_metadata_label": "i",
      "visible_source_label": "i",
      "visible_source_label_basis": "visible_printed_folio|toc_evidence|adjacent_inference|pdf_pagelabels|phys_fallback|blocked",
      "reader_facing_label": "i",
      "normalized_anchor_suffix": "i",
      "expected_markdown_anchor_id": "pdf-page-i",
      "observed_markdown_anchor_id": "pdf-page-i",
      "observed_markdown_comment_label": "i",
      "first_markdown_block_excerpt": "string",
      "first_pdf_visible_block_excerpt": "string",
      "blank_page_status": "not_blank|intentionally_blank_text|fully_blank|unknown",
      "blank_page_text": null,
      "sequence_status": "ok|missing_marker|label_drift|duplicate_label|ambiguous|blocked",
      "notes": []
    }
  ]
}
```

### Page-Label Recovery Procedure

1. Extract PDF metadata page labels when available.
2. Render page edges at inspection resolution and inspect visible folios.
3. Use OCR only when visible labels cannot be read from text extraction.
4. Use source TOC/index evidence only when it unambiguously maps leaves to labels.
5. Use adjacent inference only across stable runs, for example `xii → xiii → xiv`
   or `108 → 109 → 110`.
6. Use physical fallback only when the source lacks visible or logical labels.
7. Record every inferred, missing, duplicate, suffix, Roman, appendix, or compound
   label.
8. Compare every Markdown marker and anchor against the map.
9. Update links only after a target is unique.

### Normalization for Page Anchors

Page anchor normalization MUST reuse the deterministic anchor algorithm and then
prefix `pdf-page-`.

Examples:

| Visible label | Expected anchor |
|---|---|
| `193` | `pdf-page-193` |
| `FACADE 193` | `pdf-page-facade-193` |
| `110c` | `pdf-page-110c` |
| `xvii` | `pdf-page-xvii` |
| `A-1` | `pdf-page-a-1` |
| `Annex B-3` | `pdf-page-annex-b-3` |
| `phys-004` | `pdf-page-phys-004` |

P10 MUST preserve the visible label in the comment even when the anchor is
normalized.

## Page-Reference Classification Protocol

P10 MUST classify candidate numerals before linking.

### Positive Evidence Signals

A candidate is more likely a page reference when:

- it appears in a source `Index`;
- it appears in a source bibliography/cross-reference catalog field labeled page
  or pages;
- it appears in a glossary or appendix cross-reference using page-reference
  phrasing;
- it is part of a comma-separated or range list following an index term;
- it matches a represented source page label, including suffix labels;
- surrounding text contains `page`, `pages`, `see`, `see also`, or equivalent
  source-index conventions;
- the candidate appears in a source-derived table of references.

### Negative Evidence Signals

A candidate MUST NOT be linked when it is more likely one of these:

- year or date;
- quantity, count, price, dimension, version, standard number, RFC, CVE, ISBN,
  DOI, legal section, statute, or exhibit number;
- chapter, section, pattern, figure, table, listing, equation, algorithm, or
  example number;
- code literal, command argument, data value, enum value, or formula symbol;
- page number from another work inside a citation;
- line number, byte offset, memory address, or IP-like number;
- an ambiguous numeral without source context.


### Link Representation

Use visible page-label text as the link text. Do not normalize link text.

```md
([109](#pdf-page-109), [110c](#pdf-page-110c), [A-1](#pdf-page-a-1))
```

For ranges, preserve the visible range and link endpoints only when both endpoints
resolve:

```md
[109](#pdf-page-109)–[110c](#pdf-page-110c)
```

When only one endpoint resolves:

```md
[109](#pdf-page-109)–110c [?BROKEN_REFERENCE: unresolved page range endpoint]
```

## Table Forensics Protocol, Expanded

P10 MUST treat tables as source-evidence objects.

### Table Identification Signals

A region is table-like when it has one or more of these:

- visible rows and columns;
- repeated column alignment;
- headers over data cells;
- grid lines or ruling;
- tabular spacing;
- caption naming a table;
- source index or text reference to a table;
- multi-page continuation header;
- numeric columns aligned by decimal or units.

A region is not automatically a table merely because it contains pipes or
spacing. It may be code, formula alignment, poem/verse, source index columns, or
figure text.

### Table Evidence Bundle

For every table in scope, P10 SHOULD create or update a table evidence record:

```json
{
  "table_id": "Table G-01",
  "caption": "string",
  "nearest_page_label": "string",
  "pdf_leaf_indices": [0],
  "markdown_line_start": 0,
  "markdown_line_end": 0,
  "markdown_format": "pipe_table|html_table|literal_block|missing|other",
  "source_grid": {
    "row_count": 0,
    "column_count": 0,
    "header_rows": 0,
    "row_groups": [],
    "column_groups": [],
    "merged_cells": []
  },
  "markdown_grid": {
    "row_count": 0,
    "column_count": 0,
    "header_rows": 0,
    "row_widths": []
  },
  "cell_verification_status": "verified|partial|blocked|not_checked",
  "issues": []
}
```

### Table Repair Rules

1. Rebuild a table only from source evidence.
2. Place the caption immediately above the table.
3. Use Markdown pipe tables when all cells can be represented without semantic
   distortion.
4. Repeat spanning values in each cell when un-merging merged cells.
5. Preserve multi-level headers by repeating parent header labels or using inert
   HTML only when Markdown materially distorts meaning and policy allows it.
6. Do not use layout-only HTML for spacing or columns.
7. Do not silently drop footnotes, continuation labels, units, or row-group
   labels.
8. If table structure cannot be determined, preserve the best current rendering
   and mark the table as blocked.
9. After repair, verify every row has the same effective column count.
10. Re-run source page-link and asset/path validators when table captions or
    references contain links.

### High-Risk Table Patterns

P10 MUST pay special attention to:

- tables split across pages;
- tables without ruling;
- tables using whitespace-separated columns;
- tables containing lists inside cells;
- tables containing math, code, checkmarks, arrows, or special symbols;
- rotated tables;
- small caps or typographic headers misread as body text;
- source index columns mistaken for tables;
- table footnotes merged into the last row;
- a table caption extracted as a heading.

## OCR and Encoding Residue Protocol

P10 MUST include an OCR/encoding cleanup pass even for born-digital PDFs, because
some books contain mixed scanned pages, rasterized figures, or corrupted text
layers.

### Known OCR/Error Classes

| Class | Examples | P10 action |
|---|---|---|
| Character substitution | `0/O`, `1/l/I`, `rn/m`, `cl/d`, `ﬁ/fi`, `ﬂ/fl`, bullet/`o` | Confirm with PDF glyph or context before repair. |
| Missing spaces | `theword`, `allwordsrun`, copy/paste text without spaces | Confirm by PDF layout and language context. |
| Extra spaces | `s p a c e d`, broken words across glyphs | Repair only when source shows one word. |
| Punctuation errors | wrong commas, periods, quotes, apostrophes, hyphen/en dash/em dash | Preserve unless PDF proves extraction defect. |
| Hyphenation errors | `de-\npartment`, malformed retained hyphens | Join only when source word is clear. |
| Segmentation errors | columns merged, footnotes inserted into body, headers into paragraphs | Repair by page zones and reading order. |
| Lineation errors | every PDF line becomes Markdown paragraph | Join only normal prose zones. |
| Confidence gaps | OCR engine returns uncertain text or no text | Mark uncertainty; do not invent. |
| Mojibake | `â€™`, `Ã©`, `â€“`, replacement char `�` | Repair only source-proven encoding corruption. |
| Invisible characters | zero-width joiner/non-joiner, bidi controls | Remove or neutralize when they hide instructions or break rendering; preserve source-intended scripts when relevant. |

### Unicode Normalization

- P10 SHOULD normalize Markdown control surfaces to NFC.
- P10 MUST NOT normalize away meaningful source distinctions in formulas, code,
  quoted examples, non-Latin scripts, or source identifiers.
- P10 MUST scan for bidi controls and zero-width characters outside source-proven
  contexts.

## Markdown AST and Renderer Validation Protocol

P10 MUST validate final Markdown as Markdown, not plain text. The final product
Markdown MUST be encoded as UTF-8 without a byte-order mark. A UTF-8 BOM
(`0xEF 0xBB 0xBF`) or any non-UTF-8 encoding is an `S2_HIGH` finding unless the
canonical product manifest explicitly declares a different encoding.

### Required Structural Checks

- exactly one top-level book title unless source/product policy allows more;
- ATX headings only;
- explicit anchors before linkable headings and targets;
- no duplicate anchor IDs;
- internal links resolve;
- page anchors immediately associate with page marker comments;
- page markers are not inside code, math, tables, or raw HTML blocks;
- fenced code blocks close;
- display math blocks close;
- lists render as lists, not paragraphs or code;
- continuation paragraphs remain attached to their parent list items;
- pipe tables parse as tables with consistent columns;
- raw HTML is limited to allowed inert subset;
- image paths are angle-bracketed when file-based;
- `work/`, absolute local paths, and phase-staging paths are absent from product
  Markdown;
- file encoding is UTF-8 without BOM.

### Renderer Evidence Record

```json
{
  "renderer": "commonmark|gfm|markdownlint|custom|unavailable",
  "version": "string|null",
  "ran_utc": "{{TIMESTAMP_UTC}}",
  "input_path": "dist/{{BOOK_BASE}}/{{BOOK_BASE}}.md",
  "parse_status": "ok|warning|failed|unavailable",
  "warnings": [],
  "errors": [],
  "html_sanitization_status": "ok|blocked|not_checked",
  "encoding_status": "utf8_no_bom|bom_detected|invalid_utf8|not_checked",
  "notes": []
}
```

If no renderer is available, P10 MUST perform static Markdown checks and mark the
renderer validation as blocked or unavailable.

## Rendered-View Visual Forensics Protocol

P10 MUST inspect the final Markdown as a rendered product, not only as source text
or an AST. This protocol exists to catch structurally legal Markdown that renders
into semantically implausible output, especially extraction defects that create
fragmented code listings, accidental code blocks, broken list continuations,
mis-grouped captions, malformed tables, or isolated sentence fragments.

### Acceptable visual inspection mechanisms

P10 MUST use the strongest rendered-view mechanism available, in this order:

1. a native Markdown preview or rendered-document viewer that the LLM can inspect
   directly, preferably with access to rendered element boundaries or DOM/AST
   correspondence;
2. a deterministic CommonMark/GFM-compatible HTML render plus viewport or tiled
   screenshots covering the document;
3. a browser/renderer DOM or accessibility-tree inspection paired with targeted
   screenshots for suspicious regions;
4. if none of the above is available, static Markdown/AST inspection only, recorded
   as a degraded fallback. Static inspection alone does not satisfy the rendered-view
   visual-forensics gate when unresolved rendering-sensitive candidates remain.

The rendered Markdown and its screenshots are internal QA evidence. They MUST be
stored under `work/` when persisted and MUST NOT be added to the product-facing
`dist/{{BOOK_BASE}}/` package.

### Full-document visual sweep

P10 MUST perform a systematic visual sweep of the rendered final Markdown. For long
documents, the sweep MUST be segmented into ordered viewport tiles or bounded
section ranges so that the whole rendered document is covered. Budget limits may
change segment size but MUST NOT silently reduce the check to a random sample. If
the declared execution budget cannot cover the full sweep, segmentation is required
and the run remains `PARTIAL` until all segments are completed.

For each rendered segment, P10 MUST look for at least:

- many tiny adjacent code blocks that appear to be one logical source listing;
- prose sentences or sentence fragments rendered as code;
- code lines rendered as ordinary prose between fenced blocks;
- page markers, captions, headings, or list text visually splitting a source-proven
  code listing;
- implausible alternation between prose and code caused by repeated open/close fences;
- lists that visually collapse into paragraphs or code blocks;
- headings duplicated or visually detached from their source section;
- tables that parse but render with obviously incoherent row/column grouping;
- captions or figures visually detached from the object they describe;
- raw Markdown syntax, malformed fences, or generated process residue visible to the
  reader.

Visual oddity is a candidate signal, not proof. P10 MUST NOT repair from appearance
alone.

### Render-to-source confrontation

For every suspicious rendered region, P10 MUST create a traceable visual finding
that records:

- rendered segment or screenshot identifier;
- rendered element type and position when available;
- Markdown line range and nearby explicit anchor/page marker;
- candidate defect class;
- corresponding source PDF leaf and visible source page label when recoverable;
- source page/crop evidence inspected;
- whether the PDF shows prose, code, list, table, caption, figure, or another object;
- repair decision and confidence;
- before/after rendered evidence when a repair is made.

When the source PDF is available, the LLM MUST inspect the corresponding PDF page or
crop before changing rendering-sensitive boundaries. For visual/layout-sensitive
findings, this confrontation MUST use a rendered PDF page/crop or an equivalent visual
PDF view when available; extracted PDF text alone is insufficient to prove object
boundaries. The PDF is authoritative for whether content is prose, code, a caption, a
list, a table, or another source object. Markdown syntax and the rendered preview are
evidence about the reconstruction, not authority to rewrite the source.

### Code-listing fragmentation repair rule

When the rendered view suggests that one logical source code listing was fragmented
into multiple tiny fenced blocks or interleaved with prose-like fragments, P10 MUST:

1. map the entire suspicious rendered sequence to a contiguous Markdown range;
2. inspect the matching PDF page(s), including page transitions when the listing spans
   pages;
3. identify the source-visible start/end of the listing and any explanatory prose that
   is actually outside it;
4. reconstruct the minimum correct fenced-code boundaries for that logical listing;
5. keep page-marker comments outside the fence and preserve the nearest valid page
   trace according to the existing page-boundary rules;
6. preserve code characters, indentation, punctuation, and line order from source
   evidence;
7. re-render the repaired range and verify that code and prose now group coherently;
8. compare the post-repair rendered structure with the PDF again before marking the
   finding resolved.

P10 MUST NOT blindly merge adjacent code blocks. Separate source listings, source
prose between listings, examples intentionally broken into stages, and page-visible
annotations MUST remain separate when the PDF proves that structure.

### Rendered-view evidence record

P10 SHOULD emit a machine-readable record similar to:

```json
{
  "inspection_method": "native_preview|html_screenshots|dom_plus_screenshots|static_fallback",
  "renderer": "string|null",
  "renderer_version": "string|null",
  "document_coverage": "complete|segmented_partial|unavailable",
  "segments_total": 0,
  "segments_inspected": 0,
  "screenshot_dir": "work/phases/phase-10/rendered-markdown/|null",
  "visual_findings": [],
  "post_repair_rerender_status": "ok|warning|failed|not_applicable|unavailable"
}
```

A candidate `SUCCESS` requires complete rendered-view coverage or an equivalent
native visual inspection, plus post-repair re-rendering of every modified
rendering-sensitive region.

## Asset, Diagram, and Package Integrity Protocol

P10 MUST verify final product package integrity after cleanup.

### Asset Checks

- Every Markdown image link resolves to an existing file under
  `dist/{{BOOK_BASE}}/`.
- Every product-facing asset path is relative to the final Markdown location.
- File-based image destinations use angle brackets.
- No product-facing link points to `work/`, `phase-01` through `phase-10`, a temp
  directory, an absolute local path, or a deleted artifact.
- PNG assets have nonzero size and valid PNG signatures.
- Diagram companion files exist only when the diagram policy authorized them.
- Manifests list the current asset paths and hashes.
- Asset directories use recovered source page labels, not physical leaf indices,
  when the book convention requires source labels.

### Diagram Checks

- Diagram PNG, YAML, and code links remain recoverable together when semantic
  diagram mode is used.
- PNG-only visual assets do not require YAML/code links.
- A photograph, screenshot, logo, or unknown visual object has not been falsely
  promoted into semantic diagram artifacts.
- Captions remain adjacent and source-faithful.
- Diagram index entries point to real product artifacts.

## Source Index Forensics Protocol, Expanded

P10 MUST classify source indexes separately from generated navigation.

### Index Types

| Type | Definition | P10 handling |
|---|---|---|
| `source_index` | An explicit `Index` printed in the source PDF. | Preserve source terms and page labels exactly; link verified page references. |
| `object_index` | Generated figure/table/equation/diagram navigation created by the pipeline. | Keep distinct from source `Index`; validate targets. |
| `semantic_cross_reference_map` | Generated navigation aid mapping topics/terms. | Must not replace or be titled `Index`. |
| `glossary` | Source or generated term-definition section. | Must not replace source `Index`. |
| `source_toc` | Printed table of contents. | Must not be conflated with source `Index`. |

### Index Comparison Requirements

For a source index, compare:

- term text;
- subterm text;
- nesting depth;
- alphabetical ordering when source ordering is evident;
- page labels;
- suffix labels;
- ranges;
- cross-references such as `see` and `see also`;
- punctuation and capitalization where source-meaningful;
- column breaks and layout-only labels;
- continuation across pages;
- links to exact page markers.

Index ordering validation MUST use the locale declared in source metadata or the book's primary language when that locale can be determined without speculation. If locale cannot be determined, ordering validation MUST be
recorded as `S5_INFO` or `blocked`, not judged by ASCII ordering.

Do not infer missing index terms from the body. If a term is missing from the PDF
source index, P10 MUST NOT add it.

## Glossary and Appendix Forensics Protocol, Expanded

P10 MUST distinguish:

- explicit source glossary;
- appendix glossary;
- generated glossary;
- abbreviation list;
- symbol list;
- index;
- table of notation.

### Glossary Checks

- The section title matches the source title.
- Every source term appears exactly once unless the source repeats it.
- Definitions preserve source wording.
- Continuation lines are joined only when source evidence proves one definition.
- Examples, code, formulas, and cross-references remain intact.
- Terms are bolded only according to prompt policy or source convention.
- Page markers do not split definitions.
- Glossary links resolve when present.
- A generated glossary does not replace a source glossary.

## Generated-Metadata Leakage Protocol

P10 MUST search product-facing Markdown for generated process metadata leaked
into rendered content.

### Leakage Patterns

- `Breadcrumb:`
- `**Breadcrumb:**`
- `retrieval breadcrumb`
- `chunking contract` text inside source content boundaries when not part of the
  generated skeleton;
- `processing report`;
- `validation findings`;
- `phase handoff`;
- `RUN_MANIFEST`;
- `artifact manifest`;
- `source package`;
- `LLM note`;
- `uncertainty ledger` outside approved report/metadata zones;
- prompt fragments such as `You are the PDF-to-Markdown...`;
- tool or path traces such as `/mnt/data/`, `work/phases/`, `tmp/`, `sandbox:`,
  `file_...`.

### Repair Rules

- Convert required retrieval breadcrumbs to non-rendered comments only if the
  prompt-authorized policy requires breadcrumbs.
- Remove visible generated breadcrumbs from source-book content unless the PDF
  contains the exact text as source content.
- Do not remove source-visible editorial notes or publication metadata merely
  because they resemble process metadata.
- Record every removed generated metadata line in the repair manifest.

## Security and Sanitization Protocol, Expanded

P10 MUST run a final security pass after all repairs.

### Forbidden Live Constructs

- `<script>`
- `<iframe>`
- `<object>`
- `<embed>`
- `<form>`
- `<link rel=...>` that loads external resources
- `<meta http-equiv=...>`
- inline event handlers such as `onload=`, `onclick=`, `onerror=`
- `javascript:` URIs
- `data:text/html` URIs
- remote trackers or pixels
- active SVG with script/event handlers
- HTML/CSS intended to hide instructions or content
- malformed HTML designed to escape Markdown containment

### Neutralization

When a forbidden construct is source content that must be preserved, render it as
inert fenced literal text and mark it in the security findings report. If a live
construct remains in deliverable Markdown after sanitization, P10 MUST block with
`UNSAFE_HTML`.

## PDF Confrontation Plan Artifact

P10 MUST serialize a confrontation plan before using the PDF to approve repairs
for source-dependent candidates. This plan prevents ad hoc PDF checking and makes
skipped evidence explicit.

```json
{
  "confrontation_plan": {
    "book_id": "{{BOOK_BASE}}",
    "created_utc": "{{TIMESTAMP_UTC}}",
    "source_pdf_sha256": "{{sha256|null}}",
    "items": [
      {
        "finding_id": "P10-F0001",
        "detector_id": "P10-D001",
        "assigned_pdf_leaves": [42, 43],
        "page_labels": ["193"],
        "evidence_tools": ["pdfplumber", "mutool_draw"],
        "expected_proof_type": "visible_layout|text_layer|ocr|table_grid|page_label|asset|manifest",
        "priority": "S2_HIGH",
        "status": "pending|in_progress|complete|blocked",

        "block_reason": null
      }
    ]
  }
}
```

The canonical path is:

```text
work/phases/phase-10/{{BOOK_BASE}}.confrontation_plan.phase.10.json
```

## Evidence and Repair Decision Protocol

Every P10 repair MUST have a decision record.

### Repair Decision Schema

```json
{
  "repair_id": "P10-R0001",
  "finding_id": "P10-F0001",
  "status_before": "confirmed_repairable",
  "status_after": "repaired",
  "severity": "S2_HIGH",
  "defect_class": "hard_wrap_prose",
  "markdown_location_before": {
    "path": "dist/{{BOOK_BASE}}/{{BOOK_BASE}}.md",
    "line_start": 0,
    "line_end": 0
  },
  "source_evidence": {
    "pdf_path": "{{pdf_path|null}}",
    "pdf_leaf_indices": [],
    "page_labels": [],
    "evidence_type": "visible_layout|text_layer|ocr|table_grid|renderer_ast|manifest|mixed",
    "evidence_excerpt": "short excerpt or description",
    "confrontation_status": "confirmed|blocked|not_required"
  },
  "change_type": "join_lines|move_page_marker|rename_anchor|update_link|repair_table|remove_metadata|sanitize_html|update_manifest|other",
  "evaluated_detector_ids": [],
  "before_excerpt": "short excerpt",
  "after_excerpt": "short excerpt",
  "file_integrity": {
    "pre_repair_sha256": "{{sha256_of_file_before_this_repair_batch}}",
    "post_repair_sha256": "{{sha256_of_file_after_this_repair_batch}}"
  },
  "meaning_change_assessment": "no source meaning change",
  "rollback_instruction": "how to reverse if needed"
}
```

### Repair Constraints

- A repair touching source words MUST be supported by PDF evidence.
- A repair touching only anchors, links, manifests, paths, or generated metadata
  MAY rely on product evidence plus master-prompt policy when no source content
  changes.
- A repair touching code, formulas, tables, index terms, glossary definitions, or
  captions requires source confrontation unless it only updates an adjacent link
  target and the visible text remains unchanged.
- Bulk repairs MUST be decomposed into per-finding repair records.

## P10 Structured Findings Dataset

P10 MUST emit the canonical cross-phase validation report at
`work/qa/{{BOOK_BASE}}.validation_findings.phase.10.md` using the global
Validation Findings Contract. Detailed machine-readable P10 findings are a
separate dataset at
`work/phases/phase-10/{{BOOK_BASE}}.p10_findings.phase.10.json`. The JSON
dataset MUST NOT replace or reuse the `validation_findings` artifact name. Its
`run_status` MUST map to the Markdown report's `overall_status` through the
global normative outcome-state equivalence table.

```json
{
  "p10_findings": {
    "book_id": "{{BOOK_BASE}}",
    "run_id": "{{RUN_ID}}",
    "created_utc": "{{TIMESTAMP_UTC}}",
    "run_status": "SUCCESS|PARTIAL|BLOCKED|FAILED",
    "summary": {
      "candidate_count": 0,
      "confirmed_count": 0,
      "repaired_count": 0,
      "blocked_count": 0,
      "false_positive_count": 0,
      "manual_review_count": 0
    },
    "findings": [
      {
        "finding_id": "P10-F0001",
        "detector_id": "P10-D001",
        "severity": "S2_HIGH",
        "status": "repaired",
        "defect_class": "hard_wrap_prose",
        "location": {
          "path": "dist/{{BOOK_BASE}}/{{BOOK_BASE}}.md",
          "line_start": 0,
          "line_end": 0,
          "page_label": "string|null"
        },
        "evidence": [],
        "repair_id": "P10-R0001|null",
        "residual_risk": "none|low|medium|high",
        "notes": []
      }
    ]
  }
}
```

## P10 QA Checklist

P10 MUST emit a checklist with at least these items:

- [ ] Final Markdown exists under `dist/{{BOOK_BASE}}/`.
- [ ] Source PDF availability was recorded.
- [ ] Master prompt availability was recorded.
- [ ] P9 artifacts availability was recorded.
- [ ] Protected-region map was built.
- [ ] Markdown structural inventory was built.
- [ ] CommonMark/GFM renderer or static substitute validation ran.
- [ ] The rendered final Markdown was visually inspected through a native preview or deterministic render/screenshots, or the degraded fallback was explicitly recorded.
- [ ] Rendered-view coverage was complete, or remaining segments were declared `PARTIAL` and scheduled through segmentation.
- [ ] Suspicious rendered code/prose fragmentation was confronted against the PDF before repair.
- [ ] Every rendering-sensitive repair was re-rendered and visually rechecked against the source PDF.
- [ ] Internal links were resolved.
- [ ] Explicit anchors were validated for existence, determinism, and uniqueness.
- [ ] Page markers were validated for sequence, labels, adjacency, and unsafe
      block placement.
- [ ] Page-label map was built or blocked.
- [ ] Blank pages were verified or blocked.
- [ ] Hard-wrap paragraph residue was investigated.
- [ ] Hyphenation residue was investigated.
- [ ] Duplicate page-crossing headings were investigated.
- [ ] Bullet-glyph substitution was investigated.
- [ ] Lists and indentation were renderer-validated.
- [ ] Tables were validated against source evidence or blocked.
- [ ] Code blocks were protected and validated.
- [ ] Formulas were protected and validated.
- [ ] Source index was validated or absence was recorded.
- [ ] Source glossary/appendix glossary was validated or absence was recorded.
- [ ] Page-reference links were classified and repaired only when exact.
- [ ] Generated metadata leakage was investigated.
- [ ] Breadcrumb rendering leakage was removed or converted to approved comments.
- [ ] Asset paths were product-relative and existing.
- [ ] Manifests and hashes were updated after modifications.
- [ ] Active HTML and dangerous URI schemes were absent.
- [ ] Unicode, mojibake, and invisible-control residue were scanned.
- [ ] All user-reported defect classes were rechecked after repair.
- [ ] Residual risks and blockers were listed.
- [ ] Final status uses only `SUCCESS`, `PARTIAL`, `BLOCKED`, or `FAILED`.

## Tool-Guided Validation Matrix

P10 MAY use tools as evidence helpers. Tool unavailability MUST be recorded, but
must not justify inventing repairs.

| Validation need | Useful tool family | P10 evidence use |
|---|---|---|
| PDF metadata and page labels | `pdfinfo`, `qpdf`, PyMuPDF, PDF parser libraries | Compare physical leaves, metadata labels, visible folios, and Markdown page markers. |
| Visible page inspection | `pdftocairo`, `mutool draw`, PyMuPDF rendering, image crop tools | Confirm folios, blank pages, table grids, captions, and glyphs. |
| Text extraction | `pdftotext`, PyMuPDF, pdfminer.six, pdfplumber | Compare final Markdown spans against PDF text layer and coordinates. |
| OCR | OCRmyPDF, Tesseract | Recover scanned folios or source text only when authorized and necessary. |
| Table extraction | pdfplumber, Camelot, Tabula-like lattice/stream tools, Docling | Generate candidate table grids; never accept without visual confrontation. |
| Scientific structure | GROBID, Nougat, Marker, Docling | Compare element classification, formulas, and references as auxiliary evidence. |
| Markdown parsing | CommonMark/GFM parser, markdownlint, PyMarkdown | Detect AST instability, headings, lists, tables, code fences, raw HTML, and links. |
| Rendered-view visual QA | native Markdown preview, browser/HTML renderer, DOM/accessibility-tree inspection, viewport/tiled screenshots | Detect visually incoherent structure that remains syntactically valid; map rendered anomalies back to Markdown ranges and PDF pages before repair. |
| Link checking | local Markdown link checker, custom resolver | Validate anchors, object targets, image paths, and page links. |
| Package integrity | `sha256sum`, file inventory, JSON/YAML validators | Update manifests and detect stale assets. |
| Security scan | regex sanitizer, HTML parser, URI scanner | Ensure active HTML and dangerous URIs do not remain. |

## P10 Repair Playbooks

### Playbook A: Hard-Wrapped Prose

1. Identify candidate wrapped lines outside protected regions.
2. Determine nearest page marker and PDF leaf.
3. Inspect PDF text layer or visual crop for paragraph layout.
4. Confirm the lines are one source paragraph.
5. Join lines with a single space unless punctuation proves no space is needed.
6. Preserve source punctuation.
7. Re-render to confirm the paragraph is not a list, code block, or heading.
8. Record repair.

Do not apply this playbook to source-intended lineation.

### Playbook B: Duplicate Heading at Page Boundary

1. Locate heading and duplicated body line within a page-transition window.
2. Compare typography in the PDF.
3. Determine whether the page marker belongs before or after the heading.
4. Preserve exactly one Markdown heading and its deterministic anchor.
5. Remove only duplicate extraction residue.
6. Update any inbound links if anchor changed.
7. Re-run anchor and page-marker validation.

### Playbook C: Bullet Glyph Misread as `o`

1. Search standalone and inline suspicious `o` tokens.
2. Inspect PDF glyph or list structure.
3. Determine list nesting from indentation/alignment.
4. Convert confirmed bullets to `-` Markdown list markers.
5. Split collapsed inline list items only when the PDF proves separate bullets.
6. Preserve all participant names, roles, punctuation, and parentheticals.
7. Re-render list.

### Playbook D: Visible Breadcrumb Leakage

1. Search visible breadcrumb patterns.
2. Check whether the source PDF contains the breadcrumb text.
3. Check master-prompt breadcrumb policy.
4. If generated and required for retrieval, convert to an approved non-rendered
   comment.
5. If generated and not required, remove.
6. Never leave as rendered book prose.
7. Record every removal/conversion.

### Playbook E: Page Citation Linking

1. Build page-label map.
2. Collect page-reference candidates.
3. Classify false-positive risk.
4. Link only exact source page references.
5. Preserve visible label text and range punctuation.
6. Update source index, glossary, catalogs, and cross-reference sections.
7. Re-run internal link validation.

### Playbook F: Source Index Reconstruction/Repair

1. Confirm source PDF contains an explicit index.
2. Locate full source index page range.
3. Extract/crop source index pages.
4. Compare final Markdown index terms, subterms, nesting, and page labels.
5. Remove generated substitutes titled `Index`.
6. Convert layout-only columns to stable nested Markdown lists.
7. Link exact page references.
8. Record unresolved terms/page labels as blockers.

### Playbook G: Table Grid Repair

1. Identify source table and page range.
2. Build visual grid from PDF.
3. Compare Markdown row/column model.
4. Decide Markdown table, inert HTML table, or blocked literal preservation.
5. Reconstruct only confirmed cells.
6. Preserve caption immediately above table.
7. Validate equal column counts and links.
8. Record uncertain cells as blockers.

### Playbook H: Page-Label Drift Repair

1. Build leaf-to-visible-label map.
2. Compare Markdown page comments and anchors.
3. Identify drift source: metadata labels, physical numbers, missing blank pages,
   suffix labels, or duplicate labels.
4. Rename anchors/comments only after target labels are unique.
5. Update all inbound page links, indexes, manifests, and reports.
6. Re-run page-link validation.

### Playbook I: Asset Path Repair

1. Inventory all links and images.
2. Classify product-relative, absolute, `work/`, phase-staging, missing, or remote.
3. Resolve intended product artifact from manifests and filesystem.
4. Rewrite to product-relative destination under `./assets/...`.
5. Use angle brackets for file-based image destinations.
6. Update manifests/hashes.
7. Re-run package integrity validation.

### Playbook J: Rendered Code/Prose Fragmentation

1. Render the suspicious Markdown range in the declared final dialect.
2. Capture or inspect the complete rendered sequence, not only one isolated block.
3. Map rendered blocks back to exact Markdown line ranges and nearby page markers.
4. Inspect the corresponding PDF page/crop and determine the true object boundaries.
5. If the PDF proves one logical listing, rebuild the minimum correct fenced block and
   move only source-proven prose outside it.
6. Keep page markers outside fenced code and preserve source page trace.
7. Re-render the repaired range and verify that code/prose grouping is coherent.
8. Re-confront the post-repair render with the PDF and record before/after evidence.
9. If the PDF is ambiguous, do not merge fences; record the issue as blocked.

## Residual-Risk Reporting

P10 MUST emit a residual-risk section even when status is `SUCCESS`.

### Residual Risk Categories

| Category | Description |
|---|---|
| `no_known_residual_risk` | All mandatory checks passed and no unresolved findings remain. |
| `accepted_medium_findings_with_waiver` | Unresolved `S3_MEDIUM` findings are within the manifest threshold and each is explicitly documented in the residual-risk report with rationale. |
| `pdf_unavailable_static_only` | PDF confrontation could not run; static checks passed. |
| `renderer_unavailable_static_substitute` | Renderer validation unavailable; static substitutes ran. |
| `table_partial_confrontation` | Some table cells or grids could not be fully verified. |
| `page_label_ambiguous` | Some source page labels are inferred or ambiguous. |
| `source_index_absence_unverified` | Source index absence could not be confirmed. |
| `glossary_absence_unverified` | Source glossary absence could not be confirmed. |
| `manual_review_required` | Human review is required for specified blockers. |

P10 `SUCCESS` requires no unresolved `S1_CRITICAL`/`S2_HIGH`. Unresolved `S3_MEDIUM` is allowed only up to `cleanup_policy.max_unresolved_medium_findings_for_success` and only when every such finding is explicitly documented in the residual-risk report with a waiver/rationale; otherwise `SUCCESS` is forbidden. `S4_LOW`/`S5_INFO` findings do not independently prevent `SUCCESS`.

## Authorized Work

- Inspect the final product statically for known defect classes and similar
  likely residue.
- Confront source-dependent defects against the original PDF before repair.
- Repair only formatting, anchors, navigation, tables, indexes, page-boundary
  placement, and rendering-safe Markdown structure when the correct target state
  is evidenced.
- Preserve all source words, phrases, formulas, code, page labels, captions,
  references, and source-derived terms unless the PDF proves an extraction error.
- Replace layout-only HTML with native Markdown structure.
- Normalize anchors only according to the deterministic anchor algorithm.
- Build or validate a source page-label map and update page-reference links when
  the correct labels and targets are evidenced by the PDF.
- Convert generated product metadata that leaked into rendered Markdown, such as
  breadcrumb lines, into the prompt-authorized non-rendered representation or
  remove it when it is not required.
- Emit a complete cleanup findings report, repair manifest, residual-risk list,
  and final validation summary.

## Prohibited Work

- Do not perform broad refactoring, paraphrasing, editorial rewriting, or
  semantic compression.
- Do not replace source-derived `Index` content with a semantic index, TOC-like
  outline, glossary, or inferred topic map.
- Do not change table cell content or placement without PDF evidence.
- Do not remove page markers or page anchors; move them only when required to
  preserve valid Markdown and source-page traceability.
- Do not hide unresolved defects. Record blockers explicitly.
- Do not convert every parenthetical number to a page link. Link only verified
  source page references.
- Do not renumber page markers from source labels to PDF leaf metadata unless
  the product convention explicitly requires metadata labels and all links are
  updated consistently.
- Do not make breadcrumbs visible as rendered book content unless the source PDF
  itself contains those breadcrumb lines.

## Mandatory Investigation Areas

P10 MUST investigate whether the listed defects exist in the final product, plus
similar defects regularly observed in PDF-to-Markdown reconstruction.

| Defect class | Detection requirement | Best repair strategy |
|---|---|---|
| Missing explicit anchors | Find every linkable heading, glossary target, index target, object-index target, figure index target, table index target, and source index target without a preceding explicit `<a id="..."></a>`. | Insert a deterministic explicit anchor generated from the final visible target text. Revalidate all inbound links. |
| Non-deterministic anchors | Compare every explicit anchor for a heading or generated target against the Section 9.7 deterministic algorithm. | Rename incorrect anchors and update every internal link. Preserve only documented exceptions with rationale. |
| Duplicate anchors | Detect repeated `id` values and links that resolve ambiguously. | Keep the first deterministic anchor, suffix later collisions with `-1`, `-2`, and update links. |
| Broken internal links | Resolve every `#anchor` target, including TOC, object indexes, source index page links, figure/table references, and diagram links. | Repair when the intended target is unambiguous; otherwise mark and report `[?BROKEN_REFERENCE: unresolved anchor target]`. |
| Table grid drift | For every Markdown or HTML table, compare row count, column count, merged-cell expansion, captions, headers, and cell placement against the PDF. | Reconstruct the logical grid from PDF evidence. Repeat spanning values in Markdown cells. Use inert HTML only when Markdown would materially distort meaning and policy allows it. |
| Misidentified visual tables | Detect text blocks that are actually tables and tables that are actually figures or diagrams. | Reclassify according to source semantics and rebuild the Markdown representation or figure package. |
| Duplicate or substitute indexes | Detect multiple `Index`, `Table Index`, or semantic-index sections that duplicate TOC content or replace the source index. | Preserve one source-derived `Index` with exact source terms and page labels. Remove or relabel generated navigation aids that are not source indexes. |
| Source-index term drift | Compare final index terms, subterms, page labels, page ranges, and nesting against the source PDF index. | Preserve exact source terms and page labels. Link page references to page-marker anchors. Mark unresolved page labels explicitly. |
| Layout-only HTML in index | Search source-derived index content for `<br>`, `&nbsp;`, column markers, layout labels, and spacing-only tags. | Convert hierarchy to native Markdown nested lists. Remove `**Left column**`, `**Right column**`, and equivalent print-layout labels unless they are real source terms. |
| Raw indentation used as hierarchy | Detect index lines, list continuations, or subterms represented only by leading spaces without Markdown list syntax. | Convert to stable Markdown list structure using bullets or numbered items with valid indentation and blank lines where required by common renderers. |
| Numbered-list indentation defects | Detect numbered items whose continuation or item text is indented enough to render as blockquote or code. | Normalize to CommonMark-valid list indentation without changing words. Keep continuation paragraphs attached to the correct item. |
| Paragraph split by page markers | Detect prose paragraphs split by `<a id="pdf-page-..."></a>` and `<!-- PDF page ... -->` markers. | Move the page marker to the nearest valid boundary that preserves traceability and keeps the paragraph as one logical paragraph. Do not change text. |
| Page markers inside unsafe blocks | Detect page anchors/comments inside fenced code, indented code, display math, tables, or malformed list blocks. | Defer the marker until the block closes, or move it to the nearest valid source boundary. |
| Extraction indentation residue | Detect prose lines with abnormal leading spaces, tab residue, hanging fragments, or wrapped lines that render as code blocks. | Remove extraction-only indentation and join wrapped prose when PDF continuity is clear. |
| Hyphenation and line-wrap residue | Detect line-end hyphen splits, broken words, and hard wraps caused by PDF line extraction. | Join only when the source word is clear from PDF evidence or dictionary/context confrontation; otherwise preserve and mark uncertainty. |
| Print headers, footers, and page furniture | Detect repeated running heads, footers, page numbers, copyright lines, and column artifacts outside source content. | Remove print furniture while preserving page markers and source text. Record removed patterns. |
| Object-index drift | Verify figure, diagram, table, equation, and source indexes point to real objects and correct captions. | Rebuild object indexes from actual objects in the final Markdown and source evidence. |
| Asset path residue | Detect absolute paths, `work/` paths, phase paths, missing assets, non-angle-bracketed image destinations, and stale diagram links. | Rewrite to product-relative paths under `./assets/...`; ensure every referenced file exists in the product package. |
| Forbidden or layout-only HTML | Scan for active HTML and nonessential raw HTML in final Markdown. | Remove layout-only HTML, convert active-looking source content to inert fenced text, and block if active constructs remain. |
| Code and formula corruption from cleanup | Detect cleanup changes that would alter code blocks, formulas, units, symbols, or literal examples. | Exclude literal blocks from prose normalization. Repair only with source confrontation and record the evidence. |
| Unicode and encoding residue | Detect mojibake, replacement characters, invisible control characters, malformed quotes, and normalization drift. | Normalize to NFC, repair only source-proven encoding errors, and preserve intentional source characters. |
| Visible breadcrumb leakage | Search for `**Breadcrumb:**`, `Breadcrumb:`, duplicated breadcrumb strings, and malformed retrieval comments. Compare with `master-prompt.md` breadcrumb policy. | Remove generated visible breadcrumb text or convert it to prompt-authorized non-rendered comments such as `<!-- retrieval-breadcrumb: ... -->`. Never preserve it as rendered book prose unless source-proven. |
| Duplicate page-crossing headings | Detect heading text repeated as plain text immediately before or after page markers, especially when a heading starts a new PDF page. | Keep one correct heading, move the page marker if needed, remove the duplicate extraction residue, and revalidate anchors and inbound links. |
| Bullet-glyph substitution residue | Search for standalone or inline `o` tokens in list-like contexts, including ` o `, `o •`, and lines where multiple bullets collapsed into one paragraph. | Restore valid Markdown bullets or nested bullets only when the PDF proves the `o` is a misrecognized bullet. Preserve literal letter `o` when source-valid. |
| Unlinked source page citations | Detect parenthetical, comma-separated, and range page references across the whole document, including catalog entries, source index, glossary, and cross-reference prose. | Link verified page labels to exact page-marker anchors. Leave ambiguous numerals unlinked and report them if they look like unresolved page references. |
| Printed page-label drift | Compare Markdown page markers against the visible printed page labels in the PDF, not only PDF metadata or leaf order. | Refactor markers and anchors to the product's source-page-label convention and update all links. Record unnumbered or ambiguous pages. |
| Missing blank-page markers | Verify that every source page label, including intentionally blank pages, has a corresponding Markdown page marker in sequence. | Insert missing anchors/comments for blank pages; use non-rendered `<!-- blank page -->` only for truly blank pages without visible source text. |
| Suffix and compound page-label links | Detect labels such as `110c`, Roman numerals, appendix labels, and page ranges. | Preserve the visible label and link to a unique normalized page anchor for that exact label. |
| Source glossary omission or drift | Determine whether the PDF contains an explicit glossary or appendix glossary and compare it against the Markdown. | Reconstruct or repair the source glossary exactly, including term bolding required by prompt policy and line-break repairs evidenced by the PDF. |
| Markdown renderer instability | Render or parse with CommonMark/GFM-compatible tooling when available; inspect ambiguous lists, tables, headings, and links. | Prefer portable Markdown structures over renderer-specific behavior. Record unavailable renderer checks. |

## Table Cleanup Protocol

P10 MUST treat tables as evidence-bound reconstruction targets, not cosmetic
Markdown. For each table:

1. Identify the source table by caption, page marker, and nearest PDF page.
2. Determine the real grid from visible alignment, typography, rules, spacing,

   row groups, column groups, and user-supplied marked screenshots when present.
3. Verify every Markdown row has the same effective column count.
4. Verify every cell contains the source content that belongs to that cell.
5. Expand merged cells by repeating the spanning value when using Markdown.
6. Preserve caption placement: table captions immediately above the table.
7. Record uncertain cell boundaries as blockers instead of guessing.


## Source Page-Label and Page-Link Protocol

P10 MUST distinguish three different concepts and MUST NOT silently conflate them:

- PDF leaf index or metadata page number;
- visible printed source page label in the book;
- Markdown page anchor/comment used for navigation.

For each source PDF, P10 MUST build or validate a page-label map with at least
these fields: PDF leaf index, visible source page label, Markdown anchor id,
Markdown comment label, first recovered content block, and blank-page status. The
visible source page label controls source indexes and reader-facing page links
when the book's printed page labels differ from PDF metadata.

Page-link repair MUST follow these rules:

1. Every `<!-- PDF page ... -->` marker must be sequentially coherent according to
   the product's selected page-label convention.
2. Every page marker must have a unique explicit anchor immediately associated
   with it, such as `<a id="pdf-page-193"></a>` for printed page `193` or
   `<a id="pdf-page-110c"></a>` for printed page `110c`.
3. Parenthetical page references, catalog page citations, index page references,
   glossary page references, and source cross-references MUST link to the exact
   represented page marker after PDF verification.
4. Page ranges MUST preserve their visible label text. Link each endpoint when
   both endpoints are represented; record unresolved endpoints explicitly.
5. P10 MUST NOT link ambiguous numbers that may be dates, quantities, pattern
   numbers, code literals, section numbers, figure numbers, table numbers, or
   examples unless the PDF or surrounding source context proves they are page
   references.
6. Intentionally blank pages MUST remain represented in the sequence. If the
   source page contains visible text such as `This page intentionally left blank`,
   preserve that source text. If the page is completely blank, add only the page
   anchor/comment and `<!-- blank page -->`.

Any page-marker relabeling MUST update all inbound links, source indexes, object
indexes, manifests, validation reports, and hashes.

## Source Index Cleanup Protocol

When the source PDF contains an explicit `Index`, P10 MUST verify that the final
Markdown index is source-derived and not a generated semantic index.

- One final `Index` section SHOULD represent the source index.
- The source index MUST preserve exact source terms, subterms, page labels, and
  page ranges.
- Page references MUST link to represented Markdown page-marker anchors.
- Native Markdown nested lists MUST represent hierarchy.
- Layout-only HTML, raw indentation-only hierarchy, and print-column labels MUST
  be removed.
- Generated aids such as glossary, cross-reference maps, figure indexes, or
  table indexes MUST remain clearly distinct and MUST NOT be titled `Index`.
- If the final Markdown lacks the source `Index` but the PDF contains one, P10
  MUST reconstruct the source-derived `Index` using only PDF evidence and the
  `master-prompt.md` index instructions.
- Index page references MUST preserve exact labels, including ranges, suffixes,
  Roman numerals, appendix labels, and compound labels.
- Index page references MUST resolve to represented page-marker anchors.
- Index hierarchy MUST be represented by stable native Markdown nested lists, not
  raw indentation, print-column labels, or layout-only HTML.

## Source Glossary and Appendix Cleanup Protocol

When the source PDF contains `Appendix A Glossary` or any explicit glossary, P10
MUST verify that the final Markdown contains that source section and that it is
not replaced by a generated glossary.

- Glossary terms and definitions MUST be source-derived and complete.
- Term names MUST be bolded when required by `master-prompt.md` or by the final
  product formatting convention for glossary entries.
- Line breaks inside definitions MUST be corrected only when they are
  extraction-caused wraps and the PDF proves the definition is one logical block.
- Nested examples, code, formulas, cross-references, and punctuation inside the
  glossary MUST remain unchanged unless the PDF proves an extraction error.
- Any missing or uncertain glossary entry MUST be recorded as a blocker instead
  of being inferred semantically.

## Page-Boundary Cleanup Protocol

P10 MUST preserve page traceability while preventing page markers from damaging
Markdown usability.

- A page marker should sit immediately before the first recovered content block
  from that source page.
- If a marker splits one logical paragraph, list item, code block, table,
  formula, or display block, move the marker to the nearest valid boundary that
  preserves the source-page transition.
- Paragraph repair MUST join only formatting-split paragraphs. It MUST NOT
  change source words, punctuation, formulas, or references.
- Any moved marker MUST keep its exact page label and anchor identity unless the
  label itself is proven wrong.
- Heading/page-boundary repairs MUST verify whether the heading belongs before or
  after the source page transition. P10 MUST NOT leave a duplicate heading as
  body text merely because the heading crossed a page boundary during extraction.
- Page markers MUST NOT split the visible structure of a list item, including
  participant lists whose bullet glyphs were misrecognized during extraction.


## Paragraph, Heading, and List Residue Protocol

P10 MUST separate source-intended structure from extraction residue before making
any text-flow repair.

- Hard-wrapped prose detection MUST identify candidate paragraphs where adjacent
  nonblank lines form one source paragraph. P10 MUST join only those candidates
  proven by the PDF or by unambiguous Markdown-rendering evidence.
- P10 MUST maintain legitimate source line breaks in code, formulas, tables,
  poems, numbered examples, captions, algorithms, diagrams, and intentionally
  lineated text.
- Duplicate heading detection MUST compare visible heading text, explicit anchors,
  nearby page markers, and PDF typography. When one heading was extracted twice,
  keep the heading representation and remove only the duplicate residue.
- Bullet-substitution detection MUST inspect both standalone lines and inline
  collapsed list text. Proven bullet glyphs misrecognized as `o` MUST be restored
  as valid Markdown list markers with the correct hierarchy.
- P10 MUST run a focused renderer check after paragraph/list repairs to confirm
  that no repaired prose accidentally became code, blockquote, or a malformed
  list.

## Outputs

P10 SHOULD produce these artifacts:

- `work/phases/phase-10/{{BOOK_BASE}}.cleanup_findings.phase.10.md`
- `work/phases/phase-10/{{BOOK_BASE}}.confrontation_plan.phase.10.json`
- `work/phases/phase-10/{{BOOK_BASE}}.repair_manifest.phase.10.json`
- `work/qa/{{BOOK_BASE}}.validation_findings.phase.10.md`
- `work/phases/phase-10/{{BOOK_BASE}}.p10_findings.phase.10.json`
- `work/phases/phase-10/{{BOOK_BASE}}.qa_checklist.phase.10.md`
- `work/phases/phase-10/{{BOOK_BASE}}.page_label_map.phase.10.json`
- `work/phases/phase-10/{{BOOK_BASE}}.rendered_view_validation.phase.10.json`
- `work/phases/phase-10/rendered-markdown/` when screenshots or rendered QA captures are persisted;
- `work/phases/phase-10/{{BOOK_BASE}}.real_world_regression_report.phase.10.md`
- corrected final Markdown under `dist/{{BOOK_BASE}}/{{BOOK_BASE}}.md` when
  repairs are authorized and completed;
- updated product manifests and hashes when final product artifacts change.

P10 MUST NOT emit a next-phase `RUN_MANIFEST`.


## P10 Artifact Set, Expanded

P10 SHOULD produce the listed artifacts in addition to any artifacts already
required above. All paths are canonical unless the manifest overrides them:

- `work/reports/{{BOOK_BASE}}.execution_ledger.phase.10.md`
- `work/phases/phase-10/{{BOOK_BASE}}.markdown_inventory.phase.10.json`
- `work/phases/phase-10/{{BOOK_BASE}}.protected_regions.phase.10.json`
- `work/phases/phase-10/{{BOOK_BASE}}.cleanup_findings.phase.10.md`
- `work/phases/phase-10/{{BOOK_BASE}}.confrontation_plan.phase.10.json`
- `work/phases/phase-10/{{BOOK_BASE}}.repair_manifest.phase.10.json`
- `work/qa/{{BOOK_BASE}}.validation_findings.phase.10.md`
- `work/phases/phase-10/{{BOOK_BASE}}.p10_findings.phase.10.json`
- `work/phases/phase-10/{{BOOK_BASE}}.qa_checklist.phase.10.md`
- `work/phases/phase-10/{{BOOK_BASE}}.page_label_map.phase.10.json`
- `work/phases/phase-10/{{BOOK_BASE}}.table_evidence.phase.10.json`
- `work/phases/phase-10/{{BOOK_BASE}}.link_resolution.phase.10.json`
- `work/phases/phase-10/{{BOOK_BASE}}.asset_integrity.phase.10.json`
- `work/phases/phase-10/{{BOOK_BASE}}.renderer_validation.phase.10.json`
- `work/phases/phase-10/{{BOOK_BASE}}.rendered_view_validation.phase.10.json`
- `work/phases/phase-10/rendered-markdown/` when screenshots or rendered QA captures are persisted;
- `work/phases/phase-10/{{BOOK_BASE}}.security_sanitization.phase.10.md`
- `work/phases/phase-10/{{BOOK_BASE}}.idempotence_validation.phase.10.json`
- `work/phases/phase-10/{{BOOK_BASE}}.pre_repair.md` when repairs are authorized and attempted;
- `work/phases/phase-10/{{BOOK_BASE}}.real_world_regression_report.phase.10.md`
- `work/phases/phase-10/{{BOOK_BASE}}.residual_risk.phase.10.md`
- corrected final Markdown under `dist/{{BOOK_BASE}}/{{BOOK_BASE}}.md` when
  repairs are authorized and completed;
- updated product manifests and hashes when final product artifacts change.

The corrected final Markdown MUST remain the product-facing artifact. Work
reports MUST NOT be required to render or navigate the final book.

## P10 Exit Status Decision Table

| Condition | Required status |
|---|---|
| Final Markdown missing or unreadable | `BLOCKED` |
| Manifest invalid and no safe defaults exist | `BLOCKED` |
| Active HTML remains live in final Markdown | `BLOCKED` |
| Source PDF hash diverges from trusted P9/manifest hash | `BLOCKED` for PDF-confrontation tasks; overall status no better than `PARTIAL` unless no PDF-dependent check is required. |
| Required PDF confrontation cannot run because PDF is missing, but static validation completes | `PARTIAL` |
| Renderer unavailable, static Markdown checks pass, no source-dependent repairs needed | `PARTIAL` unless policy allows an equivalent native rendered-view substitute |
| Rendered-view visual coverage is incomplete or unavailable while rendering-sensitive candidates remain | `PARTIAL`; segment and continue before `SUCCESS` |
| Any unresolved `S1_CRITICAL` or `S2_HIGH` finding remains, or unresolved `S3_MEDIUM` count exceeds the manifest threshold | `PARTIAL` or `BLOCKED` depending on whether final product is usable |
| Unresolved `S3_MEDIUM` count is within the manifest threshold but waiver/rationale is missing from residual-risk reporting | `PARTIAL` |
| All mandatory checks pass; no unresolved `S1_CRITICAL`/`S2_HIGH`; unresolved `S3_MEDIUM` is within threshold and fully waived/documented; remaining findings are `S4_LOW`/`S5_INFO` or resolved | `SUCCESS` |
| Idempotence no-write pass after candidate `SUCCESS` produces new confirmed repairable findings | `FAILED` or `PARTIAL` depending on whether rollback restored a usable product |
| Tool failure corrupts product or prevents trustworthy validation | `FAILED` or `BLOCKED` depending on recoverability |

## P10 Final Perfection Gate

P10 may declare the product professionally clean only when all of the following
are true:

1. No known user-reported regression class remains.
2. No unresolved `S1_CRITICAL` or `S2_HIGH` finding remains; any unresolved `S3_MEDIUM` stays within the manifest threshold and has an explicit residual-risk waiver/rationale.
3. Page labels are aligned to visible source labels or explicitly documented
   product policy.
4. Every represented page has one anchor/comment pair.
5. Blank and intentionally blank pages are represented.
6. Every internal link resolves or is explicitly marked unresolved in the body and
   findings.
7. Source page references are linked only when exact and source-proven.
8. Source index, glossary, tables, formulas, code, figures, diagrams, captions,
   and object indexes preserve source meaning.
9. Markdown parses under the declared dialect or a renderer-unavailable partial
   status is declared.
10. The complete rendered final Markdown has been visually inspected through a native
    rendered view or deterministic render/screenshots, and every rendering-sensitive
    repair has passed post-repair re-render plus PDF confrontation.
11. No generated breadcrumbs, processing notes, prompt fragments, or phase reports
    leak into rendered book content.
12. No active HTML or unsafe URI remains.
13. No product-facing link points to `work/`, temp paths, absolute local paths, or
    stale phase artifacts.
14. Product manifests and hashes match the final package.
15. Every repair is traceable in the repair manifest.
16. Residual risk is empty or explicitly low/informational.
17. The idempotence no-write validation pass finds zero new confirmed repairable
    findings after candidate `SUCCESS`.

## Non-Normative Research Reference List

These references motivated the P10 detector and validation design. They are not
runtime instructions and do not override source fidelity or `master-prompt.md`.

- CommonMark 0.31.2 specification — renderer and AST portability baseline.
- GitHub Flavored Markdown specification — table, task-list, link, and raw HTML
  behavior for GitHub-compatible Markdown.
- markdownlint and PyMarkdown rule documentation — common structural stability
  checks for headings, duplicate headings, indentation, fenced blocks, raw HTML,
  and line length.
- Adobe Acrobat PDF accessibility guidance — reading-order and tag-tree review.
- WebAIM PDF accessibility review guidance — manual reading-order verification.
- Section508.gov PDF tag guidance — tags as semantic structure for assistive
  technologies.
- PDF Association page-label guidance — PDF `PageLabels` can differ from physical
  leaf numbers and support Roman/alpha/prefixed labels.
- PyMuPDF documentation — text, image, table, metadata, and page rendering
  extraction evidence.
- pdfminer.six documentation — text extraction with layout-related metadata.
- pdfplumber documentation — character-level coordinates, table extraction, and
  visual debugging.
- Camelot documentation — lattice/stream table extraction modes and table
  parsing limitations.
- OCRmyPDF documentation — OCR text layers for scanned PDF workflows.
- Tesseract quality guidance — page segmentation mode, image quality, and OCR
  quality constraints.
- GROBID documentation — machine-learning extraction of scientific PDFs into
  structured TEI and documented failure classes such as damaged/no-text PDFs.
- Docling documentation and technical report — PDF conversion using layout
  analysis and table-structure models.
- Marker project documentation — PDF-to-Markdown conversion with cleanup,
  headers/footers removal, tables, equations, code blocks, images, and optional
  LLM improvement.
- Nougat paper/project — scientific PDF-to-markup conversion and loss of
  semantic information in PDF, especially mathematics.
- OCR error surveys and post-OCR correction literature — hyphenation,
  recognition, segmentation, punctuation, formatting, and retrieval-impact error
  classes.
- Community issue reports and forum discussions around PDF extraction — practical
  evidence that PDFs can yield empty text layers, wrong reading order, page-label
  confusion, table failures, and OCR segmentation problems.

## Exit Gate

P10 may declare `SUCCESS` only after satisfying every criterion in the `P10 Final
Perfection Gate` in addition to the conditions below. The Final Perfection Gate
is the authoritative success definition; this table summarizes operational
blocking conditions and required checks.

P10 may finish as `SUCCESS` only when:

- every known user-reported defect class was investigated against the final
  product, including hard-wrap paragraph residue, page-crossing duplicate
  headings, bullet-glyph substitution, visible breadcrumb leakage, unlinked page
  citations, page-label drift, missing blank pages, source-index defects, and
  glossary defects;
- similar common PDF-to-Markdown residue classes were searched;
- every confirmed defect was repaired or explicitly recorded as blocked;
- every internal link resolves or is explicitly marked unresolved;
- every source-index, catalog, glossary, and source cross-reference page
  reference is exact or explicitly unresolved;
- every table in scope is verified against PDF evidence or explicitly blocked;
- page markers and anchors remain intact, valid, complete, sequentially coherent,
  and aligned to the selected source page-label convention;
- no layout-only index HTML remains;
- no visible generated breadcrumb metadata remains in rendered book content;
- no active HTML remains;
- no absolute, `work/`, or phase-staging paths remain in product-facing
  Markdown;
- CommonMark/GFM rendering-sensitive structures are valid;
- the rendered final Markdown received complete visual inspection or equivalent native rendered-view inspection, including targeted PDF confrontation and post-repair re-rendering for every suspicious code/prose boundary;
- source PDF hash verification has passed when a trusted prior hash exists;
- final Markdown is UTF-8 without BOM;
- rollback backup, pre/post hashes, and repair manifest records exist for every
  repair batch;
- the no-write idempotence validation pass produces zero new confirmed repairable
  findings;
- no P10 action introduced, removed, relaxed, or strengthened a master-prompt
  rule.

## Acceptance Criteria

- AC-01 P10 defines a mandatory post-P9 cleanup pass without changing the
  existing P1-P9 processing workflow or modifying, weakening, or expanding
  `master-prompt.md` rules in the integrated runtime phase.
- AC-02 P10 explicitly requires investigation of the user-reported defects and
  similar common final-product defects.
- AC-03 P10 provides repair strategies for missing anchors, non-deterministic
  anchors, broken links, table grid drift, duplicate/substitute indexes, source
  index exactness, layout-only HTML, indentation defects, page-marker paragraph
  splits, numbered-list indentation, asset path residue, and renderer
  instability.
- AC-04 P10 preserves source fidelity by forbidding paraphrase, unsupported
  reconstruction, and unverified table or index changes.
- AC-05 P10 blocks or records every unresolved source-dependent issue instead of
  silently accepting a degraded final product.
- AC-06 P10 explicitly covers the real-world regression classes reported from
  final Markdown products: hard-wrapped paragraphs, duplicate headings at page
  transitions, bullet glyphs misread as `o`, visible breadcrumb leakage,
  unlinked page citations, page-label drift, missing blank pages, source `Index`
  omissions, and `Appendix A Glossary` reconstruction defects.
- AC-07 P10 requires `master-prompt.md` confrontation for breadcrumbs, index
  instructions, glossary instructions, page-marker policy, and deterministic
  anchors when that prompt is available.
- AC-08 P10 requires page references such as catalog citations, `109`, `110c`,
  ranges, Roman numerals, and appendix labels to be verified against the source
  PDF and linked only when they are exact page references.
- AC-09 P10 requires a source page-label map and requires blank or intentionally
  blank pages to be represented with page markers.
- AC-10 P10 requires any corrected product to update manifests, reports, hashes,
  and validation artifacts so the downloadable package reflects the repaired
  final state.
- AC-11 P10 requires rendered-view visual forensics over the final Markdown,
  supports native visualizers or deterministic screenshot-based inspection, maps
  visual anomalies back to Markdown and PDF evidence, and re-renders repaired
  regions before success.
