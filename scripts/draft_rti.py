#!/usr/bin/env python3
"""
Interactive CLI helper to draft Right to Information (RTI) Act, 2005 applications
from templates in this repository. Uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = REPO_ROOT / "templates"
PLACEHOLDER_RE = re.compile(r"\[([A-Z][A-Z0-9_]{2,})\]")


def list_templates() -> list[Path]:
    """Return all Markdown templates sorted by relative path."""
    if not TEMPLATES_DIR.exists():
        return []
    return sorted(TEMPLATES_DIR.rglob("*.md"))


def extract_placeholders(text: str) -> list[str]:
    """Return unique placeholders in order of first appearance."""
    seen: set[str] = set()
    ordered: list[str] = []
    for match in PLACEHOLDER_RE.finditer(text):
        key = match.group(1)
        if key not in seen:
            seen.add(key)
            ordered.append(key)
    return ordered


def render_template(text: str, values: dict[str, str]) -> str:
    """Replace [PLACEHOLDER] tokens with provided non-empty values."""

    def replacer(match: re.Match[str]) -> str:
        key = match.group(1)
        val = values.get(key, "").strip()
        return val if val else match.group(0)

    return PLACEHOLDER_RE.sub(replacer, text)


def choose_template(templates: list[Path]) -> Path:
    """Prompt the user to pick a template by number."""
    print("\nAvailable RTI Templates:\n")
    for idx, path in enumerate(templates, start=1):
        rel = path.relative_to(REPO_ROOT).as_posix()
        print(f"  {idx:2d}. {rel}")

    while True:
        choice = input("\nSelect template number: ").strip()
        if choice.isdigit():
            idx = int(choice)
            if 1 <= idx <= len(templates):
                return templates[idx - 1]
        print(f"Please enter a number between 1 and {len(templates)}.")


def prompt_placeholders(placeholders: list[str]) -> dict[str, str]:
    """Interactively collect values for each placeholder."""
    print("\nFill in the details (press Enter to leave a placeholder as-is):\n")
    values: dict[str, str] = {}
    for key in placeholders:
        label = key.replace("_", " ").title()
        values[key] = input(f"  {label} [{key}]: ").strip()
    return values


def count_words(text: str) -> int:
    """Simple word counter to help users check Central RTI 500-word guideline."""
    return len(re.findall(r"\b\w+\b", text))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Draft an RTI application or appeal from repository templates."
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List all available templates and exit.",
    )
    parser.add_argument(
        "--template",
        type=str,
        help="Relative path to a template file (e.g. templates/01-general-rti-application.md).",
    )
    parser.add_argument(
        "--output",
        type=str,
        help="Output file path for the generated draft.",
    )
    parser.add_argument(
        "--no-prompt",
        action="store_true",
        help="Copy template without interactive prompting.",
    )
    args = parser.parse_args(argv)

    templates = list_templates()
    if not templates:
        print("Error: No templates found under templates/.", file=sys.stderr)
        return 1

    if args.list:
        for path in templates:
            print(path.relative_to(REPO_ROOT).as_posix())
        return 0

    if args.template:
        template_path = Path(args.template)
        if not template_path.is_absolute():
            template_path = REPO_ROOT / template_path
        if not template_path.exists():
            print(f"Error: Template not found: {args.template}", file=sys.stderr)
            return 1
    else:
        template_path = choose_template(templates)

    content = template_path.read_text(encoding="utf-8")
    if not args.no_prompt:
        placeholders = extract_placeholders(content)
        values = prompt_placeholders(placeholders)
        rendered = render_template(content, values)
    else:
        rendered = content

    if args.output:
        output_path = Path(args.output)
    else:
        default_name = f"drafts/{template_path.stem}_draft.md"
        entered = input(f"\nSave draft to [{default_name}]: ").strip()
        output_path = Path(entered) if entered else REPO_ROOT / default_name

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(rendered, encoding="utf-8")

    words = count_words(rendered)
    print(f"\nDraft saved to: {output_path}")
    print(f"Approximate word count: {words} words")
    if words > 500:
        print(
            "Note: Exceeds 500 words (Central RTI Rules, 2012 Rule 3 guideline). "
            "Consider trimming or attaching extra details as an annexure."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
