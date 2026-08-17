## Phase 5 / P5 — Detailed tasks to be performed by the LLM

**Formal name:**
**P5 — Diagram Capture, Boundary Refinement, and Evidence Lock**

**Objective:** create a clean, auditable, locked capture only for positively classified diagram-like visual objects that are eligible under `RUN_MANIFEST.diagram_policy`. P5 writes observations only when `diagram_policy.processing_mode` is `semantic_and_code`; PNG-only runs record `observation_status: disabled_by_manifest`.

---

### 1. Mandatory P5 preflight

Before processing any diagram, the LLM must:

1. Load `RUN_MANIFEST.phase.05.yaml`.
2. Confirm that:

```yaml
phase: P5
```

3. Confirm `mode: execute`. Reserved future modes `validate` and `block-only` are invalid in `0.1.0-dev`.

4. Verify that the manifest contains no unresolved placeholders:

```text
{{...}}
```

5. Validate `execution_scope`.
6. Validate specifically:

```yaml
execution_scope:
  diagrams:
    mode: all_diagrams | diagram_id | diagram_batch
```

7. Determine whether P5 is processing:

   * all diagrams;
   * one diagram ID;
   * one declared diagram batch.

8. Validate required inputs:

   * P4 stabilized Markdown;
   * diagram inventory;
   * candidate crop artifacts;
   * captions;
   * diagram IDs;
   * evidence bundles, when diagrams are present.

9. Validate `product_output`.

10. Validate `pdf_processing`.

11. Validate `visual_asset_policy` and `diagram_policy.processing_mode`.

12. Validate `quality_gates`.

13. Determine whether the PDF is available for confrontation.

14. Determine whether the declared diagram scope is too large for safe execution.

15. Execute only P5.

The minimum usable input for P5 is the P4 stabilized artifact plus diagram inventory/evidence candidates.

---

### 2. Confirm declared diagram scope

The LLM must honor:

```yaml
RUN_MANIFEST.execution_scope.diagrams
```

It must not silently process diagrams outside the declared scope.

Cases:

| Mode            | Required behavior                       |
| --------------- | --------------------------------------- |
| `all_diagrams`  | Process every detected diagram if safe. |
| `diagram_id`    | Process exactly one declared diagram.   |
| `diagram_batch` | Process only the declared batch.        |

If the document is diagram-heavy, P5 should prefer `diagram_id` or `diagram_batch` execution. Document segmentation and diagram batching are independent scopes. If the declared document/diagram scope is too large and no valid narrower scope is declared, P5 must block with `TRUNCATION_RISK` rather than silently truncate.

P5 must record out-of-scope diagrams as out of scope for the current run, not ignore them.

---

### 3. Load inherited artifacts

The LLM must load and inspect:

1. P4 stabilized Markdown.
2. P4 processing report.
3. P4 artifact manifest.
4. P4 handoff note, if present.
5. P1/P3 diagram inventory.
6. Candidate crop paths.
7. Diagram IDs.
8. Captions.
9. Candidate bounding boxes.
10. Evidence bundles.
11. OCR status.
12. Vector/text extraction status.
13. Layout evidence.
14. Nearby text references.
15. Existing uncertainty markers.
16. Open blockers from prior phases.

P5 must not regenerate P1 extraction or P4 stabilization.

---

### 4. Preserve the final-book skeleton

If Markdown is carried forward or updated, the LLM must preserve the Section 9.14.1 skeleton order.

It may update only phase-authorized evidence pointers.

It must not restructure the document, rebuild navigation, or change the source-body architecture.

---

### 5. Inspect each declared diagram candidate

For each diagram in scope, the LLM must inspect it against all available evidence:

1. PDF page.
2. Page image.
3. Candidate crop.
4. OCR evidence.
5. PDF-native text extraction.
6. Vector extraction.
7. Caption.
8. Nearby paragraphs.
9. Nearby lists.
10. Nearby table references.
11. Layout geometry.
12. Page marker.
13. Section/chapter context.
14. Existing evidence bundle.

P5’s authorized work explicitly includes inspecting each declared diagram candidate against PDF page, page image, candidate crop, OCR, vector/text extraction, caption, nearby text, and layout evidence.

---

### 6. Validate diagram identity

For each candidate, the LLM must confirm:

1. The candidate is actually a diagram.
2. The diagram matches its declared `diagram_id`.
3. The caption belongs to the diagram.
4. The candidate crop corresponds to the right page.
5. The candidate crop corresponds to the right source order.
6. Nearby text supports the same object identity.
7. There is no mismatch between caption, crop, page, and inventory.

If identity is uncertain, mark the diagram as blocked or requiring manual review.

---

### 7. Review candidate bounding box

For each diagram, the LLM must review the current bbox.

It must check:

1. top boundary;
2. bottom boundary;
3. left boundary;
4. right boundary;
5. whether the full diagram is included;
6. whether any part is clipped;
7. whether nearby text is included;
8. whether unrelated visual material is included.

The goal is to refine the bbox so the locked crop contains the complete diagram and excludes non-diagram material.

---

### 8. Refine the diagram boundary

The LLM must adjust the boundary so the locked crop includes:

1. full diagram body;
2. labels;
3. legends;
4. axes;
5. symbols;
6. arrowheads;
7. line endpoints;
8. containers;
9. panel boundaries;
10. visual grouping.

It must avoid clipping any semantically meaningful element.

---

### 9. Exclude non-diagram contamination

The locked crop must exclude:

1. adjacent columns;
2. unrelated paragraphs;
3. headers;
4. footers;
5. page numbers;
6. unrelated captions;
7. table fragments;
8. unrelated graphics;
9. scanner borders;
10. page background;
11. unrelated figure material;
12. layout artifacts.

P5 must block instead of emitting `SUCCESS` if crop contamination could change semantic reconstruction semantics in `semantic_and_code`, unless the contamination is unavoidable, bounded, and recorded for review. In `png_only`, P5 verifies PNG/crop/reference integrity only when needed and does not create semantic evidence.

---

### 10. Produce the locked crop

For each unblocked diagram, the LLM must produce a locked clean crop under declared `product_output.work_root`.

Canonical examples include:

```text
work/diagrams/{diagram_id}/source.locked-crop.phase.05.png
```

or a project-specific equivalent under the declared `work/` pattern.

The locked crop is not yet the final product-facing PNG. It is the internal evidence artifact for P6.

---

### 11. Hash the locked crop when available

If hashing is available, the LLM must record the locked crop hash.

Recommended field:

```yaml
locked_crop_sha256: "<hash-or-null>"
```

If hashing is unavailable, it must record that hash generation was unavailable rather than silently omitting the field.

---

### 12. Create or update the evidence bundle

For each declared diagram, the LLM must create or update the internal evidence bundle under declared `product_output.work_root`.

The bundle must capture:

1. crop path;
2. source representation kind;
3. bbox;
4. OCR status;
5. PDF-native text status;
6. vector primitive status;
7. layout geometry status;
8. caption status;
9. nearby text status;
10. legend/callout status;
11. context references;
12. recovery status;
13. uncertainty notes.

The evidence bundle is an internal audit and reconstruction input, not a final product artifact.

---

### 13. Confirm source representation kind

For each diagram, the LLM must preserve or confirm one source representation kind:

```text
raster_image
pdf_vector_graphics
pdf_text_and_lines
mixed_raster_vector_text
page_region_crop
unknown
```

This classification supports evidence handling. It does not authorize semantic reconstruction yet.

---

### 14. Complete evidence-channel status

For each diagram, the LLM must record status for:

1. OCR;
2. PDF text;
3. vector primitives;
4. layout geometry;
5. caption;
6. nearby text;
7. legend;
8. callouts;
9. labels;
10. axes;
11. containers;
12. arrows;
13. grouping.

Typical statuses:

```text
available
partial
missing
not_required
failed
needs_ocr
needs_vector_extraction
needs_manual_review
blocked
```

---

### 15. Create the capture-lock record

For each declared diagram, the LLM must create a capture-lock record under declared `product_output.work_root`.

Canonical example:

```text
work/diagrams/{diagram_id}/{{BOOK_BASE}}.{diagram_id}.capture_lock.phase.05.yaml
```

The capture lock must record:

1. diagram ID;
2. page label;
3. physical page;
4. source order;
5. locked crop path;
6. final bbox;
7. crop hash if available;
8. boundary review status for all four sides;
9. contamination checks;
10. evidence-channel status;
11. observation file path;
12. confidence;
13. blocker status.

The capture-lock artifact proves the locked crop boundary, contamination checks, evidence status, and observation coverage.

---

### 16. Perform four-side boundary review

For each locked crop, the LLM must explicitly review:

| Side   | Required check                                              |
| ------ | ----------------------------------------------------------- |
| Top    | no clipped labels, headings, arrows, axes, or containers    |
| Bottom | no clipped legend, labels, footnotes, axes, or diagram base |
| Left   | no clipped labels, nodes, containers, axes, or arrowheads   |
| Right  | no clipped labels, nodes, containers, axes, or arrowheads   |

Each side must be marked with a status, for example:

```text
PASS
FAIL
UNCERTAIN
NEEDS_MANUAL_REVIEW
```

---

### 17. Perform contamination-class review

For each crop, the LLM must explicitly check for contamination from:

1. adjacent text column;
2. nearby paragraph;
3. header;
4. footer;
5. page number;
6. unrelated caption;
7. unrelated figure;
8. table fragment;
9. page border;
10. scanner background;
11. unrelated graphics;
12. OCR overlay;
13. hidden or active markup.

If contamination is present and could affect semantics, P5 must block or mark the diagram as requiring manual review.

---

### 18. Conditionally write or disable `observations.yaml`

P5 writes or refreshes `observations.yaml` only when:

```text
RUN_MANIFEST.diagram_policy.processing_mode == semantic_and_code
```

Canonical path in `semantic_and_code`:

```text
work/diagrams/{diagram_id}/observations.yaml
```

In `semantic_and_code`, the observations file must include:

1. diagram identifier;
2. crop identifier;
3. observed text;
4. observed visual objects;
5. observed connectors;
6. observed containment;
7. observed ordering;
8. observed labels;
9. evidence channel for each observation;
10. confidence per observation;
11. `source_evidence_projection` for P6.

If `RUN_MANIFEST.diagram_policy.processing_mode` is `png_only`, P5 MUST NOT create `observations.yaml`, MUST NOT prepare semantic reconstruction evidence, and MUST record:

```text
observation_status: disabled_by_manifest
```

P5 MUST NOT create capture locks, evidence bundles, or `observations.yaml` for photographs, natural images, decorative graphics, logos, portraits, non-diagram screenshots, illustrations, or `unknown` visual objects.

### 19. Keep observations non-semantic where necessary

When observations are authorized, `observations.yaml` must not become the final semantic model; it is the normalized observation source and source-evidence projection for P6.

---

### 20. Record unreadable regions

If any region is unclear, clipped, blurred, low-resolution, or OCR-degraded, the LLM must record:

1. region location;
2. affected label or symbol;
3. reason unreadable;
4. impact on reconstruction;
5. whether P6 must preserve uncertainty;
6. whether manual review is required.

---

### 21. Record open questions for P6

The LLM must explicitly record unresolved issues that P6 must preserve.

Examples:

```text
Label on rightmost arrow unreadable.
Legend color mapping uncertain.
Bottom-left container boundary partially obscured.
```

P5 must not silently convert those uncertainties into final semantic claims.

---

### 22. Confront locked crop against PDF

When PDF evidence is available, the LLM must verify:

1. crop comes from the correct page;
2. crop corresponds to the correct object;
3. bbox includes all diagram elements;
4. bbox excludes unrelated material;
5. caption is correctly associated;
6. labels and visual elements match the PDF;
7. no page marker or layout artifact contaminated the evidence.

The P5 module requires confronting the locked crop and evidence record against the PDF when available.

---

### 23. Update Markdown only when needed

P5 may carry forward Markdown as the primary artifact when evidence pointers need updates.

Expected path:

```text
work/phases/phase-05/{{BOOK_BASE}}.extracted.phase.05.md
```

Rules:

1. Preserve skeleton order.
2. Preserve content boundaries.
3. Do not insert final diagram links.
4. Do not insert product-facing PNG references.
5. Do not insert final YAML links.
6. Do not insert diagram code links.
7. Only update evidence pointers or placeholders when authorized.

---

### 24. Validate page-marker integrity

If Markdown is carried forward, the LLM must confirm:

1. page anchors remain intact;
2. page comments remain intact;
3. page markers are not inside code blocks;
4. page markers are not inside display math;
5. diagram page references still resolve to page markers;
6. no crop evidence points to the wrong page.

---

### 25. Handle blocked diagrams

If a diagram cannot be safely locked, the LLM must create an explicit blocker.

Blocker reasons may include:

1. crop unavailable;
2. bbox ambiguous;
3. crop clipped;
4. crop contaminated;
5. caption mismatch;
6. page mismatch;
7. OCR required but unavailable;
8. vector evidence required but unavailable;
9. unreadable diagram;
10. multiple diagrams merged;
11. source object not recoverable;
12. manual review required.

The phase can be `PARTIAL` if some diagrams are locked and others have explicit blockers, depending on quality gates and scope.

---

### 26. Avoid semantic reconstruction

P5 must not produce:

1. final diagram semantic YAML;
2. diagram code artifact;
3. final product-facing PNG;
4. Markdown PNG embedding;
5. product-relative YAML link;
6. product-relative diagram-code link;
7. navigation integration;
8. TOC updates;
9. glossary;
10. index;
11. retrieval optimization.

These are explicitly unauthorized in P5.

---

### 27. Validate output sanitization

The LLM must scan all emitted Markdown, YAML, reports, and manifests for active or executable content.

Forbidden live constructs include:

```text
<script>
<iframe>
<object>
<embed>
<form>
onclick=
onload=
javascript:
data:text/html
```

If active HTML remains in a deliverable:

```text
BLOCKED → UNSAFE_HTML
```

---

### 28. Produce locked crop files

For every unblocked declared diagram, produce a locked crop file under declared `product_output.work_root`.

Example:

```text
work/diagrams/{diagram_id}/source.locked-crop.phase.05.png
```

The crop is the evidence anchor for P6.

It must not be silently replaced later by P6.

---

### 29. Produce capture-lock records

In `semantic_and_code`, produce a capture-lock record for every declared semantic-eligible diagram.

For unblocked semantic diagrams, it records the final lock.

For blocked semantic diagrams, it records why no reliable lock could be created.

In `png_only`, do not produce capture locks for semantic reconstruction; record PNG/reference verification status instead.

---

### 30. Produce or update evidence bundles

In `semantic_and_code`, produce or update the evidence bundle for every declared semantic-eligible diagram.

The evidence bundle must be sufficient for P6 to reconstruct from evidence rather than memory.

In `png_only`, do not produce semantic evidence bundles; record `disabled_by_manifest` statuses and PNG/reference integrity evidence only.

---

### 31. Produce or intentionally disable `observations.yaml`

In `semantic_and_code`, for every unblocked declared semantic diagram, produce:

```text
work/diagrams/{diagram_id}/observations.yaml
```

Blocked semantic diagrams may instead record why observations could not be completed.

In `png_only`, do not produce `observations.yaml`; record:

```text
observation_status: disabled_by_manifest
```

---

### 32. Produce processing report for P5

The LLM must emit:

```text
work/reports/{{BOOK_BASE}}.processing_report.phase.05.md
```

It must include:

1. phase status;
2. input artifacts used;
3. declared diagram scope;
4. diagrams processed;
5. diagrams out of scope;
6. diagrams locked;
7. diagrams blocked;
8. per-diagram bbox status;
9. per-diagram boundary review;
10. contamination review;
11. evidence-channel status;
12. observation coverage;
13. PDF confrontation status;
14. uncertainty and unreadable regions;
15. manual-review requirements;
16. output sanitization status;
17. last stable checkpoint;
18. next action for P6.

The P5 processing report must include per-diagram boundary and contamination status.

---

### 33. Produce artifact manifest for P5

The LLM must emit:

```text
work/manifests/{{BOOK_BASE}}.artifact_manifest.phase.05.json
```

It must list:

1. carried-forward Markdown, if emitted;
2. locked crop files;
3. capture-lock records;
4. evidence bundles;
5. `observations.yaml` files only in `semantic_and_code`, or `disabled_by_manifest` statuses in `png_only`;
6. processing report;
7. handoff note, if emitted;
8. `RUN_MANIFEST.phase.06.yaml`;
9. hashes, if available;
10. blockers, if any.

---

### 34. Prepare `RUN_MANIFEST.phase.06.yaml`

If P5 ends in `SUCCESS` or `PARTIAL`, the LLM must prepare:

```text
RUN_MANIFEST.phase.06.yaml
```

The next manifest must preserve the same `execution_scope.diagrams` unless the P5 report declares the next batch.

It must point P6 to:

1. P5 capture-lock package;
2. locked crop files;
3. evidence bundles;
4. `observations.yaml` only in `semantic_and_code`, or `observation_status: disabled_by_manifest` in `png_only`;
5. captions/context;
6. P5 processing report;
7. declared blockers.

---

### 35. Produce handoff note for P5

The LLM should emit:

```text
work/reports/{{BOOK_BASE}}.handoff.phase.05.md
```

It should state:

1. final run status;
2. diagrams locked;
3. diagrams blocked;
4. declared scope completed;
5. unresolved crop issues;
6. evidence limitations;
7. manual review items;
8. whether P6 can proceed;
9. next action:

```text
CONTINUE_TO_NEXT_PHASE
```

or:

```text
MANUAL_REVIEW
SEGMENT_AND_RESUME
ESCALATE
```

---

### 36. P5 exit gate

P5 can pass only if:

1. every diagram in declared scope has a locked clean crop or explicit blocker;
2. the Section 9.14.1 skeleton remains present and ordered;
3. crop boundaries are reviewed on all four sides;
4. contamination classes are reviewed;
5. no semantic-impacting non-diagram material remains inside the crop unless explicitly unavoidable and blocker-reviewed;
6. `observations.yaml` exists for every unblocked declared diagram only in `semantic_and_code`; in `png_only`, `observation_status: disabled_by_manifest` is recorded;
7. observations trace to crop/OCR/vector/text/layout evidence;
8. `source_evidence_projection` is present for P6;
9. P5 produced no final semantic YAML;
10. P5 produced no diagram code;
10. P5 produced no final product-facing PNG delivery;
11. P5 inserted no final Markdown diagram artifact links;
12. `RUN_MANIFEST.phase.06.yaml` preserves the same diagram scope unless the report declares the next batch.

---

### 37. Work explicitly prohibited in P5

P5 must not:

1. generate final diagram semantic YAML;
2. generate diagram code artifacts;
3. select final diagram notation;
4. create final product-facing PNG delivery;
5. insert Markdown PNG/YAML/code links;
6. reconstruct navigation;
7. rebuild TOC;
8. create glossary;
9. reconstruct index;
10. optimize retrieval;
11. promote anything to `dist/`;
12. silently skip diagrams;
13. silently accept contaminated crops;
14. infer diagram semantics beyond evidence observations;
15. replace uncertainty with confident claims.

---

### Operational summary

P5 is the **diagram evidence-locking phase**.

Its job is:

```text
candidate visual asset → positive diagram-like classification → manifest routing → semantic capture package only in `semantic_and_code`; PNG-only assets bypass observations/YAML/code
```

It does **not** reconstruct the diagram semantically.
It does **not** generate diagram code.
It does **not** publish final diagram assets.
It prepares trustworthy, bounded evidence so P6 can reconstruct from source-backed material instead of guessing.

### 38. P5 visual-asset routing hard gates

P5 MUST process only visual objects that are positively classified as diagram-like and are eligible under `RUN_MANIFEST.diagram_policy`.

If `RUN_MANIFEST.diagram_policy.processing_mode` is `png_only`, P5 MUST NOT create `observations.yaml` and MUST NOT prepare semantic reconstruction evidence. It may verify PNG crop/reference integrity only when explicitly needed for product delivery.

If a photograph, natural image, decorative graphic, logo, portrait, non-diagram screenshot, illustration, or `unknown` object reaches P5, P5 MUST route it to PNG-only visual handling or record the prior routing defect. It MUST NOT create capture locks, evidence bundles, or observations for that object.
