---
name: local-pdf-extraction
description: Extract text from local PDFs with a cross-platform Python helper using available pdftotext, pypdf, pdfplumber, or PyMuPDF. Use for text extraction; use a layout-aware workflow when visual fidelity matters.
---

# Local PDF Text Extraction

1. Resolve the PDF paths the user selected. Process a directory only when the request calls for batch extraction; do not automatically convert unrelated PDFs.
2. Select an available Python interpreter. For Codex bundled runtimes, read the workspace-dependency capability when present. Do not assume `python3` is functional on Windows or install into a shared runtime.
3. Run [extract_pdf.py](scripts/extract_pdf.py) by absolute path. No Bash, heredoc, or particular host tool name is required.

```text
"<python-executable>" -B "<skill-dir>/scripts/extract_pdf.py" "<source.pdf>" --output "<source.txt>"
"<python-executable>" -B "<skill-dir>/scripts/extract_pdf.py" "<pdf-directory>" --output-dir "<text-directory>"
```

The directory mode handles immediate `*.pdf` children. Add `--recursive` only for an explicitly requested recursive batch. `--backend` can select `pdftotext`, `pypdf`, `pdfplumber`, or `pymupdf`; the default selects an available backend. `--pdftotext` accepts a verified absolute binary path when it is not on PATH. The helper writes UTF-8, adds a numeric suffix on collisions, and stages output before publication. Never describe an empty extraction as success.

4. Read the saved text and assess coverage. The JSON result reports the actual output and backend; a batch may have both successes and errors. Report each failed input. Image-only or empty output returns an OCR-needed error without creating a misleading text file. For partial image pages, request OCR only where needed if available; otherwise disclose coverage limits. Do not claim OCR was performed without an OCR tool.
5. If no backend exists, report that limit and use an authorized isolated dependency environment or available PDF capability. Do not automatically install system packages. Preserve tables, formulas, and page citations by inspecting relevant pages when plain-text extraction is inadequate.
