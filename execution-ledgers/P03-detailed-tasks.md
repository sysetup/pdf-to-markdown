## Phase 3 / P3 — Detailed tasks the LLM must execute

**Formal name:**
**P3 — Local Semantic Reconstruction and Linkage Repair**

**Objective:** restore local continuity among text, references, captions, tables, images, and formulas **without invention or speculative reconstruction**. The minimum input is the cleaned P2 Markdown or an authorized equivalent.

---

### 1. Mandatory P3 preflight

Before modifying content, the LLM must:

1. Load `RUN_MANIFEST.phase.03.yaml`.
2. Confirm that `phase: P3`.
3. Confirm `mode: execute`. Reserved future modes `validate` and `block-only` are invalid in `0.1.0-dev`.
4. Verify that the manifest has no `{{...}}` placeholders.
5. Validate `execution_scope`.
6. Validate `inputs.markdown_path`.
7. Confirm that the input is:

   * cleaned P2 Markdown, or
   * an authorized equivalent.
8. Review `prior_artifacts`.
9. Review the P2 handoff, if one exists.
10. Validate `product_output`.
11. Validate `pdf_processing`.
12. Validate `diagram_policy`.
13. Validate `quality_gates`.
14. Determine whether the PDF is available for confrontation.
15. Determine whether there is truncation risk.
16. Execute only P3.

If the minimum input is missing, it must block. The minimum-input table specifies that P3 requires the cleaned P2 artifact or an authorized equivalent.

---

### 2. Load inherited P2 artifacts

It must use as its base:

1. cleaned P2 Markdown.
2. P2 processing report.
3. P2 artifact manifest.
4. P2 handoff.
5. diagram inventory inherited from P1/P2, if one exists.
6. notes about captions, IDs, page markers, and broken references.
7. recorded uncertainties.
8. unresolved blockers.

P3 must not ignore uncertainties or decisions from P2.

---

### 3. Confirm execution scope

It must determine whether it is working on:

1. the entire document (`execution_scope.document.mode: all`), or
2. the active member of a valid declared document segment plan (`execution_scope.document.mode: declared_segments`).

If the document exceeds safe context and no valid segmentation plan is declared, it must block with:

```text id="ow48cl"
TRUNCATION_RISK
```

---

### 4. Classify each repair

P3 is the first phase where **Class C — Evidential Reconstruction** is directly allowed.

It must apply only repairs that are:

1. high confidence;
2. based on local evidence;
3. confrontable against the PDF when available;
4. non-meaning-altering;
5. non-invented.

Class C includes repairs such as broken references, captions, continued formulas, and truncated sentences when local evidence supports them.

---

### 5. Preserve the canonical skeleton

It must keep the inherited skeleton order intact:

1. YAML front matter.
2. editorial/publication notes, if they exist.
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

P3 may repair continuity within the body and object references, but it may not change the global architecture of the document.

---

### 6. Repair local semantic continuity

It must review areas where content became disconnected.

Examples:

1. a paragraph explaining a figure was separated from it;
2. a caption was separated from its image;
3. a textual reference points to a nearby table;
4. a formula is explained in the preceding or following paragraph;
5. a diagram has a nearby legend;
6. an image is followed by explanatory text that became isolated;
7. a table is mentioned in the text but has no clear link.

The core task is to reconnect text, references, captions, tables, images, and formulas.

---

### 7. Reconnect explanatory prose with structural objects

It must associate local explanations with:

1. figures;
2. tables;
3. diagrams;
4. images;
5. formulas;
6. equations;
7. notes;
8. captions;
9. legends;
10. callouts.

It must do this only when the evidence is sufficient.

---

### 8. Restore broken local references

It must identify references such as:

```text id="tpmgkr"
see Figure 2.1
as shown in Table 3
the equation above
the diagram below
this process
the following architecture
```

And repair the link if the target is clear.

It must:

1. locate the referenced object;
2. confirm textual proximity;
3. confirm caption, number, or topic match;
4. preserve the source text;
5. create or use an existing anchor;
6. mark uncertainty if the target is not clear.

---

### 9. Relocate captions only with strong evidence

P3 may move captions, but only when the object-caption relationship is evident.

It must validate:

1. visual or textual proximity;
2. figure/table/diagram number;
3. source order;
4. nearby reference;
5. absence of another competing object;
6. corresponding page marker.

If there is no strong evidence, it must not move the caption.

---

### 10. Reconstruct incomplete captions only with local evidence

It may repair truncated captions if:

1. the missing fragment is on the next line;
2. the cut was caused by a page break;
3. the PDF evidences clear continuity;
4. the reconstructed phrase requires no invention.

If it is not safe, it must preserve the text and mark:

```text id="0qnnve"
[?INCOMPLETE_CAPTION: ...]
```

---

### 11. Preserve or generate usable identifiers

It must preserve source identifiers when they exist:

```text id="f0qx3k"
Figure 1
Table 2.3
Equation 4
Diagram A
```

If a referenceable object has no usable ID, P3 may generate a deterministic one when necessary.

Examples:

```text id="j3nccs"
Figure G-01
Table G-01
Diagram G-01
Equation G-01
```

It must record all ID generation or normalization in the processing report.

---

### 12. Repair local formula continuity

It must review formulas that are:

1. split across pages;
2. separated from their explanation;
3. isolated from their identifier;
4. near a caption or label;
5. associated with a broken textual reference.

It may repair continuity if the evidence is clear.

It must not invent formulas.

If there is no certainty:

```text id="n0zp0i"
[?UNCERTAIN_FORMULA: ...]
```

---

### 13. Repair table continuity

It must review whether each table is connected to:

1. caption;
2. header;
3. preceding explanation;
4. following explanation;
5. local references;
6. page marker;
7. table ID.

It may repair local links and captions.

It must not scientifically reconstruct complex tables; that belongs more to P4.

---

### 14. Repair figure and image continuity

It must review each figure or image to confirm:

1. logical location;
2. caption;
3. inherited basic alt text;
4. nearby reference;
5. local explanation;
6. PDF page;
7. identifier.

It must join or move the visual block closer to its caption when evidence supports it.

---

### 15. Repair diagram continuity

For diagrams, P3 must link them locally with:

1. caption;
2. legend;
3. nearby paragraphs;
4. internal references;
5. page markers;
6. evidence bundles;
7. capture candidates for P5.

The P3 module specifically authorizes linking diagrams with captions, legends, nearby paragraphs, page markers, evidence bundles, and P5 capture candidates when there is sufficient evidence.

---

### 16. Record candidate observation notes

P3 may record candidate observations as local context.

Examples:

```yaml id="h4i9qh"
candidate_observation_notes:
  - "Diagram appears to show a three-layer architecture."
  - "Legend text is adjacent to the bottom-right of the figure."
```

But these notes are preliminary.

P3 **does not** create the final `observations.yaml`. P5 owns the locked-crop `observations.yaml`.

---

### 17. Record candidate diagram-classification hints

P3 may record hints such as:

1. possible flowchart;
2. possible architecture;
3. possible visual table;
4. possible sequence;
5. possible graph;
6. possible visual formula;
7. possible candidate notation.

But it must not select the final notation.

P6 owns the final notation selection and diagram reconstruction.

---

### 18. Keep page markers intact

It must verify that page markers remain in canonical form:

```md id="aanx60"
<a id="pdf-page-<normalized-label>"></a>
<!-- PDF page <label> -->
```

It must ensure:

1. that they are not deleted;
2. that they are not altered without evidence;
3. that they do not end up inside code;
4. that they do not end up inside formulas;
5. that they remain useful for local references.

---

### 19. Resolve clear internal references

When a broken internal link has an evident target, P3 may repair it.

It must:

1. confirm the real target;
2. confirm an existing anchor or generate an allowed one;
3. update the link;
4. record the repair if it is non-trivial.

If it is not evident:

```text id="h02g53"
[?BROKEN_REFERENCE: unresolved anchor target]
```

---

### 20. Mark uncertainty explicitly

P3 must preserve uncertainty in a machine-detectable format.

Valid markers:

```text id="q8quk4"
[?UNCERTAIN: ...]
[?PROBABLE_INTERPRETATION: ...]
[?INCOMPLETE_CAPTION: ...]
[?UNCERTAIN_FORMULA: ...]
[?BROKEN_REFERENCE: ...]
[?UNCERTAIN_IDENTIFIER: ...]
```

It may not convert uncertainty into a confident assertion.

---

### 21. Record evidence for Class C repairs

Every non-trivial Class C repair must be recorded.

It must include:

1. affected fragment;
2. PDF page;
3. repair type;
4. local evidence used;
5. decision applied;
6. remaining uncertainty;
7. whether it was confronted against the PDF;
8. result.

The prompt requires recording evidence for non-trivial repairs in the processing report.

---

### 22. Execute PDF confrontation when available

For P3, confrontation against the PDF is preferred.

It must especially review:

1. moved captions;
2. repaired references;
3. continued formulas;
4. linked tables;
5. figures connected with text;
6. diagrams connected with captions;
7. generated identifiers;
8. page markers used as evidence.

---

### 23. Validate sanitization

It must scan the enriched artifact to confirm that no active constructs remain:

1. `<script>`;
2. `<iframe>`;
3. `<object>`;
4. `<embed>`;
5. `<form>`;
6. handlers such as `onclick=`;
7. `javascript:`;
8. `data:text/html`;
9. hidden active HTML.

If live active content remains, block with:

```text id="l2h3u7"
UNSAFE_HTML
```

---

### 24. Produce the enriched P3 Markdown

It must emit:

```text id="3rjfms"
work/phases/phase-03/{{BOOK_BASE}}.extracted.phase.03.md
```

Although the state is “enriched,” the filename keeps `.extracted` by lineage contract.

The primary output of P3 is enriched Markdown.

---

### 25. Produce the P3 processing report

It must emit:

```text id="a83sbb"
work/reports/{{BOOK_BASE}}.processing_report.phase.03.md
```

It must include:

1. phase status;
2. input used;
3. processed scope;
4. Class C repairs applied;
5. rejected repairs;
6. restored local references;
7. relocated captions;
8. identifiers generated or preserved;
9. restored text-object links;
10. diagram links to local context;
11. candidate observations, if any;
12. diagram-classification hints, if any;
13. uncertainties;
14. PDF confrontation;
15. sanitization;
16. blockers;
17. last stable checkpoint;
18. recommendation for P4.

---

### 26. Produce the P3 artifact manifest

It must emit:

```text id="73wmq7"
work/manifests/{{BOOK_BASE}}.artifact_manifest.phase.03.json
```

It must list:

1. P3 Markdown;
2. P3 processing report;
3. P3 handoff;
4. `RUN_MANIFEST.phase.04.yaml`;
5. updated inventories or logs;
6. hashes, if available.

---

### 27. Prepare `RUN_MANIFEST.phase.04.yaml`

If P3 finishes with `SUCCESS` or `PARTIAL`, it must produce:

```text id="rjzsth"
RUN_MANIFEST.phase.04.yaml
```

It must point to the enriched P3 Markdown as the input for P4.

P1–P9 must prepare the next phase manifest before advancing; P10 is terminal.

---

### 28. Produce the P3 handoff

It must emit:

```text id="c39v4m"
work/reports/{{BOOK_BASE}}.handoff.phase.03.md
```

It must indicate:

1. final status;
2. main artifact;
3. completed local repairs;
4. remaining uncertainties;
5. pending captions;
6. unresolved references;
7. diagrams requiring P5;
8. formulas or tables requiring P4;
9. next action:

```text id="3wuvg7"
CONTINUE_TO_NEXT_PHASE
```

or the corresponding next action.

---

### 29. P3 exit gate

P3 passes only if:

1. local continuity was improved;
2. the Section 9.14.1 skeleton remains present and ordered;
3. figures, tables, diagrams, and formulas are connected with nearby explanation when evidence supports it;
4. no speculative reconstruction is presented as fact;
5. diagram capture candidates and local context remain preserved for P5;
6. no final `observations.yaml` is produced;
7. no semantic YAML for diagrams is produced;
8. no diagram code is produced;
9. no final diagram package is produced;
10. nothing is promoted to `dist/`.

---

### 30. Work prohibited in P3

P3 must not:

1. execute complete P2 cleanup;
2. perform broad scientific stabilization from P4;
3. perform P5 capture-lock;
4. create final `observations.yaml`;
5. create semantic YAML for diagrams;
6. create diagram code;
7. create final diagram packages;
8. publish final diagram assets;
9. reconstruct final P7 navigation;
10. perform P8 retrieval validation;
11. promote to `dist/`;
12. invent captions;
13. invent formulas;
14. invent semantic relationships;
15. invent references;
16. present inferences as facts;
17. hide broken references;
18. delete unresolved uncertainties.

---

### Operational summary

P3 is the **local semantic repair** phase.

Its function is to connect what P1 extracted and P2 cleaned:

```text id="2vmfde"
text ↔ caption ↔ object ↔ reference ↔ page ↔ nearby context
```

It does not finalize diagrams.
It does not stabilize all technical content.
It does not reconstruct navigation.
It does not promote final artifacts.

It prepares the document for P4, where formulas, tables, scientific notation, and structural objects are stabilized.
