#!/usr/bin/env python3
"""
Export a Markdown referee report to PDF with Pandoc.

This helper is intended for `review_reports/paper_review_*.md` outputs, but it
works with any Markdown file path.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Convert a Markdown referee report to PDF via Pandoc."
    )
    parser.add_argument("input", help="Path to the Markdown file to export.")
    parser.add_argument(
        "-o",
        "--output",
        help="Optional output PDF path. Defaults to the input path with a .pdf suffix.",
    )
    return parser


def contains_cjk(text: str) -> bool:
    return any("\u4e00" <= char <= "\u9fff" for char in text)


def export_pdf(input_path: Path, output_path: Path) -> int:
    markdown_text = input_path.read_text(encoding="utf-8")
    document_class = "ctexart" if contains_cjk(markdown_text) else "article"

    command = [
        "pandoc",
        str(input_path),
        "--standalone",
        "--from=markdown",
        "--to=pdf",
        "--pdf-engine=xelatex",
        "-V",
        f"documentclass:{document_class}",
        "-V",
        "geometry:margin=1in",
        "-o",
        str(output_path),
    ]

    print(f"Exporting {input_path} -> {output_path}")
    result = subprocess.run(command, check=False)
    if result.returncode != 0:
        print("Pandoc PDF export failed.", file=sys.stderr)
    return result.returncode


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    input_path = Path(args.input).resolve()
    if not input_path.exists():
        print(f"Input file not found: {input_path}", file=sys.stderr)
        return 1
    if input_path.suffix.lower() != ".md":
        print("Input must be a Markdown (.md) file.", file=sys.stderr)
        return 1

    if args.output:
        output_path = Path(args.output).resolve()
    else:
        output_path = input_path.with_suffix(".pdf")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    return export_pdf(input_path, output_path)


if __name__ == "__main__":
    sys.exit(main())
