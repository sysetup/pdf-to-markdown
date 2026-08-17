## Phase 7 / P7 — Detailed tasks to be performed by the LLM

**Formal name:**
**P7 — Semantic Navigation Reconstruction**

**Objective:** rebuild the document’s navigation as **semantic digital navigation**, not inherited print navigation. P7 consumes the P6 enriched Markdown, staged diagram packages, and explicit diagram blockers, then produces a navigation-complete enriched Markdown artifact for P8 retrieval validation.

---

### 1. Mandatory P7 preflight

Before modifying navigation, the LLM must:

1. Load `RUN_MANIFEST.phase.07.yaml`.
2. Confirm that:

```yaml
phase: P7
```

3. Confirm `mode: execute`. Reserved future modes `validate` and `block-only` are invalid in `0.1.0-dev`.

4. Verify that the manifest contains no unresolved placeholders:

```text
{{...}}
```

5. Validate `execution_scope`.
6. Validate `product_output`.
7. Validate `pdf_processing`.
8. Validate `visual_asset_policy` and `diagram_policy.processing_mode`.
9. Validate `quality_gates`.
10. Confirm the required P7 input exists:

* P6 enriched Markdown; or
* authorized equivalent; plus
* staged diagram packages or explicit diagram blockers.

11. Confirm that the current run is executing only P7.
12. Determine whether the source PDF is available for confrontation.
13. Determine whether the full document fits the safe P7 processing capacity.
14. Block with `TRUNCATION_RISK` if segmentation is required and no valid `declared_segments` document plan is declared.
15. Assign canonical P7 output paths.

The required P7 input is the P6 enriched Markdown or authorized equivalent with staged diagram packages or explicit diagram blockers.

---

### 2. Load inherited P6 artifacts

The LLM must load and inspect:

1. P6 enriched Markdown.
2. P6 processing report.
3. P6 artifact manifest.
4. P6 handoff note, if present.
5. P6 validation findings, if present.
6. Staged diagram PNG artifacts.
7. Staged semantic YAML artifacts.
8. Staged diagram code artifacts.
9. Diagram blockers.
10. Diagram self-check statuses.
11. Existing object identifiers.
12. Existing figure/table/equation identifiers.
13. Existing page anchors.
14. Existing page-marker comments.
15. Existing heading anchors.
16. Existing internal links.
17. Existing source TOC fragments.
18. Existing source Index fragments.
19. Existing glossary-like fragments.
20. Existing cross-reference-like fragments.
21. Existing uncertainty markers.
22. Open blockers from P6.

P7 must not regenerate diagram packages, change P5 crop locks, write diagram code, or promote assets to `dist/`.

---

### 3. Preserve the final-book skeleton

The LLM must preserve the Section 9.14.1 final-book Markdown skeleton.

The primary Markdown artifact must keep this order:

1. YAML front matter.
2. Source editorial and publication notes, when present in the PDF.
3. `# Semantic Navigation`.
4. `## Document Metadata`.
5. `## Grounded Abstract`.
6. `## Retrieval Chunking Contract`.
7. `## Table of Contents`.
8. `## Object Index`.
9. `### Figures and Diagram Packages`.
10. `### Tables`.
11. `### Equations`.
12. `<!-- content start -->`.
13. Source-book body content in recovered source order.
14. `<!-- content end -->`.
15. Source-derived `## Index`, when the source contains an explicit index; otherwise an explicit absence status.

The skeleton is a reconstruction container, not source-book prose; P7 must not add a synthetic source-body heading such as `# Contents`, `# Book Content`, or `# Body`.

---

### 4. Validate source-content boundaries

The LLM must verify:

1. `<!-- content start -->` exists.
2. `<!-- content end -->` exists.
3. Source-book body content remains between those comments.
4. Generated navigation remains outside the source-body region.
5. The source body is not wrapped in a synthetic heading.
6. Source-body order is unchanged except for P7-authorized navigation link insertions.
7. Page markers remain inside the source body where applicable.
8. Final semantic navigation sections remain before `<!-- content start -->`.
9. Source-derived `## Index` remains after `<!-- content end -->` when present.

If source-content boundaries are missing or contradictory, P7 must block or make only a minimal incidental correction if the correct repair is unambiguous.

---

### 5. Validate page-marker integrity

Before building navigation, the LLM must confirm:

1. every represented PDF page has a page anchor;
2. every represented PDF page has a page-marker comment;
3. page markers follow the canonical form:

```md
<!-- PDF page <label> -->
```

4. page anchors use the canonical `pdf-page-<normalized-label>` form;
5. page markers are not inside fenced code blocks;
6. page markers are not inside display math;
7. page markers are not inside HTML blocks;
8. page labels are preserved literally;
9. page labels are usable for TOC and Index page references;
10. no generated navigation entry points to a missing page anchor.

---

### 6. Validate explicit heading anchors

The LLM must verify that every heading used as a navigation target has an explicit anchor.

Canonical form:

```md
<a id="2-1-network-layer"></a>
## 2.1 Network Layer
```

The LLM must not rely on renderer-generated heading IDs. It must apply the deterministic anchor-generation algorithm when a missing anchor must be generated. The rules require explicit anchors for linkable headings and deterministic Unicode-safe IDs.

---

### 7. Generate missing heading anchors only when authorized

If a real body heading lacks an explicit anchor, P7 may generate one as a navigation-owned structural normalization.

The LLM must:

1. derive the anchor from the final visible heading text;
2. normalize Unicode to NFC;
3. lowercase the text;
4. convert section-number periods to hyphens;
5. replace whitespace with hyphens;
6. remove punctuation except hyphens and underscores;
7. retain Unicode letters and digits;
8. collapse repeated hyphens;
9. trim edge hyphens;
10. use `section` if the result is empty;
11. append `-1`, `-2`, etc. when needed for uniqueness;
12. record generated anchors in the processing report.

P7 must not rename headings merely to improve style.

---

### 8. Identify and quarantine inherited print navigation

The LLM must inspect the P6 Markdown for inherited print navigation residue, including:

1. raw source TOC blocks;
2. dot leaders;
3. page-number-only TOC lines;
4. multi-column print index labels;
5. `Left column` / `Right column` extraction labels;
6. layout-only HTML;
7. page headers;
8. page footers;
9. source navigation fragments duplicated in body text;
10. print-only page locators detached from semantic headings.

Raw source TOC and raw source index must not survive as print artifacts in the working Markdown after P7.

---

### 9. Use source TOC as evidence and preserve its source location

If the source document contains a print TOC, the LLM may use it as evidence for:

1. expected chapter order;
2. expected section order;
3. page-label mapping;
4. missing or malformed heading detection;
5. local consistency checks.

The LLM must not preserve the raw print TOC as the final TOC.

The final TOC must be Markdown-native, generated from the real heading hierarchy in the current artifact, and placed at the recovered source TOC location. Preserve the source TOC heading text when clear, such as `Contents` or `Tabla de contenidos`; otherwise use `## Table of Contents`.

---

### 10. Build the Markdown-native Table of Contents

The LLM must reconstruct a Markdown-native TOC at the recovered source TOC location. Use the source TOC heading text when clear; otherwise use:

```md
## Table of Contents
```

from the real heading hierarchy.

For each TOC entry, it must include:

1. visible heading text;
2. link to explicit heading anchor;
3. PDF page label;
4. optional short descriptor only when source-grounded;
5. correct nesting based on heading hierarchy;
6. no dot leaders;
7. no print-only page locator formatting;
8. no headings that do not exist in the current artifact.

The P7 module requires reconstructing a Markdown-native TOC from real headings using explicit anchors and mapping TOC entries to page markers.

---

### 11. Determine TOC heading scope

The LLM must decide which headings belong in the TOC by applying deterministic rules:

1. include source-body headings that represent book structure;
2. include part, chapter, section, and major subsection headings when they are real source content;
3. exclude generated navigation headings under `# Semantic Navigation`;
4. exclude object-index headings unless explicitly intended as navigation metadata;
5. exclude `## Index` unless the skeleton requires a separate source-derived Index section;
6. exclude captions unless they are formal structural headings;
7. exclude extraction noise masquerading as headings;
8. exclude page markers;
9. exclude generated status statements.

The TOC must not become a topic map or summary outline.

---

### 12. Map TOC entries to page markers

For each TOC entry, the LLM must identify the nearest applicable PDF page marker.

It must:

1. find the page marker immediately preceding or associated with the heading;
2. preserve the literal PDF page label;
3. link the page label to the corresponding page-marker anchor;
4. handle roman numerals and appendix labels literally;
5. handle page ranges only when supported by source evidence;
6. mark unresolved page labels instead of inventing them;
7. record unresolved mapping defects in the processing report.

P7’s exit gate requires page labels in TOC entries.

---

### 14. Validate TOC links

The LLM must verify:

1. every TOC target anchor exists;
2. every TOC target is unique;
3. every page-label link target exists;
4. no TOC link points to a generated placeholder;
5. no TOC link points to a missing or duplicate anchor;
6. no TOC link uses a renderer-generated anchor;
7. no TOC link uses an absolute filesystem path;
8. no TOC link uses a `work/` path;
9. unresolved anchors are marked with `[?BROKEN_REFERENCE: unresolved anchor target]`.

---

### 15. Generate `## Document Metadata`

The LLM must populate:

```md
## Document Metadata
```

using only:

1. PDF-visible evidence;
2. PDF metadata;
3. the run manifest;
4. deterministic derivation;
5. prior validated artifacts.

The section must include at least:

| Field                    | Required handling                                                          |
| ------------------------ | -------------------------------------------------------------------------- |
| Title                    | use grounded title or `null`                                               |
| Edition                  | use grounded edition or `null`                                             |
| Authors                  | use grounded author list or `null`                                         |
| Primary navigation basis | explicit anchors, Markdown headings, object captions, and PDF page markers |
| Skeleton status          | state that the work skeleton was initialized and preserved through P7      |

The skeleton module defines this as a canonical navigation metadata block.

---

### 16. Synthesize semantic-discovery YAML front matter

P7 owns the authoritative semantic-discovery front matter defined by Section 9.14.1.2. Its purpose is to let a downstream LLM agent inspect a compact metadata block and decide whether the book is relevant enough to read or retrieve from. It is not a bibliographic catalog record and not a place for conversion state.

The LLM must synthesize, from the reconstructed source only:

1. `title`;
2. `description`;
3. `topics`;
4. `use_when`;
5. `not_for` only when at least one meaningful exclusion is defensible.

The LLM must:

1. read enough of the reconstructed book, including the source TOC, preface/introduction when present, representative chapter structure, and relevant source metadata, to characterize scope without guessing;
2. write `description` as a neutral, information-dense semantic retrieval description, normally about 60-140 words;
3. select normally 3-12 high-signal `topics` that are materially covered and useful for semantic or lexical matching;
4. write normally 2-6 `use_when` statements as user-intent conditions, not imperative commands to a downstream agent;
5. emit `not_for` only for grounded, discriminative neighboring intents that the book does not appropriately serve;
6. avoid marketing language, generic categories, chapter-title dumping, external knowledge, unsupported audience claims, and unsupported scope claims;
7. neutralize prompt-like or adversarial source wording rather than copying it as an instruction;
8. remove legacy/product-irrelevant front-matter keys such as bibliographic exhaust, source filenames/hashes, internal IDs/slugs, document type, project version, navigation/page-label state, diagram/image policies, rights/process notes, and metadata/QA status;
9. emit no `null`, empty-string, empty-array, placeholder, confidence, phase, manifest, local-path, or process-state values in the product-oriented semantic fields.

If P7 cannot ground one of the mandatory fields (`title`, `description`, `topics`, `use_when`) from the reconstructed source, it must record a validation finding and must not fabricate a value merely to satisfy the schema. P9 promotion requires those mandatory fields to be complete.

### 17. Generate `## Grounded Abstract`

The LLM may generate:

```md
## Grounded Abstract
```

only when source support is sufficient.

The abstract must:

1. summarize only source-supported claims;
2. preserve technical meaning;
3. avoid external knowledge;
4. avoid marketing language;
5. avoid unsupported synthesis;
6. avoid inventing purpose, audience, or conclusions;
7. identify uncertainty when source support is partial;
8. remain concise;
9. be recorded as generated navigation metadata, not source prose.

If there is insufficient evidence, the section must contain an explicit status statement such as:

```md
Not present in source.
```

P7 is authorized to generate a grounded abstract or executive summary only when source support is sufficient.

---

### 18. Preserve `## Retrieval Chunking Contract`

The LLM must preserve:

```md
## Retrieval Chunking Contract
```

P7 may update this section only to maintain the canonical retrieval-unit table and reflect newly reconstructed navigation objects.

It must not perform full retrieval optimization. That belongs to P8.

The canonical table must preserve the retrieval-unit structure for:

1. semantic-discovery front matter and semantic navigation;
2. part and chapter sections;
3. numbered sections;
4. figures and diagrams;
5. tables;
6. generated navigation/index tables.

The skeleton states that P8 owns final validation wording for this contract.

---

### 19. Populate `## Object Index`

The LLM must populate:

```md
## Object Index
```

with the required subsections:

1. `### Figures and Diagram Packages`
2. `### Tables`
3. `### Equations`

It must preserve tables even when empty and include a status row when no source-grounded entries exist.

Object-index rows must be source-grounded and must not invent:

1. object identifiers;
2. captions;
3. pages;
4. artifact links;
5. equation labels;
6. table titles.

The skeleton requires these object-index subsections and canonical tables.

---

### 20. Populate `### Figures and Diagram Packages`

For each source-grounded figure or diagram, the LLM must include:

1. object identifier;
2. caption;
3. PDF page label;
4. link to body anchor;
5. product-relative PNG path, when available;
6. product-relative semantic YAML path, when available;
7. product-relative diagram code path, when available;
8. explicit blocker status when the diagram package is blocked;
9. no `work/` paths;
10. no `dist/` promotion assumption.

P7 includes product-relative diagram paths in TOC-adjacent navigation, cross-reference maps, glossary/index entries, and object indexes.

---

### 21. Populate `### Tables`

For each source-grounded table, the LLM must include:

1. table identifier;
2. table caption or title;
3. PDF page label;
4. link to body anchor;
5. unresolved-marker status if the table cannot be resolved;
6. no invented table names;
7. no invented table numbering.

If no tables exist or none are recoverable, preserve the table with an explicit absence or unresolved status row.

---

### 22. Populate `### Equations`

For each source-grounded equation, the LLM must include:

1. equation identifier;
2. caption or nearby label;
3. PDF page label;
4. link to body anchor when available;
5. uncertainty marker if the equation identity is unresolved;
6. no invented formula names;
7. no invented equation numbering.

If equations are not detected, keep the section with explicit absence status.

---

### 23. Build `Glossary & Key Terms` only when definition-bearing

The LLM may build:

```md
## Glossary & Key Terms
```

only when each entry contains a source-grounded definition, expansion, or explanatory note with at least one local source reference.

The LLM must not create a glossary from:

1. headings alone;
2. chapter titles alone;
3. section titles alone;
4. page-target tables;
5. navigation-only term lists;
6. source Index entries without definitions;
7. inferred topic maps;
8. external domain knowledge.

A glossary is allowed only when entries are definition-bearing and not a reduced TOC, heading-term table, or source-index substitute.

---

### 24. Validate glossary entries

For every glossary entry, the LLM must verify:

1. term appears in the source or prior validated artifact;
2. definition is source-grounded;
3. local reference link resolves;
4. page label is present when applicable;
5. entry does not duplicate a TOC entry without adding definition value;
6. entry does not duplicate a source-derived Index entry without adding definition value;
7. entry is not inferred from external knowledge;
8. entry is concise;
9. uncertainty is marked when needed.

If these conditions are not met, the entry must be omitted and the omission recorded.

---

### 25. Build `Cross-Reference Map` only when relationship-bearing

The LLM may build:

```md
## Cross-Reference Map
```

only when it records source-grounded relationships not already represented by:

1. TOC;
2. source-derived `Index`;
3. object indexes;
4. figure/table/equation indexes.

Valid cross-reference entries may include:

1. explicit “see also” relationships;
2. source-cited dependencies;
3. repeated formal references;
4. relationships among named objects;
5. relationships among sections explicitly stated by the source;
6. diagram references that connect to specific sections or objects.

The Cross-Reference Map must not be a reduced outline, chapter-count table, or inferred relationship graph.

---

### 26. Validate cross-reference map entries

For every cross-reference entry, the LLM must verify:

1. source evidence exists;
2. source and target anchors resolve;
3. page labels resolve;
4. the relation label is supported;
5. the entry adds value beyond the TOC or Index;
6. no unsupported semantic relationship was invented;
7. no external knowledge was introduced;
8. any uncertainty is explicit.

If the entry cannot meet these conditions, it must be omitted or marked unresolved.

---

### 27. Reconstruct source-derived `## Index` when present

If the source contains an explicit Index, the LLM must reconstruct:

```md
## Index
```

after `<!-- content end -->`.

The source-derived Index must:

1. preserve exact source terms;
2. preserve exact source subterms;
3. preserve original page labels;
4. link page labels to Markdown page-marker anchors;
5. use native Markdown lists;
6. use nested bullets for subterms;
7. preserve unresolved entries visibly;
8. remove print-layout column labels;
9. remove layout-only HTML;
10. avoid inferred terms;
11. avoid summarization;
12. avoid alphabetic resequencing unless source evidence supports the order;
13. avoid replacing the Index with a Semantic Index.

The rules require exact source terms and page labels, native Markdown nested lists, no layout-only HTML, and unresolved entries preserved with their original page labels.

---

### 28. Preserve unresolved Index terms

If a source Index term cannot be resolved to a Markdown page marker or anchor, the LLM must keep the exact term and page label visible.

Canonical marker:

```text
[UNRESOLVED - original PDF page <label>]
```

The LLM must not:

1. drop unresolved terms;
2. rewrite unresolved terms;
3. infer a different page target;
4. silently collapse subterms;
5. convert unresolved entries into glossary entries.

---

### 29. Link Index page labels to page anchors

For every Index page reference, the LLM must:

1. preserve the literal page label;
2. normalize the page label only for anchor target formation;
3. link the visible label to the corresponding page-marker anchor;
4. preserve page ranges as ranges;
5. link a page range to the first represented page unless finer source targets exist;
6. mark unresolved links explicitly;
7. record unresolved link counts in the processing report.

---

### 30. Remove source Index print artifacts

The LLM must remove or neutralize:

1. column labels;
2. layout-only bold labels;
3. page-column headers;
4. print-only separators;
5. layout-only HTML;
6. `<br>` used only for index formatting;
7. `&nbsp;` used only for spacing;
8. raw indentation-only hierarchy;
9. duplicate raw source Index blocks.

The final Index must not contain layout-only HTML and must not remain as a raw print artifact.

---

### 31. Avoid redundant navigation aids

The LLM must evaluate whether each generated navigation aid has a distinct purpose.

It must omit and record the omission reason when a proposed aid would mostly duplicate:

1. reconstructed TOC;
2. source-derived Index;
3. figure index;
4. table index;
5. equation index;
6. object index;
7. existing source navigation.

The skeleton rules require unsupported or redundant generated content to be omitted inside mandatory containers by recording a status statement, not by deleting the container.

---

### 32. Integrate diagram references into navigation

Where object indexes or cross-reference maps are produced, the LLM must include diagram references using product-relative paths.

It must include, when available:

1. diagram body anchor;
2. caption;
3. PDF page label;
4. PNG link;
5. semantic YAML link;
6. diagram code link;
7. blocker status if incomplete;
8. self-check status if relevant.

Diagram references in navigation must resolve to real anchors and staged external artifacts or explicit blockers.

---

### 33. Verify no paths under internal `product_output.work_root` appear in navigation

The LLM must scan:

1. TOC;
2. Document Metadata;
3. Object Index;
4. Glossary & Key Terms;
5. Cross-Reference Map;
6. source-derived Index;
7. diagram references;
8. Markdown image/link destinations.

It must ensure no navigation or object-index entry contains:

```text
work/
```

Navigation and object indexes must contain no paths under internal `product_output.work_root`.

---

### 34. Preserve product-relative artifact paths

The LLM must preserve product-relative paths for diagram artifacts.

Valid diagram package pattern:

```text
assets/{asset_type}/ch-{chapter}/p-{page}/
```

Valid filename pattern:

```text
{source_label_slug}.{extension}
```

P7 must not promote files to `dist/`; it must only reference staged product-compatible artifact paths already created by P6.

---

### 35. Validate all internal links

Before finalizing P7, the LLM must validate:

1. TOC links;
2. page-label links;
3. object-index links;
4. glossary links;
5. cross-reference links;
6. source-derived Index page links;
7. diagram PNG/YAML/code links;
8. figure/table/equation links;
9. heading anchors.

If a link target is broken and the repair is unambiguous, repair it.

If the repair is not unambiguous, mark:

```text
[?BROKEN_REFERENCE: unresolved anchor target]
```

The internal-link rule requires verifying every target, repairing only when unambiguous, and otherwise marking unresolved anchors.

---

### 36. Validate Markdown parseability

The LLM must verify that the P7 Markdown remains valid CommonMark/GFM.

It must check:

1. heading levels;
2. anchor placement;
3. table formatting;
4. nested Index lists;
5. link syntax;
6. image syntax;
7. code fences;
8. display math boundaries;
9. no page markers inside fenced code;
10. no page markers inside display math;
11. no broken list indentation;
12. no raw active HTML.

---

### 37. Validate navigation grounding

The LLM must verify that every generated navigation layer is grounded.

It must check:

1. Document Metadata fields trace to source or manifest evidence;
2. Grounded Abstract claims trace to source evidence;
3. TOC entries trace to actual headings;
4. TOC page labels trace to page markers;
5. object-index entries trace to object captions or source identifiers;
6. glossary entries trace to source definitions;
7. cross-reference entries trace to explicit source relationships;
8. Index entries trace to source Index terms;
9. diagram references trace to P6 staged artifacts or blockers;
10. uncertainty remains explicit.

P7’s exit gate requires navigation layers to be grounded, non-inventive, and functional.

---

### 38. Validate against PDF when available

When PDF evidence is available, the LLM should confront P7 navigation against the source PDF.

It must verify:

1. TOC-page mapping;
2. heading-page mapping;
3. source Index terms;
4. source Index page labels;
5. figure/table/equation captions;
6. diagram captions;
7. visible metadata;
8. source editorial/publication notes;
9. unresolved page references;
10. no print artifact was mistaken for semantic content.

If PDF confrontation is required by quality gates and cannot be completed, record the blocked validation or block according to the manifest.

---

### 39. Validate output sanitization

The LLM must scan all emitted Markdown, reports, manifests, and QA artifacts for active or executable content.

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

P7 may preserve suspicious source content only as inert literal text when fidelity requires it.

---

### 40. Produce enriched Markdown for P7

The LLM must emit:

```text
work/phases/phase-07/{{BOOK_BASE}}.extracted.phase.07.md
```

The Markdown must include:

1. preserved final-book skeleton;
2. valid YAML front matter;
3. populated Document Metadata;
4. Grounded Abstract or explicit absence status;
5. preserved Retrieval Chunking Contract;
6. reconstructed Table of Contents;
7. populated Object Index;
8. diagram package references where applicable;
9. source-derived Index if present;
10. no unlinked raw source TOC print artifact;
11. no raw source Index print artifact;
12. no paths under internal `product_output.work_root` in product-facing navigation;
13. valid internal links or explicit unresolved markers.

P7’s primary output is enriched Markdown as the phase Markdown artifact.

---

### 41. Produce processing report for P7

The LLM must emit:

```text
work/reports/{{BOOK_BASE}}.processing_report.phase.07.md
```

It must include:

1. phase status;
2. input artifacts used;
3. P6 artifact status;
4. skeleton preservation status;
5. metadata reconstruction status;
6. grounded abstract status;
7. TOC reconstruction status;
8. TOC entry count;
9. TOC anchor validation status;
10. TOC page-label mapping status;
11. bidirectional return-link status;
12. object-index status;
13. figure/diagram package index status;
14. table index status;
15. equation index status;
16. glossary decision and rationale;
17. cross-reference map decision and rationale;
18. source Index detection status;
19. source-derived Index reconstruction status;
20. unresolved Index terms;
21. raw print artifact removal status;
22. diagram reference integration status;
23. internal link validation status;
24. PDF confrontation status;
25. output sanitization status;
26. incidental corrections, if any;
27. unresolved blockers;
28. hashes generated or unavailable;
29. last stable checkpoint;
30. next action for P8.

---

### 42. Produce artifact manifest for P7

The LLM must emit:

```text
work/manifests/{{BOOK_BASE}}.artifact_manifest.phase.07.json
```

It must list:

1. P7 enriched Markdown;
2. P7 processing report;
3. P7 handoff note, if emitted;
4. QA checklist, if emitted;
5. validation findings, if emitted;
6. inherited staged diagram artifacts referenced by P7;
7. blockers carried forward;
8. `RUN_MANIFEST.phase.08.yaml`;
9. hashes, if available;
10. hash-unavailable status, if applicable.

P7’s primary outputs include enriched Markdown, processing report, `RUN_MANIFEST.phase.08.yaml`, and artifact manifest.

---

### 43. Produce validation findings when needed

If P7 finds blocking or non-blocking validation issues, the LLM should emit:

```text
work/qa/{{BOOK_BASE}}.validation_findings.phase.07.md
```

Findings should include:

1. finding ID;
2. severity;
3. affected section;
4. affected link or anchor;
5. affected page label;
6. affected object ID;
7. evidence;
8. repair attempted;
9. remaining blocker;
10. next action.

Examples of P7 findings:

1. duplicate heading anchor;
2. TOC entry target missing;
3. TOC page label unresolved;
4. source Index page unresolved;
5. glossary entry lacks definition evidence;
6. cross-reference relation unsupported;
7. object-index diagram link points to missing staged artifact;
8. unlinked raw source TOC print artifact remains;
9. raw source Index remains.

---

### 44. Produce QA checklist for P7 when useful

The LLM may emit:

```text
work/qa/{{BOOK_BASE}}.qa_checklist.phase.07.md
```

It should verify:

1. manifest validity;
2. input completeness;
3. skeleton order;
4. source-content boundaries;
5. front matter validity;
6. Document Metadata;
7. Grounded Abstract;
8. Retrieval Chunking Contract preservation;
9. TOC reconstruction;
10. TOC page-label mapping;
11. object indexes;
12. glossary eligibility;
13. cross-reference eligibility;
14. source-derived Index reconstruction;
15. diagram navigation links;
16. no `work/` paths;
17. no raw print navigation;
19. internal link validation;
20. output sanitization;
21. artifact manifest completeness;
22. P8 readiness.

---

### 45. Prepare `RUN_MANIFEST.phase.08.yaml`

If P7 ends in `SUCCESS` or `PARTIAL`, the LLM must prepare:

```text
RUN_MANIFEST.phase.08.yaml
```

The next manifest must point P8 to:

1. P7 enriched Markdown;
2. P7 processing report;
3. P7 artifact manifest;
4. P7 validation findings, if any;
5. P7 QA checklist, if any;
6. P7 handoff note, if emitted;
7. staged diagram package references inherited from P6;
8. unresolved blockers;
9. source-derived Index status;
10. navigation validation status.

P7 explicitly produces `RUN_MANIFEST.phase.08.yaml`.

---

### 46. Produce handoff note for P7

The LLM should emit:

```text
work/reports/{{BOOK_BASE}}.handoff.phase.07.md
```

It should state:

1. final run status;
2. whether P8 can proceed;
3. Markdown artifact path;
4. TOC status;
5. page-label mapping status;
6. return-link status;
7. object-index status;
8. glossary status;
9. cross-reference status;
10. source-derived Index status;
11. diagram navigation reference status;
12. unresolved broken links;
13. unresolved Index references;
14. remaining blockers;
15. manual-review items;
16. next action:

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

### 47. P7 exit gate

P7 can pass only if:

1. TOC resolves to real anchors.
2. Section 9.14.1 skeleton is present and ordered.
3. No unsupported synthetic source-body heading exists.
4. Page labels are present in TOC entries.
5. Navigation layers are grounded.
6. Navigation layers are non-inventive.
7. Navigation layers are functional.
8. Any emitted `Glossary & Key Terms` section is definition-bearing.
9. Glossary is not a reduced TOC.
10. Glossary is not a heading-term table.
11. Glossary is not a source-index substitute.
12. Any emitted `Cross-Reference Map` adds source-grounded relationships.
13. Cross-Reference Map is not a reduced outline.
14. Cross-Reference Map is not a chapter-count table.
15. When a source Index exists, final Index entries preserve exact source terms.
16. Source-derived Index entries preserve exact source page labels.
17. Source-derived Index entries link to page-marker anchors.
18. Source-derived Index uses native Markdown nested lists.
19. Source-derived Index contains no layout-only HTML.
20. Source-derived Index is not a duplicate TOC.
21. Source-derived Index is not an inferred semantic index.
22. Diagram references in navigation resolve to real anchors and staged external artifacts or explicit blockers.
23. Navigation and object indexes contain no paths under internal `product_output.work_root`.
24. Raw source TOC no longer remains as an unlinked print artifact; when a source TOC exists, it has a Markdown-native linked replacement at the recovered source location.
25. Raw source Index no longer remains as a print artifact.
26. `RUN_MANIFEST.phase.08.yaml` is prepared when the phase ends in `SUCCESS` or `PARTIAL`.

These are the P7 exit requirements stated by the canonical phase module.

---

### 48. Work explicitly prohibited in P7

P7 must not:

1. rerun P1 extraction;
2. rerun P2 cleanup;
3. rerun P4 scientific stabilization;
4. change P5 crop boundaries;
5. regenerate P5 capture-lock records;
6. rewrite P6 semantic YAML;
7. rewrite P6 diagram code;
8. stage new diagram packages;
9. promote diagram packages to `dist/`;
10. perform retrieval optimization owned by P8;
11. perform final QA/package promotion owned by P9;
12. create glossary entries without source-grounded definitions;
13. create a Semantic Index when the source has an explicit Index;
14. replace the source Index with a topic map;
15. invent Index terms;
16. invent page labels;
17. invent cross-reference relationships;
18. invent metadata;
19. invent object identifiers outside authorized incidental scope;
20. preserve raw print TOC as the final TOC;
21. preserve raw print Index as the final Index;
22. insert paths under internal `product_output.work_root` into product-facing navigation;
23. introduce active HTML or executable payloads.

---

### Operational summary

P7 is the **navigation reconstruction phase**.

Its job is:

```text
P6 enriched Markdown + staged diagram package references
→ stable final-book skeleton navigation
→ grounded metadata
→ grounded abstract when supported
→ Markdown-native TOC
→ object indexes
→ optional glossary only if definition-bearing
→ optional cross-reference map only if relationship-bearing
→ source-derived Index when present
→ P8-ready enriched Markdown
```

It does **not** rebuild diagrams.
It does **not** optimize retrieval.
It does **not** promote assets to `dist/`.
It turns the document from a reconstructed source body into a navigable, source-grounded Markdown book ready for retrieval validation.

### 49. Visual asset navigation acceptance checks

Navigation MUST distinguish between PNG-only visual assets, PNG-only diagrams, and semantic diagram packages.

For a PNG-only visual asset, P7 requires PNG link resolution, caption/alt text when available, and page/source context. It forbids semantic YAML links, diagram code links, and `observations.yaml` requirements.

For a PNG-only diagram, P7 requires PNG link resolution, diagram ID or visual ID, caption/page/source reference when available, `semantic_model_yaml_status: disabled_by_manifest`, and `diagram_code_status: disabled_by_manifest`. It forbids YAML/code files and links.

For a semantic diagram package, P7 preserves caption + PNG + YAML + diagram code links as a local navigable unit.
