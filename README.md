# Paper Review Workflow

A small standalone Codex repo for AI-assisted academic manuscript review.

This repository is a standalone extraction of the paper-review workflow from Prof. Pedro Sant'Anna's Claude Code workflow (https://github.com/pedrohcgs/claude-code-my-workflow).

## Structure

```text
.
+-- AGENTS.md
+-- .codex/skills/review-paper/SKILL.md
+-- papers/
+-- review_reports/
+-- scripts/export_review_pdf.py
```

## Quick Start

Place manuscripts in `papers/`, then ask Codex:

```text
Use the review-paper workflow to review papers/my_manuscript.docx.
```

Supported manuscript inputs are `.pdf`, `.docx`, `.tex`, and `.qmd`. Reports are written to `review_reports/`. The `papers/` folder is kept for source manuscripts only; extracted text files are temporary working files and should be deleted after report verification.

## PDF Export

To export an existing Markdown report to PDF:

```powershell
python scripts/export_review_pdf.py review_reports/paper_review_example.md
```

The helper uses `ctexart` automatically for Chinese-language reports.

## Dependencies

The core workflow is intentionally lightweight:

- Codex, to use the local `.codex/skills/review-paper/` workflow.
- Python 3, to run `scripts/export_review_pdf.py` and the optional `.docx` text extractor.

The PDF export step additionally requires:

- Pandoc.
- XeLaTeX, usually from MiKTeX, TeX Live, or MacTeX.

For Chinese-language PDF reports, use a LaTeX installation with `ctexart` support. A full TeX Live installation or a properly configured MiKTeX installation usually provides this.

No Python packages need to be installed; the export and `.docx` extraction helpers use only the Python standard library.

Check local availability with:

```powershell
python --version
pandoc --version
xelatex --version
```

## Agent Instructions

`AGENTS.md` contains the agent-facing workflow contract. `.codex/skills/review-paper/SKILL.md` contains the detailed review rubric and output format.
