# Markitdown Converter

A collection of conversion tools built on top of [microsoft/markitdown](https://github.com/microsoft/markitdown) - a Python tool for converting files and office documents to Markdown.

## Installation

```bash
uv venv --python=3.12 .venv
source .venv/bin/activate
# Windows: .venv\scripts\activate
uv pip install 'markitdown[all]'
```

## Tools

### docx2md.py

Convert Word documents (.docx) to Markdown files (.md).

**Features:**
- Batch convert entire directories (including subdirectories)
- Convert single files
- Preserves folder structure in target directory
- Maintains original filenames (only changes extension)
- Automatically creates target directories if needed
- UTF-8 encoding support for international characters

**Usage:**

```bash
# Convert entire directory (including subdirectories)
uv run docx2md.py <source_directory> <target_directory>

# Convert single file
uv run docx2md.py <source_file.docx> <target_file.md>
```

**Examples:**

```bash
# Convert all docx files in docs/reports to target/reports
uv run docx2md.py docs/reports target/reports

# Convert a single document
uv run docx2md.py docs/report.docx target/report.md
```

## License

MIT License