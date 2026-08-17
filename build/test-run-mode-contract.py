#!/usr/bin/env python3
"""Regression tests for the RUN_MANIFEST mode surface in 0.1.0-dev."""
from __future__ import annotations

import copy
import json
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = json.loads((ROOT / "schemas/run_manifest.schema.json").read_text())
BASE = yaml.safe_load((ROOT / "examples/RUN_MANIFEST.phase.01.yaml").read_text())
VALIDATOR = Draft202012Validator(SCHEMA)


def accepted(mode: str) -> bool:
    doc = copy.deepcopy(BASE)
    doc["mode"] = mode
    return not list(VALIDATOR.iter_errors(doc))


def main() -> None:
    cases = {"execute": True, "validate": False, "block-only": False}
    for mode, expected in cases.items():
        actual = accepted(mode)
        if actual != expected:
            raise AssertionError(f"mode={mode!r}: accepted={actual}, expected={expected}")
        print(f"PASS {'accepted' if expected else 'rejected'}: mode={mode}")
    print("OK: RUN_MANIFEST mode contract is execute-only for 0.1.0-dev.")


if __name__ == "__main__":
    main()
