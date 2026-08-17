## Phase 6 / P6 — Detailed tasks to be performed by the LLM

**Formal name:**
**P6 — Diagram Routing, PNG Staging, and Conditional Semantic/Code Reconstruction**

**Objective:** route diagram assets according to `RUN_MANIFEST.diagram_policy.processing_mode`. P6 creates final semantic YAML and exactly one primary diagram code artifact only for positively classified diagram-like visual objects when `processing_mode` is `semantic_and_code`. In `png_only`, P6 stages or preserves PNG artifacts and emits Markdown image links only. It does not promote artifacts to `dist/`; promotion belongs to P9.

---

### 1. Mandatory P6 preflight and processing-mode gate

Before doing any semantic reconstruction, P6 MUST evaluate `RUN_MANIFEST.diagram_policy.processing_mode`.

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

P6 MUST reject any visual object whose `visual_class` is `photograph`, `illustration`, `decorative`, `logo`, `screenshot` without diagram semantics, `unknown`, or any non-diagram class. Rejection means route to PNG-only visual asset handling, not blocker, unless the manifest required semantic reconstruction for a positively classified diagram.

Before processing any diagram, the LLM must:

1. Load `RUN_MANIFEST.phase.06.yaml`.
2. Confirm that:

```yaml
phase: P6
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

7. Determine whether P6 is processing:

   * all diagrams;
   * one diagram ID;
   * one declared diagram batch.

8. Validate `product_output`, including:

   * `book_id`;
   * `book_title`;
   * `work_root`;
   * `dist_root`;
   * `assets_dir`;
   * `visual_asset_dir_pattern`;
   * `visual_asset_filename_pattern`;
   * `diagram_dir_pattern`;
   * `diagram_filename_pattern`.

9. Validate `pdf_processing`.

10. Validate `diagram_policy`.

11. Confirm that `diagram_policy.outputs` matches `diagram_policy.processing_mode`. In `semantic_and_code`, it requires:

```yaml
png_crop: required
semantic_model_yaml: required
diagram_code: required
```

12. Confirm that `diagram_policy.code_notation_strategy` matches the processing mode:

```yaml
semantic_and_code: best_semantic_fit
png_only: disabled
disabled: disabled
```

13. Confirm that `diagram_policy.allowed_code_notations` contains at least one valid notation in `semantic_and_code`, and is empty when `code_notation_strategy` is `disabled`.
14. Validate `quality_gates`.
15. Determine whether the source PDF is available for confrontation.
16. Determine whether the declared diagram scope is too large for safe execution.
17. Execute only P6.

The minimum usable input for P6 in `semantic_and_code` is the P5 capture-lock package for the declared diagram scope, including locked crop, evidence bundle, `observations.yaml`, caption/context, and the P5 processing report. In `png_only`, the visual asset inventory, PNG artifact or extraction blocker, caption/source context, and current Markdown are sufficient.

---

### 2. Confirm declared diagram scope

The LLM must honor:

```yaml
RUN_MANIFEST.execution_scope.diagrams
```

It must not silently process diagrams outside the declared scope.

| Mode            | Required behavior                                 |
| --------------- | ------------------------------------------------- |
| `all_diagrams`  | Process every declared unblocked diagram if safe. |
| `diagram_id`    | Process exactly one declared diagram.             |
| `diagram_batch` | Process only the declared batch.                  |

P6 may inspect document-level context only to preserve link consistency and blocker consistency. It must not perform semantic reconstruction for diagrams outside the declared scope or for non-diagram visual classes.

If the document is diagram-heavy, P6 should prefer `diagram_id` or `diagram_batch` execution. Document segmentation and diagram batching are independent scopes. If the declared document/diagram scope is too large and no valid narrower scope is declared, P6 must block with `TRUNCATION_RISK` rather than silently truncate.

---

### 3. Load inherited P5 artifacts

The LLM must load and inspect:

1. P5 carried-forward Markdown, if present.
2. P5 processing report.
3. P5 artifact manifest.
4. P5 handoff note, if present.
5. P5 capture-lock records.
6. P5 locked crop files.
7. P5 evidence bundles.
8. P5 `observations.yaml` files only in `semantic_and_code`, or `disabled_by_manifest` statuses in `png_only`.
9. Captions.
10. Nearby source context.
11. Diagram IDs.
12. Page labels.
13. Physical page references.
14. Source-order references.
15. OCR evidence.
16. PDF-native text evidence.
17. Vector primitive evidence.
18. Layout geometry evidence.
19. Existing uncertainty markers.
20. P5 blocker records.
21. Manual-review requirements from P5.
22. Any open prior-phase blockers that affect diagram reconstruction.

P6 must not regenerate P1 extraction, rerun P4 scientific stabilization, or redo P5 boundary locking. P5 is the authority for locked crop boundaries and observation evidence.

---

### 4. Verify P5 readiness for each declared diagram

For each diagram in scope, the LLM must confirm that the diagram has:

1. a declared `diagram_id`;
2. a P5 capture-lock record;
3. a locked crop path or explicit blocker;
4. a locked crop hash if hashing was available;
5. an evidence bundle;
6. an `observations.yaml` file for every unblocked semantic diagram only in `semantic_and_code`;
7. caption/context evidence;
8. source page reference;
9. source-order reference;
10. evidence-channel status;
11. uncertainty notes;
12. manual-review notes, if any.

If any unblocked semantic diagram in `semantic_and_code` lacks a P5 capture lock, locked crop, evidence bundle, or `observations.yaml`, P6 must not fabricate the missing evidence. In `png_only`, P6 must not demand those semantic inputs.

Required handling:

```text
BLOCKED or PARTIAL → MISSING_INPUT / UNUSABLE_PRIOR_ARTIFACT / VALIDATION_BLOCKED
```

P6 blocks instead of reporting `SUCCESS` when any diagram in the declared scope lacks the required P5 inputs or the required P6 outputs.

---

### 5. Preserve the final-book Markdown skeleton

If Markdown is carried forward or updated, the LLM must preserve the Section 9.14.1 final-book skeleton order.

The LLM must:

1. preserve metadata containers;
2. preserve navigation containers;
3. preserve object-index containers;
4. preserve `<!-- content start -->`;
5. preserve `<!-- content end -->`;
6. preserve source-body order;
7. preserve page anchors;
8. preserve page-marker comments;
9. preserve heading hierarchy unless a minimal local incidental correction is required;
10. insert diagram artifact links only at source-grounded logical locations.

P6 must not restructure the document, rebuild navigation, rebuild the TOC, create a glossary, reconstruct an index, or optimize retrieval. Those tasks belong to later phases.

---

### 6. Classify each unblocked diagram into a primary profile

For each unblocked diagram, the LLM must classify the diagram into the nearest `classification.primary_profile` based only on locked evidence.

The classification must use the profile registry and record at least:

1. `classification.primary_profile`;
2. `classification.secondary_profiles`;
3. `classification.uml_diagram_type` when applicable;
4. `classification.notation_candidates`;
5. `classification.selected_notation`;
6. `classification.selection_rationale`;
7. `classification.confidence`.

Allowed profile names are the profiles listed in Section 9.15.4, including professional UML profiles, C4 profiles, architecture, workflow/process, state-machine, data/ER, concept-map, network, graph/tree, analytical, mathematical, timeline, matrix/table, decision, mixed, and unknown diagrams.

If the diagram does not clearly fit a profile, the LLM must use `unknown_diagram` or the closest safe generic profile and mark uncertainty rather than inventing a stronger type.

---

### 7. Preserve P5 uncertainty

For each diagram, the LLM must carry forward all relevant P5 uncertainty.

Examples:

```text
Label on rightmost arrow unreadable.
Legend color mapping uncertain.
Bottom-left container boundary partially obscured.
```

P6 must not convert uncertainty into confident semantic claims.

It must preserve uncertainty in:

1. semantic YAML;
2. diagram code comments or safe annotations when useful;
3. processing report;
4. validation findings, when the uncertainty affects fidelity;
5. handoff note.

---

### 8. Stage the locked crop as product-compatible PNG

For each unblocked diagram, the LLM must stage the locked crop as a product-compatible PNG artifact.

The staged path must follow the product diagram directory and filename contract:

```text
assets/{asset_type}/ch-{chapter}/p-{page}/
```

and:

```text
{source_label_slug}.png
```

P6 may stage product-compatible artifacts under `work/phases/phase-06/` or another declared `work/` staging path, but staged filenames must already match the final product naming pattern.

P6 must not:

1. change the crop boundary;
2. silently replace the locked crop;
3. crop again;
4. remove visual evidence;
5. add visual elements;
6. promote the file to final `dist/`.

---

### 9. Verify PNG reference integrity

For each staged PNG, the LLM must verify:

1. the staged PNG exists;
2. the staged PNG corresponds to the P5 locked crop;
3. the staged PNG path is product-relative;
4. the filename follows `visual_asset_filename_pattern` or the specialized `diagram_filename_pattern`;
5. the directory follows `visual_asset_dir_pattern` or the specialized `diagram_dir_pattern`;
6. the PNG path is suitable for later P9 promotion;
7. the Markdown image reference points to the staged product-compatible path;
8. no remote image URL is introduced;
9. no active HTML is introduced;
10. no path escapes the product package.

If PNG reference integrity fails and cannot be corrected within P6 scope:

```text
BLOCKED → VALIDATION_BLOCKED
```

---

### 10. Select exactly one primary diagram code notation

For each unblocked diagram, the LLM must select exactly one primary diagram code notation from:

```text
plantuml
structurizr
d2
mermaid
graphviz
bpmn
dmn
latex
markdown_table
```

The selected notation must be present in:

```yaml
RUN_MANIFEST.diagram_policy.allowed_code_notations
```

Selection must use `best_semantic_fit`.

The LLM must choose the notation that best preserves:

1. diagram type;
2. node identity;
3. labels;
4. relationships;
5. directionality;
6. hierarchy;
7. grouping;
8. containers;
9. legends;
10. axes;
11. states;
12. messages;
13. flows;
14. cardinalities;
15. formulas;
16. annotations;
17. source-visible ordering.

P6 must record the notation selection rationale in `classification.selection_rationale`, rejected or lossy candidates in `classification.notation_candidates`, and target limitations in `rendering_targets.primary.known_losses` and the processing report.

---

### 11. Reject unsupported notation choices

The LLM must not choose a notation because it is convenient if it weakens semantic fidelity.

Examples:

| Source diagram            | Preferred notation tendency                                  |
| ------------------------- | ------------------------------------------------------------ |
| sequence interaction      | PlantUML sequence or Mermaid sequence                        |
| C4/container architecture | Structurizr or PlantUML C4 when allowed                      |
| graph/network             | Graphviz, D2, Mermaid, or PlantUML depending on evidence     |
| process flow              | BPMN, Mermaid, PlantUML, or D2 depending on source semantics |
| decision table/model      | DMN or Markdown table when appropriate                       |
| mathematical derivation   | LaTeX when it best preserves meaning                         |
| table-like diagram        | Markdown table when it is the most faithful representation   |

If no allowed notation can represent the diagram faithfully, P6 must preserve the PNG and YAML, set `rendering_targets.primary.self_check_status: blocked`, record `known_losses`, mark the diagram code as blocked, and set the phase status according to the applicable quality gate.

---

### 12. Build the semantic YAML from locked evidence

For each unblocked diagram, the LLM must write final semantic YAML from:

1. P5 locked crop;
2. P5 `observations.yaml`;
3. P5 evidence bundle;
4. caption;
5. nearby source context;
6. page marker;
7. PDF-native text evidence, if available;
8. OCR evidence, if available;
9. vector evidence, if available;
10. layout geometry evidence, if available.

The semantic YAML must not be written from memory or external assumptions.

It must separate:

1. `source_evidence`: evidence items, observed facts, inferred facts, assumptions, unknowns, contradictions, and evidence coverage;
2. `semantic_model`: logical model truth, including the cross-profile core and first-class profile structures;
3. `visual_view`: presentation truth, including visual elements, paths, text, spatial relationships, containment, compartments, panels, legend, and style semantics;
4. `rendering_targets`: code-generation truth, primary target, known losses, constraints, and self-check status;
5. `traceability`: source-to-model, source-to-view, semantic-to-view, semantic-to-code, code-to-source, and uncertainty-to-source mappings;
6. `validation`: schema, package, evidence, semantic, visual, profile, UML, code, link, blocker status, and findings;
7. `compatibility`: elements/relationships compatibility projection and degradation notes.

The P6 exit gate explicitly requires `project_version: "@@PROJECT_VERSION@@"` and separation of evidence, semantic model, visual view, rendering targets, traceability, validation, and compatibility.

---

### 13. Required semantic YAML contents

For each unblocked diagram, the semantic YAML must include, where evidence permits:

1. `project_version: "@@PROJECT_VERSION@@"`;
2. `book.id` and `book.title`;
3. `location.chapter`, `location.section`, page label, physical page, source order, Markdown anchor, and nearby context;
4. `diagram.id`, source identifier, caption, title, diagram family, and source representation summary;
5. `source_evidence.evidence_items` with granular IDs such as `ev-001`;
6. `source_evidence.observed`, `inferred`, `assumptions`, `unknowns`, `contradictions`, and `evidence_coverage`;
7. `classification.primary_profile`, secondary profiles, UML type when applicable, notation candidates, selected notation, rationale, and confidence;
8. `semantic_model.profile`, `elements`, `relationships`, `structures`, `behavior`, `data`, `analytical`, `constraints`, `annotations`, and `profile_extensions`;
9. `semantic_model.uml` profile modules when UML notation is visible;
10. non-relational model structures such as analytical axes/series, timelines, matrices, decision models, mathematical formulas, units, symbols, or approximations when applicable;
11. `visual_view` coordinate/canvas data, visual elements, paths, text, spatial relationships, containment, attachments, compartments, layout groups, panels, legend, and style semantics;
12. `rendering_targets.primary` notation, extension, product-relative path, code-generation profile, self-check status, supported/unsupported features, and known losses;
13. `traceability` mappings for source-to-model, source-to-view, semantic-to-view, semantic-to-code, code-to-source, and uncertainty-to-source;
14. `validation` status and findings;
15. `compatibility.elements_relationships_projection`, degradation notes, and unsupported features;
16. hash values when available in product manifests or reports, not as required product-YAML dependencies.

---

### 14. Preserve traceability inside semantic YAML

Every non-trivial semantic, visual, and code-generation claim in the YAML must trace back to `source_evidence.evidence_items`.

The LLM must record whether each claim is supported by:

1. locked crop visual evidence;
2. OCR text;
3. PDF-native text;
4. vector primitives;
5. layout geometry;
6. caption;
7. nearby explanatory text;
8. prior observation;
9. explicit inference from visible notation.

Traceability must cover:

1. `source_to_semantic_model`;
2. `source_to_visual_view`;
3. `semantic_model_to_visual_view`;
4. `semantic_model_to_code`;
5. `code_to_source`;
6. `uncertainty_to_source`.

If evidence is insufficient, the claim must be omitted or moved to `source_evidence.unknowns`, `source_evidence.assumptions`, or `source_evidence.contradictions`.

P6 must not invent:

1. labels;
2. arrows;
3. directions;
4. values;
5. units;
6. symbols;
7. formulas;
8. relationships;
9. hierarchy;
10. colors;
11. emphasis;
12. semantic roles;
13. architecture patterns;
14. process semantics.

---

### 15. Write exactly one primary diagram code artifact

For each unblocked diagram, the LLM must write exactly one primary diagram code artifact.

The artifact must be derived from:

1. semantic YAML;
2. `semantic_model`;
3. `visual_view`;
4. `source_evidence`;
5. `rendering_targets.rendering_constraints`, `rendering_targets.primary.known_losses`, and selected notation;
6. P5 locked crop;
7. P5 observations;
8. caption/context.

The diagram code must not add unsupported elements, relationships, labels, directions, flows, values, hierarchy, colors, or visual emphasis. This is an explicit P6 exit requirement.

---

### 16. Required diagram code artifact behavior

The diagram code artifact must:

1. use the selected notation;
2. use a valid file extension for that notation;
3. preserve visible labels;
4. preserve node identity;
5. preserve connector identity;
6. preserve arrow direction;
7. preserve grouping;
8. preserve hierarchy;
9. preserve legends when representable;
10. preserve axes when representable;
11. preserve units when present;
12. preserve formulas when present;
13. preserve annotations when present;
14. preserve ordering where meaningful;
15. preserve cardinalities when present;
16. preserve states/messages/flows when present;
17. include uncertainty comments only when syntax-safe and useful;
18. avoid active payloads;
19. avoid remote references;
20. remain inert as a source artifact.

---

### 17. Record diagram code status

For each diagram code artifact, the LLM must record status.

Allowed status values should be normalized to a small controlled set such as:

```text
PASS
PARTIAL
BLOCKED
FAILED
NEEDS_MANUAL_REVIEW
```

The status must reflect:

1. whether the code was written;
2. whether the syntax is plausibly valid;
3. whether local validation tooling was available;
4. whether rendering was attempted;
5. whether rendering passed;
6. whether the code preserves semantic fidelity;
7. whether known uncertainties remain.

In `semantic_and_code`, tool unavailability does not remove the LLM’s obligation to write the diagram code artifact. In `png_only` or `disabled`, no diagram code artifact may be written.

---

### 18. Validate diagram code against semantic YAML

For each diagram, the LLM must compare the diagram code against the semantic YAML, especially `semantic_model`, `visual_view`, `source_evidence`, and `traceability.semantic_model_to_code`.

It must verify that:

1. every YAML node represented in code is evidence-backed;
2. every code node is represented in `semantic_model` or explicitly justified through `traceability`;
3. every edge/relationship in code is represented in `semantic_model.relationships` or a profile-specific structure;
4. directionality matches YAML;
5. labels match YAML;
6. grouping matches YAML;
7. hierarchy matches YAML;
8. legends match YAML when representable;
9. units/symbols/formulas match YAML when representable;
10. no unsupported decoration has been introduced.

If mismatch is found, the LLM must correct the code or mark the diagram package as blocked.

---

### 19. Insert product-relative PNG reference in Markdown

For each unblocked diagram, the LLM must insert a Markdown image reference at the original logical diagram location.

Canonical form:

```md
![<source-grounded alt text>](<assets/{asset_type}/ch-{chapter}/p-{page}/{source_label_slug}.png>)
```

The alt text must be grounded in:

1. source caption;
2. diagram title;
3. visible labels;
4. generic diagram type if no caption exists.

It must not include speculative interpretation.

---

### 20. Insert nearby semantic YAML link only in `semantic_and_code`

Near the PNG reference, the LLM must insert a product-relative link to the semantic YAML.

Example:

```md
[Diagram semantic model](<assets/{asset_type}/ch-{chapter}/p-{page}/{source_label_slug}.semantic.yaml>)
```

The link must be close enough that downstream retrieval keeps the diagram, caption, page marker, PNG, YAML, and diagram code references together.

---

### 21. Insert nearby diagram code link only in `semantic_and_code`

Near the PNG reference and YAML link, the LLM must insert a product-relative link to the diagram code artifact.

Example:

```md
[Diagram code](<assets/{asset_type}/ch-{chapter}/p-{page}/{source_label_slug}.mmd>)
```

The extension must match the selected notation.

P6 must link exactly one primary diagram code artifact per unblocked declared diagram.

---

### 22. Preserve diagram-caption adjacency

The LLM must ensure that each diagram’s Markdown block keeps together:

1. page marker;
2. diagram anchor, if present;
3. PNG reference;
4. caption;
5. semantic YAML link;
6. diagram code link;
7. local uncertainty marker, if needed.

A retrieval unit that includes a diagram must include, or point directly to, the PNG, YAML, caption, page marker, and diagram code artifact references.

---

### 23. Maintain Markdown parseability

After inserting diagram links, the LLM must verify:

1. Markdown remains CommonMark/GFM-compatible;
2. image syntax is valid;
3. links are valid Markdown links;
4. no links are placed inside code blocks accidentally;
5. no links are placed inside display math;
6. page markers remain outside code and display math;
7. heading structure remains valid;
8. source-body boundaries remain intact.

---

### 24. Validate internal and local links

The LLM must verify that every inserted link resolves to a staged artifact.

It must check:

1. PNG link target;
2. semantic YAML link target;
3. diagram code link target;
4. page-anchor reference, if used;
5. local Markdown anchor, if used;
6. no path escapes the product package;
7. no absolute filesystem path is inserted into product-facing Markdown;
8. no `work/` path is required for product consumption.

If the correct link target is ambiguous, preserve uncertainty and record the issue rather than inventing a path.

---

### 25. Confront reconstructed artifacts against locked crop

For each unblocked diagram, the LLM must compare:

1. PNG against P5 locked crop;
2. semantic YAML against P5 observations;
3. semantic YAML against locked crop;
4. diagram code against semantic YAML;
5. diagram code against locked crop;
6. Markdown caption/link block against source context.

The confrontation must verify:

1. no diagram element was lost;
2. no unsupported element was added;
3. directionality is preserved;
4. grouping is preserved;
5. hierarchy is preserved;
6. labels are preserved;
7. uncertain regions remain uncertain;
8. source-visible ambiguity is not over-resolved.

---

### 26. Confront reconstructed artifacts against PDF when available

When the source PDF is available, the LLM must verify:

1. the locked crop corresponds to the correct PDF page;
2. the caption still matches the source object;
3. the page label matches the source page;
4. the Markdown insertion location matches the source logical location;
5. the visible diagram elements match the PDF;
6. the semantic YAML does not exceed PDF evidence;
7. the diagram code does not exceed PDF evidence.

If PDF confrontation is required by `quality_gates` and cannot be completed:

```text
BLOCKED → VALIDATION_BLOCKED
```

unless the manifest permits partial execution with recorded blocked validation.

---

### 27. Handle diagrams blocked by P5

For each diagram declared in scope but blocked in P5, the LLM must:

1. preserve the blocker;
2. not produce semantic YAML as if the diagram were understood;
3. not generate diagram code from insufficient evidence;
4. not embed a final PNG if no reliable locked crop exists;
5. record the diagram as blocked in the P6 processing report;
6. include the blocker in the artifact manifest;
7. carry the blocker forward to P7 handoff.

If the phase includes both reconstructable and blocked diagrams, the phase may be `PARTIAL` if quality gates allow it.

---

### 28. Route bad P5 locks back to P5

If P6 discovers that a P5 locked crop is:

1. contaminated;
2. clipped;
3. ambiguous;
4. caption-mismatched;
5. page-mismatched;
6. insufficient for faithful reconstruction;
7. missing required evidence;
8. inconsistent with observations;
9. inconsistent with the PDF;

then P6 must not fix the crop itself.

Required handling:

```text
BLOCKED or PARTIAL → route diagram back to P5
```

The P6 exit gate explicitly requires blocking and routing back to P5 when the locked crop is contaminated, clipped, ambiguous, or insufficient for faithful reconstruction.

---

### 29. Stage complete product-compatible diagram packages

For each unblocked diagram, P6 must stage a complete product-compatible package under declared `product_output.work_root`.

Expected package contents:

```text
work/phases/phase-06/assets/{asset_type}/ch-{chapter}/p-{page}/
```

or another declared `work/` staging path.

Each package must contain:

1. product-compatible PNG;
2. final semantic YAML;
3. exactly one primary diagram code artifact;
4. optional validation/render notes;
5. hash records when available;
6. blocker or uncertainty record when relevant.

The package must be product-compatible but not yet promoted to final `dist/`.

---

### 30. Hash staged artifacts when available

If hashing is available, the LLM must record hashes for:

1. staged PNG;
2. semantic YAML;
3. diagram code artifact;
4. updated Markdown;
5. processing report;
6. validation findings;
7. artifact manifest;
8. handoff note;
9. `RUN_MANIFEST.phase.07.yaml`.

If hashing is unavailable, the LLM must state that hashes were unavailable rather than silently omitting them.

---

### 31. Validate semantic fidelity

For each diagram, the LLM must explicitly verify that the semantic YAML:

1. preserves observed labels;
2. preserves nodes/elements;
3. preserves connectors;
4. preserves arrowheads and directions;
5. preserves groups and containers;
6. preserves legends;
7. preserves axes;
8. preserves units;
9. preserves formulas;
10. preserves annotations;
11. preserves hierarchy;
12. preserves source-visible order;
13. separates `source_evidence` from `semantic_model`;
14. separates `semantic_model` from `visual_view`;
15. records rendering target losses;
16. marks unknowns, assumptions, and contradictions;
17. maintains a compatibility projection;
18. does not invent content.

The quality gates require semantic fidelity: YAML must represent observed elements, relationships, profile constructs, visual claims, and code mappings without unsupported invention.

---

### 32. Validate visual fidelity

For each diagram, the LLM must verify that the product-facing PNG preserves:

1. meaningful visible labels;
2. nodes;
3. connectors;
4. symbols;
5. legends;
6. grouping;
7. hierarchy;
8. source-visible spatial relationships;
9. source-visible emphasis when semantically meaningful;
10. uncertainty regions.

The quality gates require visual fidelity for labels, nodes, connectors, symbols, legends, grouping, and hierarchy.

---

### 33. Validate traceability

For each diagram package, the LLM must verify that:

1. YAML semantic elements map to source evidence or explicit inference;
2. YAML visual view claims map to source evidence;
3. diagram code maps to YAML through `semantic_model_to_code`;
4. code statements map back to source through `code_to_source`;
5. PNG maps to locked crop;
6. Markdown references map to staged artifacts;
7. captions map to source context;
8. uncertainty maps to P5 observations or evidence limitations;
9. blockers map to P5/P6 validation evidence.

The quality gates require traceability from semantic elements back to source observations or marked inference.

---

### 34. Validate diagram package completeness according to processing mode

A P6 diagram package is complete only if it has:

1. P5 capture lock;
2. locked crop or explicit blocker;
3. `observations.yaml` only in `semantic_and_code`;
4. staged product-facing PNG;
5. semantic YAML satisfying the inline contract;
6. exactly one primary diagram code artifact;
7. Markdown PNG embedding;
8. nearby YAML link;
9. nearby diagram code link;
10. explicit self-check status;
11. link validation status;
12. package manifest entry;
13. hash status when available.

Semantic diagram completion criteria require Markdown embedding, nearby YAML/code links, a resolving PNG path, a valid YAML model, and one diagram code artifact with notation, extension, path, status, and rationale. PNG-only completion criteria require Markdown PNG embedding, resolving PNG path, disabled-by-manifest semantic/code statuses, and absence of YAML/code files or links.

---

### 35. Produce enriched Markdown for P6

The LLM must emit the P6 primary Markdown artifact:

```text
work/phases/phase-06/{{BOOK_BASE}}.extracted.phase.06.md
```

The Markdown must include, for each unblocked diagram:

1. product-relative PNG image reference;
2. source-grounded alt text;
3. caption preserved or repaired only within authorized scope;
4. nearby semantic YAML link;
5. nearby diagram code link;
6. uncertainty markers where needed;
7. preserved page markers;
8. preserved skeleton order.

---

### 36. Produce semantic YAML artifacts only in `semantic_and_code`

For every unblocked declared diagram, the LLM must produce final semantic YAML.

Canonical staged path pattern:

```text
work/phases/phase-06/assets/{asset_type}/ch-{chapter}/p-{page}/{source_label_slug}.semantic.yaml
```

The YAML must satisfy the inline semantic model contract and pass external schema validation when tooling is available.

---

### 37. Produce diagram code artifacts only in `semantic_and_code`

For every unblocked declared diagram, the LLM must produce exactly one primary diagram code artifact.

Canonical staged path pattern:

```text
work/phases/phase-06/assets/{asset_type}/ch-{chapter}/p-{page}/{source_label_slug}.{extension}
```

The extension must correspond to the selected notation.

Examples:

| Notation       | Possible extension |
| -------------- | ------------------ |
| Mermaid        | `.mmd`             |
| PlantUML       | `.puml`            |
| Graphviz       | `.dot`             |
| D2             | `.d2`              |
| Structurizr    | `.dsl`             |
| LaTeX          | `.tex`             |
| Markdown table | `.md`              |
| BPMN           | `.bpmn`            |
| DMN            | `.dmn`             |

---

### 38. Produce staged PNG artifacts

For every unblocked declared diagram, the LLM must stage a product-compatible PNG.

Canonical staged path pattern:

```text
work/phases/phase-06/assets/{asset_type}/ch-{chapter}/p-{page}/{source_label_slug}.png
```

The staged PNG must be derived from the P5 locked crop and must preserve the P5 evidence boundary.

---

### 39. Produce validation findings when needed

If reconstruction checks produce blocking or non-blocking findings, the LLM must emit:

```text
work/qa/{{BOOK_BASE}}.validation_findings.phase.06.md
```

It must record:

1. diagram ID;
2. finding severity;
3. affected artifact;
4. failed check;
5. evidence source;
6. correction applied, if any;
7. remaining uncertainty;
8. blocker status;
9. next action.

P6 primary outputs include validation findings when semantic reconstruction checks or PNG-only integrity checks produce blocking or non-blocking findings.

---

### 40. Validate output sanitization

The LLM must scan all emitted Markdown, YAML, diagram code, reports, manifests, and validation files for active or executable content.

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

Diagram code must be treated as inert source text and must not contain active payloads.

---

### 41. Produce processing report for P6

The LLM must emit:

```text
work/reports/{{BOOK_BASE}}.processing_report.phase.06.md
```

It must include:

1. phase status;
2. input artifacts used;
3. declared diagram scope;
4. diagrams processed;
5. diagrams out of scope;
6. diagrams blocked before P6;
7. diagrams reconstructed;
8. diagrams routed back to P5;
9. per-diagram capture-lock status;
10. per-diagram observation status;
11. per-diagram semantic model profile;
12. per-diagram notation selection;
13. per-diagram PNG staging status;
14. per-diagram semantic YAML status;
15. per-diagram diagram code status;
16. visual fidelity self-check status;
17. semantic fidelity self-check status;
18. traceability self-check status;
19. PNG reference integrity status;
20. diagram code consistency status;
21. local link correctness status;
22. PDF confrontation status;
23. uncertainty carried forward;
24. manual-review requirements;
25. validation findings summary;
26. output sanitization status;
27. hashes generated or unavailable;
28. incidental corrections, if any;
29. last stable checkpoint;
30. next action for P7.

The P6 phase module requires the processing report to include per-diagram semantic, visual, code, link, and package status.

---

### 42. Produce artifact manifest for P6

The LLM must emit:

```text
work/manifests/{{BOOK_BASE}}.artifact_manifest.phase.06.json
```

It must list:

1. P6 enriched Markdown;
2. staged PNG files;
3. semantic YAML files;
4. diagram code artifacts;
5. validation findings, if emitted;
6. processing report;
7. QA checklist, if emitted;
8. handoff note, if emitted;
9. `RUN_MANIFEST.phase.07.yaml`;
10. hashes, if available;
11. blockers, if any;
12. diagrams routed back to P5;
13. diagrams out of scope;
14. package completeness status.

---

### 43. Produce QA checklist for P6 when useful or required

The LLM may emit:

```text
work/qa/{{BOOK_BASE}}.qa_checklist.phase.06.md
```

It should include checklist items for:

1. manifest validity;
2. scope compliance;
3. P5 input completeness;
4. skeleton preservation;
5. PNG staging;
6. semantic YAML validity;
7. diagram code generation;
8. diagram code consistency;
9. Markdown link insertion;
10. local link validation;
11. PDF confrontation;
12. sanitization;
13. artifact manifest completeness;
14. P7 handoff readiness.

---

### 44. Prepare `RUN_MANIFEST.phase.07.yaml`

If P6 ends in `SUCCESS` or `PARTIAL`, the LLM must prepare:

```text
RUN_MANIFEST.phase.07.yaml
```

The next manifest must point P7 to:

1. P6 enriched Markdown;
2. staged diagram packages;
3. semantic YAML artifacts;
4. diagram code artifacts;
5. staged PNG artifacts;
6. P6 processing report;
7. P6 artifact manifest;
8. validation findings, if any;
9. blockers, if any;
10. diagrams routed back to P5;
11. handoff note, if emitted.

P6 explicitly prepares `RUN_MANIFEST.phase.07.yaml`.

---

### 45. Produce handoff note for P6

The LLM should emit:

```text
work/reports/{{BOOK_BASE}}.handoff.phase.06.md
```

It should state:

1. final run status;
2. declared scope completed;
3. diagrams reconstructed;
4. diagrams blocked;
5. diagrams routed back to P5;
6. staged package locations;
7. Markdown artifact path;
8. semantic YAML status;
9. diagram code status;
10. PNG reference status;
11. unresolved uncertainties;
12. validation limitations;
13. manual-review items;
14. whether P7 can proceed;
15. next action:

```text
CONTINUE_TO_NEXT_PHASE
```

or:

```text
MANUAL_REVIEW
SEGMENT_AND_RESUME
ESCALATE
RETRY
```

---

### 46. P6 exit gate

P6 can pass only if:

1. every unblocked diagram in the declared scope has a staged product-facing PNG;
2. every unblocked diagram has final semantic YAML;
3. every unblocked diagram has exactly one primary diagram code artifact;
4. every unblocked diagram has Markdown PNG embedding;
5. every unblocked diagram has nearby YAML and code links;
6. every unblocked diagram has explicit self-check status;
7. the final-book skeleton remains present and ordered;
8. semantic YAML separates observed facts, inferred relationships, assumptions, and unknowns;
9. diagram code adds no unsupported elements, relationships, labels, directions, flows, values, hierarchy, colors, or visual emphasis;
10. PNG reference integrity passes;
11. capture-lock consistency passes;
12. diagram-code checks pass or block;
13. local links resolve or are explicitly blocked;
14. source uncertainty remains explicit;
15. diagrams with bad P5 locks are routed back to P5;
16. no diagram package is promoted to `dist/`;
17. `RUN_MANIFEST.phase.07.yaml` is prepared when the phase ends in `SUCCESS` or `PARTIAL`.

These are the P6 exit requirements stated by the canonical phase module.

---

### 47. Work explicitly prohibited in P6

P6 must not:

1. change P5 crop boundaries;
2. silently replace locked crops;
3. rerun P5 boundary refinement;
4. perform broad scientific stabilization owned by P4;
5. perform broad cleanup owned by P2;
6. rebuild navigation;
7. rebuild the TOC;
8. create glossary entries;
9. reconstruct the index;
10. perform retrieval optimization;
11. promote diagram packages to `dist/`;
12. generate multiple competing primary code artifacts for one diagram;
13. invent labels;
14. invent diagram relationships;
15. invent flow direction;
16. invent architecture semantics;
17. invent formulas;
18. invent units;
19. invent captions;
20. silently skip declared diagrams;
21. silently accept missing P5 locks;
22. silently accept missing observations;
23. silently accept broken PNG/YAML/code links;
24. convert P5 uncertainty into confident claims.

P6’s explicitly unauthorized work includes changing P5 crop boundaries, broad P4 stabilization, navigation reconstruction beyond local diagram links, retrieval optimization, and final package promotion.

---

### Operational summary

P6 is the **diagram routing, PNG staging, and conditional semantic reconstruction phase**.

Its job is:

```text
P5 locked crop + evidence bundle + observations.yaml only in `semantic_and_code`; PNG artifact + visual inventory in `png_only`
→ if `semantic_and_code`: semantic YAML + one diagram code artifact + product-compatible PNG + Markdown PNG/YAML/code links + staged diagram package
→ if `png_only`: product-compatible PNG + Markdown image link only + disabled semantic/code statuses
→ P7-ready handoff
```

It does **not** lock crops.
It does **not** change diagram boundaries.
It does **not** rebuild navigation.
It does **not** promote final assets to `dist/`.

It reconstructs diagrams only from P5-locked evidence and stages complete, auditable, product-compatible diagram packages for later navigation and final packaging.

### 48. P6 PNG-only and non-diagram hard gates

When `semantic_model_yaml` or `diagram_code` is disabled, P6 MUST NOT insert placeholder YAML/code links, empty files, stub models, or synthetic code artifacts.

Every unblocked semantic diagram package has PNG, final semantic YAML, one diagram code artifact, Markdown PNG embedding, nearby YAML/code links, and explicit self-check status.

Every PNG-only diagram has PNG and Markdown embedding only, with YAML/code explicitly disabled by manifest.

Every PNG-only visual asset has PNG and Markdown embedding only, with no observations, semantic YAML, diagram code, or YAML/code links.
