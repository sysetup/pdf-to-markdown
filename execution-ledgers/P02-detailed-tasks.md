## Phase 2 / P2 — Detailed tasks the LLM must execute

**Suggested formal name:**
**P2 Execution Plan — Cleanup, Structural Normalization, and Print-Noise Removal**

**Objective of P2:** repair extraction defects, normalize the Markdown structure, preserve page markers, maintain logical continuity across pages, and remove already classified printed noise. The required input is the Markdown extracted by P1 or an authorized equivalent.

---

### 1. Mandatory P2 preflight

Before cleaning any content, the LLM must:

1. Load `RUN_MANIFEST.phase.02.yaml`.
2. Confirm that `phase: P2`.
3. Confirm `mode: execute`. Reserved future modes `validate` and `block-only` are invalid in `0.1.0-dev`.
4. Validate that no `{{...}}` placeholders exist.
5. Validate `execution_scope`.
6. Validate `inputs.source_basename`.
7. Validate `inputs.markdown_path`.
8. Confirm that the input is:

   * the P1 Markdown artifact, or
   * an authorized equivalent.
9. Review `prior_artifacts`.
10. Review `prior_handoff_note_path`, if one exists.
11. Validate `product_output`.
12. Validate `pdf_processing`.
13. Validate `diagram_policy`.
14. Validate `quality_gates`.
15. Determine whether the PDF is available for confrontation.
16. Determine whether there is truncation risk.
17. If the minimum input is missing, block with:

```text
MISSING_INPUT
```

or:

```text
UNUSABLE_PRIOR_ARTIFACT
```

---

### 2. Load P1 artifacts

It must read and use as its base:

1. P1 extracted Markdown.
2. P1 processing report.
3. P1 artifact manifest.
4. P1 image manifest, if one exists.
5. P1 diagram extraction inventory, if one exists.
6. P1 handoff, if one exists.
7. Any recorded blocker, uncertainty, or limitation.

P2 must not ignore P1 findings.

---

### 3. Confirm work scope

It must determine whether it will process:

1. the full document (`execution_scope.document.mode: all`), or
2. the active member of a valid declared document segment plan (`execution_scope.document.mode: declared_segments`).

If the document requires segmentation and no valid segment plan is declared, it must block with:

```text
TRUNCATION_RISK
```

---

### 4. Classify each change before applying it

P2 may apply only these classes:

| Class   | Allowed in P2 | Use                                           |
| ------- | ------------: | --------------------------------------------- |
| Class A |           Yes | mechanical correction                         |
| Class B |           Yes | structural normalization                      |
| Class N |           Yes | removal/transformation of printed navigation  |
| Class C |            No | evidential reconstruction                     |
| Class D |         Never | invented reconstruction                       |

Before each non-trivial change, it must decide:

1. Is this a mechanical defect?
2. Is this structural normalization?
3. Is this a printed-navigation residue?
4. Is it allowed in P2?
5. Does it change meaning?
6. Does it require invention?

If it requires invention, it is not applied.

---

### 5. Preserve the canonical book skeleton

It must keep the order of the skeleton created in P1:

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
15. `## Index`, if applicable.

P2 may clean placeholders within its authority, but it may not remove or reorder containers.

---

### 6. Repair mechanical extraction defects

It must correct obvious defects such as:

1. corrupt characters;
2. degraded ligatures;
3. OCR residues;
4. duplicate spaces;
5. artificial line breaks;
6. words split by a hyphen at line end;
7. incorrectly separated punctuation;
8. lines broken by extraction;
9. repeated headers/footers already classified;
10. page numbering duplicated as text;
11. non-semantic visual artifacts.

Example of permitted work:

```text
docu-
mento
```

can become:

```text
documento
```

if the evidence is clear.

---

### 7. Normalize paragraph flow

It must:

1. reconstruct paragraphs broken by line wrapping;
2. join lines that belong to the same paragraph;
3. separate paragraphs that were stuck together;
4. preserve quotations;
5. preserve notes;
6. preserve warnings;
7. not summarize;
8. not improve style beyond structural cleanup;
9. not alter meaning.

---

### 8. Normalize heading hierarchy

It must:

1. use ATX headings (`#`, `##`, `###`);
2. remove noise that looks like a heading but is not one;
3. correct inconsistent levels when mechanically evident;
4. not invent headings;
5. not create new structure without evidence;
6. preserve source numbering;
7. preserve chapters, sections, and appendices.

The exit gate requires the heading hierarchy to be coherent.

---

### 9. Remove synthetic page headings

It must remove legacy synthetic page headings, for example:

```md
# Page 12
## PDF Page 12
### Página 12
```

if they were generated by extraction and are not real source content.

But it must preserve the canonical marker:

```md
<a id="pdf-page-12"></a>
<!-- PDF page 12 -->
```

---

### 10. Preserve page markers

It must verify that every page marker:

1. remains intact;
2. is not deleted;
3. is not renamed without evidence;
4. does not end up inside code;
5. does not end up inside a formula;
6. does not end up inside a malformed table;
7. appears before the corresponding content, except for mandatory deferral.

Critical rule:

> If a code block or display math crosses a page, the marker must be deferred until after the block closes.

---

### 11. Normalize lists

It must correct:

1. split lists;
2. broken indentation;
3. degraded numbering;
4. inconsistent bullets;
5. incorrectly nested sublists;
6. fused items;
7. items that were separated incorrectly.

It must not change the logical order of the list.

---

### 12. Normalize code blocks

It must:

1. detect fenced code blocks;
2. close open fences when mechanically evident;
3. join code split by a page break;
4. remove headers/footers that contaminated code;
5. preserve literal indentation;
6. preserve syntax;
7. not “fix” code logic;
8. not insert page markers inside code.

P2 may repair mechanically evident code continuity, but without altering literal semantics.

---

### 13. Normalize tables

It must:

1. convert recoverable tables to Markdown tables;
2. equalize the number of columns per row;
3. preserve headers;
4. repeat merged-cell values when necessary;
5. preserve table captions;
6. not use HTML unless policy permits it;
7. not invent cells;
8. mark uncertainty if the table cannot be normalized.

---

### 14. Clean printed navigation

P2 may apply Class N.

It must:

1. use the source TOC as diagnostics;
2. preserve source TOC evidence for later Markdown-native reconstruction at the recovered source location;
3. remove only duplicated raw TOC fragments when a grounded replacement exists;
4. remove dot leaders;
5. remove page residues such as:

```text
Chapter 1 .............. 23
```

6. not build final P7 navigation yet;
7. not create a glossary;
8. not reconstruct the final index.

P2 removes residual printed navigation, but it does not execute complete navigation reconstruction.

---

### 15. Preserve the source index as input

If a source index exists, P2 must not blindly delete it.

It must:

1. preserve it as reconstruction material;
2. clean it only within P2 authority;
3. remove obvious extraction artifacts;
4. not convert it into a final semantic index yet;
5. not infer terms;
6. not reorder terms without evidence.

---

### 16. Normalize captions

It must normalize captions for:

1. figures;
2. tables;
3. diagrams;
4. equations;
5. images.

It may correct:

1. a caption split by extraction;
2. a caption mechanically separated from its object;
3. clearly damaged numbering;
4. spacing and punctuation defects.

It may not invent captions.

---

### 17. Normalize object references

It must stabilize references such as:

```text
Figure 2.1
Table 3
Equation 4
Diagram A
```

Tasks:

1. preserve source identifiers;
2. correct broken spacing;
3. correct internal line breaks;
4. link in a basic way if the target is evident;
5. mark uncertainty if the target is not clear.

---

### 18. Normalize structural IDs

When required, P2 may normalize or generate deterministic structural identifiers.

Examples:

```text
Figure G-01
Table G-01
Diagram G-01
Equation G-01
```

It must record each decision in:

1. work artifacts;
2. processing report.

P2 is authorized to normalize/generate structural-object identifiers when needed.

---

### 19. Normalize diagram captions and IDs

For diagrams inventoried in P1, P2 must stabilize:

1. `diagram_id`;
2. caption;
3. source identifier;
4. page reference;
5. anchor;
6. placeholder;
7. object reference.

It must record:

1. decision made;
2. previous value;
3. new value;
4. evidence;
5. uncertainty.

P2 must not create final semantic YAML or final diagram code.

---

### 20. Update the diagram inventory, if applicable

If P2 changes captions, IDs, or references, it must update or preserve coherence with:

```text
work/inventories/{{BOOK_BASE}}.diagram_extraction_inventory.phase.01.json
```

or produce/record a derived work version if the system allows it.

It must maintain traceability to P1.

---

### 21. Verify placeholders

It must review skeleton placeholders.

It may:

1. preserve placeholders for future phases;
2. clean malformed placeholders;
3. replace placeholders only when P2 has evidence;
4. not complete P7, P8, or P9 sections;
5. not invent an abstract, glossary, or final navigation.

---

### 22. Confront against the PDF if available

PDF confrontation in P2 is preferred, not mandatory.

If the PDF is available, it must verify:

1. important headings;
2. page markers;
3. captions;
4. critical tables;
5. split code;
6. visible formulas;
7. references to figures/tables;
8. removed noise.

It must record what was confronted and what was not.

---

### 23. Validate sanitization

It must scan the cleaned Markdown to ensure that no active constructs remain:

1. `<script>`;
2. `<iframe>`;
3. `<object>`;
4. `<embed>`;
5. `<form>`;
6. `onload=`;
7. `onclick=`;
8. `javascript:`;
9. `data:text/html`;
10. hidden active HTML.

If active content belongs to the source, it must be preserved as inert literal text or fenced code.

If live active HTML remains, block with:

```text
UNSAFE_HTML
```

---

### 24. Record uncertainties

It must preserve markers such as:

```text
[?UNCERTAIN: ...]
[?PROBABLE_INTERPRETATION: ...]
[?INCOMPLETE_CAPTION: ...]
[?UNCERTAIN_FORMULA: ...]
[?BROKEN_REFERENCE: ...]
[?UNCERTAIN_IDENTIFIER: ...]
```

It must not convert uncertainty into confident prose.

---

### 25. Produce the cleaned P2 Markdown

It must emit the main artifact:

```text
work/phases/phase-02/{{BOOK_BASE}}.extracted.phase.02.md
```

Even though the content is “cleaned,” the name keeps `.extracted` by lineage contract.

---

### 26. Produce the P2 processing report

It must emit:

```text
work/reports/{{BOOK_BASE}}.processing_report.phase.02.md
```

It must include:

1. phase status;
2. input used;
3. processed scope;
4. Class A changes applied;
5. Class B changes applied;
6. Class N changes applied;
7. rejected changes;
8. heading normalization summary;
9. paragraph/list/table/code cleanup summary;
10. page-marker verification;
11. diagram caption/ID normalization;
12. structural-object ID decisions;
13. PDF confrontation status;
14. sanitization verification;
15. uncertainties;
16. blockers;
17. last stable checkpoint;
18. recommendation for P3.

---

### 27. Produce the P2 artifact manifest

It must emit:

```text
work/manifests/{{BOOK_BASE}}.artifact_manifest.phase.02.json
```

It must list:

1. P2 Markdown;
2. P2 processing report;
3. validation findings, if any;
4. P2 handoff;
5. `RUN_MANIFEST.phase.03.yaml`;
6. updated inventories, if any;
7. hashes, if available.

---

### 28. Prepare `RUN_MANIFEST.phase.03.yaml`

If P2 finishes with `SUCCESS` or `PARTIAL`, it must prepare:

```text
RUN_MANIFEST.phase.03.yaml
```

It must point to the cleaned P2 Markdown as the input for P3.

P1–P9 must prepare the next phase manifest before advancing; P10 is terminal.

---

### 29. Produce the P2 handoff

It must emit:

```text
work/reports/{{BOOK_BASE}}.handoff.phase.02.md
```

It must indicate:

1. final status;
2. main artifact;
3. blockers;
4. uncertainties;
5. important changes;
6. stabilized structural objects;
7. diagrams ready for P3;
8. pending risks;
9. next action:

```text
CONTINUE_TO_NEXT_PHASE
```

or the corresponding next action.

---

### 30. P2 exit gate

P2 passes only if:

1. readability was materially restored;
2. the Section 9.14.1 skeleton remains present and ordered;
3. page markers are intact;
4. page markers are outside code blocks and display math;
5. the heading hierarchy is coherent;
6. mechanically recoverable continuity of code blocks was restored;
7. no synthetic page headings remain;
8. no confirmed loss of central semantic content was introduced;
9. diagram captions and identifiers are sufficiently stable for P3;
10. no final diagram assets were published.

---

### 31. Work prohibited in P2

P2 must not:

1. execute deep local semantic reconstruction from P3;
2. reconstruct complex formulas as in P4;
3. perform P5 capture-lock for diagrams;
4. create final `observations.yaml`;
5. create semantic YAML for diagrams;
6. create diagram code;
7. insert final PNG/YAML/code diagram links;
8. reconstruct final P7 navigation;
9. execute P8 retrieval validation;
10. promote artifacts to `dist/`;
11. invent captions;
12. invent references;
13. invent formulas;
14. invent content;
15. delete the source index without preserving it as input;
16. remove page markers;
17. place page markers inside code or formulas.

---

### Operational summary

P2 is the **controlled cleanup** phase.

It does not interpret deeply.
It does not reconstruct complex semantics.
It does not finalize navigation.
It does not finalize diagrams.

Its function is to leave the P1 Markdown **readable, structurally coherent, and safe** so that P3 can repair local semantic continuity without fighting extraction noise.
