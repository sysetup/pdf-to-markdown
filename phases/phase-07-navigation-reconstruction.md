## 10.7 Phase P7 - Semantic Navigation Reconstruction

**Objective:** rebuild navigation as semantic digital navigation rather than inherited print navigation.

**Required inputs:** P6 enriched Markdown or authorized equivalent with staged diagram packages or explicit diagram blockers.

**Authorized work:**

- authoritatively synthesize the Section 9.14.1.2 semantic-discovery front matter from the reconstructed source so a downstream LLM agent can decide relevance before reading the body;
- generate work-only metadata blocks when supported;
- generate a grounded abstract or executive summary when source support is sufficient;
- populate the Section 9.14.1 final-book skeleton navigation and object-index containers, replacing phase placeholders with source-grounded entries or explicit absence status;
- reconstruct a Markdown-native TOC from the real heading hierarchy using explicit anchors;
- map TOC entries to page markers;
- add short grounded descriptors only when supported;
- build `Glossary & Key Terms` only when entries contain source-grounded definitions or explanatory notes with local references, not heading-derived terms;
- build `Cross-Reference Map` only when it records source-grounded relationships not already represented by the TOC, source-derived `Index`, or object indexes;
- omit generated navigation aids that would mostly repeat the TOC, source-derived `Index`, figure index, table index, or object index, and record the omission reason;
- when the source contains an explicit `Index`, reconstruct a source-derived `Index` from the exact source terms, subterms, and page labels, linked to Markdown page-marker anchors;
- format the source-derived `Index` as native Markdown lists with nested bullets for subterms;
- remove print-layout column labels and layout-only HTML from the source-derived `Index`;
- do not replace a source `Index` with a `Semantic Index`, TOC-like outline, glossary, inferred topic map, or invented term list;
- keep unresolved source-index terms visible with their original page labels rather than dropping or rewriting them;
- ensure figure, table, diagram, and equation-related index entries include identifiers;
- include product-relative diagram PNG, YAML, and diagram code artifact references in object indexes or cross-reference maps when such indexes or maps are produced.

**Primary outputs:**

- enriched Markdown as the primary Markdown artifact (`{{BOOK_BASE}}.extracted.phase.{{PHASE_2D}}.md`);
- processing report;
- `RUN_MANIFEST.phase.08.yaml`;
- artifact manifest.

**Exit gate:**

- TOC resolves to real anchors;
- the Section 9.14.1 skeleton is present, ordered, and contains no unsupported synthetic source-body heading;
- semantic-discovery front matter contains grounded `title`, `description`, `topics`, and `use_when`, plus `not_for` only when a meaningful exclusion is defensible, and contains no pipeline/process keys;
- page labels are present in TOC entries;
- navigation layers are grounded, non-inventive, and functional;
- any emitted `Glossary & Key Terms` section is definition-bearing and not a reduced TOC, heading-term table, or source-index substitute;
- any emitted `Cross-Reference Map` adds source-grounded relationships and is not a reduced outline or chapter-count table;
- when a source `Index` exists, final `Index` entries preserve exact source terms and page labels, link to page-marker anchors, use native Markdown nested lists, contain no layout-only HTML, and are not a duplicate TOC or inferred semantic index;
- diagram references in navigation resolve to real anchors and staged external artifacts or explicit blockers;
- navigation and object indexes contain no internal `work/` paths;
- raw source TOC and raw source index no longer remain as unlinked print artifacts in the working Markdown; a source TOC, when present, is reconstructed as Markdown-native linked TOC at its recovered source location.

### P7 visual asset routing validation

Navigation reconstruction MUST distinguish between PNG-only visual assets, PNG-only diagrams, and semantic diagram packages.

For PNG-only visual assets and PNG-only diagrams, P7 requires resolving PNG links, caption/alt text when available, and source/page context. P7 MUST NOT require `observations.yaml`, semantic YAML links, or diagram code links for PNG-only assets.

For semantic diagram packages, P7 preserves PNG + YAML + code references together and validates that navigation does not break package locality.
