#!/usr/bin/env python3
"""Negative/positive contract tests for RUN_MANIFEST filesystem paths."""
from __future__ import annotations

import copy
import importlib.util
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = json.loads((ROOT / "schemas/run_manifest.schema.json").read_text())
BASE = yaml.safe_load((ROOT / "examples/RUN_MANIFEST.phase.01.yaml").read_text())
P10_BASE = yaml.safe_load((ROOT / "examples/RUN_MANIFEST.phase.10.yaml").read_text())

spec = importlib.util.spec_from_file_location("path_contract", ROOT / "build/validate-path-contract.py")
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)

validator = Draft202012Validator(SCHEMA)


def schema_ok(doc):
    return not list(validator.iter_errors(doc))


def semantic_ok(doc):
    errors, _ = module.validate(doc, ROOT)
    return not errors


def run(name, mutate, expect_schema, expect_semantic, *, base=BASE):
    doc = copy.deepcopy(base)
    mutate(doc)
    actual_schema = schema_ok(doc)
    actual_semantic = semantic_ok(doc) if actual_schema else False
    if actual_schema != expect_schema or (actual_schema and actual_semantic != expect_semantic):
        raise AssertionError(
            f"{name}: schema={actual_schema} semantic={actual_semantic}; "
            f"expected schema={expect_schema} semantic={expect_semantic}"
        )
    print(f"PASS: {name}")


def main():
    run(
        "workspace-relative roots",
        lambda d: None,
        True,
        True,
    )
    run(
        "external relative roots and input with arbitrary dist root name",
        lambda d: (
            d["inputs"].update(pdf_path="../external-input/book.pdf"),
            d["product_output"].update(
                work_root="../external-work/book-alpha/",
                dist_root="../external-dist/release-slot-17/",
                final_markdown_path="../external-dist/release-slot-17/book-alpha.md",
                assets_dir="../external-dist/release-slot-17/assets/",
            ),
        ),
        True,
        True,
    )
    run(
        "absolute external roots and input",
        lambda d: (
            d["inputs"].update(pdf_path="/opt/source/book.pdf"),
            d["product_output"].update(
                work_root="/var/tmp/pdf-to-markdown/book-alpha/",
                dist_root="/srv/releases/book-alpha/",
                final_markdown_path="/srv/releases/book-alpha/book-alpha.md",
                assets_dir="/srv/releases/book-alpha/assets/",
            ),
        ),
        True,
        True,
    )
    run(
        "source basename may differ from canonical book id",
        lambda d: d["inputs"].update(source_basename="source-scan-v2"),
        True,
        True,
    )
    run(
        "final Markdown basename must match book id",
        lambda d: d["product_output"].update(final_markdown_path="./dist/book-alpha/beta.md"),
        True,
        False,
    )
    run(
        "assets directory must be dist_root assets child exactly",
        lambda d: d["product_output"].update(assets_dir="./dist/book-alpha/static-assets/"),
        True,
        False,
    )
    run(
        "P10 input Markdown matches final product",
        lambda d: None,
        True,
        True,
        base=P10_BASE,
    )
    run(
        "P10 input Markdown differs from final product",
        lambda d: d["inputs"].update(markdown_path="./dist/book-alpha/other.md"),
        True,
        False,
        base=P10_BASE,
    )
    run(
        "source_basename traversal",
        lambda d: d["inputs"].update(source_basename="../../escape"),
        False,
        False,
    )
    run(
        "final Markdown escapes declared dist root",
        lambda d: d["product_output"].update(final_markdown_path="../outside/book-alpha.md"),
        True,
        False,
    )
    run(
        "assets directory escapes declared dist root",
        lambda d: d["product_output"].update(assets_dir="../outside/assets/"),
        True,
        False,
    )
    run(
        "work and dist roots collapse to same path",
        lambda d: d["product_output"].update(dist_root="./work/", final_markdown_path="./work/book-alpha.md", assets_dir="./work/assets/"),
        True,
        False,
    )
    run(
        "dist root nested inside work root",
        lambda d: d["product_output"].update(
            work_root="./state/",
            dist_root="./state/release/",
            final_markdown_path="./state/release/book-alpha.md",
            assets_dir="./state/release/assets/",
        ),
        True,
        False,
    )
    run(
        "final Markdown placed inside assets directory",
        lambda d: d["product_output"].update(final_markdown_path="./dist/book-alpha/assets/book-alpha.md"),
        True,
        False,
    )
    run(
        "custom asset pattern traversal",
        lambda d: d["diagram_policy"].update(artifact_dir_pattern="assets/diagrams/../../outside/"),
        False,
        False,
    )
    run(
        "custom asset pattern safe subtree",
        lambda d: d["diagram_policy"].update(artifact_dir_pattern="assets/diagrams/custom/{source_label_slug}/"),
        True,
        True,
    )
    print("OK: filesystem path contract positive and negative tests passed.")


if __name__ == "__main__":
    main()
