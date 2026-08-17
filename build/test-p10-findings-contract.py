#!/usr/bin/env python3
from __future__ import annotations

import copy
import json
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
P10_SCHEMA = json.loads((ROOT / "schemas/p10_findings.schema.json").read_text())
VALIDATION_SCHEMA = json.loads((ROOT / "schemas/validation_findings.schema.json").read_text())
EXAMPLE = json.loads((ROOT / "examples/p10_findings.phase.10.json").read_text())

p10_validator = Draft202012Validator(P10_SCHEMA)
validation_validator = Draft202012Validator(VALIDATION_SCHEMA)


def assert_valid(instance: dict, validator: Draft202012Validator, label: str) -> None:
    errors = sorted(validator.iter_errors(instance), key=lambda e: list(e.path))
    if errors:
        raise AssertionError(f"{label}: expected valid, got: {errors[0].message}")
    print(f"PASS valid: {label}")


def assert_invalid(instance: dict, validator: Draft202012Validator, label: str) -> None:
    errors = list(validator.iter_errors(instance))
    if not errors:
        raise AssertionError(f"{label}: expected invalid")
    print(f"PASS rejected: {label}")


Draft202012Validator.check_schema(P10_SCHEMA)
Draft202012Validator.check_schema(VALIDATION_SCHEMA)
assert_valid(EXAMPLE, p10_validator, "canonical P10 structured findings example")

header = {
    "report_type": "validation_findings",
    "phase": "P10",
    "run_id": "run-p10-example",
    "overall_status": "pass",
    "metrics_evaluated": 1,
    "blocking_metric_count": 0,
}
assert_valid(header, validation_validator, "canonical P10 Markdown front-matter model")

old_root = {"p10_validation_findings": copy.deepcopy(EXAMPLE["p10_findings"])}
assert_invalid(old_root, p10_validator, "legacy p10_validation_findings root key")

old_status = copy.deepcopy(EXAMPLE)
old_status["p10_findings"]["overall_status"] = old_status["p10_findings"].pop("run_status")
assert_invalid(old_status, p10_validator, "legacy overall_status in structured P10 JSON")

lowercase_run_status = copy.deepcopy(EXAMPLE)
lowercase_run_status["p10_findings"]["run_status"] = "pass"
assert_invalid(lowercase_run_status, p10_validator, "artifact-local lowercase status in run_status")

uppercase_validation_status = copy.deepcopy(header)
uppercase_validation_status["overall_status"] = "SUCCESS"
assert_invalid(uppercase_validation_status, validation_validator, "canonical run status in Markdown overall_status")

mapping = {
    "SUCCESS": "pass",
    "PARTIAL": "partial",
    "BLOCKED": "blocked",
    "FAILED": "failed",
}
if mapping[EXAMPLE["p10_findings"]["run_status"]] != header["overall_status"]:
    raise AssertionError("P10 JSON run_status and Markdown overall_status are not equivalent")
print("PASS equivalent: P10 JSON run_status <-> Markdown overall_status")
