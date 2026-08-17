# 10. Phase Modules

## 10.1 Phase P1 — Inspection, Extraction, Visual Asset Classification, and Baseline Establishment

**Objective:** inspect the PDF directly, perform a fidelity-first extraction, recover page labels, classify every detected visual object, externalize authorized visual assets as PNG, and establish the validation baseline.

**Required inputs:** readable PDF.

**Authorized work:**

- inspect the PDF as source of truth;
- extract text in natural reading order;
- initialize the Section 9.14.1 final-book Markdown skeleton; populate only semantic-discovery front-matter values already grounded by source inspection and defer unsupported semantic fields rather than inventing them;
- write page markers without placing them inside open fenced code or display-math blocks;
- inventory headings, lists, code blocks, notes, references, appendices, source TOC, source index, formulas, figures, tables, visual assets, and diagrams;
- detect every visual object and classify it before downstream routing with this taxonomy: `diagram`, `chart`, `table_as_image`, `screenshot`, `photograph`, `illustration`, `decorative`, `logo`, `unknown`;
- externalize authorized visual objects as PNG only when `visual_asset_policy.extraction_scope` authorizes extraction and `pdf_processing.image_handling` is `externalize`;
- insert Markdown PNG links for authorized PNG-only visual assets when `visual_asset_policy.markdown_embedding` is `embedded_png_link`;
- create the visual asset inventory at `work/inventories/{{BOOK_BASE}}.visual_asset_inventory.phase.01.json`;
- derive the diagram extraction inventory only from visual assets classified as `diagram`, `chart`, or a table image that explicitly requires diagrammatic structure;
- inventory each diagram-like object's page label, physical page, caption candidate, source identifier, source representation kind, extractability, recovery strategy, candidate diagram ID, and candidate diagram code notations when semantic processing is allowed;
- create or record candidate page-region crops only for diagram-like visual objects when semantic processing may be required;
- record a diagram evidence bundle only for diagram-like objects routed toward semantic processing;
- preserve source code blocks and display formulas as contiguous logical units across page boundaries when the PDF evidence is clear;
- classify each visual object's PDF source representation as `raster_image`, `pdf_vector_graphics`, `pdf_text_and_lines`, `mixed_raster_vector_text`, `page_region_crop`, or `unknown`;
- detect suspicious prompt-like or adversarial content;
- identify immediate omissions against the source.

**Routing rules:**

- P1 MUST classify every detected visual object before routing it to any downstream diagram phase.
- A visual object is eligible for semantic YAML and diagram code only when it is positively classified as `diagram` or a chart-like diagram and `RUN_MANIFEST.diagram_policy.processing_mode` is `semantic_and_code`.
- Photographs, natural images, portraits, product photos, decorative graphics, logos, screenshots without diagram semantics, illustrations, and `unknown` visual objects MUST NOT enter P5/P6 semantic reconstruction.
- P1 MUST NOT label a photograph, decorative image, logo, portrait, or non-diagram raster image as a diagram merely because it appears near a figure caption.
- If `visual_class` is `unknown`, the object MUST NOT be semantically reconstructed. Treat it as PNG-only unless the manifest disables extraction.

**Primary outputs:**

- extracted Markdown as the primary Markdown artifact (`{{BOOK_BASE}}.extracted.phase.{{PHASE_2D}}.md`);
- processing report;
- image manifest when images are externalized;
- image directory when images are externalized;
- internal visual asset inventory at `work/inventories/{{BOOK_BASE}}.visual_asset_inventory.phase.01.json`;
- internal diagram extraction inventory at `work/inventories/{{BOOK_BASE}}.diagram_extraction_inventory.phase.01.json` when diagram-like objects are detected;
- internal diagram evidence bundles under `work/diagrams/{diagram_id}/` only for semantic-eligible diagram-like objects;
- `RUN_MANIFEST.phase.02.yaml`;
- artifact manifest.

**PNG-only Markdown examples:**

```markdown
![{{ALT_OR_CAPTION}}](<./assets/{{ASSET_TYPE}}/ch-{{CHAPTER}}/p-{{PAGE}}/{{SOURCE_LABEL_SLUG}}.png>)
```

```markdown
![{{DIAGRAM_CAPTION}}](<./assets/{{ASSET_TYPE}}/ch-{{CHAPTER}}/p-{{PAGE}}/{{SOURCE_LABEL_SLUG}}.png>)
```

P1 MUST NOT insert YAML/code links for PNG-only visual assets or PNG-only diagrams.

**Prohibited work:**

- full cleanup;
- full navigation reconstruction beyond Section 9.14.1 skeleton initialization;
- glossary or source-index reconstruction beyond required Section 9.14.1 skeleton placeholders;
- unsupported repair beyond extraction-critical normalization;
- semantic YAML or diagram code generation.

**Exit gate:**

- extraction covers the readable PDF scope;
- the primary Markdown artifact uses the Section 9.14.1 final-book skeleton, keeps front matter free of conversion/process metadata, and wraps source-book body content only with `<!-- content start -->` and `<!-- content end -->`;
- page-label recovery status is recorded;
- structural-object inventory exists;
- visual asset inventory exists when visual objects are visible or referenced;
- diagram inventory exists only for diagram-like visual objects;
- every visual asset records visual class, classification confidence, semantic eligibility, extraction action, output format, PNG path or blocker, Markdown reference when emitted, source order, caption candidate, and uncertainty;
- page-marker placement does not contaminate literal code or formula blocks;
- security inspection completed;
- truncation risk is either absent or explicitly segmented with a valid `execution_scope.document` plan.
