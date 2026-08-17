## Phase 10 / P10 — Detailed tasks to be performed by the LLM

**Formal name:**
**P10 — Final Cleanup, Residue Investigation, and Product Perfection**

**Objective:** execute the post-P9 forensic conformance pass against the
product-facing Markdown package, repair only evidence-bound defects, update
lineage and hashes, and emit terminal validation and handoff artifacts.

P10 MUST use the common RUN_MANIFEST contract with phase: P10 and the
conditional p10_policy extension. It MUST execute only P10, use the global
ledger states PENDING, IN_PROGRESS, DONE, and BLOCKED, and MUST not emit a
successor manifest.

---

### 1. Mandatory P10 preflight

Before inventory or repair, the LLM must:

1. Load RUN_MANIFEST.phase.10.yaml.
2. Confirm `phase: P10` and `mode: execute`; reserved future modes are invalid in `0.1.0-dev`.
3. Confirm that the final Markdown path resolves under the normalized
   `product_output.dist_root` declared by the manifest.
4. Confirm that the final Markdown exists; otherwise block with
   MISSING_INPUT.
5. Load the P9 processing report, findings, QA checklist, book manifest,
   artifact manifest, diagram index when present, and handoff note.
6. Load the source PDF when available and verify its hash against
   p10_policy.expected_source_pdf_sha256 when supplied.
7. Load the assembled master prompt as the authority for generated structures.
8. Validate the declared page/table scope, cleanup policy, performance policy,
   and quality gates.
9. Determine whether renderer validation, PDF confrontation, or segmentation
   is unavailable or unsafe; record the resulting partial/block condition.
10. Initialize the P10 execution ledger before making any product change.
11. Execute only P10.

If the PDF is unavailable, P10 may perform static validation, but required
PDF-confrontation checks are blocked and the overall result cannot exceed
PARTIAL. If the final Markdown is missing or unreadable, P10 is BLOCKED.

---

### 2. P10 task registry

## P10 Detailed Task Registry

The phase execution ledger MUST instantiate these tasks in source order.

| Task | Title | Required action | Required output |
|---|---|---|---|
| P10-00 | Load runtime contract | Load the P10 manifest and canonical P10 phase instructions. Confirm the run is post-P9 and the product-facing package exists. Initialize the execution ledger. | Preflight entry or blocker. |
| P10-01 | Load authority and evidence | Load final Markdown, master prompt if present, source PDF if present, P9 artifacts, manifests, user examples, optional error corpus, and existing page-label map. Verify source PDF hash against trusted P9/manifest evidence when available. | Evidence inventory + PDF integrity decision. |
| P10-02 | Confirm execution mode | Require `mode: execute`; determine repair authorization from the P10 cleanup policy, not from a reserved run mode. | Mode decision. |
| P10-03 | Build protected-region map | Identify fenced code, indented code, inline code, display math, HTML blocks, tables, diagrams, image links, YAML front matter, and generated metadata zones. | Protected-region map. |
| P10-04 | Build Markdown structural inventory | Inventory headings, explicit anchors, page anchors, page-marker comments, links, images, tables, formulas, code blocks, HTML, comments, indexes, glossary sections, TOC, object indexes, and manifests. | `markdown_inventory.phase.10.json`. |
| P10-05 | Parse/render Markdown | Parse with a CommonMark/GFM-compatible parser or record renderer unavailability. Capture AST instability, renderer warnings, and UTF-8-without-BOM status. | Renderer validation findings. |
| P10-05a | Inspect rendered product visually | Inspect the complete rendered Markdown using the strongest available mechanism: native rendered preview, deterministic HTML plus tiled screenshots, or DOM/accessibility-tree inspection paired with screenshots. Detect visually incoherent code/prose fragmentation, malformed lists/tables, detached captions/headings, and other render-only anomalies; map every candidate back to Markdown line ranges and nearby page markers. Static AST-only inspection is a degraded fallback, not equivalent visual evidence. | `rendered_view_validation.phase.10.json` + internal `work/` screenshots/captures when persisted + visual candidate findings. |
| P10-05b | Emit confrontation plan | Serialize every source-dependent candidate, including rendered-view visual findings, into a confrontation plan before PDF inspection or repair. | `confrontation_plan.phase.10.json`. |
| P10-06 | Build or validate page-label map | If PDF is available, map PDF leaf index to visible printed label, PDF metadata label when available, blank-page status, first content block, Markdown marker, and anchor ID. | `page_label_map.phase.10.json`. |
| P10-07 | Validate page-marker sequence | Verify one marker per represented source page, proper anchor adjacency, no duplicate labels unless source-proven, and no markers inside forbidden blocks. | Page-marker findings. |
| P10-08 | Detect hard-wrap and paragraph residue | Scan prose zones for suspicious line breaks, hanging fragments, hyphenated line endings, and paragraph splits around page markers. | Paragraph candidate list. |
| P10-09 | Detect heading and anchor residue | Find duplicate page-crossing headings, heading text repeated as body text, missing anchors, non-deterministic anchors, duplicate anchors, skipped heading levels, and renderer-derived-anchor dependence. | Heading/anchor findings. |
| P10-10 | Detect list and bullet residue | Find bullet glyph substitutions, `o` residue, collapsed inline lists, malformed nested lists, accidental code blocks from indentation, and invalid numbered-list continuations. | List findings. |
| P10-11 | Detect table defects | Inventory every table and table-like region; verify row/column counts, caption placement, headers, merged-cell expansion, multi-page continuations, and table-vs-figure classification. | Table findings. |
| P10-12 | Detect formula and code corruption | Verify formulas and code blocks were not modified by cleanup residue, page markers, line wraps, or Markdown fences. Correlate static fence structure with rendered-view evidence to detect one source listing fragmented into multiple tiny code blocks or prose/code interleaving. | Formula/code findings. |
| P10-13 | Detect source index drift | If a source index exists, compare source terms, subterms, nesting, page labels, ranges, and links. Detect generated substitutes and layout-only HTML. | Source-index findings. |
| P10-14 | Detect glossary and appendix drift | If an explicit source glossary or appendix glossary exists, compare entries, terms, definitions, indentation, examples, formulas, and links. | Glossary findings. |
| P10-15 | Detect page-reference link defects | Classify candidate parenthetical, comma-separated, range, suffix, Roman, appendix, catalog, index, and glossary page references. Link only source-proven page labels. | Page-reference findings. |
| P10-16 | Validate assets and diagrams | Check every image path, diagram path, YAML/code companion path when applicable, product-relative location, file existence, and manifest entry. | Asset findings. |
| P10-17 | Validate generated metadata boundaries | Detect visible breadcrumbs, visible retrieval metadata, leaked phase notes, `work/` paths, processing-report fragments, or prompt text inside book content. | Generated-metadata findings. |
| P10-18 | Validate security and sanitization | Scan for active HTML, event handlers, JavaScript/data URIs, hidden CSS, raw executable payloads, prompt-injection surfaces, and zero-width obfuscation. | Security findings. |
| P10-19 | Confront source-dependent candidates | For each candidate requiring source evidence, including every suspicious rendered code/prose boundary, inspect PDF page/crop/text/OCR/table evidence and record proof or blocker. For visual/layout-sensitive candidates, use a rendered PDF page/crop or equivalent visual PDF view when available; extracted text alone is insufficient to prove boundaries. The PDF decides the actual source object type and boundary. | Evidence ledger. |
| P10-20 | Apply only evidence-bound repairs | Modify final Markdown only for confirmed repairable findings using the transactional rollback protocol. For code-listing fragmentation, reconstruct the minimum source-proven fence boundaries and keep page markers outside code. Record exact before/after spans, hashes, and reason. | Corrected Markdown + repair manifest. |
| P10-21 | Revalidate repaired product | Re-run structural inventory, renderer parse, full/affected rendered-view inspection, links, anchors, page labels, tables in scope, assets, encoding, and sanitization. Re-render every modified rendering-sensitive region and confront the post-repair render against the PDF before resolution. | Canonical `validation_findings.phase.10.md` + structured `p10_findings.phase.10.json` + updated rendered-view evidence. |
| P10-22 | Verify idempotence | Run no-write detector and validation pass after candidate success; confirm no new confirmed repairable findings are introduced by P10 output. | Idempotence validation record. |
| P10-23 | Update product manifests and hashes | Update book manifest, artifact manifest, diagram index, page label map, hashes, and package metadata after any product change. | Updated manifests. |
| P10-24 | Produce final reports | Emit cleanup findings, canonical Markdown validation findings, structured P10 findings dataset, repair manifest, residual risk, QA checklist, regression report, and final status. | P10 report package. |

No task may be marked `DONE` until its required output exists or it is
explicitly `not_applicable` with a concise rationale.


---

### 3. P10 reporting and terminal handoff

The LLM must emit the P10 artifacts named by the phase module, including the
processing report, execution ledger, canonical Markdown validation findings, structured
P10 findings dataset, QA checklist, repair manifest, residual-risk report, and artifact
manifest.

The P10 handoff front matter MUST set:

~~~yaml
phase_executed: P10
phase_status: complete | partial | blocked | failed
next_phase: null
~~~

A successful P10 artifact manifest uses a terminal action such as
MANUAL_REVIEW; it MUST NOT use CONTINUE_TO_NEXT_PHASE. A blocked or failed
run uses the existing retry, escalation, manual-review, or segmentation action
appropriate to the recorded condition.

After every repair batch, P10 MUST revalidate Markdown structure, rendered-view
visual coherence, links, assets, sanitization, page markers, manifests, and hashes.
Every rendering-sensitive repair MUST be re-rendered and compared again with the
source PDF. A candidate success requires complete rendered-view coverage and the
no-write idempotence pass to produce zero new confirmed repairable findings.
