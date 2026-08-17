#!/usr/bin/env python3
"""Verify PDF_HASH_MISMATCH is legal in schemas and the normative runtime blocker list."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CODE = "PDF_HASH_MISMATCH"


def enums_with_missing_input(node):
    found = []
    if isinstance(node, dict):
        enum = node.get("enum")
        if isinstance(enum, list) and "MISSING_INPUT" in enum:
            found.append(enum)
        for value in node.values():
            found.extend(enums_with_missing_input(value))
    elif isinstance(node, list):
        for value in node:
            found.extend(enums_with_missing_input(value))
    return found


def main() -> None:
    for rel in ("schemas/blocking_state.schema.json", "schemas/processing_report_header.schema.json"):
        doc = json.loads((ROOT / rel).read_text())
        enums = enums_with_missing_input(doc)
        if not enums or not all(CODE in enum for enum in enums):
            raise AssertionError(f"{rel}: {CODE} missing from blocker enum")
        print(f"PASS schema blocker code: {rel}")

    text = (ROOT / "modules/30-capabilities-state-and-preflight.md").read_text()
    marker = "### 5.2.1 Blocker codes"
    start = text.index(marker)
    end = text.index("### 5.2.2 Next-action codes", start)
    section = text[start:end]
    if CODE not in section:
        raise AssertionError(f"runtime normative blocker list omits {CODE}")
    print("PASS runtime blocker list: PDF_HASH_MISMATCH")
    print("OK: PDF_HASH_MISMATCH is legal end-to-end.")


if __name__ == "__main__":
    main()
