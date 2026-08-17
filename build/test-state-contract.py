#!/usr/bin/env python3
"""Positive and negative regression cases for state-transition semantics."""
from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("state_contract", ROOT / "build/validate-state-contract.py")
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)


def run(name, doc, expected):
    errors = module.validate(doc)
    actual = not errors
    if actual != expected:
        raise AssertionError(f"{name}: valid={actual}, expected={expected}; errors={errors}")
    print(f"PASS {'valid' if expected else 'rejected'}: {name}")


def main():
    run("P3 complete to P4", {"phase": "P3", "phase_status": "complete", "next_phase": "P4"}, True)
    run("P10 complete terminal", {"phase": "P10", "phase_status": "complete", "next_phase": None}, True)
    run("blocked terminal state", {"phase": "P4", "phase_status": "blocked", "next_phase": None}, True)

    run("SUCCESS plus RETRY", {"phase": "P3", "run_status": "SUCCESS", "next_action": "RETRY"}, False)
    run("SUCCESS plus active blocker", {"phase": "P3", "phase_status": "complete", "block_reason": "VALIDATION_BLOCKED", "next_phase": "P4"}, False)
    run("BLOCKED plus CONTINUE_TO_NEXT_PHASE", {"phase": "P4", "run_status": "BLOCKED", "next_action": "CONTINUE_TO_NEXT_PHASE"}, False)
    run("FAILED plus CONTINUE_TO_NEXT_PHASE", {"phase": "P4", "run_status": "FAILED", "next_action": "CONTINUE_TO_NEXT_PHASE"}, False)
    run("P10 complete plus next_phase P1", {"phase": "P10", "phase_status": "complete", "next_phase": "P1"}, False)
    run("P4 blocked plus next_phase P5", {"phase": "P4", "phase_status": "blocked", "next_phase": "P5"}, False)
    run("P4 complete skips to P6", {"phase": "P4", "phase_status": "complete", "next_phase": "P6"}, False)
    print("OK: state-transition contract rejects impossible combinations.")


if __name__ == "__main__":
    main()
