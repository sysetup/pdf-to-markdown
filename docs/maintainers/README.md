# Maintainers Surface

This subtree is informative and maintainer-facing. It is not part of the normative runtime specification for phase execution.

- `governance/` contains prompt maintenance, regression, promotion, and release-discipline guidance.
- `regression/` contains focused manual regression cases for policy-sensitive behavior.

Use these materials for maintenance, evolution, and verification planning, not as direct runtime control inputs.

## Public Standards Baseline

Maintainers should align package maintenance, review, and release decisions with these recognized public standards where applicable:

- ISO/IEC/IEEE 12207: software life-cycle processes, change control, configuration management, verification, validation, and maintenance discipline.
- ISO/IEC/IEEE 29148: requirements quality, traceability, validation, and requirements change control.
- ISO/IEC/IEEE 42010: architecture description consistency, stakeholders, concerns, viewpoints, and architecture decision traceability.
- ISO/IEC/IEEE 24765: consistent systems and software engineering terminology.
- IEEE 730: software quality assurance planning, evidence, review, audit, and nonconformance handling.
- NIST SP 800-218 and 800-218A: Secure Software Development Framework practices for secure-by-design changes, verification, provenance, and DevSecOps controls.
- OWASP SAMM, OWASP ASVS, OWASP SCVS, and OWASP Top 10: application security maturity, verification expectations, component risk, and common security failure classes when web, API, or software-component concerns are in scope.
- MITRE CWE and CWE Top 25: weakness classification for code, schema, script, and automation defects when a defect maps to an implementation weakness.
- SLSA, SPDX, and CycloneDX: supply-chain provenance, dependency transparency, artifact integrity, and release evidence when dependency or build artifacts are introduced.
- NIST AI RMF and NIST Generative AI Profile: AI-system risk framing, documentation, evaluation, and governance when prompt behavior, model use, or AI-assisted processing changes materially.

These standards do not replace project-specific instructions, but they are the reference baseline for deciding whether maintenance work is complete, traceable, verifiable, and reviewable.