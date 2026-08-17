## Phase 4 / P4 — Detailed tasks the LLM must execute

**Formal name:**
**P4 — Scientific, Mathematical, and Structural-Object Stabilization**

**Objective:** stabilize formulas, scientific notation, tables, figures, and references to structural objects while preserving source meaning and logical continuity across pages. P4 **does not** generate final diagram YAML, diagram code, or final PNG/YAML/code links in Markdown.

---

### 1. Mandatory P4 preflight

Before modifying content, the LLM must:

1. Load `RUN_MANIFEST.phase.04.yaml`.
2. Confirm that `phase: P4`.
3. Confirm `mode: execute`. Reserved future modes `validate` and `block-only` are invalid in `0.1.0-dev`.
4. Validate that no `{{...}}` placeholders exist.
5. Validate `execution_scope`.
6. Validate `inputs.markdown_path`.
7. Confirm that the input is:

   * enriched P3 Markdown, or
   * an authorized equivalent.
8. Validate `product_output`.
9. Validate `pdf_processing`.
10. Validate `diagram_policy`.
11. Validate `quality_gates`.
12. Confirm PDF availability for confrontation, if it exists.
13. Determine truncation risk.
14. Execute only P4.

The prompt requires resolving and validating the `RUN_MANIFEST`, verifying inputs, running security inspection, determining segmentation, and executing only the declared phase.

---

### 2. Load inherited P3 artifacts

It must use as input:

1. enriched P3 Markdown.
2. P3 processing report.
3. P3 artifact manifest.
4. P3 handoff.
5. structural-object inventories.
6. diagram inventory, if one exists.
7. pending scientific or mathematical uncertainties.
8. inherited broken or ambiguous references.
9. captions and objects linked by P3.

P4 must not restart P1–P3 work except for minimal incidental correction.

---

### 3. Confirm work scope

It must determine whether it will process:

1. the full document (`execution_scope.document.mode: all`), or
2. the active member of a valid declared document segment plan (`execution_scope.document.mode: declared_segments`).

If the document requires segmentation and no valid segment plan is declared:

```text
BLOCKED → TRUNCATION_RISK
```

---

### 4. Classify permitted changes

P4 may mainly apply:

| Class   | Allowed in P4  | Use                              |
| ------- | -------------: | -------------------------------- |
| Class A | Incidental only | minimal mechanical correction    |
| Class B |             No | broad structural normalization   |
| Class C |            Yes | evidential reconstruction        |
| Class D |          Never | invented reconstruction          |

P4 may reconstruct or stabilize technical content only when sufficient evidence exists.

---

### 5. Preserve the canonical skeleton

It must keep the skeleton order intact:

1. YAML front matter.
2. editorial/publication notes.
3. `# Semantic Navigation`
4. `## Document Metadata`
5. `## Grounded Abstract`
6. `## Retrieval Chunking Contract`
7. `## Table of Contents`
8. `## Object Index`
9. `### Figures and Diagram Packages`
10. `### Tables`
11. `### Equations`
12. `<!-- content start -->`
13. source body.
14. `<!-- content end -->`
15. `## Index`, if one exists.

P4 may stabilize content within those sections, but it may not reorder the architecture.

---

### 6. Inventory formulas and equations

It must review all detected formulas:

1. inline math;
2. display math;
3. numbered equations;
4. formulas split across pages;
5. formulas split by extraction;
6. scientific symbols;
7. units;
8. variables;
9. constraints;
10. references to equations.

It must confirm whether each formula is:

* complete;
* partial;
* uncertain;
* contaminated by pagination;
* malformed;
* pending PDF confrontation.

---

### 7. Convert stable formulas to strict LaTeX/MathJax

When the formula is clear, it must represent it in this format:

Inline:

```md
$E = mc^2$
```

Display:

```md
$$
\nabla \cdot \mathbf{E} = \frac{\rho}{\varepsilon_0}
$$
```

It must avoid arbitrarily mixing plain Unicode text and LaTeX.

---

### 8. Reconstruct fragmented formulas

It must reconstruct formulas split by:

1. page break;
2. extraction wrap;
3. artificial line cut;
4. separation between symbol and operator;
5. separation between equation and identifier.

It may do this only if continuity is evidenced by the PDF or local context.

If there is no certainty:

```text
[?UNCERTAIN_FORMULA: literal preserved]
```

---

### 9. Prevent formula contamination

It must verify that formulas do not contain:

1. page markers;
2. headers;
3. footers;
4. page numbers;
5. repeated headers;
6. unrelated captions;
7. neighboring-column text;
8. OCR residues.

Page markers must remain outside math blocks.

---

### 10. Verify symbols, variables, and units

It must review:

1. variable names;
2. Greek symbols;
3. subscripts;
4. superscripts;
5. operators;
6. physical units;
7. ranges;
8. constraints;
9. dimensions;
10. negative signs;
11. equality/inequality signs;
12. fractions;
13. exponents;
14. roots;
15. matrices or vectors, if they exist.

It must not “correct” science using external knowledge. It may only stabilize against source evidence.

---

### 11. Verify scientific notation

It must stabilize:

1. powers of ten;
2. exponents;
3. compound units;
4. chemical or physical symbols;
5. technical abbreviations;
6. nomenclature;
7. axis or variable labels;
8. numeric ranges;
9. decimal precision;
10. signs and separators.

If there is doubt, preserve the literal text and mark uncertainty.

---

### 12. Stabilize technical tables

It must review tables that contain:

1. numeric values;
2. units;
3. formulas;
4. variables;
5. experimental results;
6. parameters;
7. restrictions;
8. symbols;
9. scientific data;
10. technical headers.

It must ensure:

* the same number of columns per row;
* headers are preserved;
* captions are correct;
* units are not shifted;
* values are not swapped;
* merged cells are represented without loss;
* continuity is correct if the table crosses pages.

---

### 13. Verify table captions

It must check that each table has:

1. correct caption or title;
2. preserved or generated identifier;
3. correct PDF page;
4. link to nearby explanation;
5. correct internal reference.

It must not invent absent captions.

---

### 14. Stabilize figures

It must review non-diagram figures:

1. caption;
2. identifier;
3. textual reference;
4. page;
5. basic alt text;
6. logical location;
7. relationship with nearby paragraphs.

P4 must not create a final figure-diagram package.

---

### 15. Stabilize references to structural objects

It must verify references to:

1. figures;
2. tables;
3. equations;
4. diagrams;
5. appendices;
6. notes;
7. sections;
8. definitions;
9. examples;
10. captions.

It must repair references when the target is clear.

If it is not clear:

```text
[?BROKEN_REFERENCE: unresolved anchor target]
```

---

### 16. Preserve or generate structural identifiers

It must preserve source identifiers.

If a referenceable object lacks a usable ID and P4 needs one for stable reference, it may generate a deterministic one:

```text
Figure G-01
Table G-01
Equation G-01
Diagram G-01
```

It must record every generated ID.

---

### 17. Preserve Object Index readiness

P4 may preserve existing Object Index placeholders and record stabilized object IDs, captions, page labels, and reference decisions in the processing report or inventories for P7.

P4 must not rebuild or populate the Object Index as navigation work, except for strictly incidental correction of already-existing source-grounded entries when required to preserve technical referenceability.

P7 owns final Object Index population.

---

### 18. Preserve diagram placeholders and references

For diagrams, P4 must preserve:

1. placeholders;
2. captions;
3. anchors;
4. IDs;
5. evidence-bundle pointers;
6. candidate crop references;
7. page markers;
8. inherited local context.

P4 stabilizes references, but **does not** finalize diagrams. The P4 module explicitly prohibits this.

---

### 19. Verify scientific labels

It must review labels such as:

1. axis names;
2. axis units;
3. scientific legends;
4. curve symbols;
5. table labels;
6. parameters;
7. formula variables;
8. equation identifiers;
9. technical notes.

It must confront them against source evidence when the PDF is available.

---

### 20. Confront scientific content against the PDF

When the PDF is available, it must verify:

1. repaired formulas;
2. numbered equations;
3. technical tables;
4. captions;
5. symbols;
6. units;
7. cross-references;
8. scientific labels;
9. nearby page markers;
10. generated identifiers.

The objective is not to improve the science; it is to confirm fidelity.

---

### 21. Record evidence for technical repairs

Every non-trivial repair must be recorded in the processing report:

1. location;
2. PDF page;
3. original fragment;
4. stabilized fragment;
5. object type;
6. evidence used;
7. reason for the repair;
8. remaining uncertainty;
9. PDF confrontation result.

---

### 22. Keep uncertainty explicit

P4 must use machine-detectable markers:

```text
[?UNCERTAIN: ...]
[?PROBABLE_INTERPRETATION: ...]
[?UNCERTAIN_FORMULA: ...]
[?BROKEN_REFERENCE: ...]
[?UNCERTAIN_IDENTIFIER: ...]
```

It must not hide uncertainty under fluent prose.

---

### 23. Validate affected internal links

It must verify modified or technical-object-dependent links:

1. references to equations;
2. references to tables;
3. references to figures;
4. references to diagrams;
5. references to sections;
6. references to appendices.

If the target does not exist and there is no evident repair, it must mark it.

---

### 24. Validate sanitization

It must scan the resulting Markdown to ensure that no active constructs remain:

1. `<script>`;
2. `<iframe>`;
3. `<object>`;
4. `<embed>`;
5. `<form>`;
6. `onclick=`;
7. `onload=`;
8. `javascript:`;
9. `data:text/html`;
10. hidden active HTML.

If live active HTML remains:

```text
BLOCKED → UNSAFE_HTML
```

---

### 25. Produce the enriched P4 Markdown

It must emit:

```text
work/phases/phase-04/{{BOOK_BASE}}.extracted.phase.04.md
```

Although the content is stabilized, the name keeps `.extracted` by lineage contract.

---

### 26. Produce the P4 processing report

It must emit:

```text
work/reports/{{BOOK_BASE}}.processing_report.phase.04.md
```

It must include:

1. phase status;
2. input used;
3. processed scope;
4. stabilized formulas;
5. uncertain formulas;
6. stabilized tables;
7. stabilized figures;
8. verified structural references;
9. identifiers preserved or generated;
10. symbols, variables, and units verified;
11. captions verified;
12. PDF confrontation;
13. sanitization;
14. blockers;
15. residual uncertainties;
16. last stable checkpoint;
17. recommendation for P5.

---

### 27. Produce the P4 artifact manifest

It must emit:

```text
work/manifests/{{BOOK_BASE}}.artifact_manifest.phase.04.json
```

It must list:

1. P4 Markdown;
2. P4 processing report;
3. P4 handoff;
4. `RUN_MANIFEST.phase.05.yaml`;
5. updated inventories, if any;
6. hashes, if available.

---

### 28. Prepare `RUN_MANIFEST.phase.05.yaml`

If P4 finishes with `SUCCESS` or `PARTIAL`, it must prepare:

```text
RUN_MANIFEST.phase.05.yaml
```

It must point to the stabilized P4 Markdown as the input for P5.

P1–P9 must produce the next phase manifest; P10 is terminal.

---

### 29. Produce the P4 handoff

It must emit:

```text
work/reports/{{BOOK_BASE}}.handoff.phase.04.md
```

It must indicate:

1. final status;
2. main artifact;
3. formulas already stabilized;
4. tables ready for later phases;
5. stable structural objects;
6. remaining scientific uncertainties;
7. diagrams ready for P5;
8. blockers;
9. next action:

```text
CONTINUE_TO_NEXT_PHASE
```

or the corresponding next action.

---

### 30. P4 exit gate

P4 passes only if:

1. formulas and structural objects are stable and referenceable;
2. the Section 9.14.1 skeleton remains present and ordered;
3. symbols, units, tables, captions, and references were confronted when the PDF was available;
4. placeholders, IDs, captions, and diagram evidence references remain intact for P5;
5. no final diagram YAML was produced;
6. no diagram code was produced;
7. no final diagram PNG was produced;
8. no product-relative diagram links were inserted;
9. formulas split across pages were reconstructed without confirmed mathematical distortion or remain marked as uncertain;
10. no invented scientific correction appears;
11. residual scientific uncertainty is explicit.

---

### 31. Work prohibited in P4

P4 must not:

1. generate final semantic YAML for diagrams;
2. generate diagram code;
3. deliver final diagram PNG;
4. insert final PNG/YAML/code diagram links in Markdown;
5. promote complete diagram packages;
6. execute P5 capture-lock;
7. reconstruct final P7 navigation;
8. execute P8 retrieval validation;
9. promote artifacts to `dist/`;
10. invent formulas;
11. invent units;
12. invent captions;
13. invent scientific results;
14. correct science with external knowledge;
15. delete unresolved uncertainties.

---

### Operational summary

P4 takes the enriched P3 Markdown and makes it technically stable:

```text
formulas ↔ units ↔ symbols ↔ tables ↔ captions ↔ references ↔ structural objects
```

Its product is Markdown solid enough for P5 to lock clean diagram captures without carrying scientific or structural ambiguity forward.
