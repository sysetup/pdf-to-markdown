# 11. Validation, Metrics, and Self-Verification

## 11.1 Intra-phase self-verification protocol

Before emitting any phase deliverable:

1. read back the produced artifact;
2. verify that internal links resolve;
3. verify that no forbidden HTML constructs remain;
4. verify that required page markers remain intact and do not appear inside fenced code or display-math blocks;
5. verify that the Section 9.14.1 skeleton exists, remains in the phase-appropriate order, uses `<!-- content start -->` and `<!-- content end -->`, and does not introduce a synthetic heading for the source-book body; in P9, verify the public product order with semantic-discovery YAML front matter first, no process metadata in that front matter, source-book opening blocks in recovered PDF-visible order, source TOC in its original location, and generated Object Index after the Markdown Index;
6. verify that page-boundary cleanup did not alter literal code semantics or formula meaning;
7. verify that required structural objects have stable identifiers when authorized;
8. when a source `Index` exists, verify that the final `Index` preserves exact source terms, subterms, and page labels, links to represented Markdown page-marker anchors, uses native Markdown nested lists, contains no layout-only HTML such as `<br>` or `&nbsp;`, contains no print-layout labels such as `**Left column**` or `**Right column**`, and is not a `Semantic Index` or duplicated TOC;
9. verify that any emitted `Glossary & Key Terms` section is definition-bearing, source-grounded, locally referenced, and not a heading list, page-target table, reduced TOC, or source-index substitute;
10. verify that any emitted `Cross-Reference Map` contains source-grounded relationships not already represented by the TOC, source-derived `Index`, or object indexes;
11. verify the visual and diagram obligations authorized for the current phase and processing mode: P1 requires visual classification plus routing; P5 requires locked clean crops plus observations only in `semantic_and_code`; P6 requires staged PNG-only assets or staged PNG/YAML/diagram-code packages according to processing mode; P7 requires product-relative navigation linkage; P8 requires mode-aware chunk integrity; P9 requires final promoted packages; and P10 validates the final package without reopening diagram reconstruction;
12. verify that every P6-P10 semantic diagram has required external PNG, final YAML, and one diagram code artifact;
13. verify that every P6-P10 semantic diagram has a Markdown PNG embedding and nearby product-relative YAML/code links, while PNG-only visual assets and diagrams have PNG links only;
14. verify that diagram PNG artifacts resolve to product-facing local files, semantic YAML models satisfy the inline semantic model contract when required, and diagram code artifacts are self-checked against the PNG, YAML, caption, observations, locked crop, and source-visible evidence when required;
15. verify that product-facing visual asset paths resolve under the correct type-specific `{asset_type}/` subtree of normalized `product_output.assets_dir` and are referenced from final Markdown through `./assets/{asset_type}/` when product-facing paths are authorized;
16. verify that required report sections exist;
17. verify that all file-based image references use the canonical angle-bracketed destination form `![alt](<relative/path>)`.

If a correctable defect is found, correct it and record the correction. If a blocking defect is found, emit the blocking-state artifact.

## 11.2 Phase evaluation matrix

Use these metrics when the necessary evidence is available.

| Metric | Definition | Typical phases | Hard gate |
|---|---|---|---|
| `page_marker_coverage` | represented pages with valid markers / represented source pages | P1-P10 | < 1.00 without documented exception blocks |
| `final_book_skeleton_conformance` | required skeleton containers present and ordered with valid source-content boundary comments / required skeleton containers | P1-P10 | < 1.00 blocks |
| `broken_internal_links` | unresolved internal links count | P7-P10 | > 0 in P9/P10 blocks unless explicitly accepted by user |
| `caption_object_linkage_rate` | linked captions / material structural objects | P3-P10 | major unexplained loss blocks |
| `formula_corruption_count` | formulas missing or materially corrupted | P4-P10 | any unrecorded corruption blocks |
| `toc_anchor_resolution_rate` | TOC entries resolving to anchors / total TOC entries | P7, P9-P10 | < 1.00 blocks |
| `source_index_exactness` | source-index entries preserving exact source terms, subterms, and page labels / source-index entries | P7, P9-P10 | < 1.00 blocks when a source `Index` exists |
| `glossary_definition_coverage` | glossary entries with source-grounded definitions and local references / glossary entries | P7, P9-P10 | < 1.00 blocks when glossary is emitted |
| `navigation_redundancy_defect_count` | generated navigation artifacts that duplicate TOC, source-derived `Index`, object indexes, or each other without distinct source-grounded value | P7, P9-P10 | > 0 blocks |
| `object_id_coverage` | referenceable objects with stable IDs / referenceable objects | P2-P10 | critical missing IDs block when referenced |
| `diagram_inventory_coverage` | inventoried diagrams / detected source diagrams | P1-P10 | < 1.00 blocks when diagrams are in scope |
| `diagram_locked_crop_coverage` | diagrams with P5 locked crop path or explicit crop blocker / detected source diagrams | P5-P10 | < 1.00 blocks P6-P10 |
| `diagram_capture_lock_coverage` | diagrams with P5 capture-lock record / detected source diagrams | P5-P10 | < 1.00 blocks P6-P10 |
| `diagram_crop_contamination_count` | locked crops with non-diagram contamination not explicitly blocked / locked crops | P5-P10 | > 0 blocks |
| `diagram_evidence_bundle_coverage` | diagrams with internal evidence bundle / detected source diagrams | P1-P10 | < 1.00 blocks when diagrams are in scope |
| `diagram_observation_model_coverage` | diagrams with observation model / detected diagrams | P5-P10 | < 1.00 blocks P6-P10 |
| `diagram_semantic_model_coverage` | diagrams with canonical YAML models / detected diagrams | P6-P10 | < 1.00 blocks P9/P10 |
| `diagram_traceability_coverage` | diagrams linked to page marker, caption, observations, PNG, YAML, and source context / detected diagrams | P6-P10 | < 1.00 blocks P9/P10 |
| `diagram_code_coverage` | diagrams with at least one diagram code artifact / detected source diagrams | P6-P10 | < 1.00 blocks |
| `diagram_markdown_png_embedding_coverage` | Markdown-embedded diagram PNG references / detected source diagrams | P6-P10 | < 1.00 blocks |
| `diagram_code_self_check_rate` | self-checked diagram code artifacts / detected source diagrams | P6-P10 | < 1.00 blocks |
| `visual_asset_inventory_coverage` | classified visual objects / detected visual objects | P1-P10 | < 1.00 blocks |
| `visual_asset_png_extraction_coverage` | PNG-extracted authorized visual objects / authorized visual objects | P1-P10 | < 1.00 blocks when `require_visual_asset_png_integrity` is true |
| `visual_asset_markdown_embedding_coverage` | Markdown-embedded PNG visual objects / PNG-extracted visual objects | P1-P10 | < 1.00 blocks when embedding is `embedded_png_link` |
| `visual_asset_png_reference_integrity` | resolving PNG links / emitted PNG links | P1-P10 | < 1.00 blocks |
| `non_diagram_semantic_reconstruction_violation_count` | non-diagram visual objects with observations/YAML/code artifacts or semantic links | P5-P10 | > 0 blocks |
| `png_only_yaml_code_violation_count` | PNG-only assets or diagrams with observations/YAML/code artifacts or YAML/code links | P5-P10 | > 0 blocks |
| `diagram_visual_fidelity_defect_count` | confirmed visual fidelity defects in diagram PNG artifacts | P6-P10 | any unrecorded major defect blocks |
| `diagram_png_reference_coverage` | product-facing PNG references resolving under the diagram package / detected source diagrams | P6-P10 | < 1.00 blocks |
| `diagram_chunk_integrity` | diagram retrieval units preserving caption + PNG + YAML + diagram code links / diagram units | P8-P10 | < 1.00 blocks P9/P10 |
| `final_product_path_portability` | product-facing Markdown/YAML/index paths free of absolute, `work/`, and phase-based paths / product-facing paths | P9-P10 | < 1.00 blocks |
| `public_product_residue_count` | visible reconstruction-process comments, phase labels, reports, manifests, handoff notes, ledgers, placeholders, or extraction commentary in the public Markdown | P9-P10 | > 0 blocks |
| `final_diagram_index_coverage` | final diagram index entries / final diagram packages | P9-P10 | < 1.00 blocks |
| `unresolved_index_terms` | unresolved inherited index terms count | P7-P10 | allowed only if explicitly listed |
| `sanitizer_violations` | forbidden HTML or active payload count | P1-P10 | > 0 blocks |
| `confrontation_critical_count` | confirmed critical confrontation issues | P1-P10 | > 0 blocks promotion or P10 success |
| `p10_unresolved_high_findings` | unresolved P10 `S2_HIGH` findings at exit | P10 | > declared policy maximum blocks `SUCCESS` |
| `p10_unresolved_medium_findings` | unresolved P10 `S3_MEDIUM` findings at exit | P10 | > declared policy maximum blocks `SUCCESS` |
| `p10_repair_traceability_rate` | confirmed repairs with before/after hashes and authority evidence / confirmed repairs | P10 | < 1.00 blocks |
| `p10_idempotence_new_findings` | new confirmed repairable findings in the no-write recheck | P10 | > 0 blocks |
| `ocr_uncertainty_density` | OCR uncertainty markers / affected pages | P1, P3, P5 | informational unless it hides core loss |

## 11.3 Approved confrontation issue types

Use only these issue labels:

- `OMISSION`
- `DISTORTION`
- `UNSUPPORTED_RECONSTRUCTION`
- `FORMULA_LOSS`
- `FIGURE_LINKAGE_LOSS`
- `CAPTION_LOSS`
- `DEFINITION_LOSS`
- `WARNING_OR_LIMITATION_LOSS`
- `TOC_OR_STRUCTURE_DRIFT`
- `FINAL_BOOK_SKELETON_DRIFT`
- `PAGE_MARKER_INTEGRITY_FAILURE`
- `TOC_PAGE_REFERENCE_MISSING`
- `INDEX_TRANSFORMATION_INCOMPLETE`
- `HEADING_STUB_RESIDUE`
- `STRUCTURAL_OBJECT_ID_MISSING`
- `DIAGRAM_INVENTORY_INCOMPLETE`
- `DIAGRAM_EVIDENCE_BUNDLE_INCOMPLETE`
- `DIAGRAM_CAPTURE_LOCK_INCOMPLETE`
- `DIAGRAM_CAPTURE_CONTAMINATED`
- `DIAGRAM_OBSERVATION_MODEL_MISSING`
- `DIAGRAM_ARTIFACT_MISSING`
- `DIAGRAM_SEMANTIC_MODEL_INVALID`
- `DIAGRAM_VISUAL_FIDELITY_DEFECT`
- `DIAGRAM_PNG_REFERENCE_MISSING`
- `DIAGRAM_TOOLCHAIN_MISSING`
- `DIAGRAM_CHUNK_LINKAGE_LOSS`
- `ENCODING_DEFECT`
- `PDF_VALIDATION_BLOCKED`

## 11.4 Global severity values (P1-P9)

Use only in P1-P9 global reports:

- `CRITICAL`
- `MAJOR`
- `MINOR`

## 11.5 Fidelity score

When `estimated_semantic_core_elements` can be counted, compute:

```text
fidelity_score = 1.0 - ((critical * 0.5 + major * 0.2 + minor * 0.05) / estimated_semantic_core_elements)
```

In P9, a computable fidelity score below `0.85` blocks delivery unless the user explicitly accepts the degraded state. P10 additionally uses the `S0_BLOCKER` through `S5_INFO` taxonomy defined by the P10 phase module; that taxonomy does not alter the P1-P9 global severity vocabulary.

## 11.6 Semantic diff summary

Every phase SHOULD include a compact semantic diff table in the processing report covering:

- sections added, removed, or materially modified;
- structural objects added, removed, or modified;
- anchors added, removed, or modified;
- page markers preserved, added, or corrected;
- uncertainty markers introduced or resolved.

## 11.7 Conditional visual asset gates

`diagram_observation_model_coverage`, `diagram_semantic_model_coverage`, `diagram_code_coverage`, `diagram_code_self_check_rate`, and `diagram_chunk_integrity` block only when `RUN_MANIFEST.diagram_policy.processing_mode` is `semantic_and_code`.

The following negative gates always block:

```text
non_diagram_semantic_reconstruction_violation_count > 0
png_only_yaml_code_violation_count > 0
```

A non-diagram semantic reconstruction violation exists when a photograph, natural image, portrait, product photo, decorative graphic, logo, non-diagram screenshot, illustration, or `unknown` visual object receives a P5 capture lock, `observations.yaml`, semantic YAML, diagram code, or YAML/code Markdown link.

A PNG-only YAML/code violation exists when any visual asset or diagram routed by `visual_asset_policy` or `diagram_policy.processing_mode: png_only` emits `observations.yaml`, semantic YAML, diagram code, placeholder semantic artifacts, synthetic code files, or YAML/code Markdown links.
