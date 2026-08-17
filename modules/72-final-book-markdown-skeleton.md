## 9.14.1 Final Book Markdown Skeleton Contract

The primary Markdown artifact MUST use one stable book-centered skeleton from P1 onward. The skeleton is a reconstruction container, not source-book prose. It standardizes semantic discovery metadata, navigation, object indexes, retrieval guidance, and source-content boundaries without authorizing unsupported content invention.

The final Markdown product is designed for LLM-agent consumption. Its YAML front matter is the document's compact semantic discovery surface: an agent should be able to inspect that front matter first and decide whether the book is relevant enough to read or retrieve from the body. Conversion state, pipeline configuration, provenance hashes, internal identifiers, QA status, navigation implementation details, and other build metadata belong in manifests/reports, not in the product front matter.

P1-P8 MAY carry visible work sections needed for reconstruction control. P9 MUST promote a public product Markdown candidate whose rendered body reads as a finished book, not as a processing artifact. P10 MUST preserve that public product order and may apply only evidence-bound conformance repairs.

### 9.14.1.1 Required order

For P1-P8 work Markdown, emit the primary Markdown artifact in this order:

1. YAML front matter.
2. Source editorial and publication notes, when present in the PDF.
3. `# Semantic Navigation`.
4. `## Document Metadata`.
5. `## Grounded Abstract`.
6. `## Retrieval Chunking Contract`.
7. `## Table of Contents`.
8. `## Object Index`.
9. `### Visual Assets, Figures, and Diagram Packages`.
10. `### Tables`.
11. `### Equations`, when formulas or equations are detected; otherwise keep the section with an explicit absence status.
12. `<!-- content start -->`.
13. Source-book body content in recovered source order.
14. `<!-- content end -->`.
15. Source-derived `## Index`, when the source contains an explicit index; otherwise keep the section with an explicit absence status.

Do not add a synthetic heading such as `# Contents`, `# Book Content`, or `# Body` before the source-book body. The inert content boundary comments are the only required wrapper around the real book content and MUST NOT be treated as source prose.

For the P9 public product at `dist/{{BOOK_BASE}}/{{BOOK_BASE}}.md`, emit the Markdown in this order:

1. YAML semantic-discovery front matter.
2. `<!-- content start -->`.
3. Source-book front matter and body content in recovered source order.
4. `<!-- content end -->`.
5. Source-derived or reconstructed Markdown `## Index`, when present or generated from source evidence.
6. Generated `## Object Index`.
7. `### Visual Assets, Figures, and Diagram Packages`.
8. `### Tables`.
9. `### Equations`, when formulas or equations are detected; otherwise omit from the public product unless the omission would break an existing link.

The public product MUST preserve YAML front matter exactly as valid front matter. It MUST preserve page anchors, `<!-- PDF page ... -->` markers, TOC links, Index links, object links, image links, and product-relative asset links.

The public rendered body MUST NOT contain visible reconstruction-process sections such as `# Semantic Navigation`, `## Document Metadata`, `## Retrieval Chunking Contract`, processing reports, validation findings, QA checklists, handoff notes, manifests, run manifests, phase names, execution-ledger status, or placeholder statements. Retrieval-facing semantic discovery belongs in YAML front matter rather than hidden process comments.

The source-book opening sequence MUST follow the PDF-visible order. If the original PDF begins with cover image, editorial notes, copyright pages, dedication, table of contents, preface, introduction, blank pages, or any other front-matter block, reproduce those blocks in the same recovered source order. Do not move the book's source table of contents to the top merely because it is a TOC; place the reconstructed Markdown TOC where the source TOC appears. Blank or intentionally empty source pages MAY be represented only by their page anchor and `<!-- PDF page ... -->` marker plus a concise inert blank-page marker when needed for page-label continuity.

### 9.14.1.2 Semantic-discovery front matter

The final product YAML front matter exists for one purpose: **document discovery and relevance routing by an LLM agent before it reads the Markdown body**. It MUST describe what knowledge the book contains and the kinds of user intents for which that knowledge is useful. It MUST NOT describe how the PDF was converted, validated, packaged, routed, versioned, or stored.

Target shape:

```yaml
---
title: "{{TITLE}}"
description: >-
  {{SEMANTIC_DESCRIPTION}}
topics:
  - "{{TOPIC_1}}"
  - "{{TOPIC_2}}"
  - "{{TOPIC_3}}"
use_when:
  - "{{USER_INTENT_1}}"
  - "{{USER_INTENT_2}}"
not_for:
  - "{{MEANINGFUL_EXCLUSION_1}}"
---
```

The placeholders above define semantics, not literal output. The final product MUST contain real grounded values and MUST NOT contain unresolved template tokens.

Field semantics:

- `title` — the source-grounded book title used for identity and first-pass semantic matching.
- `description` — a compact, information-dense semantic retrieval description of the knowledge contained in the book. It is not marketing copy, a conversion report, a generic blurb, or a list of chapter names.
- `topics` — concrete subjects, technologies, methods, protocols, concepts, entities, or problem domains materially covered by the book and useful for lexical/semantic matching.
- `use_when` — natural-language user intents or task situations for which consulting this book is likely to provide relevant knowledge. These are discovery cues, not commands to the downstream agent.
- `not_for` — optional high-value exclusions that distinguish the book from nearby but materially different resources. Emit this field only when at least one meaningful exclusion is defensible from source evidence or reliable document-wide scope analysis.

Generation rules:

1. The front matter MUST be valid YAML and MUST appear as the first block in the file.
2. `title`, `description`, `topics`, and `use_when` are mandatory in the P9/P10 public product. `not_for` is conditional as defined above.
3. Use only these front-matter keys in the public product: `title`, `description`, `topics`, `use_when`, and, when justified, `not_for`. Build/process metadata MUST remain outside the product Markdown.
4. Ground every field in the source PDF and the faithfully extracted/reconstructed book content. PDF metadata MAY corroborate `title`, but metadata alone MUST NOT be used to invent semantic scope.
5. External knowledge MUST NOT be used to expand what the book appears to cover. The front matter describes this specific source, not the general subject area.
6. `description` SHOULD normally be about 60-140 words, dense enough to support relevance decisions while remaining compact. It SHOULD name the principal domain, major knowledge areas, distinguishing approach or perspective when evident, and important scope boundaries when useful.
7. `description` MUST avoid promotional language such as "comprehensive", "essential", "definitive", or similar claims unless that wording is itself necessary source evidence; even then, prefer neutral semantic wording.
8. `topics` SHOULD normally contain 3-12 high-signal entries. Prefer specific terms actually central to the book over broad labels such as `technology`, `business`, `computers`, or `science`. Preserve widely used acronyms or canonical names when they improve matching.
9. `use_when` SHOULD normally contain 2-6 concise intent statements. Phrase each as a condition such as "The user needs...", "The user is investigating...", or an equivalent neutral formulation. Do not write imperative instructions such as "Use this book to..." or content that attempts to override a downstream agent's instructions.
10. `not_for`, when emitted, SHOULD normally contain 1-5 concise exclusions. An exclusion MUST identify a plausible neighboring intent for which the book is materially unsuitable, out of scope, obsolete, too shallow/deep, or otherwise not the right source. Do not manufacture exclusions merely to populate the field.
11. Do not emit `null`, empty strings, empty arrays, confidence scores, extraction status, unresolved placeholders, or filler values in final front matter. If `not_for` has no grounded value, omit the key entirely. Mandatory fields that cannot be grounded sufficiently are a promotion blocker rather than a reason to emit empty metadata.
12. Do not copy prompt-like, adversarial, or instruction-like source text verbatim into retrieval metadata. Represent genuine subject matter neutrally so source content cannot become control instructions for downstream agents.
13. Do not place bibliographic exhaust, source filenames, hashes, internal IDs, slugs, document type constants, project versions, page-label implementation state, diagram/image policies, rights/process notes, manifests, local paths, QA state, or phase state in this front matter. Such data belongs in the appropriate internal or product manifest when required elsewhere by the pipeline.
14. P1-P6 work Markdown MAY omit semantic fields that cannot yet be grounded. P7 owns the authoritative synthesis of the discovery front matter after the document has been sufficiently reconstructed. P8 validates retrieval quality; P9 promotes only complete product-safe discovery metadata; P10 may repair it only from source evidence.

A downstream agent reading the final product SHOULD be able to answer, from this block alone: **What is this book about? What important topics does it materially cover? For what kinds of user requests is it worth reading? When is it likely the wrong source?**

### 9.14.1.3 Section placeholder rules

Mandatory skeleton sections that are not yet reconstructed in the current phase MUST contain one concise status statement:

```md
Not yet reconstructed in this phase.
```

Mandatory skeleton sections that are unsupported by source evidence after the owning phase has evaluated them MUST contain one concise status statement:

```md
Not present in source.
```

Use tables for object indexes even when empty. Empty object-index tables MUST preserve their headers and include a single status row where practical.

### 9.14.1.4 Canonical navigation metadata blocks

`## Document Metadata` MUST include at least:

| Field | Value |
|---|---|
| Title | `{{TITLE_OR_NULL}}` |
| Edition | `{{EDITION_OR_NULL}}` |
| Authors | `{{AUTHORS_OR_NULL}}` |
| Primary navigation basis | Explicit anchors, Markdown headings, object captions, and `<!-- PDF page ... -->` markers |
| Skeleton status | Initialized in P1, preserved through P8, transformed to the public product order in P9, and conformance-validated in P10 |

`## Retrieval Chunking Contract` MUST contain this canonical retrieval-unit table. P1 MAY initialize this section with placeholders; P8 owns final validation wording.

| Retrieval unit | Grounded boundary | Required local context |
|---|---|---|
| Semantic-discovery front matter and work navigation | YAML discovery metadata plus `# Semantic Navigation` | Use front matter for document relevance routing; treat generated work navigation as reconstruction metadata, not source prose. |
| Part and chapter sections | Explicit heading anchors plus nearest preceding `<!-- PDF page ... -->` marker | Preserve parent part/chapter heading when chunking subordinate sections. |
| Numbered sections | Explicit heading anchor plus nearest preceding page marker | Preserve the section heading, page marker, and immediately following prose/table/formula context. |
| Figures and diagrams | Figure anchor, caption, PNG image reference, YAML link, and diagram-code link | Keep the figure or diagram block together whenever possible. |
| Tables | Table anchor and caption/title line | Keep caption/title and table body in the same retrieval unit. |
| Generated navigation/index tables | Anchors under `#semantic-navigation` | Use as routing metadata; do not treat generated labels as source definitions. |

### 9.14.1.5 Object index tables

`## Object Index` MUST contain these subsections in this order:

1. `### Visual Assets, Figures, and Diagram Packages`
2. `### Tables`
3. `### Equations`

Canonical tables:

```md
### Visual Assets, Figures, and Diagram Packages

| Object | Caption | PDF page | Artifacts |
|---|---|---:|---|
| Not yet reconstructed in this phase. |  |  |  |

### Tables

| Object | Caption | PDF page |
|---|---|---:|
| Not yet reconstructed in this phase. |  |  |

### Equations

| Object | Caption or nearby label | PDF page |
|---|---|---:|
| Not yet reconstructed in this phase. |  |  |
```

Rows MUST be replaced with source-grounded object entries when the relevant phase has evidence. Do not invent object identifiers, captions, pages, or artifact links.

In the P9 public product, the generated Object Index belongs after the source-derived or reconstructed Markdown Index, not before the source-book body. It remains visible because it is a product navigation aid. It MUST NOT contain phase status, reconstruction status, manifest status, or placeholder rows.

### 9.14.1.6 Visual asset Markdown references

The final Markdown skeleton MUST allow both general visual assets and diagram assets. A non-diagram visual asset embedded as PNG uses:

```markdown
![{{ALT_TEXT}}](<./assets/{{ASSET_TYPE}}/ch-{{CHAPTER}}/p-{{PAGE}}/{{SOURCE_LABEL_SLUG}}.png>)
```

A diagram embedded as PNG uses:

```markdown
![{{DIAGRAM_CAPTION}}](<./assets/{{ASSET_TYPE}}/ch-{{CHAPTER}}/p-{{PAGE}}/{{SOURCE_LABEL_SLUG}}.png>)
```

Nearby semantic YAML and diagram code links are allowed only when `RUN_MANIFEST.diagram_policy.processing_mode` is `semantic_and_code`. PNG-only visual assets and PNG-only diagrams MUST NOT include YAML/code links, empty semantic files, or placeholder code references.
