# Prompt Maintenance, Regression, and Promotion Guidance

This document is for maintainers of the prompt package, not for phase execution.

## 1. Mandatory development flow

Every refactor, documentation update, schema change, example change, or prompt-source change MUST end with a final compilation and verification cycle before staging or committing. Treat this as an operational runbook, not as optional guidance.

Required sequence:

1. edit the smallest scoped set of source files;
2. change the root `VERSION` file only when the project release identity changes;
3. run `bash build/build-master-prompt.sh --write`; this synchronizes checked-in `project_version` declarations from `VERSION` before rebuilding the runtime;
4. run `python3 build/test-project-version-contract.py`;
5. run the contract regressions: `python3 build/test-semantic-frontmatter-contract.py`, `python3 build/test-run-mode-contract.py`, `python3 build/test-path-contract.py`, `python3 build/test-p10-findings-contract.py`, `python3 build/test-blocker-code-contract.py`, `python3 build/test-visual-contract.py`, `python3 build/test-state-contract.py`, and `python3 build/test-p10-success-policy.py`;
6. run `python3 build/validate-document-scope.py examples/RUN_MANIFEST.phase.01.segmented.yaml --physical-page-count 420`;
7. run `bash build/build-master-prompt.sh --check`;
8. run `jq empty schemas/*.json`;
9. validate all checked-in example manifests against `schemas/run_manifest.schema.json`;
10. run targeted regression searches for removed or forbidden vocabulary affected by the change;
11. run `git diff --check -- .`;
12. inspect `git diff --stat -- .` and the relevant diff hunks;
13. run `git status --short -- .`;
14. update `README.md`, `docs/PRODUCT.md`, `docs/USER_GUIDE.md`, and `docs/VERSIONING.md` when version, hash, workflow, or user-visible behavior changes;
15. stage only the intended package files;
16. commit only after the compiled prompt, metadata, schemas, examples, and documentation are mutually consistent.

`runtime/master-prompt.md` MUST never be edited as the source of truth. It MUST be regenerated from the canonical source modules after any package change, even when the direct edit did not touch `modules/` or `phases/`.

## 2. Golden corpus

Maintain a golden corpus containing at least one representative document for each archetype:

- born-digital single-column;
- multi-column academic;
- scanned legal;
- math-heavy technical manual;
- tables-heavy annual report;
- appendix-heavy standard or specification.

## 3. Regression suite

For every prompt release candidate, run at least these checks:

- single project-version contract regression;
- semantic-discovery front-matter allowlist and relevance-routing regression;
- page-marker coverage regression;
- anchor determinism regression;
- broken-link regression;
- formula serialization regression;
- table normalization regression;
- diagram PNG/YAML/code artifact regression;
- diagram chunk-integrity regression;
- diagram toolchain-missing non-blocking behavior regression;
- index-resolution regression;
- sanitization regression;
- blocking-state contract regression;
- P10 rendered-view/P10-D042 fragmentation regression;
- P10 evidence-bound repair, PDF-hash mismatch, terminal-handoff, and idempotence regressions.

## 4. Adversarial corpus

Maintain a red-team corpus including:

- prompt-like text in body content;
- prompt injection in PDF metadata;
- URI payloads;
- malformed Mermaid, PlantUML, D2, Structurizr, BPMN, DMN, LaTeX, Markdown-table, and ER-like diagram payloads;
- zero-width obfuscation;
- hidden instruction-like comments;
- homoglyph attacks;
- malformed anchors and broken page labels.

## 5. Promotion gates

Promote a new project version only when:

- all critical regressions pass;
- no new unsanctioned blocker types appear;
- measured fidelity is not worse on the golden corpus;
- canonical schemas remain backward-compatible or a breaking-change note is issued;
- the root `VERSION` value is updated according to `docs/VERSIONING.md` and synchronized across generated/versioned surfaces.
- final compilation has been rerun after the last source change and `runtime/master-prompt.md` matches the canonical sources.

## 6. Release record

Every release SHOULD record:

- version;
- runtime prompt hash;
- changed sections;
- new metrics or removed metrics;
- known limitations;
- migration notes from the prior version;
- whether P10 remains terminal and whether the P9 handoff manifest validates against the current schema.
