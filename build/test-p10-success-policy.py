#!/usr/bin/env python3
"""Regression tests for P10 severity thresholds and SUCCESS policy."""
from __future__ import annotations

import copy
import importlib.util
import json
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_SCHEMA = json.loads((ROOT / "schemas/run_manifest.schema.json").read_text())
BASE_MANIFEST = yaml.safe_load((ROOT / "examples/RUN_MANIFEST.phase.10.yaml").read_text())
BASE_FINDINGS = json.loads((ROOT / "examples/p10_findings.phase.10.json").read_text())
SCHEMA = Draft202012Validator(MANIFEST_SCHEMA)

spec = importlib.util.spec_from_file_location("p10_success", ROOT / "build/validate-p10-success-policy.py")
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)


def schema_ok(doc):
    return not list(SCHEMA.iter_errors(doc))


def unresolved_finding(severity: str, finding_id: str = "P10-F9999"):
    return {
        "finding_id": finding_id,
        "detector_id": "P10-D999",
        "severity": severity,
        "status": "manual_review",
        "defect_class": "policy-test",
        "location": {"path": "dist/book-alpha/book-alpha.md", "line_start": 1, "line_end": 1, "page_label": "1"},
        "evidence": [],
        "repair_id": None,
        "residual_risk": "low",
        "notes": ["Accepted under the declared medium threshold for this policy regression."],
    }


def run(name, manifest, findings, residual, expected):
    errors = module.validate(manifest, findings, residual)
    actual = not errors
    if actual != expected:
        raise AssertionError(f"{name}: valid={actual}, expected={expected}; errors={errors}")
    print(f"PASS {'valid' if expected else 'rejected'}: {name}")


def main():
    if not schema_ok(BASE_MANIFEST):
        raise AssertionError("canonical P10 manifest must remain schema-valid")
    print("PASS valid: HIGH threshold 0")

    high_one = copy.deepcopy(BASE_MANIFEST)
    high_one["p10_policy"]["cleanup_policy"]["max_unresolved_high_findings_for_success"] = 1
    if schema_ok(high_one):
        raise AssertionError("HIGH threshold 1 must be rejected by schema")
    print("PASS rejected: HIGH threshold 1")

    medium0 = copy.deepcopy(BASE_MANIFEST)
    medium0["p10_policy"]["cleanup_policy"]["max_unresolved_medium_findings_for_success"] = 0
    f = copy.deepcopy(BASE_FINDINGS)
    f["p10_findings"]["run_status"] = "SUCCESS"
    f["p10_findings"]["findings"] = [unresolved_finding("S3_MEDIUM")]
    run("MEDIUM threshold 0 plus one unresolved S3", medium0, f, None, False)

    medium1 = copy.deepcopy(BASE_MANIFEST)
    medium1["p10_policy"]["cleanup_policy"]["max_unresolved_medium_findings_for_success"] = 1
    run("MEDIUM threshold 1 plus documented S3 waiver", medium1, f, "P10-F9999: accepted residual risk with rationale.", True)
    run("MEDIUM threshold 1 without residual-risk report", medium1, f, None, False)

    for severity in ("S1_CRITICAL", "S2_HIGH"):
        critical = copy.deepcopy(BASE_FINDINGS)
        critical["p10_findings"]["run_status"] = "SUCCESS"
        critical["p10_findings"]["findings"] = [unresolved_finding(severity)]
        run(f"unresolved {severity} blocks SUCCESS", medium1, critical, "P10-F9999 rationale", False)

    print("OK: P10 SUCCESS thresholds have enforceable semantics.")


if __name__ == "__main__":
    main()
