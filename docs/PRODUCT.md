# Product Identity

Name: PDF-to-Markdown Semantic Reconstruction Specification  
Status: Development / Unstable  
Project Version Source: `VERSION`  
Versioning Policy: `docs/VERSIONING.md`  
Distribution Class: Runtime Specification  
Primary Artifact: `runtime/master-prompt.md`  
Runtime Companion: current `RUN_MANIFEST.phase.##.yaml` only  
Build Script: `build/build-master-prompt.sh`  
Normative Source Modules: `modules/`, `phases/`, `execution-ledgers/`, `appendices/`  
Maintenance Validation Surface: `schemas/`, `examples/`  

Visual Asset and Diagram Contract: every detected visual object is classified before routing. Non-diagram images are never eligible for semantic YAML or diagram code. `diagram_policy.processing_mode` controls whether diagram-like objects use `semantic_and_code`, `png_only`, or `disabled`; P5/P6 may run by diagram ID or diagram batch.

Terminal Cleanup Contract: P9 emits a P10 manifest for successful or partial delivery candidates. P10 performs evidence-bound final Markdown conformance, residue investigation, renderer/link/package validation, and terminal reporting without reopening prior reconstruction phases.

Semantic Discovery Front Matter Contract: the final Markdown product begins with a compact YAML discovery surface for LLM agents. The public front matter uses `title`, `description`, `topics`, `use_when`, and conditionally `not_for` only. Its purpose is first-pass relevance routing before body retrieval. Conversion state, hashes, IDs, versions, navigation implementation details, visual/diagram policy, QA state, and other pipeline metadata remain in manifests/reports rather than the final Markdown front matter.

## Diagram semantic YAML

Diagram reconstruction uses the canonical project version from `VERSION`; it has no independent schema release number. The semantic-model contract separates evidence, logical model, visual view, rendering targets, traceability, validation, and compatibility. Maintain the schema at `schemas/diagram_semantic_model.schema.json`; maintain profile metadata at `schemas/diagram_profile_registry.yaml`.
