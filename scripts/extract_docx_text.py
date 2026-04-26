"""Extract readable text from a .docx manuscript.

This helper intentionally uses only the Python standard library. It extracts
paragraphs and table-cell text from the main Word document body and writes the
result to stdout or to an optional output path.
"""

from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree


WORD_NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract paragraphs and table text from a .docx file."
    )
    parser.add_argument("input_docx", type=Path, help="Path to the .docx manuscript.")
    parser.add_argument(
        "output_txt",
        nargs="?",
        type=Path,
        help="Optional output .txt path. Defaults to stdout.",
    )
    return parser.parse_args()


def iter_block_text(root: ElementTree.Element) -> list[str]:
    lines: list[str] = []
    body = root.find("w:body", WORD_NS)
    if body is None:
        return lines

    for block in body:
        tag = block.tag.rsplit("}", 1)[-1]
        if tag == "p":
            text = paragraph_text(block)
            if text:
                lines.append(text)
        elif tag == "tbl":
            lines.extend(table_text(block))
    return lines


def paragraph_text(paragraph: ElementTree.Element) -> str:
    parts: list[str] = []
    for node in paragraph.iter():
        tag = node.tag.rsplit("}", 1)[-1]
        if tag == "t" and node.text:
            parts.append(node.text)
        elif tag in {"tab", "br"}:
            parts.append("\t" if tag == "tab" else "\n")
    return "".join(parts).strip()


def table_text(table: ElementTree.Element) -> list[str]:
    rows: list[str] = []
    for row in table.findall(".//w:tr", WORD_NS):
        cells: list[str] = []
        for cell in row.findall("w:tc", WORD_NS):
            cell_parts = [
                paragraph_text(paragraph)
                for paragraph in cell.findall(".//w:p", WORD_NS)
            ]
            cell_text = " ".join(part for part in cell_parts if part)
            cells.append(cell_text)
        if any(cells):
            rows.append("\t".join(cells))
    return rows


def extract_docx_text(input_docx: Path) -> str:
    if input_docx.suffix.lower() != ".docx":
        raise ValueError(f"Expected a .docx file, got: {input_docx}")
    if not input_docx.exists():
        raise FileNotFoundError(input_docx)

    with zipfile.ZipFile(input_docx) as docx:
        try:
            document_xml = docx.read("word/document.xml")
        except KeyError as exc:
            raise ValueError(f"{input_docx} does not contain word/document.xml") from exc

    root = ElementTree.fromstring(document_xml)
    return "\n\n".join(iter_block_text(root)).strip() + "\n"


def main() -> int:
    args = parse_args()
    try:
        text = extract_docx_text(args.input_docx)
    except (FileNotFoundError, ValueError, zipfile.BadZipFile, ElementTree.ParseError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if args.output_txt:
        args.output_txt.parent.mkdir(parents=True, exist_ok=True)
        args.output_txt.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
