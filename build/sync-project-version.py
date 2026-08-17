#!/usr/bin/env python3
"""Synchronize generated/instance version declarations from the root VERSION file."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION_FILE = ROOT / "VERSION"
SEMVER_RE = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-((?:0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*)"
    r"(?:\.(?:0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*))*))?"
    r"(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?$"
)

VERSIONED_SCHEMAS = (
    "artifact_manifest.schema.json",
    "diagram_capture_lock.schema.json",
    "diagram_evidence_bundle.schema.json",
    "diagram_extraction_inventory.schema.json",
    "diagram_observation_model.schema.json",
    "diagram_profile_registry.schema.json",
    "diagram_semantic_model.schema.json",
    "processing_report_header.schema.json",
    "run_manifest.schema.json",
    "visual_asset_inventory.schema.json",
)

VERSIONED_YAML = (
    "schemas/diagram_profile_registry.yaml",
    "examples/diagram_semantic_model.uml_class.yaml",
    "runtime/RUN_MANIFEST.phase.01.yaml",
    "examples/RUN_MANIFEST.phase.01.yaml",
    "examples/RUN_MANIFEST.phase.01.external-paths.yaml",
    "examples/RUN_MANIFEST.phase.01.segmented.yaml",
    "examples/RUN_MANIFEST.phase.05.yaml",
    "examples/RUN_MANIFEST.phase.10.yaml",
)

LEGACY_FIELDS = ("prompt_version", "schema_version", "reconstruction_version")
OPERATIONAL_ROOTS = (
    "README.md", "VERSION", "modules", "phases", "execution-ledgers", "appendices",
    "build", "docs", "examples", "runtime", "schemas"
)


def read_version() -> str:
    try:
        version = VERSION_FILE.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        raise SystemExit("ERROR: root VERSION file is missing")
    if not SEMVER_RE.fullmatch(version):
        raise SystemExit(f"ERROR: VERSION is not canonical SemVer: {version!r}")
    return version


def sync_schema(path: Path, version: str, write: bool) -> list[str]:
    errors: list[str] = []
    data = json.loads(path.read_text(encoding="utf-8"))
    prop = data.get("properties", {}).get("project_version")
    if not isinstance(prop, dict):
        return [f"{path.relative_to(ROOT)}: missing properties.project_version"]
    current = prop.get("const")
    if current != version:
        if write:
            prop.clear()
            prop.update({
                "description": "Canonical project version. Must match the repository root VERSION file.",
                "type": "string",
                "const": version,
            })
            path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        else:
            errors.append(f"{path.relative_to(ROOT)}: project_version const={current!r}, expected {version!r}")
    return errors


def sync_yaml(path: Path, version: str, write: bool) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    match = re.search(r"(?m)^project_version:\s*['\"]?([^'\"\s#]+)['\"]?(?:\s*#.*)?$", text)
    if not match:
        return [f"{path.relative_to(ROOT)}: missing top-level project_version"]
    current = match.group(1)
    if current != version:
        if write:
            text = text[:match.start()] + f'project_version: "{version}"' + text[match.end():]
            path.write_text(text, encoding="utf-8")
        else:
            errors.append(f"{path.relative_to(ROOT)}: project_version={current!r}, expected {version!r}")
    return errors


def iter_operational_files():
    for entry in OPERATIONAL_ROOTS:
        p = ROOT / entry
        if p.is_file():
            yield p
        elif p.is_dir():
            for child in p.rglob("*"):
                if child.is_file() and ".git" not in child.parts and child.suffix.lower() in {".md", ".json", ".yaml", ".yml", ".py", ".sh"}:
                    yield child


def check_legacy_fields() -> list[str]:
    errors: list[str] = []
    allowed_mentions = {
        ROOT / "build" / "sync-project-version.py",
        ROOT / "docs" / "VERSIONING.md",
    }
    for path in iter_operational_files():
        if path in allowed_mentions:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for legacy in LEGACY_FIELDS:
            if re.search(rf"\b{re.escape(legacy)}\b", text):
                errors.append(f"{path.relative_to(ROOT)}: legacy version field {legacy!r} remains")
    return errors


def check_source_tokens() -> list[str]:
    errors: list[str] = []
    allowed_roots = {"modules", "phases", "execution-ledgers", "appendices", "build"}
    for path in iter_operational_files():
        if path == ROOT / "runtime" / "master-prompt.md":
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if "@@PROJECT_VERSION@@" in text and path.parts[len(ROOT.parts)] not in allowed_roots:
            errors.append(f"{path.relative_to(ROOT)}: build-time project-version token outside canonical runtime sources")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--print", action="store_true", dest="print_version")
    args = parser.parse_args()

    version = read_version()
    if args.print_version:
        print(version)
        return 0

    errors: list[str] = []
    for name in VERSIONED_SCHEMAS:
        errors.extend(sync_schema(ROOT / "schemas" / name, version, args.write))
    for rel in VERSIONED_YAML:
        errors.extend(sync_yaml(ROOT / rel, version, args.write))

    errors.extend(check_legacy_fields())
    errors.extend(check_source_tokens())

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    action = "synchronized" if args.write else "verified"
    print(f"OK: project version {version} {action} from VERSION.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
