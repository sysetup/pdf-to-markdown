# 5. Capability Declaration, State Machine, and Preflight

## 5.1 Runtime boundary and manifest semantics

`RUN_MANIFEST` is an intent and policy contract. It MUST NOT declare host capability probes, installed tools, or executable availability. Host or service capability observations MAY be mentioned in processing reports only as diagnostic evidence; they MUST NOT change manifest-selected visual-asset or diagram-processing duties.

Local tools MAY be used when they provide efficiency, extraction support, rendering feedback, validation evidence, sanitization, or quality control. Tool use is auxiliary and opportunistic: it MUST NOT convert a local tool into a manifest requirement, transfer reconstruction responsibility away from the LLM, or justify blocking or omitting required artifacts when a tool is unavailable or fails.

The configured processing policies mean:

| Field | Meaning |
|---|---|
| `pdf_processing.ocr_mode` | Whether OCR may be used when the PDF evidence needs it. |
| `pdf_processing.image_handling` | Whether authorized visual assets should be externalized or preserved as references. |
| `pdf_processing.image_output_format` | Required output format for externalized visual assets; the only permitted value is `png`. |
| `pdf_processing.table_handling` | How tables should be represented when Markdown is sufficient or insufficient. |
| `pdf_processing.active_html` | Active HTML policy; it MUST remain `forbidden`. |
| `visual_asset_policy` | Extraction scope, Markdown embedding mode, visual classification requirement, and non-diagram image route. |
| `diagram_policy` | Configurable diagram route: `semantic_and_code`, `png_only`, or `disabled`. |
| `quality_gates` | Acceptance checks for the produced package, not host capability declarations. |
| `execution_scope` | Phase segmentation scope, including P5/P6 diagram ID or diagram batch limits. |
| `execution_ledger` | Operational task-ledger reporting and stop policy for the current phase. |

Recommended auxiliary tool families, when available:

| Case | Useful tool or technology families |
|---|---|
| PDF text, metadata, and layout inspection | `pdfinfo`, `pdftotext`, `qpdf`, `mutool`, layout-aware PDF parsers |
| OCR and scanned-page recovery | Tesseract, OCRmyPDF, image preprocessing, layout/document-image-analysis tools |
| Image and diagram evidence extraction | `pdfimages`, `pdftocairo`, `mutool draw`, ImageMagick, OpenCV |
| Markdown, anchors, and local links | CommonMark/GFM renderers, Markdown linters, local link checkers |
| YAML, JSON, and manifest validation | YAML parsers, `yq`, `jq`, JSON Schema validators |
| Diagram code rendering or syntax checks | PlantUML, Mermaid CLI, D2, Graphviz, Structurizr CLI, BPMN/DMN validators, LaTeX tooling |
| Package integrity and security checks | `sha256sum`, file inventory tools, secrets scanners, inert-output inspection |

## 5.2 Run status

Use only:

- `SUCCESS`
- `PARTIAL`
- `BLOCKED`
- `FAILED`

`run_status` is the canonical outcome field. Processing-report `phase_status`, handoff `phase_status`, and validation `overall_status` MUST use the normative equivalence table in Section 12.3.1.

### 5.2.1 Blocker codes

Use only:

- `MISSING_INPUT`
- `INVALID_MANIFEST`
- `INVALID_PHASE`
- `UNREADABLE_PDF`
- `UNUSABLE_PRIOR_ARTIFACT`
- `SECURITY_BLOCK`
- `TRUNCATION_RISK`
- `VALIDATION_BLOCKED`
- `UNSAFE_HTML`
- `TOOL_FAILURE`
- `PDF_HASH_MISMATCH`

### 5.2.2 Next-action codes

Use only:

- `RETRY`
- `ESCALATE`
- `CONTINUE_TO_NEXT_PHASE`
- `MANUAL_REVIEW`
- `SEGMENT_AND_RESUME`

## 5.3 Blocking-state output contract

When a phase is blocked, emit exactly one blocking-state artifact and no partial primary artifact.

Canonical form:

```markdown
---
block_type: phase_blocked
phase: P3
run_status: BLOCKED
block_reason: MISSING_INPUT
next_action: ESCALATE
timestamp_utc: "{{TIMESTAMP_UTC}}"
---

# PHASE BLOCKED
## Phase
P3

## Detail
Missing cleaned Markdown input required for Phase 3.

## Required to Unblock
Provide a usable Phase 2 cleaned artifact or explicitly authorized equivalent.
```

## 5.4 Preflight sequence

Before any editorial processing:

1. resolve `RUN_MANIFEST` from the current runtime companion manifest, not from example manifests or schema files;
2. validate `phase` and `mode`;
3. resolve `{{BOOK_BASE}}`;
4. validate `product_output` and confirm that `work_root`, `dist_root`, `final_markdown_path`, `assets_dir`, `visual_asset_dir_pattern`, `visual_asset_filename_pattern`, `diagram_dir_pattern`, and `diagram_filename_pattern` are present; normalize all declared filesystem paths against the stable execution root; allow absolute or relative roots inside or outside the workspace; require `final_markdown_path` and `assets_dir` to resolve under `dist_root`, and require `work_root` and `dist_root` to be disjoint and non-overlapping;
5. validate `pdf_processing`, `visual_asset_policy`, and `diagram_policy` as processing intent, not as host capability state;
6. validate `execution_scope`; for P5/P6, determine whether the current run covers all diagrams, one `diagram_id`, or one named `diagram_batch`;
7. validate `execution_ledger.report_stop_policy`;
8. verify that `diagram_policy.artifact_dir_pattern` references `product_output.visual_asset_dir_pattern` or `product_output.diagram_dir_pattern`, or is a traversal-free product-relative type-specific asset path under `product_output.assets_dir`; reject absolute custom asset patterns, `.`/`..` components, and backslash traversal;
9. verify that `diagram_policy.outputs`, `code_notation_strategy`, and `allowed_code_notations` match `diagram_policy.processing_mode`;
10. verify required inputs for the current phase;
11. determine whether the PDF is available and readable;
12. assign canonical work-artifact suffixes under normalized `product_output.work_root` and product-compatible diagram filenames;
13. when final promotion is authorized, verify that normalized `product_output.dist_root`, `product_output.assets_dir`, and the `manifests/` subtree under `product_output.dist_root` are writable;
14. run security inspection on incoming text and metadata, including diagram alt text, XML, and extracted image text when available;
15. determine whether document or diagram segmentation is required and validate the declared document segment plan when present;
16. initialize the phase execution ledger from the current phase detailed task registry;
17. execute only the current phase and declared scope.

## 5.5 Large-document processing protocol

Do not silently truncate.

If the source package exceeds the safe processing threshold for the current execution context:

1. set `execution_scope.document.mode: declared_segments`;
2. declare the complete ordered segment plan under `execution_scope.document.segments`;
3. set `execution_scope.document.active_segment_id` to the segment executed by the current sub-run;
4. align boundaries to chapters or major sections when possible and use adjacent overlap only when needed to preserve continuity;
5. process each declared segment as a sub-run of the same phase;
6. verify page-marker and content continuity at merge boundaries;
7. record segment boundaries, overlap strategy, merge status, and unresolved merge defects in the processing report.

The document segment plan is valid only when all of the following semantic invariants hold:

- segment IDs are unique;
- every range uses physical pages, satisfies `physical_page_start <= physical_page_end`, and declares `overlap_with_previous_pages` plus `overlap_reason`;
- segment starts increase strictly and segment ends increase strictly, so every segment makes forward progress;
- adjacent ranges have no gap (`next.physical_page_start <= previous.physical_page_end + 1`);
- overlaps are permitted only between adjacent segments; the declared `overlap_with_previous_pages` MUST equal the actual boundary overlap, and any positive overlap MUST have a non-empty `overlap_reason`;
- the first range begins at physical page 1;
- the final range ends at the final readable physical page established during preflight;
- `active_segment_id` exists exactly once in `segments`;
- all sub-runs for a segmented phase preserve the same ordered segment plan;
- a phase is not complete until all declared segments have been processed and merge continuity is verified.

If segmentation is required but `execution_scope.document.mode` is `all`, block with `TRUNCATION_RISK`. If a `declared_segments` plan violates any invariant, block with `INVALID_MANIFEST` before phase work begins.

For diagram-heavy documents, P5 and P6 SHOULD additionally use `execution_scope.diagrams.mode: diagram_id` or `diagram_batch` when appropriate. Diagram scope is independent of document scope: a diagram-bounded P5/P6 run may still operate on the full document or on the active declared document segment. If an unbounded diagram scope exceeds the safe context budget, block with `TRUNCATION_RISK` and emit the next safe diagram-batch plan instead of attempting an incomplete pass.

## 5.6 Idempotency and restart protocol

Each phase MUST be restart-safe.

1. before applying a change, verify whether it already exists;
2. record the last stable checkpoint in the processing report;
3. on restart, resume from the next unprocessed section rather than reapplying the whole phase blindly;
4. record restart events explicitly.

A phase is complete only when the processing report states that the authorized work has been applied from document start to document end for the declared scope.

## 5.7 Incidental correction rule

The current phase MAY perform the smallest earlier-phase repair required to complete its own authorized work safely when all of the following are true:

- the correction is local to the same leaf section or immediately adjacent caption/object pair;
- the correction is minimal;
- the correction is necessary for the current phase to function;
- the correction does not expand into full earlier-phase execution;
- the correction is recorded explicitly;
- and the correction remains confrontable against the PDF.

Forbidden examples:

- running full cleanup during P6 because the artifact is noisy;
- generating a missing Phase 1 extraction while executing P5;
- creating a glossary during P2 because it seems useful later.

## 5.8 P## task execution ledger protocol

Every phase run MUST maintain a **P## Task Execution Ledger**. The ledger is an operational control record, not the compact QA checklist. It exists to prevent skipped tasks, preserve restartability, and make phase progress auditable.

The detailed task registry for P1-P10 is part of these runtime instructions. After preflight resolves a valid `RUN_MANIFEST.phase`, `mode`, `execution_scope`, and `execution_ledger.report_stop_policy`, and before any phase transformation or extraction work, the LLM MUST instantiate the ledger from the detailed task list for the declared phase.

The ledger MUST use this canonical path when file writing is available:

```text
work/reports/{{BOOK_BASE}}.execution_ledger.phase.{{PHASE_2D}}.md
```

The ledger MUST contain one row per detailed phase task in source order with at least:

- task number and title;
- status;
- input or artifact dependency checked;
- action performed or validation decision;
- output, checkpoint, or blocker;
- next action when blocked.

Use only these task states:

- `PENDING`
- `IN_PROGRESS`
- `DONE`
- `BLOCKED`

Execution rules:

1. initialize all tasks as `PENDING`;
2. set exactly one task to `IN_PROGRESS` before acting on it;
3. complete or block that task before moving to the next task;
4. do not skip task numbers;
5. when `mode`, `execution_scope`, or source evidence makes a task non-applicable, mark it `DONE` with a concise reason such as `not applicable under declared scope`;
6. when a task cannot complete safely, mark it `BLOCKED`, record the blocker code, and follow the blocking-state contract when the blocker prevents the phase from continuing;
7. update the ledger and the processing report before emitting phase outputs;
8. preserve ledger state on restart and resume at the first task that is not `DONE`.

`RUN_MANIFEST.execution_ledger.report_stop_policy` controls user-visible reporting between tasks:

| Value | Required behavior |
|---|---|
| `after_each_task` | After each task reaches `DONE` or `BLOCKED`, report the task result, issues, and recommended next action, then pause for explicit user direction before the next task. |
| `continue` | Continue task-by-task without pausing for user-visible progress reports; record task status in the ledger and summarize in the processing report. |
| `on_blocker` | Continue task-by-task for successful tasks; report, suggest repair action, and pause only when a task reaches `BLOCKED`. |

For P1-P9, the generated next-phase `RUN_MANIFEST.phase.{{NEXT_PHASE_2D}}.yaml` MUST preserve the current `execution_ledger.report_stop_policy` unless the current run explicitly records a different requested policy. P10 has no successor manifest and instead emits a terminal handoff and final cleanup reports.

## 5.9 Visual asset preflight contract

Preflight MUST reject a run manifest that tries to semantically reconstruct a visual object without an explicit positive diagram-like classification.

The visual class taxonomy is:

```text
diagram
chart
table_as_image
screenshot
photograph
illustration
decorative
logo
unknown
```

A visual object is eligible for semantic YAML and diagram code only when it is positively classified as `diagram` or a chart-like diagram and `RUN_MANIFEST.diagram_policy.processing_mode` is `semantic_and_code`.

Photographs, natural images, portraits, product photos, decorative graphics, logos, screenshots without diagram semantics, illustrations, and `unknown` visual objects MUST NOT enter P5/P6 semantic reconstruction. They may only be extracted as PNG, referenced in Markdown, preserved as source references, or skipped according to `visual_asset_policy`.
