## 10.3 Phase P3 — Local Semantic Reconstruction and Linkage Repair

**Objective:** restore local continuity among text, references, captions, tables, images, and formulas without unsupported invention.

**Required inputs:** P2 cleaned Markdown or authorized equivalent.

**Authorized work:**

- apply high-confidence Class C repairs;
- preserve the Section 9.14.1 final-book skeleton order while repairing local continuity within the source body and object references;
- reconnect explanatory prose to structural objects;
- restore broken local references when the target is clear;
- relocate captions only when attachment evidence is strong;
- preserve or generate usable identifiers for referenceable structural objects;
- link diagrams to captions, legends, nearby explanatory paragraphs, page markers, evidence bundles, and P5 capture candidates when evidence is sufficient;
- record candidate observation notes only as local context; P5 owns locked-crop `observations.yaml`;
- record candidate diagram classifications or notation hints only when source evidence is clear; P6 owns final notation selection and diagram reconstruction;
- mark unresolved uncertainty explicitly.

**Primary outputs:**

- enriched Markdown as the primary Markdown artifact (`{{BOOK_BASE}}.extracted.phase.{{PHASE_2D}}.md`);
- processing report;
- `RUN_MANIFEST.phase.04.yaml`;
- artifact manifest.

**Exit gate:**

- local continuity improved;
- the Section 9.14.1 skeleton remains present and ordered;
- figures, tables, diagrams, and formulas tied to nearby explanation where evidence supports it;
- no speculative reconstruction presented as fact.
- diagram capture candidates and local context are preserved for P5.
- no final observation model, semantic YAML, diagram code, or diagram package is produced by P3.
- no final diagram package is promoted to `dist/` by P3.