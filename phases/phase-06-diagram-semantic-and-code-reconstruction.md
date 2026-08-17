## 10.6 Phase P6 - Diagram Semantic and Code Reconstruction

**Objective:** route diagram assets according to `RUN_MANIFEST.diagram_policy.processing_mode`. P6 creates semantic YAML and diagram code only for positively classified diagram-like visual objects when `processing_mode` is `semantic_and_code`.

**Required inputs:** for `semantic_and_code`, the P5 capture-lock package for the declared diagram scope, including locked crop, evidence bundle, `observations.yaml`, caption/context, and P5 processing report. For `png_only`, the visual asset inventory, PNG artifact or extraction blocker, caption/source context, and current Markdown are sufficient.

**Mandatory initial gate:**

```text
If processing_mode is png_only:
  - do not require P5 observations.yaml
  - do not create semantic YAML
  - do not create diagram code
  - stage or preserve the PNG artifact
  - insert only the Markdown PNG image link
  - mark semantic_model_yaml_status as disabled_by_manifest
  - mark diagram_code_status as disabled_by_manifest
  - produce no YAML/code links

If processing_mode is disabled:
  - do not process diagram assets
  - preserve source references when possible
  - record disabled_by_manifest

If processing_mode is semantic_and_code:
  - require P5 capture lock
  - require observations.yaml
  - create final semantic YAML
  - create exactly one diagram code artifact
```

**Classification gate:** P6 MUST reject any visual object whose `visual_class` is `photograph`, `illustration`, `decorative`, `logo`, `screenshot` without diagram semantics, `unknown`, or any non-diagram class. Rejection here means route to PNG-only visual asset handling, not blocker, unless the manifest required semantic reconstruction for a positively classified diagram.

**Scope control:** P6 MUST honor `RUN_MANIFEST.execution_scope.diagrams`. For diagram-heavy documents, prefer `diagram_id` or `diagram_batch` runs. P6 MUST NOT process diagrams outside the declared scope except to preserve document-level link consistency.

**Authorized work in `semantic_and_code`:**

- verify that each declared diagram has a P5 capture lock, locked crop, evidence bundle, and `observations.yaml`;
- preserve the Section 9.14.1 final-book skeleton order while inserting diagram artifact links at source-grounded logical locations;
- classify each diagram into the nearest `classification.primary_profile` from the profile registry;
- select exactly one primary diagram code notation using `diagram_policy.allowed_code_notations` and record target losses;
- stage the locked crop as the product-compatible PNG artifact without changing its evidence boundary;
- write final semantic YAML from locked-crop evidence, observations, caption, immediate source context, and available PDF-native text/vector/OCR/layout evidence;
- populate `source_evidence`, `semantic_model`, `visual_view`, `rendering_targets`, `traceability`, `validation`, and `compatibility` as separate top-level objects;
- write exactly one primary diagram code artifact from the semantic YAML and locked evidence;
- insert product-relative external PNG references at the original logical diagram locations in Markdown;
- insert nearby product-relative links to the YAML semantic model and diagram code artifact;
- self-check visual fidelity, semantic fidelity, traceability, PNG reference integrity, diagram code consistency, and local link correctness;
- stage complete product-compatible diagram packages under `work/phases/phase-06/` or another declared `work/` staging path;
- confront reconstructed diagram artifacts against the locked crop and source PDF when available;
- prepare `RUN_MANIFEST.phase.07.yaml`.

**Authorized work in `png_only`:**

- stage or preserve the PNG artifact;
- insert a Markdown image link using the product-relative PNG path;
- preserve caption/alt text and page/source reference when available;
- record `semantic_model_yaml_status: disabled_by_manifest` and `diagram_code_status: disabled_by_manifest`;
- validate PNG reference integrity and local link correctness.

**Explicitly unauthorized:**

- changing P5 crop boundaries or silently replacing locked crops;
- broad scientific stabilization already owned by P4;
- navigation layer reconstruction beyond local diagram artifact links;
- retrieval optimization or final package promotion;
- placeholder YAML/code links, empty files, stub semantic models, or synthetic code artifacts when semantic YAML or diagram code is disabled.

**Primary outputs:**

- enriched Markdown as the primary Markdown artifact (`{{BOOK_BASE}}.extracted.phase.{{PHASE_2D}}.md`);
- for `semantic_and_code`: staged product-compatible PNG, semantic YAML, and one diagram code artifact for each unblocked declared diagram;
- for `png_only`: staged or preserved PNG artifact and Markdown PNG embedding only;
- processing report with per-diagram semantic, visual, code, link, package, and manifest-routing status;
- validation findings when reconstruction checks produce blocking or non-blocking findings;
- `RUN_MANIFEST.phase.07.yaml`;
- artifact manifest.

**Exit gate:**

- every unblocked semantic diagram package has a product-facing PNG, final semantic YAML, one diagram code artifact, Markdown PNG embedding, nearby YAML/code links, and explicit self-check status;
- every PNG-only diagram has PNG and Markdown embedding only, with YAML/code explicitly disabled by manifest;
- the Section 9.14.1 skeleton remains present and ordered;
- semantic YAML uses the canonical `project_version` only in `semantic_and_code`;
- PNG reference integrity, capture-lock consistency where applicable, and diagram-code checks pass or block;
- P6 blocks and routes the diagram back to P5 when a required semantic locked crop is contaminated, clipped, ambiguous, or insufficient for faithful reconstruction;
- no diagram package is promoted to `dist/` by P6.
