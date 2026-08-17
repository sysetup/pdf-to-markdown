## 10.9 Phase P9 - Final QA, Sanitization, Packaging, and Handoff

**Objective:** assemble the P10-ready delivery candidate, run final validation and sanitization, and produce a complete handoff to the mandatory terminal cleanup phase.

**Required inputs:** near-final enriched Markdown plus prior findings as available.

**Authorized work:**

- verify page markers, page labels, anchors, TOC integrity, glossary/cross-reference/index coherence, and structural-object identifiers;
- transform the P1-P8 work skeleton into the Section 9.14.1 public product order before promotion;
- run mandatory output sanitization;
- run public-product residue eradication so no visible phase, report, manifest, placeholder, or extraction-process commentary remains in the final Markdown;
- validate diagram package completeness, evidence-bundle status, capture-lock status, observation status, PNG reference integrity, YAML semantic-model status, diagram code self-check status, and artifact hashes when available;
- run final self-verification and fidelity scoring when computable;
- promote validated product-facing Markdown and assets into `dist/{{BOOK_BASE}}/`;
- produce the final book manifest and diagram index under `dist/{{BOOK_BASE}}/manifests/`;
- assemble the final package and handoff artifacts;
- perform only incidental corrections within scope.

**Primary outputs:**

- final Markdown product at `dist/{{BOOK_BASE}}/{{BOOK_BASE}}.md`;
- final visual assets and diagram packages under type-specific `dist/{{BOOK_BASE}}/assets/{asset_type}/...` directories;
- final book manifest at `dist/{{BOOK_BASE}}/manifests/{{BOOK_BASE}}.book_manifest.json`;
- final diagram index at `dist/{{BOOK_BASE}}/manifests/{{BOOK_BASE}}.diagram_index.json` when diagrams are present;
- final processing report;
- final validation findings;
- final QA checklist;
- final handoff note;
- final artifact manifest.
- `RUN_MANIFEST.phase.10.yaml` when P9 ends in `SUCCESS` or `PARTIAL`.

**Exit gate:**

- package completeness verified;
- final Markdown begins with the Section 9.14.1.2 semantic-discovery YAML front matter, preserves source-order front matter and body blocks, `<!-- content start -->` and `<!-- content end -->`, source-derived or reconstructed Markdown Index, and the generated Object Index at the end;
- final Markdown contains no visible process residue, including phase labels, report text, manifests, handoff notes, run manifests, execution-ledger status, placeholder reconstruction statements, or extraction commentary;
- no unresolved blocker is hidden;
- sanitization gate passed;
- every detected visual asset and diagram satisfies its selected route: PNG-only assets have product-facing PNG and Markdown image links only, while semantic diagrams have P5 locked crop/evidence bundle, P5 capture lock, observation model, product-facing PNG, YAML, one diagram code artifact with explicit self-check status, Markdown PNG embedding, nearby YAML/code links, and complete Section 9.15 validation evidence;
- product-facing Markdown, YAML, and indexes contain no internal `work/` paths;
- internal links resolve or are explicitly flagged;
- a valid `RUN_MANIFEST.phase.10.yaml` is emitted for `SUCCESS` or `PARTIAL`;
- no `RUN_MANIFEST.phase.11.yaml` or other successor manifest is emitted;
- final `dist/{{BOOK_BASE}}/` package is ready for P10 cleanup.

### P9 final visual asset validation

Final QA MUST validate PNG-only visual assets and PNG-only diagrams without requiring semantic diagram package completeness.

For PNG-only assets, required checks are PNG existence, Markdown image link resolution, caption/alt text when available, page/source reference when available, and absence of YAML/code files or links.

For semantic diagram packages, required checks are PNG, `observations.yaml`, semantic YAML, diagram code, Markdown PNG embedding, nearby YAML/code links, and self-check status.
