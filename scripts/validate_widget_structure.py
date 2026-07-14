#!/usr/bin/env python3
"""Validates the expected file structure for a Sitefinity renderer widget."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Iterable


PUBLIC_TYPE_PATTERN = re.compile(
    r"^\s*public\s+(?:abstract\s+|sealed\s+|static\s+|partial\s+)*(?:class|interface|record|struct|enum)\s+([A-Za-z_][A-Za-z0-9_]*)",
    re.MULTILINE,
)


def pascal_case(value: str) -> str:
    """Converts a provided value into a conservative PascalCase token."""
    parts = re.split(r"[^A-Za-z0-9]+", value.strip())
    return "".join(part[:1].upper() + part[1:] for part in parts if part)


def expected_paths(project_root: Path, widget_name: str) -> list[Path]:
    """Builds the list of expected widget file paths."""
    return [
        project_root / "ViewComponents" / f"{widget_name}ViewComponent.cs",
        project_root / "Entities" / widget_name / f"{widget_name}Entity.cs",
        project_root / "Models" / widget_name / f"I{widget_name}Model.cs",
        project_root / "Models" / widget_name / f"{widget_name}Model.cs",
        project_root / "Models" / widget_name / f"{widget_name}ViewModel.cs",
        project_root / "Views" / "Shared" / "Components" / widget_name / "Default.cshtml",
    ]


def find_missing(paths: Iterable[Path]) -> list[Path]:
    """Returns the paths that do not exist."""
    return [path for path in paths if not path.exists()]


def has_xml_comments(path: Path) -> bool:
    """Checks whether a C# file contains XML documentation comments."""
    if path.suffix.lower() != ".cs":
        return True

    content = path.read_text(encoding="utf-8", errors="ignore")
    return "/// <summary>" in content and "/// </summary>" in content


def public_types(path: Path) -> list[str]:
    """Returns public top-level type names found in a C# file."""
    if path.suffix.lower() != ".cs":
        return []

    content = path.read_text(encoding="utf-8", errors="ignore")
    return PUBLIC_TYPE_PATTERN.findall(content)


def validate_public_type_file(path: Path) -> list[str]:
    """Validates that a C# file has one public type and that it matches the file name."""
    types = public_types(path)
    errors: list[str] = []

    if not types:
        errors.append(f"{path}: no public top-level type was found")
        return errors

    if len(types) > 1:
        joined = ", ".join(types)
        errors.append(f"{path}: contains multiple public top-level types: {joined}")

    expected_name = path.stem
    if expected_name not in types:
        joined = ", ".join(types)
        errors.append(f"{path}: file name should match public type. Expected {expected_name}; found {joined}")

    return errors


def main() -> int:
    """Runs the widget structure validation."""
    parser = argparse.ArgumentParser(description="Validate a Sitefinity renderer widget structure.")
    parser.add_argument("--project-root", default=".", help="Path to the renderer project root.")
    parser.add_argument("--widget-name", required=True, help="Widget name in PascalCase or human-readable form.")
    parser.add_argument(
        "--enforce-one-public-type-per-file",
        action="store_true",
        help="Validate that every expected C# file contains exactly one public top-level type and that the file name matches it.",
    )
    args = parser.parse_args()

    project_root = Path(args.project_root).resolve()
    widget_name = pascal_case(args.widget_name)
    paths = expected_paths(project_root, widget_name)

    missing = find_missing(paths)
    if missing:
        print("Missing expected files:")
        for path in missing:
            print(f"- {path}")
        return 1

    undocumented = [path for path in paths if not has_xml_comments(path)]
    if undocumented:
        print("C# files missing XML documentation comments:")
        for path in undocumented:
            print(f"- {path}")
        return 2

    if args.enforce_one_public_type_per_file:
        type_errors: list[str] = []
        for path in paths:
            if path.suffix.lower() == ".cs":
                type_errors.extend(validate_public_type_file(path))

        if type_errors:
            print("Public type/file separation errors:")
            for error in type_errors:
                print(f"- {error}")
            return 3

    print(f"Widget structure looks valid for {widget_name}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
