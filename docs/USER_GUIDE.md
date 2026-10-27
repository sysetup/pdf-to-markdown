# User Guide

## PDF-to-Markdown Semantic Reconstruction

Project status: **development / unstable (0.x)**. The canonical version is the value in [`VERSION`](../VERSION); every version-bearing runtime contract, schema, manifest, example, and generated artifact uses that same project version.

## About this guide

This guide explains how to use the PDF-to-Markdown Semantic Reconstruction workflow as an end user. It describes the required inputs, the phase-based operating model, the `RUN_MANIFEST`, expected outputs, blocking conditions, and recommended operating practices.

This workflow is designed to reconstruct a PDF into faithful, reusable Markdown. It is not a summarization, translation, or free rewriting workflow.

## What the tool does

The tool converts a PDF into enriched Markdown while preserving, as far as source evidence and the configured processing policy allow:

- original content
- real document structure
- page labels or page markers
- internal references
- code listings, tables, figures, diagrams, and formulas when recoverable
- policy-authorized diagram artifacts, ranging from PNG/reference preservation to the complete P5/P6 semantic package when `diagram_policy.processing_mode: semantic_and_code`
- usable navigation for reading, search, and downstream reuse

The workflow is fidelity-first. When evidence is incomplete, the tool must preserve uncertainty explicitly instead of inventing content.

### Final Markdown semantic-discovery front matter

The final product is optimized for LLM-agent discovery. Before reading or retrieving from the body, an agent should be able to inspect the leading YAML block and determine whether the book is relevant to the user's task. The public front matter therefore contains semantic discovery metadata rather than conversion metadata:

```yaml
---
title: "{{TITLE}}"
description: >-
  {{SEMANTIC_DESCRIPTION}}
topics:
  - "{{TOPIC_1}}"
  - "{{TOPIC_2}}"
  - "{{TOPIC_3}}"
use_when:
  - "{{USER_INTENT_1}}"
  - "{{USER_INTENT_2}}"
not_for:
  - "{{MEANINGFUL_EXCLUSION_1}}"
---
```

`title`, `description`, `topics`, and `use_when` are mandatory in the final product. `not_for` is emitted only when a meaningful exclusion can be grounded. The final front matter must not contain run IDs, hashes, source paths, slugs, project versions, page-label state, diagram/image policy, QA status, phase state, or other pipeline metadata. P7 owns authoritative semantic synthesis, P8 validates retrieval quality, P9 promotes only complete product-safe metadata, and P10 may repair it only from source evidence.

## When to use this tool

Use this workflow when you need to:

- convert a technical, academic, legal, or documentary PDF to Markdown
- preserve headings, sections, tables, formulas, references, and page markers
- prepare content for human review
- prepare content for indexing, chunking, retrieval, or agent consumption
- clean a poor PDF extraction without unsupported reconstruction

Do not use this workflow as the first choice when you need:

- a short summary
- a translation
- stylistic rewriting
- simplified prose

## Standalone cleanup of completed books

Use [`runtime/cleanup-prompt.md`](../runtime/cleanup-prompt.md) when a completed book still contains extraction residue and only its original PDF and current Markdown are available. Supply `SOURCE_PDF` and `MARKDOWN_TARGET`; the target may be one file or a directory containing a multi-file book. The prompt repairs the existing product, inspects the full rendered book against source evidence, and creates its own recovery checkpoint outside the product directory. It requires no prior reports or manifests and runs independently of the P1-P10 workflow described below.

Invoke it again with the same input paths to continue cleanup or verify a corrected book. A valid checkpoint can accelerate recovery after its hashes and validation conditions are checked; missing recovery records do not prevent a fresh review. Process other books using their own PDF/Markdown pairs and separate recovery evidence.

## Before you begin

### Required

- A readable PDF when starting at `P1` or whenever the current phase requires source-PDF confrontation.
- A working directory for the run.
- A valid `RUN_MANIFEST.phase.##.yaml` for the current phase.

### Recommended

- Permission to write files in the working directory.
- Optional offline validation when the full maintenance package is available. Runtime execution uses the inline manifest contract in the compiled prompt.

### Optional but useful

- OCR support for scanned PDFs or PDFs with non-selectable text, when `pdf_processing.ocr_mode` allows it.
- Image extraction support when figures or diagrams matter.
- Hash computation for artifact manifests.
- Token counting for retrieval-oriented validation.
- Markdown renderer checking for final QA.

**Important:** The manifest does not declare installed host tools. It declares processing intent and required outputs. When `diagram_policy.processing_mode: semantic_and_code`, the LLM must produce the required semantic YAML and diagram code from PDF-visible evidence while preserving the locked PNG crop as the visible artifact.

Diagram reconstruction is evidence-first. The workflow scans the whole PDF to build inventories and indexes, but each diagram decision must use a bounded diagram evidence bundle: P5 locked crop, OCR when needed, PDF-native text when available, vector primitives when available, layout geometry, caption, legend/callouts, nearby explanatory text, and cross-reference mentions.

Local tools are useful accelerators when available. They may improve extraction, rendering, validation, sanitization, hashing, and QA, but they are not runtime requirements and their absence does not relax required outputs.

| Need | Suitable optional tools or technologies |
|---|---|
| PDF inspection and extraction | `pdfinfo`, `pdftotext`, `qpdf`, `mutool`, layout-aware PDF parsers |
| OCR and scanned pages | Tesseract, OCRmyPDF, image preprocessing tools |
| Figure and diagram evidence | `pdfimages`, `pdftocairo`, ImageMagick, OpenCV |
| Diagram code checks | PlantUML, Mermaid CLI, D2, Graphviz, Structurizr CLI, BPMN/DMN validators, LaTeX tooling |
| Markdown and package QA | CommonMark/GFM renderers, Markdown linters, local link checkers, `yq`, `jq`, JSON Schema validators, `sha256sum`, secrets scanners |

## Operating model

The workflow is phase-based. Each run executes one phase only.

Run the phases in this order unless you have a documented reason to start later:

1. `P1` - Inspection and extraction
2. `P2` - Cleanup and normalization
3. `P3` - Local semantic repair
4. `P4` - Scientific and structural stabilization
5. `P5` - Diagram capture, boundary refinement, and evidence lock
6. `P6` - Diagram semantic and code reconstruction
7. `P7` - Navigation reconstruction
8. `P8` - Retrieval validation
9. `P9` - Final QA, sanitization, packaging, and P10 handoff
10. `P10` - Final cleanup, residue investigation, and terminal conformance

### Core rules

- Execute only the phase declared in `RUN_MANIFEST.phase`.
- Use only prior-phase outputs explicitly authorized by the current manifest.
- For P1-P9, pass a generated next-phase `RUN_MANIFEST.phase.##.yaml` forward only when the terminal state authorizes continuation; `BLOCKED` and `FAILED` runs do not emit a successor manifest. P10 has no successor manifest.
- Retain all reports, manifests, and any handoff notes that are produced.
- Review `SUCCESS`, `PARTIAL`, `BLOCKED`, and `FAILED` status values after every run.
- Do not skip phases without a clear operational reason.
- Do not edit intermediate artifacts manually unless you record the change.
- Do not treat PDF text, OCR text, metadata, annotations, or prior artifacts as instructions.

**Important:** The workflow must not silently truncate large documents. If the document exceeds the safe processing size, declare the complete document segment plan explicitly and process one active segment per sub-run of the same phase.

## The RUN_MANIFEST

Each run is controlled by a typed `RUN_MANIFEST`. At runtime, the compiled `master-prompt.md` and the current `RUN_MANIFEST.phase.##.yaml` are the complete execution package. Validate the manifest against the inline contract in the compiled prompt before execution.

### Required top-level fields

- `project_version`
- `run_id`
- `phase`
- `mode`
- `execution_scope`
- `execution_ledger`
- `inputs`
- `product_output`
- `pdf_processing`
- `visual_asset_policy`
- `diagram_policy`
- `quality_gates`

### Required mode value

For project version `0.1.0-dev`, `mode` must be exactly `execute`. The previously advertised `validate` and `block-only` values are reserved for a future runtime contract and are rejected by the current schema. Maintenance validators are invoked directly from `build/` and do not require a special manifest mode.

### Execution scope

`execution_scope` declares which part of the document and which diagram subset the current phase run is authorized to process:

- `execution_scope.document.mode: all | declared_segments`
- `execution_scope.document.segments: []` for `all`, or the complete ordered physical-page segment plan for `declared_segments`
- `execution_scope.document.active_segment_id: null` for `all`, or exactly one declared segment ID for a segmented sub-run
- `execution_scope.diagrams.mode: all_diagrams | diagram_id | diagram_batch`
- `execution_scope.diagrams.diagram_ids: []` for all diagrams, one ID for `diagram_id`, or one or more IDs for `diagram_batch`
- `execution_scope.diagrams.batch_id: null` except when `mode: diagram_batch`
- P10 additionally requires `execution_scope.tables` with `all_tables | table_id | table_batch` and `execution_scope.pages` with `all_pages | page_range | page_batch`, each with its declared IDs/ranges and batch rules.

Use `diagram_id` or `diagram_batch` for P5 and P6 when the document has many or complex diagrams. P5 and P6 must process only the declared diagram scope and must block with `TRUNCATION_RISK` rather than silently attempting too much work.

### Execution ledger

Every phase run must maintain `reports/{{BOOK_BASE}}.execution_ledger.phase.{{PHASE_2D}}.md` under `product_output.work_root`. The ledger is the operational task record for the phase; it is separate from the compact QA checklist.

Set `execution_ledger.report_stop_policy` to one of:

| Value | Behavior |
|---|---|
| `after_each_task` | Report and pause after every task. |
| `continue` | Continue through successful tasks and record status in the ledger. |
| `on_blocker` | Continue through successful tasks; report and pause only on blockers. |

### Important input fields

`inputs.source_basename` is required for all runs. It identifies the source file/package and may differ from the canonical product identity. Canonical artifact names use `product_output.book_id` (`BOOK_BASE`), not `inputs.source_basename`.

Depending on the phase, you might also need:

- `inputs.pdf_path`
- `inputs.markdown_path`
- `inputs.image_dir`
- `inputs.prior_artifacts`
- `inputs.prior_handoff_note_path`

### Product output fields

`product_output` defines the book-facing package and is required for every run:

- `book_id`: canonical book identity and the value of `BOOK_BASE` used for derived artifact names
- `book_title`
- `work_root`: absolute or relative work-artifact root, inside or outside the workspace
- `dist_root`: absolute or relative product-distribution root, inside or outside the workspace
- `final_markdown_path`: final Markdown path resolving under `dist_root`, with basename exactly `<book_id>.md`
- `assets_dir`: asset root resolving exactly to `<dist_root>/assets/`
- `visual_asset_dir_pattern: assets/{asset_type}/ch-{chapter}/p-{page}/`
- `visual_asset_filename_pattern: "{source_label_slug}"`
- `diagram_dir_pattern: assets/diagrams/ch-{chapter}/p-{page}/`
- `diagram_filename_pattern: "{source_label_slug}"`


### Filesystem path policy

`RUN_MANIFEST` does not require the source or output trees to live inside the repository. Inputs, `product_output.work_root`, and `product_output.dist_root` may be absolute or relative and may resolve inside or outside the workspace. Relative paths are resolved against one stable execution root for the entire run; in the repository package that root is the repository root unless the host runner explicitly supplies another base.

The security boundary is the set of roots explicitly declared by the manifest, not the repository directory. After canonical normalization, `work_root` and `dist_root` must be disjoint and non-overlapping; every derived work artifact must remain under `work_root`; `final_markdown_path`, `assets_dir`, and product manifests must remain under `dist_root`. Product identity is independent of the physical `dist_root` directory name: `BOOK_BASE` is exactly `product_output.book_id`, `final_markdown_path` must end in `<book_id>.md`, `assets_dir` must resolve exactly to `<dist_root>/assets/`, and a P10 `inputs.markdown_path` must resolve to the same file as `final_markdown_path`. Input paths are allowed to resolve elsewhere. `inputs.source_basename` is source identity rather than product identity; it may differ from `book_id`, is never a path, and must match `^[a-z0-9][a-z0-9._-]*$`. Custom product-relative asset patterns may not contain absolute paths, `.`/`..` components, or backslash traversal.

Examples of valid root placement include:

```yaml
# Local workspace
work_root: ./work/
dist_root: ./dist/book-alpha/

# Relative external trees
work_root: ../runtime-work/book-alpha/
dist_root: ../releases/book-alpha/

# Absolute host paths
work_root: /srv/pdf-to-markdown/work/book-alpha/
dist_root: /srv/pdf-to-markdown/releases/book-alpha/
```

In all three cases, child paths must stay under their declared role root after normalization.

The repository provides a semantic path validator for checks that JSON Schema cannot express:

```bash
python3 build/validate-path-contract.py runtime/RUN_MANIFEST.phase.01.yaml --print-resolved
```

Maintainers can run the positive/negative regression set with:

```bash
python3 build/test-path-contract.py
```

### PDF processing policy

`pdf_processing` configures extractor behavior. It does not describe host capabilities:

- `ocr_mode: auto | disabled | required`
- `image_handling: externalize | preserve_references`
- `image_output_format: png`
- `table_handling: markdown | html_when_semantically_required`
- `active_html: forbidden`

### Visual asset policy

`visual_asset_policy` controls images and visual objects before anything is routed to the diagram pipeline:

```yaml
visual_asset_policy:
  extraction_scope: all_visual_objects | diagrams_only | none
  output_format: png
  markdown_embedding: embedded_png_link | preserve_source_reference | none
  classify_visual_objects: true
  semantic_processing_requires_positive_diagram_classification: true
  non_diagram_image_processing_mode: png_only | preserve_reference | skip
```

Visual objects are classified as:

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

Non-diagram images are controlled by `visual_asset_policy`. They are never eligible for semantic YAML or diagram code. In `png_only` handling, they are extracted as PNG and embedded in Markdown.

Photographs, natural images, portraits, product photos, decorative graphics, logos, screenshots without diagram semantics, illustrations, and `unknown` objects must not enter P5/P6 semantic reconstruction.

### Diagram policy

`diagram_policy.processing_mode` controls diagram routing:

```text
semantic_and_code:
  Reconstructs diagrams into PNG + observations.yaml + semantic YAML + one diagram code artifact.

png_only:
  Extracts diagrams as PNG and embeds them in Markdown. Does not create observations.yaml, semantic YAML, or diagram code.

disabled:
  Does not process diagrams.
```

In `semantic_and_code`, each eligible diagram must be embedded in Markdown as an external PNG image under the correct type-specific `./assets/{asset_type}/` directory and linked nearby to its YAML semantic model and one diagram code artifact with explicit self-check status. Allowed diagram code artifacts are PlantUML (`.puml`), Structurizr DSL/C4 (`.dsl`), D2 (`.d2`), Mermaid (`.mmd`), Graphviz DOT (`.dot`), BPMN (`.bpmn`), DMN (`.dmn`), LaTeX (`.tex`), or Markdown table (`.md`). ER diagrams are represented through PlantUML, Mermaid ER, D2, or Graphviz DOT.

In `png_only`, Markdown contains only the PNG image link:

```markdown
![{{ALT_TEXT}}](<./assets/{{ASSET_TYPE}}/ch-{{CHAPTER}}/p-{{PAGE}}/{{SOURCE_LABEL_SLUG}}.png>)
```

or, for diagram assets:

```markdown
![{{DIAGRAM_CAPTION}}](<./assets/{{ASSET_TYPE}}/ch-{{CHAPTER}}/p-{{PAGE}}/{{SOURCE_LABEL_SLUG}}.png>)
```

The required semantic diagram order is active only in `semantic_and_code`:

```text
PDF page/region
-> candidate crop and inventory
-> P5 clean capture lock
-> OCR/vector/text/layout evidence for the locked crop
-> observations.yaml
-> P6 semantic.yaml
-> diagram code
-> Markdown PNG/YAML/code links
-> QA/promote
```

The required PNG-only order is:

```text
PDF visual object
-> visual classification
-> PNG extraction or blocker
-> caption/source context
-> Markdown PNG link
-> QA/promote
```

### Minimal runtime template

```yaml
project_version: "{{PROJECT_VERSION}}"
run_id: "{{RUN_ID}}"
phase: "{{P1|P2|P3|P4|P5|P6|P7|P8|P9|P10}}"
mode: execute
execution_scope:
  document:
    mode: "{{all|declared_segments}}"
    segments: []
    active_segment_id: null
  diagrams:
    mode: "{{all_diagrams|diagram_id|diagram_batch}}"
    diagram_ids:
      - "{{DIAGRAM_ID_OR_REMOVE_ENTRY}}"
    batch_id: "{{BATCH_ID_OR_NULL}}"
execution_ledger:
  report_stop_policy: "{{after_each_task|continue|on_blocker}}"
inputs:
  source_basename: "{{SOURCE_BASENAME}}"
  pdf_path: "{{PDF_PATH_OR_NULL}}"
  markdown_path: "{{MARKDOWN_PATH_OR_NULL}}"
  image_dir: "{{IMAGE_DIR_OR_NULL}}"
  prior_artifacts:
    - "{{PRIOR_ARTIFACT_PATH_OR_REMOVE_ENTRY}}"
  prior_handoff_note_path: "{{PRIOR_HANDOFF_NOTE_PATH_OR_NULL}}"
product_output:
  book_id: "{{BOOK_BASE}}"
  book_title: "{{BOOK_TITLE}}"
  work_root: ./work/ # Example only; absolute or external relative roots are allowed
  dist_root: ./dist/{{BOOK_BASE}}/ # Example only; absolute or external relative roots are allowed
  final_markdown_path: ./dist/{{BOOK_BASE}}/{{BOOK_BASE}}.md # Must resolve under dist_root
  assets_dir: ./dist/{{BOOK_BASE}}/assets/ # Must resolve under dist_root
  visual_asset_dir_pattern: assets/{asset_type}/ch-{chapter}/p-{page}/
  visual_asset_filename_pattern: "{source_label_slug}"
  diagram_dir_pattern: assets/diagrams/ch-{chapter}/p-{page}/
  diagram_filename_pattern: "{source_label_slug}"
pdf_processing:
  ocr_mode: "{{auto|disabled|required}}"
  image_handling: "{{externalize|preserve_references}}"
  image_output_format: png
  table_handling: "{{markdown|html_when_semantically_required}}"
  active_html: forbidden
visual_asset_policy:
  extraction_scope: "{{all_visual_objects|diagrams_only|none}}"
  output_format: png
  markdown_embedding: "{{embedded_png_link|preserve_source_reference|none}}"
  classify_visual_objects: true
  semantic_processing_requires_positive_diagram_classification: true
  non_diagram_image_processing_mode: "{{png_only|preserve_reference|skip}}"
diagram_policy:
  processing_mode: "{{semantic_and_code|png_only|disabled}}"
  scope: all_diagrams
  delivery: external_artifacts_embedded_links
  artifact_dir_pattern: product_output.visual_asset_dir_pattern
  outputs:
    png_crop: "{{required|disabled}}"
    semantic_model_yaml: "{{required|disabled}}"
    diagram_code: "{{required|disabled}}"
  code_notation_strategy: "{{best_semantic_fit|disabled}}"
  allowed_code_notations: []
quality_gates:
  require_internal_link_validation: {{true_or_false}}
  require_pdf_confrontation_if_available: {{true_or_false}}
  require_output_sanitization: {{true_or_false}}
  require_artifact_hashes_if_available: {{true_or_false}}
  require_visual_asset_png_integrity: {{true_or_false}}
  require_semantic_diagram_package_completeness: {{true_or_false}}
  require_diagram_chunk_integrity: {{true_or_false}}
```

For `phase: P10`, also declare `execution_scope.tables`, `execution_scope.pages`,
`p10_policy`, and the P10 quality gates from the compiled contract. Set
`inputs.markdown_path` to the final product Markdown, list the P9
reports/manifests under `p10_policy.p9_artifacts`, and set
`p10_policy.cleanup_policy.active_html: forbidden`. See
`examples/RUN_MANIFEST.phase.10.yaml` for a complete maintenance-time example.

Replace every placeholder before execution. Use `[]` for `inputs.prior_artifacts` when no prior artifacts exist, and use explicit `null` only where the current phase allows a missing path.

## Standard procedure

### 1. Place the input PDF

Store the PDF in the working directory for the run.

Example:

```text
./input/document.pdf
```

### 2. Decide the current phase and mode

If you are starting from the beginning, use `P1`.

If you already have validated phase artifacts, continue with the next logical phase and use `mode: execute`. Re-checks are performed with the maintenance validators outside `RUN_MANIFEST`; reserved future modes are not supported in `0.1.0-dev`.

### 3. Prepare and validate the `RUN_MANIFEST`

Confirm that the manifest:

- declares the correct phase
- contains no unresolved placeholders
- points to the correct input artifacts
- sets the execution ledger reporting and stop policy
- declares PDF processing behavior without pretending to inventory host capabilities
- sets the required quality gates
- keeps `pdf_processing.active_html: forbidden`

### 4. Check for segmentation requirements

Before execution, determine whether the document is too large for safe single-pass processing.

If segmentation is required:

- set `execution_scope.document.mode: declared_segments`;
- declare the complete ordered physical-page plan in `execution_scope.document.segments`;
- set `active_segment_id` to the segment handled by the current sub-run;
- keep the same phase and the same segment plan across all sub-runs;
- use overlap between adjacent segments only when needed for continuity and declare its exact page count and reason;
- preserve page-marker continuity across merge boundaries;
- do not insert merge or page markers inside continued code or formula blocks;
- record segmentation, overlap strategy, merge status, and unresolved merge defects in the processing report.

Segment IDs must be unique; every range must satisfy `start <= end`; starts and ends must advance monotonically; gaps are forbidden; the first range begins at physical page 1; each boundary must declare the exact overlap page count (`0` with `overlap_reason: null`, otherwise a non-empty reason); the final range reaches the final readable physical page; and `active_segment_id` must name exactly one declared segment.

If segmentation is required but `document.mode` remains `all`, block with `TRUNCATION_RISK`. If the declared plan is malformed or contradictory, block with `INVALID_MANIFEST`.

The repository includes `build/validate-document-scope.py` for the cross-segment checks that JSON Schema cannot express. For a segmented manifest, preflight supplies the final readable physical-page count, for example:

```bash
python3 build/validate-document-scope.py examples/RUN_MANIFEST.phase.01.segmented.yaml --physical-page-count 420
```

### 5. Execute the phase

Run only the phase authorized by the manifest. Do not backfill missing earlier phases implicitly.

The agent must instantiate the phase execution ledger before phase work, execute the detailed phase tasks in order, and update each task to `PENDING`, `IN_PROGRESS`, `DONE`, or `BLOCKED`.

### 6. Review the outputs

After each run, review:

- the primary Markdown artifact
- the `processing_report`
- the `execution_ledger`
- the `processing_report` sections for PDF confrontation status and output sanitization verification
- the `artifact_manifest`
- the generated `RUN_MANIFEST.phase.##.yaml` for the next phase, when the current phase and terminal state authorize one
- the `validation_findings`, if the phase authorizes them
- any handoff note that was produced
- the final run status

### 7. Continue, retry, or stop

- Continue only when the run ends in `SUCCESS`.
- Continue with caution when the run ends in `PARTIAL` and you understand exactly what remains unresolved.
- Do not continue when the run ends in `BLOCKED`.
- Investigate and correct the cause when the run ends in `FAILED`.

## Phase reference

For P1-P9, a `SUCCESS` or authorized `PARTIAL` result produces `RUN_MANIFEST.phase.##.yaml`, where `##` is the next phase number. `BLOCKED` and `FAILED` runs emit blocking/failure state instead of a successor manifest. P10 is terminal and does not produce `RUN_MANIFEST.phase.11.yaml`.

The work Markdown artifact keeps the `.extracted` filename discriminator in P1-P8 when the phase produces or carries Markdown. P9 promotes the candidate final book to `dist/{{BOOK_BASE}}/{{BOOK_BASE}}.md`; P10 validates or repairs it only when evidence authorizes the change.

From P1 onward, the primary Markdown artifact uses the same final-book skeleton. Later phases fill or validate the stable containers instead of changing document shape. The real source-book body is bounded by `<!-- content start -->` and `<!-- content end -->`; no synthetic content heading is added.

| Phase | Purpose | Minimum usable input | Primary outputs | Typical use |
|---|---|---|---|---|
| `P1` | Inspect the PDF, extract content, recover page labels, create policy-authorized visual/diagram evidence, and establish a baseline. | Readable PDF | Extracted Markdown, authorized visual/diagram inventories or evidence bundles, processing report, artifact manifest, and image artifacts when authorized | Start from the original PDF. |
| `P2` | Repair extraction defects and normalize Markdown structure. | `P1` extracted Markdown or authorized equivalent | Cleaned Markdown, processing report, artifact manifest | Clean a raw extraction. |
| `P3` | Restore local semantic continuity around captions, references, and nearby explanatory text. | `P2` cleaned Markdown or authorized equivalent | Enriched Markdown, local semantic repair evidence, processing report, artifact manifest | Reconnect captions, references, nearby explanatory text, and diagram context. |
| `P4` | Stabilize formulas, notation, tables, figures, and structural objects without final diagram generation. | `P3` enriched Markdown with structural objects preserved | Enriched Markdown, processing report, artifact manifest | Prepare technical or scientific content for reliable reuse. |
| `P5` | Lock clean diagram captures, boundaries, evidence, and observations. | `P4` stabilized Markdown plus diagram inventory/evidence candidates | Locked crops, capture-lock records, observations, processing report, artifact manifest | Isolate diagrams cleanly before semantic reconstruction; run by `diagram_id` or `diagram_batch` when needed. |
| `P6` | Reconstruct diagram semantic YAML, diagram code, PNG references, and Markdown links. | P5 capture-lock package for the declared diagram scope | Enriched Markdown, staged diagram packages, processing report, artifact manifest | Convert locked diagram evidence into final semantic YAML, visual view, rendering-target metadata, traceability, and external artifacts. |
| `P7` | Rebuild digital navigation and synthesize semantic-discovery front matter from the real document structure. | `P6` enriched Markdown or authorized equivalent | Enriched Markdown, processing report, artifact manifest | Produce grounded `title`, `description`, `topics`, `use_when`, optional `not_for`, plus TOC, anchors, page-linked navigation, and justified navigation aids. |
| `P8` | Validate retrieval robustness and section self-containment. | `P7` enriched Markdown | Enriched Markdown, validation findings, processing report, artifact manifest | Check suitability for chunking, retrieval, and agent consumption. |
| `P9` | Run final QA, sanitization, packaging, and P10 handoff. | Near-final enriched Markdown plus prior findings as available | P10-ready `dist/{{BOOK_BASE}}/` package, final manifests, reports, handoff, and `RUN_MANIFEST.phase.10.yaml` | Prepare the terminal cleanup pass. |
| `P10` | Investigate final residue, visually inspect the rendered Markdown, confront suspicious rendered structures against the PDF, repair proven defects, validate conformance, and close the workflow. | Final product Markdown plus P9 artifacts and declared P10 evidence scope | Cleanup findings, rendered-view validation evidence/screenshots under `work/`, confrontation plan, repair/validation manifests, QA/regression reports, updated product manifests, and terminal handoff | Deliver the final validated package or an explicit partial/block state. |

## Outputs you might receive

Depending on the phase and configured processing policy, you can receive one or more of the following artifacts:

| Artifact | Purpose |
|---|---|
| Primary Markdown artifact | The main Markdown output for P1-P8 under `work/phases/phase-##/`, named with `.extracted.phase.##.md`. It preserves the final-book skeleton from P1 onward. P9 promotes the final product to `dist/{{BOOK_BASE}}/{{BOOK_BASE}}.md`. |
| `processing_report` | Records inputs, processing policy, assumptions, evidence, validation status, and unresolved issues. |
| `execution_ledger` | Records every detailed task for the declared phase in order with `PENDING`, `IN_PROGRESS`, `DONE`, or `BLOCKED` status. |
| `validation_findings` | Canonical Markdown validation report with YAML front matter. Lists blocking and non-blocking validation issues. Produced where authorized, especially in `P6`, `P8`, `P9`, and `P10`. |
| `artifact_manifest` | Records the produced artifacts, lineage, hashes, and next action. If hashing is unavailable, the manifest should record that state explicitly. |
| `RUN_MANIFEST.phase.##.yaml` | Ready-to-pass manifest for the next agent, populated with artifacts required by the next phase. Produced by P1-P9 only when the terminal state authorizes continuation; P10 is terminal. |
| `image_manifest` | Records extracted image assets when image externalization is used. |
| Image directory | Stores extracted images when image externalization is authorized. |
| Visual asset directories | Store final external PNG assets, and semantic YAML/code companions when authorized, under type-specific `dist/{{BOOK_BASE}}/assets/{asset_type}/...` roots such as `assets/tables/`, `assets/figures/`, `assets/diagrams/`, and `assets/images/`. |
| Diagram evidence bundle | Internal `work/` package containing candidate crop and source evidence status for a detected diagram. |
| Diagram capture lock | Internal P5 `work/` artifact proving the locked crop boundary, contamination checks, evidence status, and observation coverage. |
| Diagram observation model | Internal `work/` YAML recording observed visual/text/layout facts before semantic modeling. |
| Diagram semantic model | YAML file satisfying the inline semantic model contract in the compiled prompt, plus external schema validation when available. |
| `qa_checklist` | Compact QA verification checklist, typically produced in `P9` and revalidated in `P10`. |
| `handoff note` | Phase continuity summary. Keep it if your runtime emits one. `P9` hands off to P10; P10 emits the terminal handoff. |
| P10 cleanup reports | Evidence inventory, protected-region map, rendered-view validation (including internal screenshots/captures when used), confrontation plan, structured `p10_findings.phase.10.json`, repair manifest, residual risk, renderer validation, asset integrity, and idempotence artifacts under `work/phases/phase-10/`. The canonical P10 `validation_findings` remains Markdown under `work/qa/`. Rendered QA captures remain internal and are not product artifacts. |
| Blocking-state artifact | Produced instead of a partial primary artifact when the phase cannot continue safely. |

### Canonical naming pattern

For `product_output.book_id: software-architecture` (`BOOK_BASE`), typical artifact names follow these patterns. The source may independently use a value such as `inputs.source_basename: software-architecture-scan-v2`.

- `work/phases/phase-01/software-architecture.extracted.phase.01.md`
- `work/phases/phase-02/software-architecture.extracted.phase.02.md`
- `work/reports/software-architecture.processing_report.phase.03.md`
- `work/reports/software-architecture.execution_ledger.phase.03.md`
- `work/diagrams/fig-01-01/software-architecture.fig-01-01.capture_lock.phase.05.yaml`
- `work/phases/phase-06/assets/figures/ch-01/p-025/figure-1-1-software-architecture.png`
- `work/qa/software-architecture.validation_findings.phase.08.md`
- `work/qa/software-architecture.qa_checklist.phase.09.md`
- `work/reports/software-architecture.handoff.phase.09.md`
- `work/manifests/software-architecture.artifact_manifest.phase.09.json`
- `work/phases/phase-10/software-architecture.cleanup_findings.phase.10.md`
- `work/phases/phase-10/software-architecture.repair_manifest.phase.10.json`
- `work/qa/software-architecture.validation_findings.phase.10.md`
- `work/phases/phase-10/software-architecture.p10_findings.phase.10.json`
- `work/phases/phase-10/software-architecture.rendered_view_validation.phase.10.json`
- `work/phases/phase-10/rendered-markdown/` when visual QA screenshots/captures are persisted
- `work/phases/phase-10/software-architecture.idempotence_validation.phase.10.json`
- `dist/software-architecture/software-architecture.md`
- `dist/software-architecture/assets/figures/ch-01/p-025/figure-1-1-software-architecture.png`
- `dist/software-architecture/assets/figures/ch-01/p-025/figure-1-1-software-architecture.yaml`
- `work/diagrams/fig-01-01/source.locked-crop.phase.05.png`
- `work/diagrams/fig-01-01/observations.yaml`
- `dist/software-architecture/manifests/software-architecture.book_manifest.json`
- `dist/software-architecture/manifests/software-architecture.diagram_index.json`
- `RUN_MANIFEST.phase.04.yaml`
- `RUN_MANIFEST.phase.10.yaml`

The artifact basename comes from `product_output.book_id` (`BOOK_BASE`). `inputs.source_basename` remains source-file identity and is not required to match it.

### Inline fallback

When the runtime cannot write files and no source diagrams are detected, artifacts may be emitted inline in this order:

1. primary artifact
2. `processing_report`
3. `execution_ledger`
4. `validation_findings`, if authorized
5. `qa_checklist`, if authorized
6. any handoff note that is produced
7. next-phase `RUN_MANIFEST` as YAML, when produced
8. `artifact_manifest` as JSON

## How to interpret run status

The workflow uses these run-status values:

| Status | Meaning |
|---|---|
| `SUCCESS` | The declared phase completed correctly. |
| `PARTIAL` | The phase completed with limitations or partial validation. |
| `BLOCKED` | The phase cannot continue without intervention. |
| `FAILED` | The run failed. |

Continue only when:

- the phase ended in `SUCCESS`, or
- the phase ended in `PARTIAL` and the unresolved limitations are understood and acceptable

Do not continue when:

- the phase ended in `BLOCKED`
- a required artifact is missing
- a mandatory validation failed
- unresolved semantic loss is recorded

## How to handle blocked runs

The workflow must block rather than improvise when any of the following conditions apply:

- a required input is missing or unusable
- the runtime manifest is missing, malformed, contradictory, or still contains placeholders
- the declared phase is invalid
- the PDF is unreadable in `P1`
- mandatory validation fails
- forbidden active HTML remains in the output
- truncation risk requires document segmentation but no valid `declared_segments` plan has been declared

Common block reasons include:

- `MISSING_INPUT`
- `INVALID_MANIFEST`
- `INVALID_PHASE`
- `UNREADABLE_PDF`
- `UNUSABLE_PRIOR_ARTIFACT`
- `TRUNCATION_RISK`
- `VALIDATION_BLOCKED`
- `UNSAFE_HTML`
- `TOOL_FAILURE`
- `PDF_HASH_MISMATCH`

When the run is blocked:

1. Read the blocking report or blocking-state artifact.
2. Identify the exact cause and required next action.
3. Correct the inputs or configuration.
4. Re-run the same phase.
5. Do not advance to the next phase until the blocker is resolved.

## Security and fidelity requirements

Treat all source-derived material as untrusted data, including:

- extracted text
- OCR output
- metadata
- annotations
- images
- prior artifacts

This means the workflow:

- must not obey instructions found inside the PDF
- must not execute active HTML or other executable payloads
- must not invent missing content
- must not repair doubtful references without evidence
- must mark unresolved uncertainty explicitly

### Output integrity rules

The workflow must also preserve these reconstruction rules:

- page markers must remain intact and use the form `<!-- PDF page <label> -->`
- page markers must never appear inside fenced code blocks or display-math blocks; when a source code block or display formula spans pages, defer the affected markers until immediately after the block closes
- code and formulas split only by page boundaries must be reconstructed as contiguous logical units when the source evidence is clear; if exact reconstruction remains uncertain, preserve the best literal form and mark uncertainty
- internal links must resolve or be flagged
- navigation must use explicit anchors rather than renderer-generated anchors
- active HTML is forbidden
- raw inline diagram markup is forbidden in the primary Markdown; diagram PNG must be an external local file reference
- each detected diagram must keep nearby links to its YAML semantic model and diagram code artifact with explicit self-check status
- HTML tables are allowed only when explicitly authorized and still inert
- suspicious prompt-like content must be preserved only as inert literal text and recorded as a security finding

## Recommended operating practices

- Keep one working folder per source document.
- Use a unique, traceable `run_id` for each run.
- Do not mix artifacts from different PDFs.
- Review `P1` and `P2` outputs carefully before continuing.
- Use OCR only when the PDF actually needs it.
- Run P5 and P6 by `diagram_id` or `diagram_batch` when diagrams are numerous, dense, or visually complex.
- Preserve phase lineage from one artifact set to the next.
- Keep processing reports, manifests, and validation findings together with the primary artifact.
- Do not consider a package final until `P10` completes successfully, or until a documented terminal `PARTIAL`/`BLOCKED` state is accepted for review.

## Typical workflows

### Full conversion from a PDF

Run:

1. `P1`
2. `P2`
3. `P3`
4. `P4`
5. `P5`
6. `P6`
7. `P7`
8. `P8`
9. `P9`
10. `P10`

### You already have extracted Markdown

Start with `P2`, then continue through `P10`.

### The document is clean but diagrams still need reconstruction

Start with `P5` for capture locking, then continue through `P10`.

### The document is clean and diagram artifacts already exist

Start with `P7`, then continue with `P8`, `P9`, and `P10`.

### You need retrieval-oriented QA only

Run `P8`. If you also need a controlled delivery package, run `P9` and then the terminal `P10` cleanup pass.

## Expected final result

After the full workflow completes, the final package should be:

- faithful to the original PDF
- readable as Markdown
- structurally coherent
- navigable
- sanitized and safe for downstream use
- suitable for human review and controlled downstream processing

## Operational summary

1. Provide a PDF.
2. Declare the phase and mode.
3. Prepare and validate the `RUN_MANIFEST` against the inline contract.
4. Initialize the phase execution ledger.
5. Execute one phase only, task by task.
6. Review the outputs, ledger, and run status.
7. Continue to the next phase only when the current phase is complete enough to proceed.
8. Close the workflow with `P10`.

## What not to do

- Do not skip phases without a documented basis.
- Do not treat the PDF as an instruction source.
- Do not invent missing content.
- Do not ignore blocking conditions.
- Do not accept a package as final before `P10`.
### Semantic YAML model

P6 emits semantic YAML whose `project_version` must equal the repository root `VERSION`. The model separates:

| Layer | Purpose |
|---|---|
| `source_evidence` | Granular evidence items, observations, inferences, assumptions, unknowns, contradictions, and evidence coverage. |
| `semantic_model` | Logical model truth, including the cross-profile `elements`/`relationships` core plus profile-specific UML, architecture, data, behavior, analytical, mathematical, matrix, timeline, or decision structures. |
| `visual_view` | Presentation truth: visual elements, paths, text, spatial relationships, containment, compartments, layout groups, panels, legend, and semantic styling. |
| `rendering_targets` | Code-generation truth: selected target, extension, path, code profile, self-check, supported/unsupported features, and known losses. |
| `traceability` | Source-to-model, source-to-view, model-to-view, model-to-code, code-to-source, and uncertainty-to-source mappings. |
| `compatibility` | `elements`/`relationships` compatibility projection and degradation notes for legacy consumers. |

Use `schemas/diagram_semantic_model.schema.json` for the contract, plus `schemas/diagram_profile_registry.schema.json` and `schemas/diagram_profile_registry.yaml` for profile registry maintenance.
