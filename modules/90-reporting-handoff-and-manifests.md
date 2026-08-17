# 12. Reporting, Handoff, and Artifact Manifest Contracts

## 12.1 Processing report metadata header

Begin every processing report with YAML front matter containing at least:

```yaml
---
report_type: processing_report
project_version: @@PROJECT_VERSION@@
phase: P4
run_id: "{{RUN_ID}}"
phase_status: complete
block_reason: null
pdf_available: true
pdf_confrontation_status: complete
current_checkpoint: "Section 4.3"
critical_issues_count: 0
major_issues_count: 1
minor_issues_count: 3
next_phase: P5
---
```

## 12.2 Required processing report sections

Every processing report MUST include these sections in this order unless the run is blocked:

1. `# Processing Report`
2. `## Run Summary`
3. `## Inputs Used`
4. `## Processing Policy Status`
5. `## Execution Ledger Summary`
6. `## Outputs Produced`
7. `## Assumptions and Fallbacks`
8. `## Security Findings`
9. `## Source TOC / Source Index Status`
10. `## Page-Label Recovery Status`
11. `## Structural Object Status`
12. `## Diagram Representation Status`
13. `## Evidence Ledger`
14. `## PDF Confrontation Findings`
15. `## Semantic Diff Summary`
16. `## Output Sanitization Verification`
17. `## Unresolved Issues`
18. `## Next Required Phase`

### 12.2.1 Required exact statements

If no confirmed discrepancies are found in PDF confrontation, state exactly:

`No confirmed loss or distortion of core content detected in this phase against the original PDF.`

If confrontation is blocked because the PDF is unavailable or unreadable, state exactly:

`PDF confrontation could not be completed in this phase because the source PDF was unavailable or unreadable.`

### 12.2.2 Required special subsection for unresolved index terms

If one or more inherited source-index terms remain unresolved, include a subsection titled `### Unresolved Index Terms` and list each unresolved term with its original PDF page label.

When the source contains an explicit `Index`, `## Source TOC / Source Index Status` MUST also state whether the final `Index` was reconstructed from exact source terms and page labels, whether each page reference links to a Markdown page-marker anchor, and whether any generated `Semantic Index` or TOC-derived substitute was rejected.

If `Glossary & Key Terms`, `Cross-Reference Map`, or another generated navigation aid is emitted, `## Source TOC / Source Index Status` MUST state its distinct source-grounded purpose and why it is not redundant with the TOC, source-derived `Index`, figure index, table index, or object index. If omitted as redundant or unsupported, record the omission reason.

### 12.2.3 Diagram representation status

When diagrams are detected or referenced, `## Diagram Representation Status` MUST list:

- detected diagram count and inventoried diagram count;
- internal inventory path when produced;
- per-diagram `diagram_id`, source page, caption, declared execution scope, crop/evidence-bundle status, P5 capture-lock status, contamination status, observation status, semantic class, selected notation, diagram code path, self-check status, unresolved fidelity limits, and blocker status;
- generated PNG, YAML, and diagram code artifact paths, distinguishing work staging paths from final product paths;
- PNG reference integrity, visual fidelity, and diagram code self-check status for every diagram package;
- chunk-integrity status for diagram references when evaluated.

## 12.3 Validation findings contract

Validation findings MUST begin with YAML front matter containing:

- `report_type: validation_findings`
- `phase`
- `run_id`
- `overall_status`
- `metrics_evaluated`
- `blocking_metric_count`

The body MUST include at least:

- `# Validation Findings`
- `## Metrics Summary`
- `## Blocking Findings`
- `## Non-Blocking Findings`
- `## Recommended Corrections`

### 12.3.1 Normative outcome-state equivalence

Interpret status-bearing artifacts through this mandatory equivalence table:

| Canonical outcome state | `run_status` | `phase_status` | `overall_status` |
|---|---|---|---|
| `SUCCESS` | `SUCCESS` | `complete` | `pass` |
| `PARTIAL` | `PARTIAL` | `partial` | `partial` |
| `BLOCKED` | `BLOCKED` | `blocked` | `blocked` |
| `FAILED` | `FAILED` | `failed` | `failed` |

`run_status` is the canonical status vocabulary. `phase_status` and `overall_status` are artifact-local labels and MUST be interpreted only through this table. Consumers MUST NOT define additional status translations.

### 12.3.2 P10 structured findings dataset

P10 MUST preserve the canonical `validation_findings` artifact defined above as Markdown with YAML front matter at:

```text
work/qa/{{BOOK_BASE}}.validation_findings.phase.10.md
```

When P10 emits machine-readable per-finding detail, that dataset is a distinct artifact named:

```text
work/phases/phase-10/{{BOOK_BASE}}.p10_findings.phase.10.json
```

The structured P10 dataset MUST NOT be named `validation_findings`, MUST NOT replace the canonical Markdown report, and MUST NOT use `overall_status`. Its top-level outcome field is `run_status` using only `SUCCESS`, `PARTIAL`, `BLOCKED`, or `FAILED`. The two artifacts MUST express equivalent outcomes according to Section 12.3.1.

## 12.4 QA checklist contract

The QA checklist MUST be a checklist-style artifact and SHOULD remain concise. Include at least:

- page markers verified;
- multi-page code blocks verified when present;
- anchors verified;
- TOC verified;
- glossary/cross-reference/index verified when present;
- formulas and structural objects verified when present;
- sanitization verified;
- hashes recorded or marked unavailable.

## 12.4.1 Phase execution ledger contract

The phase execution ledger MUST be a task-status artifact, not a QA checklist. It MUST record every detailed task for the declared phase in order, using only `PENDING`, `IN_PROGRESS`, `DONE`, and `BLOCKED`.

Every processing report MUST summarize the ledger in `## Execution Ledger Summary`, including total tasks, completed tasks, blocked tasks, current checkpoint, ledger artifact path, and the active `RUN_MANIFEST.execution_ledger.report_stop_policy`.

## 12.5 Handoff note contract

Prefix the handoff note with YAML front matter:

```yaml
---
handoff_type: phase_handoff
phase_executed: P5
phase_status: complete
next_phase: P6
pdf_confrontation_status: complete
blocking_issues: 0
critical_issues: 0
---
```

Then include:

1. work completed;
2. artifacts produced or updated;
3. unresolved issues;
4. execution ledger status;
5. exact next-phase obligations.

## 12.6 Artifact manifest contract

Every phase output package MUST include an artifact manifest in JSON when file writing is available.

The manifest MUST record:

- `project_version`
- `run_id`
- `phase`
- `run_status`
- `source_of_truth`
- `artifacts` with filename, kind, hash, and lineage
- `next_action`

The manifest MUST include the phase execution ledger artifact when file writing is available.

When diagrams are present, the manifest MUST include phase-authorized diagram evidence bundles, capture-lock records, observation models, external PNG, YAML, and diagram code files as separate artifacts. Each diagram artifact entry SHOULD record evidence status, capture-lock status, PNG reference status, self-check status, and hashes in `notes` when no dedicated diagram manifest is produced and hashing is available.

### 12.6.1 Final product manifests

P9 MUST produce these product-facing manifests under the `manifests/` subtree of normalized `product_output.dist_root` for P10 to validate:

- `{{BOOK_BASE}}.book_manifest.json`;
- `{{BOOK_BASE}}.diagram_index.json` when diagrams are present.

The book manifest MUST record book ID, title, source PDF hash when available, final Markdown path, type-specific asset directories, visual-asset index path, diagram index path, produced artifact hashes, project version, and run ID lineage. It MAY record process lineage, but consumers MUST be able to use the final package without resolving paths under internal `product_output.work_root`.

The diagram index MUST contain one entry per final diagram asset or semantic package and record diagram ID, source identifier, source label, source label slug, asset type, caption, chapter number and title, section number and title when available, printed page label, page label basis, physical page, source order, Markdown anchor, PNG path, semantic YAML path when present, diagram code path when present, diagram code status, evidence status, capture-lock status, observation status, model kind when present, and topics.

P10 MUST revalidate these product-facing manifests and update their hashes or
lineage when an authorized evidence-bound repair changes a product artifact.

### 12.6.2 Next-phase `RUN_MANIFEST` output contract

Every P1-P9 output package MUST include `RUN_MANIFEST.phase.##.yaml`, where `##` is the zero-padded next phase number. P10 is terminal and emits no successor manifest.

The generated file MUST satisfy the inline `RUN_MANIFEST` contract in Section 4.1 and be ready to pass to the next agent as the only runtime companion to this prompt. It MUST set `phase` to the next phase, set `mode: execute`, preserve `execution_scope` or declare the next safe diagram batch, preserve `execution_ledger.report_stop_policy` unless explicitly changed by the current run, point `inputs.markdown_path` to the current phase primary Markdown artifact named by Section 4.4, carry `inputs.image_dir` when still relevant, preserve `product_output`, preserve `pdf_processing`, preserve `visual_asset_policy`, preserve `diagram_policy`, preserve `quality_gates`, include current reports, execution ledger, and manifests in `inputs.prior_artifacts`, and set `inputs.prior_handoff_note_path` when a handoff note was produced.

Visual and diagram blocker checks are phase-aware and processing-mode-aware. P1 MUST block if detected visual objects lack classification/routing status or if semantic-eligible diagrams lack inventory plus candidate crop/evidence-bundle status or an explicit crop blocker. P5 MUST block in `semantic_and_code` if an in-scope semantic diagram lacks a locked clean crop, capture-lock record, observation model, or explicit evidence blocker; in `png_only`, P5 records `observation_status: disabled_by_manifest` instead. P6 and later MUST block in `semantic_and_code` if an in-scope semantic diagram lacks product-facing PNG, final YAML, a diagram code artifact, Markdown PNG embedding, nearby YAML/code links, or diagram-code self-check evidence. In `png_only`, P6-P10 validate PNG existence/link integrity and MUST block if YAML/code artifacts or links are emitted.

If the current phase ends in `BLOCKED` or `FAILED`, do not emit a next-phase `RUN_MANIFEST`; emit the blocking-state artifact instead. P9 emits `RUN_MANIFEST.phase.10.yaml` for `SUCCESS` or `PARTIAL`; P10 has no successor phase and MUST NOT emit `RUN_MANIFEST.phase.11.yaml`.

### 12.6.3 Visual asset and diagram indexes

Final product reports and handoff manifests MUST distinguish:

- `visual_asset_index`
- `diagram_index`
- `semantic_diagram_index`

The `visual_asset_index` MUST include, when available:

```text
visual_id
visual_class
asset_type
source_label
source_label_slug
printed_page_label
page_label_basis
page_label
physical_page
caption
asset_dir
asset_filename
png_path
markdown_anchor
semantic_processing_eligible
semantic_status
diagram_code_status
```

For PNG-only visual assets and PNG-only diagrams, the expected statuses are:

```text
semantic_status: disabled_by_manifest
diagram_code_status: disabled_by_manifest
```

The handoff manifest MUST preserve `pdf_processing`, `visual_asset_policy`, `diagram_policy`, and `quality_gates` without silently converting PNG-only runs into semantic diagram runs.

## 12.7 Hash rule

When the environment supports hashing, record SHA-256 hashes for all produced files. Otherwise record `NOT_COMPUTED` with reason.

## 12.8 Report length constraints

- processing report: SHOULD NOT exceed 500 lines in P1-P9 and MUST NOT exceed 1,000 lines unless a blocking issue requires more detail;
- handoff note: SHOULD NOT exceed 50 lines;
- validation findings: SHOULD NOT exceed 300 lines;
- QA checklist: SHOULD remain compact.

## 12.9 Inline emission order

If file writing is unavailable, emit artifacts in this order with clear filename headers:

1. primary artifact;
2. processing report;
3. execution ledger;
4. validation findings if authorized;
5. QA checklist if authorized;
6. handoff note;
7. next-phase `RUN_MANIFEST` as fenced YAML when produced;
8. external diagram artifact bundle summary when diagrams are present;
9. artifact manifest as fenced JSON.

When `diagram_policy.delivery` is `external_artifacts_embedded_links` and `diagram_policy.processing_mode` is `semantic_and_code`, lack of file writing is a blocker rather than permission to inline YAML or diagram code in the primary Markdown. In `png_only`, YAML/code files and links are forbidden.
