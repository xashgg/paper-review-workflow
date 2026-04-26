# AGENTS.md -- Codex workflow for manuscript review

This repository is a paper review workflow. 

## Core Workflow

- Use `.codex/skills/review-paper/SKILL.md` as the main review rubric.
- Put manuscripts in `papers/` or pass a direct path to a `.pdf`, `.docx`, `.tex`, or `.qmd` file.
- Save review reports to `review_reports/paper_review_[sanitized_name].md`.
- Export report PDFs with `python scripts/export_review_pdf.py review_reports/paper_review_[sanitized_name].md`.
- Keep `papers/` manuscript-only. Do not leave extracted `.txt` files there after Markdown and PDF reports are generated; use `review_reports/` or a temporary location only while reviewing, then delete extracted text working files after verification.

## Review Standard

The review should read like a rigorous but constructive academic referee report. It should cover argument structure, literature positioning, identification strategy, econometric specification, writing quality, presentation, and likely referee objections.

## Verification

After producing a report:

1. Confirm the Markdown file exists.
2. Run the PDF export when Pandoc and XeLaTeX are available.
3. Confirm the PDF exists, or record why export could not be run.
4. Delete extracted text working files.
5. Confirm no extracted text artifact remains in `papers/`.

## Notes For Agents

- Read the local Codex skill file and execute the checklist manually.
- Do not fabricate page, table, or equation references. If a PDF section is unreadable, say so in the report.
- Do not append workflow verification notes to the review report; report verification status only in the final response.
- For Chinese-language reports, the PDF helper automatically switches Pandoc to `ctexart` when CJK characters are detected.
