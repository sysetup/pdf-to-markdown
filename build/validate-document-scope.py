#!/usr/bin/env python3
"""Validate semantic invariants for RUN_MANIFEST.execution_scope.document.

JSON Schema enforces the local shape. This validator enforces the cross-item
segment-plan invariants that Draft 2020-12 cannot express portably.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

import yaml


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)


def validate_document_scope(manifest: dict, physical_page_count: int | None) -> list[str]:
    errors: list[str] = []
    try:
        document = manifest["execution_scope"]["document"]
    except (KeyError, TypeError):
        return ["missing execution_scope.document object"]

    if not isinstance(document, dict):
        return ["execution_scope.document must be an object"]

    mode = document.get("mode")
    segments = document.get("segments")
    active = document.get("active_segment_id")

    if mode not in {"all", "declared_segments"}:
        errors.append("document.mode must be 'all' or 'declared_segments'")
        return errors

    if not isinstance(segments, list):
        errors.append("document.segments must be an array")
        return errors

    if mode == "all":
        if segments:
            errors.append("document.segments must be empty when mode is 'all'")
        if active is not None:
            errors.append("document.active_segment_id must be null when mode is 'all'")
        return errors

    if len(segments) < 2:
        errors.append("declared_segments requires at least two segments")
    if not isinstance(active, str) or not active:
        errors.append("declared_segments requires a non-empty active_segment_id")

    normalized: list[tuple[str, int, int]] = []
    seen_ids: set[str] = set()
    for index, item in enumerate(segments, start=1):
        prefix = f"segment #{index}"
        if not isinstance(item, dict):
            errors.append(f"{prefix} must be an object")
            continue
        seg_id = item.get("id")
        start = item.get("physical_page_start")
        end = item.get("physical_page_end")
        overlap_pages = item.get("overlap_with_previous_pages")
        overlap_reason = item.get("overlap_reason")
        if not isinstance(seg_id, str) or not seg_id:
            errors.append(f"{prefix} has an invalid id")
            continue
        if seg_id in seen_ids:
            errors.append(f"duplicate segment id: {seg_id}")
        seen_ids.add(seg_id)
        if not isinstance(start, int) or isinstance(start, bool) or start < 1:
            errors.append(f"{seg_id}: physical_page_start must be an integer >= 1")
            continue
        if not isinstance(end, int) or isinstance(end, bool) or end < 1:
            errors.append(f"{seg_id}: physical_page_end must be an integer >= 1")
            continue
        if start > end:
            errors.append(f"{seg_id}: physical_page_start must be <= physical_page_end")
        if not isinstance(overlap_pages, int) or isinstance(overlap_pages, bool) or overlap_pages < 0:
            errors.append(f"{seg_id}: overlap_with_previous_pages must be an integer >= 0")
            continue
        if overlap_pages == 0 and overlap_reason is not None:
            errors.append(f"{seg_id}: overlap_reason must be null when overlap_with_previous_pages is 0")
        if overlap_pages > 0 and (not isinstance(overlap_reason, str) or not overlap_reason.strip()):
            errors.append(f"{seg_id}: positive overlap requires a non-empty overlap_reason")
        normalized.append((seg_id, start, end, overlap_pages))

    if active and sum(1 for seg_id, _, _, _ in normalized if seg_id == active) != 1:
        errors.append("active_segment_id must identify exactly one declared segment")

    if normalized:
        first_id, first_start, _, first_overlap = normalized[0]
        if first_start != 1:
            errors.append(f"{first_id}: first segment must begin at physical page 1")
        if first_overlap != 0:
            errors.append(f"{first_id}: first segment must declare overlap_with_previous_pages: 0")

        for previous, current in zip(normalized, normalized[1:]):
            prev_id, prev_start, prev_end, _ = previous
            cur_id, cur_start, cur_end, cur_overlap = current
            if cur_start <= prev_start:
                errors.append(f"{cur_id}: segment starts must increase strictly")
            if cur_end <= prev_end:
                errors.append(f"{cur_id}: segment ends must increase strictly")
            if cur_start > prev_end + 1:
                errors.append(f"gap between {prev_id} and {cur_id}: page {prev_end + 1} is not covered")
            expected_overlap = max(0, prev_end - cur_start + 1)
            if cur_overlap != expected_overlap:
                errors.append(
                    f"{cur_id}: overlap_with_previous_pages is {cur_overlap}, expected {expected_overlap} from declared ranges"
                )

        if physical_page_count is None:
            errors.append("--physical-page-count is required for declared_segments to verify full-document coverage")
        elif physical_page_count < 1:
            errors.append("physical page count must be >= 1")
        else:
            last_id, _, last_end, _ = normalized[-1]
            if last_end != physical_page_count:
                errors.append(
                    f"{last_id}: final segment ends at page {last_end}, expected final readable physical page {physical_page_count}"
                )
            for seg_id, start, end, _ in normalized:
                if start > physical_page_count or end > physical_page_count:
                    errors.append(f"{seg_id}: range exceeds physical page count {physical_page_count}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--physical-page-count", type=int, default=None)
    args = parser.parse_args()

    try:
        manifest = yaml.safe_load(args.manifest.read_text(encoding="utf-8"))
    except Exception as exc:  # YAML/parser diagnostics are user-facing here.
        fail(f"cannot parse {args.manifest}: {exc}")
        return 2

    if not isinstance(manifest, dict):
        fail("manifest root must be a mapping")
        return 2

    errors = validate_document_scope(manifest, args.physical_page_count)
    if errors:
        for error in errors:
            fail(error)
        return 1

    print("OK: execution_scope.document semantic invariants satisfied")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
