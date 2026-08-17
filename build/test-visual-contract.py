#!/usr/bin/env python3
"""Regression tests for visual-asset and diagram-extraction contracts."""
from __future__ import annotations

import copy
import json
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
VIS_SCHEMA = json.loads((ROOT / "schemas/visual_asset_inventory.schema.json").read_text())
DIAG_SCHEMA = json.loads((ROOT / "schemas/diagram_extraction_inventory.schema.json").read_text())
VIS_BASE = json.loads((ROOT / "examples/visual_asset_inventory.phase.01.json").read_text())
DIAG_BASE = json.loads((ROOT / "examples/diagram_extraction_inventory.phase.01.json").read_text())
VIS = Draft202012Validator(VIS_SCHEMA)
DIAG = Draft202012Validator(DIAG_SCHEMA)


def ok(validator, doc):
    return not list(validator.iter_errors(doc))


def expect(name, validator, doc, expected):
    actual = ok(validator, doc)
    if actual != expected:
        errors = [e.message for e in validator.iter_errors(doc)]
        raise AssertionError(f"{name}: valid={actual}, expected={expected}; errors={errors}")
    print(f"PASS {'valid' if expected else 'rejected'}: {name}")


def main():
    expect("official visual inventory example", VIS, VIS_BASE, True)

    photo_semantic = copy.deepcopy(VIS_BASE)
    photo_semantic["visual_assets"][0].update(
        semantic_processing_eligible=True, extraction_action="semantic_and_code"
    )
    expect("photograph plus semantic_and_code", VIS, photo_semantic, False)

    noneligible_semantic = copy.deepcopy(VIS_BASE)
    noneligible_semantic["visual_assets"][0].update(
        visual_class="diagram", semantic_processing_eligible=False, extraction_action="semantic_and_code"
    )
    expect("non-eligible object plus semantic_and_code", VIS, noneligible_semantic, False)

    missing_png_asset = copy.deepcopy(VIS_BASE)
    missing_png_asset["visual_assets"][0]["asset_path"] = None
    expect("PNG action without canonical asset_path", VIS, missing_png_asset, False)

    expect("diagram inventory linked by visual_id with empty notation list", DIAG, DIAG_BASE, True)

    missing_visual_id = copy.deepcopy(DIAG_BASE)
    del missing_visual_id["diagrams"][0]["visual_id"]
    expect("diagram inventory without visual_id", DIAG, missing_visual_id, False)

    print("OK: visual subsystem contracts are internally consistent.")


if __name__ == "__main__":
    main()
