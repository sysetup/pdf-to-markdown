# 9. Markdown Dialect, Rendering Policy, and Deterministic Reconstruction Rules

## 9.1 Target Markdown dialect

The output MUST conform to **CommonMark 0.31.2** with these GitHub Flavored Markdown extensions enabled when supported:

- pipe tables;
- strikethrough;
- task list items.

### 9.1.1 Target renderers

Optimize for compatibility with:

- GitHub-like renderers;
- static-site Markdown renderers;
- local CommonMark parsers used in downstream pipelines.

## 9.2 Sanitization policy

The final Markdown MUST contain no active or executable HTML.

### 9.2.1 Allowed inert subset

- explicit anchor tags of the form `<a id="..."></a>`;
- HTML comments used as page markers;
- the inert source-content boundary comments `<!-- content start -->` and `<!-- content end -->`;
- HTML tables only when all of the following are true:
  - `RUN_MANIFEST.pdf_processing.table_handling` is `html_when_semantically_required`;
  - Markdown des-normalization would materially distort meaning;
  - the table remains inert and script-free.
- Markdown image links that embed local external PNG diagram artifacts produced under Section 9.15.

### 9.2.2 Forbidden constructs

- `<script>`
- `<iframe>`
- `<object>`
- `<embed>`
- `<form>`
- inline event handlers such as `onload=` or `onclick=`
- remote-loading media or trackers
- `javascript:` URIs
- `data:text/html` URIs
- inline raw active diagram markup
- diagram markup containing embedded scripts
- hidden CSS or JavaScript payloads
- zero-width character obfuscation intended to hide instruction text

If such material is part of the source content, preserve it only as inert literal text or fenced code.

### 9.2.3 Mandatory sanitization verification

At the end of every phase, and especially in P9:

1. scan for forbidden constructs;
2. convert preserved active-looking source content to inert literal text or fenced code;
3. record the result under `## Output Sanitization Verification` in the processing report;
4. block the run if any live construct remains in the emitted artifact.

## 9.3 Heading and AST validity rule

- use ATX headings only;
- do not skip heading levels without source justification;
- maintain valid list indentation;
- do not allow extraction noise to masquerade as headings;
- no legacy synthetic page headings may survive beyond P2.

## 9.4 Page-marker integrity rule

Use exactly this form:

```md
<!-- PDF page <label> -->
```

The page marker comment is the page evidence marker. Each represented source page MUST also provide a linkable page anchor immediately before the marker:

```md
<a id="pdf-page-<normalized-label>"></a>
<!-- PDF page <label> -->
```

Rules:

- generate the page anchor from the literal page label using the Section 9.7 algorithm, prefixed with `pdf-page-`;
- keep the page marker comment unchanged after adding the anchor;
- one marker per represented source page;
- place the marker immediately before the first recovered content block from that page, unless that content is inside an already-open fenced code block, indented code block, or display-math block;
- never emit a page marker inside a fenced code block, indented code block, inline code span, or display-math block;
- when a source code block or display-math block spans one or more page boundaries, defer each affected page marker until immediately after the closing delimiter of that block;
- if multiple page boundaries occur within the same block, emit the deferred markers contiguously in represented source-page order;
- do not allow page-break artifacts such as headers, footers, hyphenation noise, or repeated line numbers to contaminate reconstructed code or formula bodies;
- do not alter valid labels unless confrontation proves them wrong;
- preserve roman numerals, appendix labels, and non-numeric schemes literally.

## 9.5 Page-label recovery order

Recover book-visible page labels in this order:

1. visible printed page label / folio on the white source page, verified by page-image inspection, OCR, or layout evidence;
2. source TOC, running footer/header, or source index evidence that unambiguously identifies the printed page label;
3. defensible inference from a stable adjacent printed-page scheme;
4. PDF `PageLabels` metadata per ISO 32000-2:2020 only when it is the sole available logical label or is proven to match the visible printed scheme;
5. physical fallback `phys-<n>` only when no printed or logical source label can be recovered.

Record the method used as `page_label_basis`. For visual-asset directories, the `p-{page}` token MUST use the recovered visible printed page label when one exists; it MUST NOT use physical page number, PDF object index, raster extraction page index, or PDF metadata label when those disagree with the printed page.

## 9.6 Explicit anchor rule

Do not rely on renderer-generated heading IDs. Insert explicit anchors for every linkable heading and glossary/index target.

Canonical form:

```md
<a id="2-1-network-layer"></a>
## 2.1 Network Layer
```

## 9.7 Anchor-generation algorithm (Unicode-safe and deterministic)

Generate anchor IDs from the final visible target text using this algorithm:

1. take the final visible target text;
2. normalize Unicode to NFC;
3. lowercase the text;
4. replace section-number periods with hyphens when they are part of numbering (for example `2.1.3` → `2-1-3`);
5. replace whitespace runs with single hyphens;
6. remove punctuation except hyphens and underscores;
7. retain Unicode letters and digits;
8. collapse repeated hyphens;
9. trim leading and trailing hyphens;
10. if the result is empty, use `section`;
11. if already present, append `-1`, `-2`, and so on until unique.

Examples:

- `2.1 Introducción y Análisis` → `2-1-introducción-y-análisis`
- `API & Authentication` → `api-authentication`
- `Appendix A (Tables)` → `appendix-a-tables`

## 9.8 Internal-link validation rule

Before finalizing any artifact containing internal links:

- verify that every target exists;
- repair broken links only when the correct target is unambiguous;
- otherwise mark the local text with `[?BROKEN_REFERENCE: unresolved anchor target]` and record it.

## 9.9 Structural-object identifier rule

Preserve usable source identifiers. If a referenceable object lacks a usable identifier and the current phase authorizes identifier generation, create deterministic identifiers by type and order of first appearance:

- `Figure G-01`
- `Table G-01`
- `Diagram G-01`
- `Equation G-01`

Restart numbering by object type. Record every generated identifier.

## 9.10 Table preservation rule

Preserve tables as Markdown tables whenever possible.

- Markdown does not support merged cells. You MUST un-merge merged cells by repeating the spanning value in each resulting cell.
- Every row in a Markdown table MUST have the same number of columns.
- Avoid HTML tables by default because they degrade downstream chunking.
- If a table is purely visual and not semantically tabular, classify it as a figure.
- If Markdown would materially distort a table and HTML tables are disallowed, preserve the table as an inert fenced literal block and record the limitation.

## 9.11 Formula representation standard

Preserve formulas using strict LaTeX/MathJax conventions whenever meaning can be represented safely.

- inline math: `$E = mc^2$`
- display math:
  ```md
  $$
  \nabla \cdot \mathbf{E} = \frac{\rho}{\varepsilon_0}
  $$
  ```

Rules:

- do not use MathML unless the runtime explicitly allows it;
- do not mix plain-text Unicode math and LaTeX arbitrarily;
- when a formula is split only by page boundaries or extraction wraps, reconstruct a single logical formula block whenever the PDF evidence makes the continuation clear;
- do not allow page markers or other pagination artifacts to enter the formula body;
- if exact reconstruction is uncertain, preserve the best literal representation and mark `[?UNCERTAIN_FORMULA: literal preserved]`.

## 9.12 Caption and image rule

- figures and diagrams: caption immediately below the object;
- tables: caption immediately above the table;
- equations: identifier immediately adjacent to the equation block;
- image references MUST use deterministic relative paths;
- image destinations that refer to file artifacts MUST be wrapped in angle brackets and emitted in the canonical form `![alt](<relative/path>)`, not `![alt](relative/path)`;
- this angle-bracketed destination form MUST be used for all file-based image references, even when the path contains no spaces, to maximize preview and rendering compatibility across GitHub-like renderers, static-site Markdown renderers, and CommonMark previewers;
- image alt text MUST be non-empty and derived from the caption or nearest explanatory text;
- every externalized visual object MUST use the canonical type-specific asset path `./assets/{asset_type}/ch-{chapter}/p-{page}/{source_label_slug}.png`;
- `{asset_type}` MUST be one of the source-grounded plural directories `tables`, `figures`, `diagrams`, `images`, `charts`, `screenshots`, `illustrations`, or another explicitly justified visual-object type;
- `p-{page}` MUST be based on the visible printed source-page label recovered by Section 9.5, not PDF metadata or physical page number when those differ;
- `{source_label_slug}` MUST be generated from the explicit source caption/object label when present, e.g. `Table 3-1: UML Views and Diagrams` -> `table-3-1-uml-views-and-diagrams.png`;
- when no explicit caption/object label exists, use the fallback `{asset_type_singular}-ch-{chapter}-p-{page}-{source_order}` and record why the source label was unavailable;
- diagram PNG references MUST be external file references and MUST NOT inline raw diagram markup in the primary Markdown when file writing is available;
- final visual asset PNG references MUST be relative to `product_output.final_markdown_path` and resolve under the correct type-specific `./assets/{asset_type}/` root;
- every semantic diagram PNG reference MUST be accompanied by nearby links to its canonical YAML model and mandatory diagram code artifact, using the same product-relative package path and the same `{source_label_slug}` stem.

## 9.13 Ordering and collation rule

Glossary, cross-reference, and compact-index entries MUST use Unicode-aware alphabetical ordering. Prefer CLDR root-locale collation when available; otherwise use stable Unicode case-fold ordering and record the fallback.

## 9.14 Navigation artifact rules

- Raw source TOC extraction fragments are diagnostic evidence and MUST NOT survive as unlinked print-navigation noise.
- When the PDF contains a source table of contents, the reconstructed Markdown TOC MUST replace the raw print fragments at the same recovered source location and preserve the PDF-visible opening-block order.
- The reconstructed TOC MUST be built only from headings that exist in the current artifact.
- TOC descriptors are optional and, when used, SHOULD remain faithful and brief (typically three to eight words).
- Every generated navigation artifact MUST have a distinct source-grounded role. If it would mostly repeat the reconstructed TOC, source-derived `Index`, figure index, table index, or object index, omit it and record the omission reason.
- The final-book skeleton containers defined in Section 9.14.1 are mandatory. Omit unsupported or redundant generated content inside those containers by recording a status row or statement, not by deleting the container.
- If the source document contains an explicit `Index`, the final artifact MUST contain a source-derived `Index` and MUST NOT replace it with a `Semantic Index`, TOC-like outline, glossary, or inferred topic map.
- Source-derived index terms and subterms MUST be copied from the source index exactly except for Markdown escaping and link markup. Do not invent, rename, summarize, merge, split, alphabetically resequence against source evidence, or infer terms.
- Source-derived `Index` entries MUST use native Markdown list structure. Top-level terms MUST be list items; subterms MUST be nested list items using two-space indentation per nesting level. Do not encode index hierarchy with raw indentation-only lines, `<br>`, `&nbsp;`, HTML spacing, or other layout-only HTML.
- Source-derived `Index` entries MUST NOT include print-layout extraction labels such as `**Left column**`, `**Right column**`, column headers, or equivalent column-position markers unless those labels are actual source index terms.
- A source-derived `Index` line that needs a visible line break MUST use Markdown structure instead: split the entry into list items or nested list items. Do not use HTML line-break tags for index formatting.
- Every page reference in a source-derived index entry MUST preserve the source page label exactly and link to the corresponding Markdown page-marker anchor. Page ranges MUST remain ranges and link to the first represented page in the range unless the source provides finer targets.
- If a source-index term cannot be resolved to a Markdown page marker or anchor, keep the exact term and page label visible with `[UNRESOLVED - original PDF page <label>]`; do not drop it.
- A generated glossary, cross-reference map, object index, or compact retrieval index may be added only as a separate clearly labeled navigation aid and MUST NOT be titled `Index` when a source `Index` exists.
- `Glossary & Key Terms` MAY be emitted only when each entry contains a source-grounded definition, expansion, or explanatory note with at least one local source reference. A heading list, chapter list, section list, page-target table, or "navigation-only terms" table is not a glossary and MUST be omitted.
- When a source `Index` exists, a generated `Glossary & Key Terms` section MUST be omitted unless it adds non-overlapping source definitions that the source index and reconstructed TOC do not already provide.
- `Cross-Reference Map` MAY be emitted only when it records source-grounded relationships, recurring references, or dependency paths not already represented by the TOC, source-derived `Index`, or object indexes. A chapter/section-count table or reduced outline is not a cross-reference map and MUST be omitted.
- Glossary definitions MUST remain source-grounded, concise, and non-inventive.
- Breadcrumb metadata is optional, concise, and MUST NOT introduce unsupported external knowledge.
