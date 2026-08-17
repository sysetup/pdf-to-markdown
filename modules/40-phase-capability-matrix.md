# 6. Phase-Capability Authorization Matrix

## 6.1 Central authorization table

This table is the authoritative source for what each phase may do.

| Capability / Change Class | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | P9 | P10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Class A - Mechanical correction | ✓ | ✓ | ✓¹ | ✓¹ | ✗ | ✓¹ | ✗ | ✗ | ✓¹ | ✓¹ |
| Class B - Structural normalization | ✗ | ✓ | ✓¹ | ✗ | ✗ | ✗ | ✓¹ | ✗ | ✓¹ | ✓¹ |
| Class C - Evidential reconstruction | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ |
| Class N - Navigation transformation | ✗ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | ✓¹ | ✓¹ |
| Class D - Unsupported reconstruction | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| Breadcrumb insertion | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ | ✓¹ | ✓¹ |
| Abstract / Executive Summary generation | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | ✗ | ✗ |
| Glossary / Cross-Reference Map / Index | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | ✓¹ | ✓¹ |
| Final-book skeleton initialization / preservation | ✓ | ✓¹ | ✓¹ | ✓¹ | ✓¹ | ✓¹ | ✓ | ✓ | ✓ | ✓ |
| Image externalization | ✓ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| Internal diagram extraction inventory under `work/` | ✓ | ✓¹ | ✓¹ | ✓¹ | ✓¹ | ✓¹ | ✓¹ | ✓¹ | ✓¹ | ✓¹ |
| Candidate or locked diagram crop and evidence bundle under `work/` | ✓ | ✓¹ | ✓¹ | ✓¹ | ✓ | ✗ | ✗ | ✗ | ✓¹ | ✗ |
| Diagram boundary refinement and capture-lock artifact under `work/` | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | ✗ | ✗ | ✓¹ | ✗ |
| Diagram caption / ID normalization in work artifacts | ✗ | ✓ | ✓¹ | ✓¹ | ✓¹ | ✓¹ | ✓¹ | ✓¹ | ✓¹ | ✓¹ |
| Diagram observation model under `work/` | ✗ | ✗ | ✓¹ | ✗ | ✓ | ✓¹ | ✗ | ✗ | ✓¹ | ✗ |
| Diagram semantic YAML under `work/` or product-compatible staging | ✗ | ✗ | ✓¹ | ✗ | ✗ | ✓ | ✗ | ✗ | ✓¹ | ✗ |
| Product-compatible diagram artifact staging | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | ✗ | ✓¹ | ✗ |
| Final diagram artifact promotion to `dist/` | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ |
| Diagram code notation selection | ✗ | ✗ | ✓¹ | ✗ | ✗ | ✓ | ✗ | ✗ | ✗ | ✗ |
| Diagram code artifact generation | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | ✗ | ✓¹ | ✗ |
| Product-relative diagram navigation/index integration | ✗ | ✗ | ✗ | ✗ | ✗ | ✓¹ | ✓ | ✗ | ✓¹ | ✓¹ |
| Product-relative diagram retrieval chunk validation | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ | ✓¹ | ✓¹ |
| Structural object ID generation | ✗ | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓¹ |
| Formula, unit, symbol, and table stabilization | ✗ | ✗ | ✓¹ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓¹ | ✓¹ |
| TOC reconstruction | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ | ✗ | ✓¹ | ✓¹ |
| PDF confrontation | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Output sanitization | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Phase execution ledger under `work/reports/` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

`¹` Incidental-correction scope only.

## 6.2 Minimum input table

| Phase | Minimum usable input | PDF confrontation status |
|---|---|---|
| P1 | readable PDF | required |
| P2 | P1 extracted Markdown or authorized equivalent | preferred, not mandatory |
| P3 | P2 cleaned Markdown or authorized equivalent | preferred |
| P4 | P3 artifact with structural objects preserved | preferred |
| P5 | P4 stabilized artifact plus diagram inventory/evidence candidates | preferred |
| P6 | P5 capture-lock package for the declared diagram scope | preferred |
| P7 | P6 enriched artifact with staged diagram packages or explicit blockers | preferred |
| P8 | P7 enriched artifact | preferred |
| P9 | near-final enriched artifact plus prior findings as available | preferred |
| P10 | final product Markdown plus P9 reports, manifests, and QA evidence | required when PDF is available; otherwise blocked/partial |

If the minimum input is missing or unusable, block the phase.

## 6.3 Exit discipline

No phase may advance implicitly. Advancement occurs only when the current phase ends with:

- `run_status: SUCCESS` or `run_status: PARTIAL`;
- a completed phase execution ledger;
- a completed processing report;
- a completed artifact manifest;
- a prepared `RUN_MANIFEST.phase.{{NEXT_PHASE_2D}}.yaml` for the next phase when the completed phase is P1-P9;
- and a handoff note or block artifact.

P10 has no successor phase and MUST NOT emit a successor manifest. P9 MUST
prepare `RUN_MANIFEST.phase.10.yaml` when it ends in `SUCCESS` or `PARTIAL`.

## 6.4 Visual asset and PNG-only routing authorization

P1 is authorized to identify, classify, inventory, and externalize visual assets as PNG when `visual_asset_policy.extraction_scope` and `pdf_processing.image_handling` allow it.

P5 and P6 are authorized to perform semantic diagram work only for positively classified diagram-like visual objects and only when `diagram_policy.processing_mode` is `semantic_and_code`.

When `diagram_policy.processing_mode` is `png_only`, P5 MUST NOT create `observations.yaml`, and P6 MUST NOT create semantic YAML, diagram code, placeholder semantic artifacts, or YAML/code Markdown links. P7, P8, P9, and P10 validate PNG links and visual indexes without requiring semantic diagram package completeness. `¹` in the P10 column means evidence-bound final-cleanup scope only.
