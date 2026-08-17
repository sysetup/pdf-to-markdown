#!/usr/bin/env python3
"""Regression checks for the final Markdown semantic-discovery front matter."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKELETON = ROOT / "modules" / "72-final-book-markdown-skeleton.md"
P7 = ROOT / "execution-ledgers" / "P07-detailed-tasks.md"
P8 = ROOT / "execution-ledgers" / "P08-detailed-tasks.md"
P9 = ROOT / "execution-ledgers" / "P09-detailed-tasks.md"
RUNTIME = ROOT / "runtime" / "master-prompt.md"

ALLOWED = {"title", "description", "topics", "use_when", "not_for"}
MANDATORY = {"title", "description", "topics", "use_when"}
FORBIDDEN_LEGACY = {
    "subtitle",
    "authors",
    "editors",
    "translators",
    "edition",
    "publisher",
    "publication_year",
    "copyright_year",
    "language",
    "isbn",
    "doi",
    "lccn",
    "series",
    "source_pdf",
    "source_pdf_sha256",
    "book_id",
    "slug",
    "document_type",
    "project_version",
    "navigation_anchor",
    "page_label_basis",
    "diagram_policy",
    "visual_asset_policy",
    "rights_note",
    "metadata_status",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def semantic_section(text: str) -> str:
    start = text.index("### 9.14.1.2 Semantic-discovery front matter")
    end = text.index("### 9.14.1.3 Section placeholder rules", start)
    return text[start:end]


def target_yaml(section: str) -> str:
    match = re.search(r"Target shape:\s*```yaml\n(.*?)\n```", section, re.S)
    require(match is not None, "semantic front-matter target YAML block is missing")
    return match.group(1)


def top_level_keys(yaml_text: str) -> set[str]:
    return set(re.findall(r"^([a-z_][a-z0-9_]*):", yaml_text, re.M))


def main() -> None:
    skeleton_text = SKELETON.read_text(encoding="utf-8")
    section = semantic_section(skeleton_text)
    yaml_text = target_yaml(section)
    keys = top_level_keys(yaml_text)

    require(keys == ALLOWED, f"target front-matter keys drifted: {sorted(keys)}")
    require(MANDATORY <= keys, "mandatory semantic-discovery keys are missing")

    for key in FORBIDDEN_LEGACY:
        require(
            re.search(rf"(?m)^\s*{re.escape(key)}\s*:", yaml_text) is None,
            f"legacy key returned to target front matter: {key}",
        )

    required_phrases = [
        "document discovery and relevance routing by an LLM agent",
        "Use only these front-matter keys in the public product",
        "Do not emit `null`, empty strings, empty arrays",
        "P7 owns the authoritative synthesis",
    ]
    for phrase in required_phrases:
        require(phrase in section, f"missing semantic front-matter rule: {phrase}")

    checks = {
        P7: ["Synthesize semantic-discovery YAML front matter", "downstream LLM agent"],
        P8: ["first-pass document routing surface for a downstream LLM agent", "only `title`, `description`, `topics`, `use_when`"],
        P9: ["public document-discovery interface for LLM agents", "No public-product keys exist outside the allowlist"],
    }
    for path, phrases in checks.items():
        text = path.read_text(encoding="utf-8")
        for phrase in phrases:
            require(phrase in text, f"{path.relative_to(ROOT)} missing contract phrase: {phrase}")

    runtime = RUNTIME.read_text(encoding="utf-8")
    runtime_section = semantic_section(runtime)
    require(top_level_keys(target_yaml(runtime_section)) == ALLOWED, "compiled runtime front-matter allowlist drifted")

    print("OK: semantic-discovery front-matter contract is consistent.")


if __name__ == "__main__":
    main()
