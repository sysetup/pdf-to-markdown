#!/usr/bin/env python3
"""Validate cross-field outcome and phase-transition semantics for state-bearing artifacts.

Schemas validate local field shapes. This validator rejects semantically impossible
status/action/next-phase combinations without introducing a new status vocabulary.
It accepts JSON, YAML, or Markdown files with YAML front matter.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError as exc:  # pragma: no cover
    raise SystemExit("PyYAML is required to validate YAML/front-matter state artifacts") from exc

PHASES = [f"P{i}" for i in range(1, 11)]
STATUS_MAP = {
    "SUCCESS": "SUCCESS",
    "PARTIAL": "PARTIAL",
    "BLOCKED": "BLOCKED",
    "FAILED": "FAILED",
    "complete": "SUCCESS",
    "partial": "PARTIAL",
    "blocked": "BLOCKED",
    "failed": "FAILED",
    "pass": "SUCCESS",
}


def load_document(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    suffix = path.suffix.lower()
    if suffix == ".json":
        data = json.loads(text)
    elif suffix in {".yaml", ".yml"}:
        data = yaml.safe_load(text)
    elif suffix == ".md":
        lines = text.splitlines()
        if not lines or lines[0].strip() != "---":
            raise ValueError("Markdown artifact has no YAML front matter")
        try:
            end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
        except StopIteration as exc:
            raise ValueError("Markdown YAML front matter is not closed") from exc
        data = yaml.safe_load("\n".join(lines[1:end]))
    else:
        raise ValueError("supported inputs are .json, .yaml, .yml, or .md with YAML front matter")
    if not isinstance(data, dict):
        raise ValueError("artifact root/header must be an object")
    return data


def canonical_status(doc: dict[str, Any]) -> str | None:
    values = []
    for field in ("run_status", "phase_status", "overall_status"):
        if field in doc:
            values.append((field, doc[field]))
    if not values:
        return None
    mapped = []
    for field, value in values:
        state = STATUS_MAP.get(value)
        if state is None:
            return None
        mapped.append((field, state))
    first = mapped[0][1]
    if any(state != first for _, state in mapped[1:]):
        return "__CONFLICT__"
    return first


def phase_of(doc: dict[str, Any]) -> str | None:
    phase = doc.get("phase", doc.get("phase_executed"))
    return phase if isinstance(phase, str) else None


def validate(doc: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    status = canonical_status(doc)
    phase = phase_of(doc)
    next_action = doc.get("next_action")
    next_phase = doc.get("next_phase")

    if status == "__CONFLICT__":
        errors.append("status fields map to conflicting canonical outcomes")
        return errors

    blocker_active = doc.get("block_reason") is not None
    blocking_issues = doc.get("blocking_issues")
    if isinstance(blocking_issues, int) and blocking_issues > 0:
        blocker_active = True

    if status == "SUCCESS":
        if next_action in {"RETRY", "STOP"}:
            errors.append(f"SUCCESS/complete/pass cannot use next_action {next_action}")
        if blocker_active:
            errors.append("SUCCESS/complete/pass cannot carry an active blocker")

    if status in {"BLOCKED", "FAILED"}:
        if next_action == "CONTINUE_TO_NEXT_PHASE":
            errors.append(f"{status} cannot use CONTINUE_TO_NEXT_PHASE")
        if next_phase is not None:
            errors.append(f"{status} must have next_phase: null")

    if phase == "P10" and next_phase is not None:
        errors.append("P10 is terminal and must have next_phase: null")

    if status == "SUCCESS" and phase in PHASES[:-1] and "next_phase" in doc:
        expected = PHASES[PHASES.index(phase) + 1]
        if next_phase != expected:
            errors.append(f"{phase} complete/SUCCESS must point to sequential next_phase {expected}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifacts", nargs="+", type=Path)
    args = parser.parse_args()

    failed = False
    for path in args.artifacts:
        try:
            doc = load_document(path.resolve(strict=True))
        except (OSError, ValueError, json.JSONDecodeError, yaml.YAMLError) as exc:
            print(f"INVALID_STATE_ARTIFACT: {path}: {exc}", file=sys.stderr)
            failed = True
            continue
        errors = validate(doc)
        if errors:
            failed = True
            for error in errors:
                print(f"INVALID_STATE_ARTIFACT: {path}: {error}", file=sys.stderr)
        else:
            print(f"OK: {path}: state contract is valid.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
