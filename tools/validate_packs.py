#!/usr/bin/env python3
"""Validate NXCraft pack JSON files and basic Bedrock pack invariants."""

from __future__ import annotations

import json
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACK_ROOTS = (ROOT / "behavior_packs", ROOT / "resource_packs")
VALID_GENERATORS = {"overworld", "nether", "end", "void"}


def fail(message: str) -> None:
    print(f"ERROR: {message}")
    raise SystemExit(1)


def check_uuid(value: object, path: Path, label: str) -> str:
    if not isinstance(value, str):
        fail(f"{path.relative_to(ROOT)}: {label} must be a UUID string.")
    try:
        uuid.UUID(value)
    except ValueError:
        fail(f"{path.relative_to(ROOT)}: {label} is not a valid UUID: {value}")
    return value.lower()


def main() -> int:
    json_files = sorted(
        path
        for pack_root in PACK_ROOTS
        if pack_root.exists()
        for path in pack_root.rglob("*.json")
    )
    if not json_files:
        fail("No pack JSON files were found.")

    parsed: dict[Path, object] = {}
    for path in json_files:
        try:
            parsed[path] = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            fail(f"{path.relative_to(ROOT)}: {exc}")

    manifests = [path for path in json_files if path.name == "manifest.json"]
    if not manifests:
        fail("No pack manifests were found.")

    seen_uuids: dict[str, Path] = {}
    for path in manifests:
        data = parsed[path]
        if not isinstance(data, dict) or data.get("format_version") != 2:
            fail(f"{path.relative_to(ROOT)}: expected manifest format_version 2.")

        header = data.get("header")
        modules = data.get("modules")
        if not isinstance(header, dict):
            fail(f"{path.relative_to(ROOT)}: missing header object.")
        if not isinstance(modules, list) or not modules:
            fail(f"{path.relative_to(ROOT)}: modules must be a non-empty array.")

        identifiers = [check_uuid(header.get("uuid"), path, "header.uuid")]
        for index, module in enumerate(modules):
            if not isinstance(module, dict):
                fail(f"{path.relative_to(ROOT)}: module {index} must be an object.")
            identifiers.append(
                check_uuid(module.get("uuid"), path, f"modules[{index}].uuid")
            )

        for identifier in identifiers:
            if identifier in seen_uuids:
                other = seen_uuids[identifier]
                fail(
                    f"Duplicate UUID {identifier} in {path.relative_to(ROOT)} "
                    f"and {other.relative_to(ROOT)}."
                )
            seen_uuids[identifier] = path

    dimensions = [path for path in json_files if path.parent.name == "dimensions"]
    for path in dimensions:
        data = parsed[path]
        dimension = data.get("minecraft:dimension") if isinstance(data, dict) else None
        if not isinstance(dimension, dict):
            fail(f"{path.relative_to(ROOT)}: missing minecraft:dimension object.")

        description = dimension.get("description")
        identifier = description.get("identifier") if isinstance(description, dict) else None
        if not isinstance(identifier, str) or ":" not in identifier:
            fail(f"{path.relative_to(ROOT)}: dimension needs a namespaced identifier.")

        components = dimension.get("components")
        if not isinstance(components, dict):
            fail(f"{path.relative_to(ROOT)}: missing dimension components.")

        generation = components.get("minecraft:generation")
        generator = generation.get("generator_type") if isinstance(generation, dict) else None
        if generator not in VALID_GENERATORS:
            fail(
                f"{path.relative_to(ROOT)}: generator_type must be one of "
                f"{', '.join(sorted(VALID_GENERATORS))}."
            )

        height = components.get("minecraft:dimension_height")
        if isinstance(height, dict):
            min_y = height.get("min_y")
            height_range = height.get("height_range")
            if not isinstance(min_y, int) or not isinstance(height_range, int):
                fail(f"{path.relative_to(ROOT)}: dimension height values must be integers.")
            if min_y % 16 != 0 or height_range <= 0 or height_range % 16 != 0:
                fail(
                    f"{path.relative_to(ROOT)}: min_y and positive height_range "
                    "must be multiples of 16."
                )

    print(
        f"NXCraft validation passed: {len(json_files)} JSON files, "
        f"{len(manifests)} manifests, {len(dimensions)} dimensions."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
