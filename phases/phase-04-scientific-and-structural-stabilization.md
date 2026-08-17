## 10.4 Phase P4 - Scientific, Mathematical, and Structural-Object Stabilization

**Objective:** stabilize formulas, notation, tables, figures, and structural-object references while preserving source meaning and cross-page logical continuity. P4 deliberately does not generate final diagram YAML, diagram code, or Markdown diagram artifact links.

**Required inputs:** P3 enriched Markdown or authorized equivalent with structural objects preserved.

**Authorized work:**

- preserve formula syntax and notation;
- preserve the Section 9.14.1 final-book skeleton order while stabilizing formulas, tables, figures, and structural-object references;
- convert stable formulas into strict LaTeX/MathJax representation;
- reconstruct formulas fragmented by page boundaries or extraction wraps when the continuation is evidenced by the PDF;
- verify symbols, variables, units, and constraints;
- prevent page markers and other pagination artifacts from entering formula bodies;
- preserve or generate identifiers for formulas and other structural objects when authorized;
- verify structural-object references and captions;
- verify tables, figure captions, equation references, and scientific labels against source evidence;
- preserve diagram placeholders, captions, anchors, IDs, evidence-bundle pointers, and candidate crop references for P5;
- confront repaired scientific content against the PDF when available.

**Explicitly unauthorized:**

- final diagram semantic YAML generation;
- diagram code artifact generation;
- final diagram PNG delivery;
- Markdown insertion of final product-relative diagram PNG/YAML/code links;
- promotion or staging of complete product-compatible diagram packages.

**Primary outputs:**

- enriched Markdown as the primary Markdown artifact (`{{BOOK_BASE}}.extracted.phase.{{PHASE_2D}}.md`);
- processing report;
- `RUN_MANIFEST.phase.05.yaml`;
- artifact manifest.

**Exit gate:**

- formulas and structural objects are stable and referenceable;
- the Section 9.14.1 skeleton remains present and ordered;
- scientific symbols, units, tables, captions, and cross-references are confronted when the PDF is available;
- diagram placeholders, IDs, captions, and evidence references remain intact for P5 capture locking;
- no final diagram YAML, diagram code, PNG delivery, or product-relative diagram links have been produced by P4;
- formulas split by page boundaries are reconstructed without confirmed mathematical distortion or explicitly marked uncertain;
- no invented scientific correction appears;
- residual scientific uncertainty is explicit.