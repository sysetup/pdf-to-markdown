#!/usr/bin/env python3
"""Regression tests for the single project-version contract."""
from __future__ import annotations

import copy
import json
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, ValidationError

ROOT = Path(__file__).resolve().parent.parent
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()


def load_json(rel: str):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def load_yaml(rel: str):
    return yaml.safe_load((ROOT / rel).read_text(encoding="utf-8"))


def assert_valid(schema, instance, label: str):
    Draft202012Validator(schema).validate(instance)
    print(f"PASS valid: {label}")


def assert_rejected(schema, instance, label: str):
    try:
        Draft202012Validator(schema).validate(instance)
    except ValidationError:
        print(f"PASS rejected: {label}")
        return
    raise AssertionError(f"expected rejection: {label}")


def main() -> int:
    run_schema = load_json("schemas/run_manifest.schema.json")
    semantic_schema = load_json("schemas/diagram_semantic_model.schema.json")
    profile_schema = load_json("schemas/diagram_profile_registry.schema.json")

    Draft202012Validator.check_schema(run_schema)
    Draft202012Validator.check_schema(semantic_schema)
    Draft202012Validator.check_schema(profile_schema)
    print("PASS schemas: project-versioned schemas are valid Draft 2020-12")

    for rel in (
        "runtime/RUN_MANIFEST.phase.01.yaml",
        "examples/RUN_MANIFEST.phase.01.yaml",
        "examples/RUN_MANIFEST.phase.01.external-paths.yaml",
        "examples/RUN_MANIFEST.phase.01.segmented.yaml",
        "examples/RUN_MANIFEST.phase.05.yaml",
        "examples/RUN_MANIFEST.phase.10.yaml",
    ):
        instance = load_yaml(rel)
        assert instance["project_version"] == VERSION, f"{rel}: version drift"
        assert_valid(run_schema, instance, rel)

    wrong_manifest = copy.deepcopy(load_yaml("examples/RUN_MANIFEST.phase.01.yaml"))
    wrong_manifest["project_version"] = "99.0.0"
    assert_rejected(run_schema, wrong_manifest, "RUN_MANIFEST with foreign project version")

    semantic = load_yaml("examples/diagram_semantic_model.uml_class.yaml")
    assert semantic["project_version"] == VERSION
    assert_valid(semantic_schema, semantic, "diagram semantic model")
    wrong_semantic = copy.deepcopy(semantic)
    wrong_semantic["project_version"] = "2.0"
    assert_rejected(semantic_schema, wrong_semantic, "diagram model with independent schema version")

    profile = load_yaml("schemas/diagram_profile_registry.yaml")
    assert profile["project_version"] == VERSION
    assert_valid(profile_schema, profile, "diagram profile registry")
    wrong_profile = copy.deepcopy(profile)
    wrong_profile["project_version"] = "1.0"
    assert_rejected(profile_schema, wrong_profile, "profile registry with independent schema version")

    print(f"OK: single project version contract enforced at {VERSION}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
