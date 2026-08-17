## 10.2 Phase P2 — Cleanup, Structural Normalization, and Print-Noise Removal

**Objective:** repair extraction defects, normalize Markdown structure, preserve page markers, maintain logical continuity across page boundaries, and remove classified print noise.

**Required inputs:** P1 extracted Markdown or authorized equivalent.

**Authorized work:**

- apply Class A, Class B, and Class N work within phase scope;
- preserve the Section 9.14.1 final-book skeleton order while cleaning source content and placeholders within phase authority;
- normalize heading hierarchy and paragraph flow;
- normalize lists, code blocks, and tables;
- repair mechanically evident page-boundary fragmentation in code blocks without altering literal semantics;
- preserve inherited source TOC evidence for later Markdown-native reconstruction, while removing only duplicated or layout-noise TOC fragments that have a grounded replacement;
- preserve source index as reconstruction input rather than deleting it blindly;
- remove legacy synthetic page headings;
- normalize diagram captions, placeholders, object references, and deterministic diagram IDs;
- record diagram ID, caption, source identifier, page reference, and anchor normalization decisions in work artifacts and the processing report;
- defer page markers until after the closing delimiter when a code block or display-math block spans pages;
- normalize or generate structural-object identifiers when required;
- confront the cleaned artifact against the PDF when available.

**Primary outputs:**

- cleaned Markdown as the primary Markdown artifact (`{{BOOK_BASE}}.extracted.phase.{{PHASE_2D}}.md`);
- processing report;
- `RUN_MANIFEST.phase.03.yaml`;
- artifact manifest.

**Exit gate:**

- readability materially restored;
- the Section 9.14.1 skeleton remains present and ordered;
- page markers intact and outside fenced code and display-math blocks;
- heading hierarchy coherent;
- mechanically recoverable code-block continuity restored without confirmed logic loss;
- synthetic page headings absent;
- no confirmed semantic-core loss introduced by cleanup.
- diagram captions and identifiers are stable enough for P3 semantic linkage.
- no final product diagram assets are published by P2.
