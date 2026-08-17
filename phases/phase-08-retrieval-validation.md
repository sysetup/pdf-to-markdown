## 10.8 Phase P8 - Retrieval Optimization and Section Self-Containment Validation

**Objective:** ensure the artifact is robust for downstream retrieval and agent consumption without compromising fidelity.

**Required inputs:** P7 enriched Markdown.

**Authorized work:**

- validate heading hierarchy as a retrieval contract;
- validate the Section 9.14.1 final-book skeleton as the stable chunking surface, including semantic-discovery front matter, semantic navigation, object indexes, retrieval contract, source-content boundary comments, and source-derived `Index` status;
- validate that front matter alone provides a compact, source-grounded relevance-routing description for a downstream LLM agent;
- verify that major sections remain interpretable in isolation where the source permits;
- add or refine breadcrumb metadata only when grounded and useful;
- verify that print noise no longer contaminates semantic sections;
- verify alignment among heading-page mapping, term-page mapping, and object-identifier mapping;
- verify diagram chunk integrity so each diagram's caption, Markdown image reference, YAML link, source page marker, chapter/section context, diagram code link, and evidence-backed semantic status remain recoverable together through product-relative paths;
- emit validation findings.

**Primary outputs:**

- enriched Markdown as the primary Markdown artifact (`{{BOOK_BASE}}.extracted.phase.{{PHASE_2D}}.md`);
- validation findings;
- processing report;
- `RUN_MANIFEST.phase.09.yaml`;
- artifact manifest.

**Exit gate:**

- sections are materially more chunk-safe;
- the Section 9.14.1 skeleton supports deterministic chunk routing without introducing a synthetic source-body heading;
- front matter is semantically discriminative, source-grounded, compact, free of process metadata, and sufficient for first-pass document relevance routing;
- breadcrumb metadata, when present, is grounded;
- unsupported semantic enrichment has not been introduced;
- diagram retrieval units preserve semantic and visual artifact linkage;
- final promotion is blocked when diagram links cannot be recovered together.

### P8 visual retrieval-unit validation

Retrieval validation MUST distinguish between:

1. PNG-only visual assets;
2. PNG-only diagrams;
3. semantic diagram packages.

PNG-only visual retrieval units preserve caption/source context plus the PNG link and must not require YAML/code links. Semantic diagram retrieval units preserve caption, PNG, YAML, and diagram code links together.
