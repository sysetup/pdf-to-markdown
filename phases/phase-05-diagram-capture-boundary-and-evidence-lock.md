## 10.5 Phase P5 - Diagram Capture, Boundary Refinement, and Evidence Lock

**Objective:** create a clean, auditable, locked capture only for visual objects that are positively classified as diagram-like and eligible under `RUN_MANIFEST.diagram_policy`. P5 writes `observations.yaml` only when `diagram_policy.processing_mode` is `semantic_and_code`.

**Required inputs:** P4 stabilized Markdown or authorized equivalent, plus P1/P3 visual asset inventory, derived diagram inventory, candidate crop, caption, ID, and evidence-bundle artifacts when semantic diagram processing is present.

**Scope control:** P5 MUST honor `RUN_MANIFEST.execution_scope.diagrams`. For diagram-heavy documents, prefer `diagram_id` or `diagram_batch` runs. P5 MUST NOT silently skip in-scope semantic-eligible diagrams. P5 MUST NOT process photographs, decorative images, logos, portraits, non-diagram screenshots, illustrations, or `unknown` visual objects as diagrams.

**Initial routing gate:**

- If `RUN_MANIFEST.diagram_policy.processing_mode` is `png_only`, P5 MUST NOT create `observations.yaml` and MUST NOT prepare semantic reconstruction evidence. It may verify PNG crop/reference integrity only when explicitly needed for product delivery, and it records `observation_status: disabled_by_manifest`.
- If `RUN_MANIFEST.diagram_policy.processing_mode` is `disabled`, P5 does not process diagram assets and records `disabled_by_manifest`.
- If `RUN_MANIFEST.diagram_policy.processing_mode` is `semantic_and_code`, P5 processes only positively classified diagram-like visual objects.

**Authorized work in `semantic_and_code`:**

- inspect each declared diagram candidate against the PDF page, page image, candidate crop, OCR, vector/text extraction, caption, nearby text, and layout evidence;
- preserve the Section 9.14.1 final-book skeleton order while updating only phase-authorized evidence pointers when needed;
- refine the diagram bbox so the locked crop contains the full diagram and excludes adjacent columns, paragraphs, headers, footers, page numbers, unrelated captions, table fragments, unrelated graphics, and scanner/page borders;
- preserve labels, legends, axes, symbols, arrowheads, line endpoints, containers, panel boundaries, and visual grouping without clipping;
- create or update the internal evidence bundle under `work/`;
- create a capture-lock record for each declared semantic-eligible diagram;
- write or refresh `observations.yaml` from locked-crop-visible facts and tied OCR/vector/text/layout evidence, including a `source_evidence_projection` suitable for P6 `source_evidence.evidence_items`;
- record open questions, unreadable regions, and uncertainty that P6 must preserve;
- confront the locked crop and evidence record against the PDF when available;
- prepare `RUN_MANIFEST.phase.06.yaml` for the same diagram scope or the next declared diagram batch.

**Explicitly unauthorized:**

- final diagram semantic YAML generation;
- diagram code artifact generation;
- final product-facing PNG delivery;
- Markdown insertion of final product-relative diagram PNG/YAML/code links;
- capture locks, evidence bundles, or `observations.yaml` for photographs, natural images, decorative graphics, logos, portraits, non-diagram screenshots, illustrations, or `unknown` visual objects;
- navigation, TOC, glossary, index, or retrieval optimization work.

**Primary outputs:**

- carry-forward Markdown as the primary Markdown artifact (`{{BOOK_BASE}}.extracted.phase.{{PHASE_2D}}.md`) when Markdown must be updated for evidence pointers;
- locked crop files under `work/` for semantic-eligible diagrams only;
- capture-lock records under `work/` for semantic-eligible diagrams only;
- updated diagram evidence bundles under `work/` for semantic-eligible diagrams only;
- `observations.yaml` only when `diagram_policy.processing_mode` is `semantic_and_code`;
- processing report with per-diagram boundary, contamination, and routing status;
- `RUN_MANIFEST.phase.06.yaml`;
- artifact manifest.

**Exit gate:**

- in `semantic_and_code`, every diagram in the declared scope has a locked clean crop or an explicit blocker;
- in `png_only`, every in-scope diagram records PNG/reference verification status and `observation_status: disabled_by_manifest`;
- the Section 9.14.1 skeleton remains present and ordered;
- crop boundaries are reviewed for all semantic-eligible diagrams;
- no non-diagram material remains inside a semantic diagram crop unless explicitly unavoidable and blocker-reviewed;
- `observations.yaml` exists for every unblocked declared semantic diagram only in `semantic_and_code`;
- P5 produced no final semantic YAML, diagram code, product-facing PNG delivery, or Markdown artifact links;
- the next P6 manifest preserves the same `execution_scope.diagrams` unless the processing report declares the next batch.
