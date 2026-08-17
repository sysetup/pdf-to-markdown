#!/usr/bin/env python3
"""Validate P10 SUCCESS severity thresholds against a RUN_MANIFEST and findings dataset."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

import yaml

UNRESOLVED_STATUSES = {"candidate", "confirmed", "blocked", "manual_review"}


def load(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    data = json.loads(text) if path.suffix.lower() == ".json" else yaml.safe_load(text)
    if not isinstance(data, dict):
        raise ValueError("document root must be an object")
    return data


def validate(manifest: dict[str, Any], dataset: dict[str, Any], residual_risk_text: str | None = None) -> list[str]:
    errors: list[str] = []
    try:
        cleanup = manifest["p10_policy"]["cleanup_policy"]
        p10 = dataset["p10_findings"]
        findings = p10["findings"]
    except (KeyError, TypeError) as exc:
        return [f"missing P10 policy/findings structure: {exc}"]

    high_max = cleanup.get("max_unresolved_high_findings_for_success")
    medium_max = cleanup.get("max_unresolved_medium_findings_for_success")
    if high_max != 0:
        errors.append("max_unresolved_high_findings_for_success must be exactly 0")
    if not isinstance(medium_max, int) or medium_max < 0:
        errors.append("max_unresolved_medium_findings_for_success must be an integer >= 0")
        return errors

    unresolved = [f for f in findings if isinstance(f, dict) and f.get("status") in UNRESOLVED_STATUSES]
    critical = [f for f in unresolved if f.get("severity") == "S1_CRITICAL"]
    high = [f for f in unresolved if f.get("severity") == "S2_HIGH"]
    medium = [f for f in unresolved if f.get("severity") == "S3_MEDIUM"]

    if p10.get("run_status") == "SUCCESS":
        if critical:
            errors.append("SUCCESS forbidden while unresolved S1_CRITICAL findings remain")
        if high:
            errors.append("SUCCESS forbidden while unresolved S2_HIGH findings remain")
        if len(medium) > medium_max:
            errors.append(
                f"SUCCESS forbidden: unresolved S3_MEDIUM count {len(medium)} exceeds threshold {medium_max}"
            )
        elif medium:
            if not residual_risk_text or not residual_risk_text.strip():
                errors.append("SUCCESS with unresolved S3_MEDIUM requires a residual-risk waiver/rationale report")
            for finding in medium:
                finding_id = finding.get("finding_id")
                if finding.get("residual_risk") in {None, "none"}:
                    errors.append(f"{finding_id}: waived S3_MEDIUM must declare non-none residual_risk")
                notes = finding.get("notes")
                if not isinstance(notes, list) or not any(isinstance(n, str) and n.strip() for n in notes):
                    errors.append(f"{finding_id}: waived S3_MEDIUM must include rationale in notes")
                if residual_risk_text is not None and isinstance(finding_id, str) and finding_id not in residual_risk_text:
                    errors.append(f"{finding_id}: residual-risk report must reference every waived S3_MEDIUM finding")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("findings", type=Path)
    parser.add_argument("--residual-risk-report", type=Path)
    args = parser.parse_args()
    try:
        manifest = load(args.manifest.resolve(strict=True))
        findings = load(args.findings.resolve(strict=True))
        residual = args.residual_risk_report.resolve(strict=True).read_text(encoding="utf-8") if args.residual_risk_report else None
    except (OSError, ValueError, json.JSONDecodeError, yaml.YAMLError) as exc:
        print(f"INVALID_P10_POLICY_INPUT: {exc}", file=sys.stderr)
        return 2
    errors = validate(manifest, findings, residual)
    if errors:
        for error in errors:
            print(f"INVALID_P10_SUCCESS_POLICY: {error}", file=sys.stderr)
        return 1
    print("OK: P10 SUCCESS severity policy is satisfied.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
