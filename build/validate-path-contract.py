#!/usr/bin/env python3
"""Validate RUN_MANIFEST filesystem-path semantics.

JSON Schema validates path field shape. This validator enforces cross-field path
relationships after canonical normalization. Declared top-level roots may be
inside or outside the project; containment is enforced by role, not by project
location.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path, PurePosixPath
from typing import Any

try:
    import yaml
except ImportError as exc:  # pragma: no cover
    raise SystemExit("PyYAML is required to validate YAML manifests") from exc

BASENAME_RE = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
ASSET_TYPES = {
    "diagrams",
    "figures",
    "tables",
    "images",
    "charts",
    "screenshots",
    "illustrations",
}
SYMBOLIC_ASSET_PATTERNS = {
    "product_output.visual_asset_dir_pattern",
    "product_output.diagram_dir_pattern",
}


def load_manifest(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        data = json.loads(text)
    else:
        data = yaml.safe_load(text)
    if not isinstance(data, dict):
        raise ValueError("manifest root must be an object")
    return data


def validate_path_string(name: str, value: Any, errors: list[str], *, nullable: bool = False) -> None:
    if value is None and nullable:
        return
    if not isinstance(value, str) or not value:
        errors.append(f"{name}: must be a non-empty path string" + (" or null" if nullable else ""))
        return
    if "\x00" in value:
        errors.append(f"{name}: NUL bytes are forbidden")
    if "\r" in value or "\n" in value:
        errors.append(f"{name}: CR/LF characters are forbidden")


def resolve_path(raw: str, base_dir: Path) -> Path:
    path = Path(raw)
    if not path.is_absolute():
        path = base_dir / path
    return path.resolve(strict=False)


def is_within(child: Path, root: Path) -> bool:
    try:
        child.relative_to(root)
        return True
    except ValueError:
        return False


def validate_asset_pattern(value: Any, errors: list[str]) -> None:
    name = "diagram_policy.artifact_dir_pattern"
    if not isinstance(value, str) or not value:
        errors.append(f"{name}: must be a non-empty string")
        return
    if value in SYMBOLIC_ASSET_PATTERNS:
        return
    if "\\" in value:
        errors.append(f"{name}: custom product-relative patterns must use '/' separators")
        return
    p = PurePosixPath(value)
    parts = p.parts
    if p.is_absolute() or not parts or parts[0] != "assets":
        errors.append(f"{name}: custom patterns must be product-relative under assets/")
        return
    if any(part in {"", ".", ".."} for part in parts):
        errors.append(f"{name}: '.', '..', and empty path components are forbidden in custom asset patterns")
    if len(parts) < 3 or parts[1] not in ASSET_TYPES:
        errors.append(f"{name}: custom patterns must select an allowed type-specific assets/<type>/ subtree")


def validate(manifest: dict[str, Any], base_dir: Path) -> tuple[list[str], dict[str, Path]]:
    errors: list[str] = []
    inputs = manifest.get("inputs")
    output = manifest.get("product_output")
    diagram_policy = manifest.get("diagram_policy")

    if not isinstance(inputs, dict):
        return ["inputs: missing or not an object"], {}
    if not isinstance(output, dict):
        return ["product_output: missing or not an object"], {}
    if not isinstance(diagram_policy, dict):
        return ["diagram_policy: missing or not an object"], {}

    basename = inputs.get("source_basename")
    if not isinstance(basename, str) or not BASENAME_RE.fullmatch(basename):
        errors.append("inputs.source_basename: must match ^[a-z0-9][a-z0-9._-]*$ and must be a basename, never a path")

    book_id = output.get("book_id")
    if not isinstance(book_id, str) or not BASENAME_RE.fullmatch(book_id):
        errors.append("product_output.book_id: must match ^[a-z0-9][a-z0-9._-]*$ and is the canonical BOOK_BASE")

    for field in ("pdf_path", "markdown_path", "image_dir", "prior_handoff_note_path"):
        validate_path_string(f"inputs.{field}", inputs.get(field), errors, nullable=True)
    prior = inputs.get("prior_artifacts", [])
    if not isinstance(prior, list):
        errors.append("inputs.prior_artifacts: must be an array")
    else:
        for idx, value in enumerate(prior):
            validate_path_string(f"inputs.prior_artifacts[{idx}]", value, errors)

    for field in ("work_root", "dist_root", "final_markdown_path", "assets_dir"):
        validate_path_string(f"product_output.{field}", output.get(field), errors)

    validate_asset_pattern(diagram_policy.get("artifact_dir_pattern"), errors)

    if errors:
        return errors, {}

    resolved = {
        "work_root": resolve_path(output["work_root"], base_dir),
        "dist_root": resolve_path(output["dist_root"], base_dir),
        "final_markdown_path": resolve_path(output["final_markdown_path"], base_dir),
        "assets_dir": resolve_path(output["assets_dir"], base_dir),
    }
    markdown_path = inputs.get("markdown_path")
    if isinstance(markdown_path, str):
        resolved["input_markdown_path"] = resolve_path(markdown_path, base_dir)

    # Location is unrestricted; role containment and canonical product identity are not.
    if not is_within(resolved["final_markdown_path"], resolved["dist_root"]):
        errors.append("product_output.final_markdown_path: resolves outside declared product_output.dist_root")
    if not is_within(resolved["assets_dir"], resolved["dist_root"]):
        errors.append("product_output.assets_dir: resolves outside declared product_output.dist_root")
    if is_within(resolved["dist_root"], resolved["work_root"]) or is_within(resolved["work_root"], resolved["dist_root"]):
        errors.append("product_output.work_root and product_output.dist_root: must resolve to disjoint, non-overlapping roots")
    if resolved["assets_dir"] == resolved["dist_root"]:
        errors.append("product_output.assets_dir: must be a descendant of dist_root, not dist_root itself")
    if resolved["final_markdown_path"] == resolved["dist_root"]:
        errors.append("product_output.final_markdown_path: must be a file path below dist_root, not dist_root itself")
    if is_within(resolved["final_markdown_path"], resolved["assets_dir"]):
        errors.append("product_output.final_markdown_path: must not resolve inside product_output.assets_dir")

    expected_markdown_name = f"{book_id}.md"
    if resolved["final_markdown_path"].name != expected_markdown_name:
        errors.append(
            "product_output.final_markdown_path: basename must be exactly "
            f"{expected_markdown_name!r}, derived from product_output.book_id (BOOK_BASE)"
        )

    expected_assets_dir = (resolved["dist_root"] / "assets").resolve(strict=False)
    if resolved["assets_dir"] != expected_assets_dir:
        errors.append(
            "product_output.assets_dir: must resolve exactly to the assets/ subdirectory "
            "of product_output.dist_root"
        )

    if manifest.get("phase") == "P10" and "input_markdown_path" in resolved:
        if resolved["input_markdown_path"] != resolved["final_markdown_path"]:
            errors.append(
                "inputs.markdown_path: P10 input must resolve exactly to "
                "product_output.final_markdown_path"
            )

    return errors, resolved


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument(
        "--base-dir",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="base used for relative manifest paths (default: repository/runtime root)",
    )
    parser.add_argument("--print-resolved", action="store_true")
    args = parser.parse_args()

    manifest_path = args.manifest.resolve(strict=True)
    base_dir = args.base_dir.resolve(strict=False)
    try:
        manifest = load_manifest(manifest_path)
    except (OSError, ValueError, json.JSONDecodeError, yaml.YAMLError) as exc:
        print(f"INVALID_MANIFEST: {exc}", file=sys.stderr)
        return 2

    errors, resolved = validate(manifest, base_dir)
    if errors:
        for error in errors:
            print(f"INVALID_MANIFEST: {error}", file=sys.stderr)
        return 1

    print("OK: manifest path contract is valid.")
    print(f"Base directory: {base_dir}")
    if args.print_resolved:
        for key, value in resolved.items():
            print(f"{key}: {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
