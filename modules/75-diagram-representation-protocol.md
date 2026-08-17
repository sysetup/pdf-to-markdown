## 9.15 Diagram Representation Protocol

This section is the mandatory visual-asset and diagram subprotocol for the current project version. It separates PDF visual objects from semantically reconstructable diagrams and controls routing through `visual_asset_policy` and `diagram_policy.processing_mode`.

### 9.15.1 Policy and activation

`RUN_MANIFEST.visual_asset_policy` controls visual-object extraction, PNG output, Markdown embedding, and non-diagram image handling. `RUN_MANIFEST.diagram_policy.processing_mode` controls diagram routing.

Allowed diagram processing modes are:

- `semantic_and_code`: requires PNG crop, P5 capture lock, `observations.yaml`, final semantic YAML, exactly one diagram code artifact, Markdown PNG embedding, and nearby YAML/code links.
- `png_only`: requires PNG extraction/staging and Markdown PNG embedding only. It forbids `observations.yaml`, final semantic YAML, diagram code, placeholder semantic artifacts, and YAML/code links unless a phase explicitly performs internal crop/reference verification without semantic modeling.
- `disabled`: forbids diagram processing and records `disabled_by_manifest`.

The LLM MUST classify every detected visual object before routing it to any downstream diagram phase. The visual class taxonomy is:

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

Every visual object MUST also receive a product asset type and route before any final Markdown link is emitted. Source-declared object kind wins when present: `Table` routes to `assets/tables/`, `Figure`/`Fig.` routes to `assets/figures/`, `Diagram` routes to `assets/diagrams/`, and `Image`/`Photo`/`Plate` routes to `assets/images/`. If no source-declared kind exists, route by visual class: `table_as_image -> tables`, `chart -> charts`, `diagram -> diagrams`, `screenshot -> screenshots`, `illustration -> illustrations`, and photographs or other generic raster content -> `images`.

Photographs, natural images, portraits, product photos, decorative graphics, logos, screenshots without diagram semantics, illustrations, and `unknown` visual objects MUST NOT enter P5/P6 semantic reconstruction. They may only be extracted as PNG, referenced in Markdown, preserved as source references, or skipped according to `visual_asset_policy`.

### 9.15.1.1 Truth hierarchy and required processing order

Semantic diagram processing is evidence-first. The system MAY process the whole PDF to build indexes and inventories, but each LLM semantic diagram decision MUST be made from a bounded evidence bundle for the specific diagram or declared batch.

For `semantic_and_code`, the truth hierarchy is:

```text
PDF page region / locked crop
-> OCR/vector/layout evidence
-> observations.yaml
-> semantic YAML
-> diagram code
-> Markdown PNG reference
```

For `png_only`, the truth hierarchy is:

```text
PDF page region / extracted PNG
-> caption/source context
-> Markdown PNG reference
```

P1 MUST create the visual asset inventory before downstream routing. P5/P6 MUST reject non-diagram classes for semantic processing and route them to PNG-only visual handling, preserve-reference handling, or skip handling as directed by the manifest.

### 9.15.2 Required representation stack

For every source diagram, produce the smallest complete external artifact package:

| Artifact | Required | Purpose | Authority |
|---|---:|---|---|
| P5 locked PNG crop and capture-lock record | yes by P5/P9 | clean evidence boundary and product-facing visual reference | visual evidence truth |
| `observations.yaml` | only in `semantic_and_code` | normalized visible/text/layout facts | observation truth |
| `{source_label_slug}.png` | yes by P6/P9 | product-facing visible diagram file copied from the locked crop or its verified product-compatible equivalent | visual delivery truth |
| `{source_label_slug}.yaml` | yes by P6/P9 | canonical semantic model derived from source evidence | semantic truth |
| `{source_label_slug}.<diagram-code>` | yes by P6/P9 | textual diagram code representation | inspectable regenerable representation |

The diagram code extension MUST be one of `.puml`, `.mmd`, `.d2`, `.dsl`, `.dot`, `.bpmn`, `.dmn`, `.tex`, or `.md`.

The P6 PNG MUST be the P5 locked crop or a product-compatible copy that preserves the same visual evidence. P6 MUST NOT silently alter P5 crop boundaries. If the locked crop is wrong, P6 blocks and routes the diagram back to P5.

The Markdown artifact MUST embed the PNG by file reference at the original diagram location, using product-relative placeholder paths until concrete paths are known. For semantic diagrams that the source labels as figures, tables, or another object type, use that type-specific `{asset_type}` directory while still preserving semantic YAML/code links when authorized:

```md
![{{DIAGRAM_CAPTION}}](<./assets/{{ASSET_TYPE}}/ch-{{CHAPTER}}/p-{{PAGE}}/{{SOURCE_LABEL_SLUG}}.png>)
```

Immediately near the embedded image, reference the semantic model and diagram code artifact using ordinary Markdown links:

```md
_Diagram model:_ [YAML](<./assets/{{ASSET_TYPE}}/ch-{{CHAPTER}}/p-{{PAGE}}/{{SOURCE_LABEL_SLUG}}.yaml>)
_Diagram code:_ [{{NOTATION_LABEL}}](<./assets/{{ASSET_TYPE}}/ch-{{CHAPTER}}/p-{{PAGE}}/{{SOURCE_LABEL_SLUG}}.{{CODE_EXTENSION}}>)
```

Do not inline raw YAML or diagram code into the primary Markdown.

### 9.15.3 Semantic model contract

Each final diagram YAML model MUST satisfy the inline semantic-model contract. External JSON Schema validation MAY be used as a secondary maintenance or tool-assisted check when available, but runtime execution MUST NOT depend on external schema files.

Final product YAML MUST include these top-level objects in the semantic-model contract:

```yaml
project_version: "@@PROJECT_VERSION@@"
book: {}
location: {}
diagram: {}
source_evidence: {}
classification: {}
semantic_model: {}
visual_view: {}
rendering_targets: {}
traceability: {}
validation: {}
compatibility: {}
```

The inline contract is:

- `project_version` MUST match the current project version `@@PROJECT_VERSION@@`.
- `book` MUST contain `id` and `title`; `id` MUST match `RUN_MANIFEST.product_output.book_id`.
- `location` MUST contain nested `chapter` and `section` objects, source page label, physical page, source order, Markdown anchor, and nearby context.
- `diagram` MUST contain `id`, `source_identifier`, `caption`, `title`, `diagram_family`, and a concise `source_representation_summary`; `source_identifier`, `caption`, and `title` MAY be `null` only when the source does not provide them or they are unreadable.
- `source_evidence` MUST contain referenceable `evidence_items`, `observed`, `inferred`, `assumptions`, `unknowns`, `contradictions`, and `evidence_coverage`.
- `classification` MUST contain `primary_profile`, `secondary_profiles`, `uml_diagram_type`, `abstraction_level`, `viewpoint`, `notation_candidates`, `selected_notation`, `selection_rationale`, and `confidence`.
- `semantic_model` MUST contain the cross-profile core `profile`, `elements`, and `relationships`, plus first-class structures for `structures`, `behavior`, `data`, `analytical`, `constraints`, `annotations`, and `profile_extensions`; UML-specific constructs MUST be placed under `semantic_model.uml` when applicable.
- `visual_view` MUST represent presentation truth through `coordinate_system`, `canvas`, `visual_elements`, `visual_paths`, `visual_text`, `spatial_relationships`, `containment`, `attachments`, `compartments`, `layout_groups`, `panels`, `legend`, and `style_semantics`.
- `rendering_targets` MUST contain exactly one `primary` target with notation, extension, product-relative path, code-generation profile, self-check status, and `known_losses`; alternates MAY be listed only as rejected or non-primary candidates.
- `traceability` MUST include mappings for `source_to_semantic_model`, `source_to_visual_view`, `semantic_model_to_visual_view`, `semantic_model_to_code`, `code_to_source`, and `uncertainty_to_source`.
- `validation` MUST record schema, package, evidence, semantic, visual, profile, UML, code, link, and blocker status, plus findings.
- `compatibility` MUST contain an `elements`/`relationships` compatibility projection and explicit `degradation_notes` for any loss relative to the full semantic model.

PDF extraction mechanics belong only in internal inventories, capture locks, evidence bundles, observations, and reports, never as product-YAML dependencies. Final YAML MUST NOT depend on paths under internal `product_output.work_root`. Product-facing paths in `rendering_targets`, PNG links, YAML links, and code links MUST be relative to the final book package.

`source_evidence.evidence_items` entries MUST be granular enough to support audit. Each item MUST identify what was observed or inferred, the evidence channel, the statement, confidence, and any region, text, dependency, uncertainty, model path, visual reference, or code reference needed for verification.

Recommended evidence channels are:

```text
locked_crop
pdf_text
ocr_text
vector_primitive
layout_geometry
caption
nearby_text
legend
callout
human_review
inferred_from_notation
```

`source_evidence.evidence_coverage` MUST report at least these dimensions with `complete`, `partial`, `not_present`, `not_applicable`, `blocked`, or `unchecked`:

```text
labels
connectors
arrowheads
containment
compartments
ordering
layout
legend
axes
formulas
uml_notation
```

The semantic model MUST separate these planes:

- `source_evidence`: what is visible, recoverable, inferred, unknown, or contradictory;
- `semantic_model`: what the diagram means;
- `visual_view`: how the diagram is drawn;
- `rendering_targets`: how code artifacts are generated and what losses are accepted.

`semantic_model.elements` entries MUST include at least `id`, `kind`, `label`, `evidence_refs`, and `confidence`. `label` MAY be `null` only when the source-visible element is unlabeled.

`semantic_model.relationships` entries MUST include at least `id`, `kind`, `source`, `target`, `label`, `direction`, `evidence_refs`, and `confidence`. `direction` MUST be one of `directed`, `bidirectional`, `undirected`, or `unspecified`.

When source-visible semantics include grouping, containment, ordering, sequence, state, cardinality, swimlanes, axes, units, legends, annotations, formulas, layout, UML syntax, or profile-specific constructs, those semantics MUST be represented as first-class fields or typed profile structures rather than flattened into generic elements and relationships.

### 9.15.4 Classification, profile registry, and notation selection

Classify every visual object before routing. P3 MAY record candidate profile and notation hints only for diagram-like objects. P6 MUST select one primary profile and exactly one primary diagram code notation only in `semantic_and_code`.

Every profile registry entry MUST define:

- profile name and family;
- required fields and optional fields;
- validation rules;
- preferred notations;
- known target losses;
- examples or equivalent implementation notes when examples exist.

Minimum supported `classification.primary_profile` values are:

```text
uml_class_diagram
uml_object_diagram
uml_package_diagram
uml_component_diagram
uml_composite_structure_diagram
uml_use_case_diagram
uml_activity_diagram
uml_state_machine_diagram
uml_sequence_diagram
uml_communication_diagram
uml_interaction_overview_diagram
uml_timing_diagram
uml_deployment_diagram
uml_profile_diagram
c4_context_diagram
c4_container_diagram
c4_component_diagram
architecture_diagram
module_structure
deployment_allocation
workflow_model
process_model
state_machine
data_model
entity_relationship_diagram
concept_map
network_diagram
graph_or_tree
analytical_model
mathematical_diagram
timeline
matrix_or_table_diagram
decision_model
mixed_diagram
unknown_diagram
```

Use this selection matrix unless source evidence makes another allowed target a better semantic fit:

| Profile family | Preferred target | Alternatives |
|---|---|---|
| UML class | PlantUML | Mermaid class, Graphviz, D2 |
| UML sequence | PlantUML | Mermaid sequence |
| UML state | PlantUML | Mermaid state |
| UML activity | PlantUML | Mermaid flowchart, BPMN if process semantics dominate |
| UML use case | PlantUML | Graphviz or D2 with loss notes |
| UML component | PlantUML | D2, Structurizr when architecture dominates |
| UML deployment | PlantUML | D2, Structurizr deployment |
| UML package | PlantUML | D2, Graphviz |
| C4 context/container/component | Structurizr DSL | PlantUML C4, D2 |
| BPMN-like process | BPMN | PlantUML activity, Mermaid flowchart |
| DMN-like decision | DMN | Markdown table |
| Analytical chart | LaTeX/TikZ or Markdown table | D2/Graphviz if structural only |
| Graph/tree | Graphviz DOT | D2, Mermaid |
| ER/data model | Mermaid ER, PlantUML | D2 |

When `diagram_policy.processing_mode` is `semantic_and_code`, the selected notation MUST be present in `RUN_MANIFEST.diagram_policy.allowed_code_notations`. Record rejected candidate notations and known losses in `classification.notation_candidates` and `rendering_targets.primary.known_losses`.

### 9.15.5 Evidence and nearby-text boundary

Use the diagram evidence bundle, locked crop, observations, and nearby source text only to classify or interpret the specific diagram. Allowed evidence includes:

- caption and source figure number;
- visible diagram labels, legend entries, callouts, axes, units, symbols, formulas, and UML property strings;
- OCR output from the locked crop, with uncertainty retained;
- PDF-native text or vector primitives extracted from the locked diagram region;
- diagram geometry, containment, alignment, arrows, connectors, lanes, compartments, panels, swimlanes, regions, and grouping from the crop or source evidence;
- the paragraph that introduces or explains the diagram;
- immediate list items or table entries that define labels visible in the diagram.

Do not import unrelated chapter commentary, external knowledge, inferred implementation detail, or unstated architecture into the diagram model. Every non-observed claim MUST be recorded under `source_evidence.inferred`, `source_evidence.assumptions`, `source_evidence.unknowns`, or `source_evidence.contradictions` and mapped through `traceability`.

Internal extraction inventories MAY record PDF-source representation details needed for audit and reconstruction. Supported internal `source_representation.kind` values are:

- `raster_image`;
- `pdf_vector_graphics`;
- `pdf_text_and_lines`;
- `mixed_raster_vector_text`;
- `page_region_crop`;
- `unknown`.

Processing reports MUST summarize unsupported or ambiguous source representations. These representation classes MUST NOT become final product-YAML dependencies; final product YAML may contain only a human-readable `diagram.source_representation_summary`.

### 9.15.6 Profile-aware semantic model obligations

Use the nearest profile and keep profile-specific facts in first-class structures under `semantic_model`. Do not invent fields that imply unsupported certainty.

Common obligations:

- preserve `semantic_model.elements` and `semantic_model.relationships` as the cross-profile compatibility core;
- use `semantic_model.structures` for groups, containers, compartments, ports, lanes, regions, panels, and boundaries when they carry meaning;
- use `semantic_model.behavior` for activities, states, interactions, messages, transitions, workflows, processes, and control/object flows;
- use `semantic_model.data` for entities, attributes, keys, cardinality, optionality, slots, and typed data relationships;
- use `semantic_model.analytical`, `semantic_model.temporal`, `semantic_model.matrix`, and `semantic_model.mathematical` for non-relational diagrams instead of forcing axes, series, milestones, matrices, formulas, or symbols into generic graph nodes;
- use `semantic_model.uml` for UML profile modules when UML notation is present.

UML profiles MUST preserve model semantics and notation separately. The following constructs MUST be first-class when visible and legible:

| UML profile | Required construct families |
|---|---|
| Class | classifiers, attributes, operations, compartments, associations, multiplicities, roles, navigability, aggregation/composition, generalizations, realizations, dependencies, templates, constraints |
| Object | instances, classifiers, slots, links |
| Package | packages, package containment, imports, merges, dependencies, qualified names |
| Component | components, provided/required interfaces, ports, assembly connectors, delegation connectors, artifacts, dependencies |
| Composite structure | structured classifiers, parts, ports, internal connectors, collaborations, roles |
| Use case | actors, subject boundary, use cases, associations, include, extend, generalizations, extension points |
| Sequence | participants, lifelines, ordered messages, replies, create/delete messages, activations, combined fragments, operands, gates |
| Communication | participants, structural links, messages, sequence numbers, nested/concurrent numbering |
| Activity | actions, control flows, object flows, pins, object nodes, partitions, fork/join, decision/merge, initial/final nodes, interruptible regions |
| State machine | states, pseudostates, transitions, triggers, guards, effects, entry/do/exit behavior, composite states, orthogonal regions |
| Deployment | nodes, devices, execution environments, artifacts, deployments, manifestations, communication paths |
| Profile | profiles, stereotypes, metaclasses, extensions, tagged values, constraints |

`visual_view` MUST capture presentation truth without conflating it with the logical model. It MUST include visual elements and paths, relevant bounds or approximate locations when available, compartments, containment, attachments, panels, legend entries, spatial relationships, and style semantics. A logical element MAY have zero, one, or many visual presentations; a visual element MAY represent a semantic element, annotation, legend entry, or non-semantic material.

`rendering_targets.primary` MUST be generated from `semantic_model + visual_view + source_evidence + rendering_constraints`; it MUST NOT be generated directly from the crop without passing through the semantic YAML. Each code statement or semantically meaningful code block MUST be mappable through `traceability.semantic_model_to_code` or `traceability.code_to_source`.

If a target cannot represent a source semantic feature, record the loss as:

```yaml
known_losses:
  - source_feature: "orthogonal state regions"
    reason: "selected target lacks direct representation"
    mitigation: "preserved in YAML; approximated in code with nested states"
    severity: medium
```

Semantic loss MUST NOT be hidden. Tool unavailability MAY block renderer validation, but it MUST NOT be used as a reason to omit evidence-backed YAML or code.

### 9.15.7 Capture quality boundary

P5 capture quality is a blocker-grade concern, not a convenience check.

The locked crop MUST:

- include the complete diagram body, all labels, connectors, arrowheads, legends, axes, callouts, symbols, and visual group boundaries;
- exclude neighboring paragraphs, unrelated captions, source TOC/index text, headers, footers, page numbers, adjacent columns, unrelated graphics, table material, scanner edges, and page background when they are not part of the diagram;
- preserve enough margin to avoid clipping line ends, arrowheads, labels, or border strokes;
- record whether the source caption is outside the crop, inside the diagram area, or ambiguous;
- record all uncertainty that could affect semantic reconstruction.

If a diagram spans pages, columns, panels, or subfigures, P5 MUST either create one declared composite lock with explicit panel/page boundaries or split the diagram into deterministic subdiagram locks and record the relationship. P6 MUST not merge subfigures or panels unless the P5 lock records that they form one source diagram.

### 9.15.8 P6 semantic and code reconstruction duty

The diagram source of truth is the visible diagram in the PDF/locked crop plus its caption and immediate explanatory context. The duty is intentionally split:

- In `semantic_and_code`, P5 MUST refine the boundary, lock the clean crop, collect OCR/vector/text/layout evidence, write `observations.yaml`, and block when the capture is contaminated or insufficient. In `png_only`, P5 MUST NOT create `observations.yaml`.
- P5 MUST NOT write final semantic YAML, diagram code, or Markdown artifact links.
- In `semantic_and_code`, P6 MUST consume only P5-locked diagram evidence for the declared scope, write final semantic YAML from that evidence, select and write exactly one primary diagram code artifact, insert Markdown PNG/YAML/code links, and self-check the package. In `png_only`, P6 stages/preserves PNG and inserts only the Markdown PNG link.
- P6 MUST NOT silently alter P5 crop boundaries. If the locked crop is wrong, P6 blocks and routes the diagram back to P5.

Do not ask for, depend on, or block because of local diagram CLIs, validators, renderers, package managers, or host-side toolchains. When exact visual or semantic facts are unreadable, preserve the best grounded semantic representation and record the uncertainty in YAML `unknowns`, traceability, and the processing report. Block when `semantic_and_code` source evidence is insufficient to produce a faithful PNG/YAML/code minimum package. In `png_only`, block only on PNG extraction/reference integrity or forbidden YAML/code emission.

Suggested auxiliary tools and technologies by case, when installed and safe to use:

| Case | Suggested tools or technologies | Use |
|---|---|---|
| Source evidence inspection | `pdftocairo`, `mutool draw`, `pdfimages`, ImageMagick, OpenCV, Tesseract | inspect crops, labels, raster/vector boundaries, and unreadable visual regions |
| Crop boundary QA | ImageMagick, OpenCV, page-image diffing, OCR region checks | verify clipping, contamination, margins, and page-region alignment |
| UML-like structure and behavior | PlantUML with Graphviz | check class, package, component, deployment, sequence, activity, state, and ER-style diagram code |
| Flowcharts, sequences, state, ER, mindmaps | Mermaid parser or CLI | syntax-check `.mmd` artifacts when Mermaid is the best semantic fit |
| Graph-like system maps | D2 CLI | syntax-check graph, concept-map, and architecture-oriented `.d2` artifacts |
| C4/software architecture views | Structurizr CLI and C4 DSL | validate C4/workspace semantics when the source diagram exposes those concepts |
| Formal graphs and trees | Graphviz DOT (`dot`, `neato`) | check `.dot` artifacts for graph/tree/data-relationship diagrams |
| Process and decision models | BPMN and DMN XML validators or modelers | check `.bpmn` and `.dmn` artifacts when the source has BPMN/DMN semantics |
| Mathematical and analytical figures | LaTeX, MathJax/KaTeX | check formulas, axes labels, symbolic relationships, and `.tex` artifacts |
| Semantic model and package checks | YAML parsers, `yq`, JSON Schema validators, local link checkers, `sha256sum` | check YAML shape, links, hashes, and package completeness |

### 9.15.9 External artifact layout

Use `RUN_MANIFEST.product_output.visual_asset_dir_pattern` as the source of truth for final visual-asset directories:

```text
assets/{asset_type}/ch-{chapter}/p-{page}/
```

Use `RUN_MANIFEST.product_output.visual_asset_filename_pattern` as the source of truth for PNG filenames:

```text
{source_label_slug}.png
```

For assets whose `{asset_type}` is `diagrams`, `RUN_MANIFEST.product_output.diagram_dir_pattern` is the specialized equivalent:

```text
assets/diagrams/ch-{chapter}/p-{page}/
```

Final visual assets MUST be rooted under the final book package without an extra `{diagram_id}` or `diagram-####` subdirectory. Example:

```text
dist/{{BOOK_BASE}}/assets/tables/ch-03/p-026/table-3-1-uml-views-and-diagrams.png
```

Generate `{source_label_slug}` from the source-visible object label plus caption. Preserve the source object number as written, normalize to lowercase ASCII where possible, replace punctuation and whitespace with single hyphens, and trim leading/trailing hyphens. For example, `Table 3-1: UML Views and Diagrams` becomes `table-3-1-uml-views-and-diagrams`. If no source-visible label/caption exists, use the fallback `{asset_type_singular}-ch-{chapter}-p-{page}-{source_order}` and record `source_label_status: missing`. Chapter numbers are zero-padded when numeric; `p-{page}` uses the normalized visible printed source page label, such as `026`, `xv`, or `A-03`, and not PDF metadata when metadata disagrees with the printed page.

P6 MAY stage product-compatible artifacts under `work/phases/phase-06/` before P9 promotion, but staged directories and filenames MUST already match the final product naming pattern.

### 9.15.10 Phase integration

- P1 inventories diagrams, page labels, physical pages, caption candidates, source identifiers, source representation kinds, extractability, recovery strategies, candidate IDs, candidate crops, and candidate diagram code notations.
- P1 creates or records candidate crops for every diagram when possible and records OCR, PDF text, vector primitive, layout geometry, caption, nearby-text, and legend/callout evidence-channel status.
- P1 records internal extraction mechanics and evidence-bundle pointers in `work/inventories/{{BOOK_BASE}}.diagram_extraction_inventory.phase.01.json`.
- P2 normalizes diagram captions, local references, image placeholders, and deterministic IDs in work artifacts.
- P3 repairs local semantic context around captions, references, and nearby explanatory text; it MAY create candidate observations or semantic shells, but it MUST NOT close final diagram packages.
- P4 stabilizes formulas, tables, figures, scientific notation, units, and structural-object references. P4 MUST NOT generate final diagram YAML, diagram code, or Markdown diagram artifact links.
- P5 refines diagram boundaries, locks clean crops, completes evidence bundles, and writes `observations.yaml` only in `semantic_and_code`. In `png_only`, P5 verifies PNG/crop/reference integrity only when explicitly needed and records `observation_status: disabled_by_manifest`. P5 MUST support `execution_scope.diagrams.mode: diagram_id` and `diagram_batch`.
- P6 consumes P5 capture locks and observations only in `semantic_and_code`, writes final semantic YAML from locked evidence, selects and writes diagram code, inserts Markdown PNG/YAML/code links, and stages product-compatible diagram packages. In `png_only`, P6 stages/preserves PNG artifacts, inserts Markdown image links only, and records disabled semantic/code statuses before producing `RUN_MANIFEST.phase.07.yaml`.
- P6 self-checks every semantic diagram package for visual fidelity, semantic fidelity, traceability, PNG reference integrity, diagram code consistency, and link correctness; PNG-only assets are checked for PNG/reference integrity and absence of YAML/code.
- In `semantic_and_code`, P6 blocks instead of reporting `SUCCESS` when any diagram in the declared scope lacks a P5 capture lock, observations, PNG, YAML, diagram code, Markdown PNG embedding, nearby YAML/code links, or explicit self-check status. In `png_only`, P6 blocks when PNG/reference integrity fails or YAML/code artifacts or links are emitted.
- P7 includes product-relative diagram paths in TOC-adjacent navigation, cross-reference maps, glossary/index entries, and object indexes.
- P8 validates retrieval integrity according to processing mode: semantic diagrams keep Markdown reference, caption, page marker, YAML, PNG, and diagram code links recoverable together; PNG-only visual assets keep caption/source context plus PNG link recoverable without YAML/code links.
- P9 promotes only complete processing-mode-specific visual assets and diagram packages to `dist/{{BOOK_BASE}}/`, then validates package completeness, hashes, book manifest entries, visual/diagram index entries, and diagram code status when applicable. P10 validates those product-facing artifacts and repairs only demonstrated conformance defects.

### 9.15.11 Document-level diagram index

When a document contains multiple diagrams, maintain `dist/{{BOOK_BASE}}/manifests/{{BOOK_BASE}}.diagram_index.json`. The index is not a replacement for per-diagram YAML. It MUST record diagram ID, source identifier, caption, chapter number and title, section number and title when available, page label, physical page, source order, Markdown anchor, PNG path, YAML path, diagram code path, diagram code status, evidence status, capture-lock status, observation status, model kind, and topics.

### 9.15.12 Quality gates

Apply these gates:

- capture boundary: locked crop contains only the diagram and preserves all semantically meaningful diagram material;
- contamination exclusion: nearby non-diagram text, headers, footers, page numbers, adjacent columns, unrelated graphics, and source print artifacts are absent or explicitly blocked;
- observation coverage: visible labels, shapes, connectors, grouping, legends, axes, symbols, and uncertainties are recorded before semantic modeling;
- representation selection: selected notation fits the native diagram semantics;
- visual fidelity: PNG preserves meaningful visible labels, nodes, connectors, symbols, legends, grouping, and hierarchy;
- semantic fidelity: YAML represents observed elements, relationships, profile-specific constructs, visual claims, and rendering mappings without unsupported invention;
- traceability: semantic, visual, code, and uncertainty claims map back to source evidence items or explicitly marked inference;
- diagram code completeness: one selected, written, linked, and self-checked diagram code artifact exists for every detected source diagram;
- diagram code fidelity: the artifact preserves visible labels, nodes, connectors, arrowheads, groups, ordering, directionality, legends, cardinalities, states, messages, flows, hierarchy, axes, units, symbols, formulas, and annotations when present;
- Markdown delivery: external PNG is embedded and YAML/diagram code artifacts are linked near the original diagram location;
- package integrity: hashes and manifest entries exist when hashing is available.

### 9.15.13 RAG and chunking rule

Do not split a diagram reference from its caption and semantic-model link during chunking guidance. A retrieval unit that includes a diagram MUST include, or point directly to, the PNG, YAML, caption, page marker, and diagram code artifact references.

### 9.15.14 Diagram completion criteria

A diagram package is complete only when:

1. the P5 capture lock has a locked clean crop path or a recorded blocker;
2. `observations.yaml` records observed visual/text/layout facts and a `source_evidence_projection` before semantic modeling;
3. the Markdown embeds the external PNG at the original logical location;
4. the Markdown includes nearby product-relative links to the YAML model and diagram code artifact;
5. the PNG path resolves under the correct type-specific product-facing asset directory and uses the source-label-derived filename;
6. the YAML model satisfies the inline semantic model contract and passes external schema validation when such tooling is available;
7. the YAML model records one `rendering_targets.primary` diagram code artifact with notation, extension, path, status, selection rationale, known losses, and self-check status;
8. the diagram code artifact has been self-checked for consistency with the PNG, YAML, caption, observations, locked crop, and source-visible evidence;
9. observed, inferred, assumptions, unknowns, contradictions, semantic model, visual view, rendering targets, traceability, validation, and compatibility are separated;
10. artifact hashes are recorded when hashing is available;
11. the processing report lists unresolved fidelity, semantic, or evidence limits;
12. unresolved capture contamination, unreadable essential elements, missing observation models, missing PNG files, missing diagram code artifacts, or missing artifact links are reported as blockers.

### 9.15.15 PNG-only and semantic completion criteria

A PNG-only visual asset is complete when:

1. the PNG exists or an explicit extraction blocker exists;
2. the Markdown embeds the PNG at the source-grounded logical location when `markdown_embedding` is `embedded_png_link`;
3. caption/alt text, source label, asset type, source-label slug, visible printed page label, page-label basis, and page/source reference are preserved when available;
4. the PNG path uses `assets/{asset_type}/ch-{chapter}/p-{page}/{source_label_slug}.png`;
5. no YAML, diagram code, or `observations.yaml` is required or linked;
6. artifact hashes are recorded when available.

A PNG-only diagram is complete when:

1. the PNG exists or an explicit extraction blocker exists;
2. the Markdown embeds the PNG at the source-grounded logical location;
3. `semantic_model_yaml_status: disabled_by_manifest` and `diagram_code_status: disabled_by_manifest` are recorded;
4. no YAML/code files, stub semantic models, synthetic code artifacts, or YAML/code links are emitted.

A semantic diagram package is complete only when `diagram_policy.processing_mode == semantic_and_code` and the package includes PNG, capture lock, `observations.yaml`, semantic YAML, exactly one diagram code artifact, Markdown PNG embedding, nearby YAML/code links, self-check status, and type-specific source-label-derived product paths.
