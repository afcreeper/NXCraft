#!/usr/bin/env python3
"""Validate NXCraft pack JSON files and basic manifest invariants."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACK_ROOTS = (ROOT / "behavior_packs", ROOT / "resource_packs")


def fail(message: str) -> None:
    print(f"ERROR: {message}")
    raise SystemExit(1)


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
        if not isinstance(data, dict):
            fail(f"{path.relative_to(ROOT)}: manifest root must be an object.")

        header = data.get("header")
        modules = data.get("modules")
        if not isinstance(header, dict) or not isinstance(header.get("uuid"), str):
            fail(f"{path.relative_to(ROOT)}: missing header UUID.")
        if not isinstance(modules, list) or not modules:
            fail(f"{path.relative_to(ROOT)}: modules must be a non-empty array.")

        identifiers = [header["uuid"]]
        for index, module in enumerate(modules):
            if not isinstance(module, dict) or not isinstance(module.get("uuid"), str):
                fail(f"{path.relative_to(ROOT)}: module {index} is missing a UUID.")
            identifiers.append(module["uuid"])

        for identifier in identifiers:
            normalized = identifier.lower()
            if normalized in seen_uuids:
                other = seen_uuids[normalized]
                fail(
                    f"Duplicate UUID {identifier} in {path.relative_to(ROOT)} "
                    f"and {other.relative_to(ROOT)}."
                )
            seen_uuids[normalized] = path

    dimensions = [
        path
        for path in json_files
        if path.parent.name == "dimensions"
    ]
    for path in dimensions:
        data = parsed[path]
        dimension = data.get("minecraft:dimension") if isinstance(data, dict) else None
        description = dimension.get("description") if isinstance(dimension, dict) else None
        identifier = description.get("identifier") if isinstance(description, dict) else None
        if not isinstance(identifier, str) or ":" not in identifier:
            fail(f"{path.relative_to(ROOT)}: dimension needs a namespaced identifier.")

    print(
        f"NXCraft validation passed: {len(json_files)} JSON files, "
        f"{len(manifests)} manifests, {len(dimensions)} dimensions."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
