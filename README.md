# Markdown Converter

![Project preview](docs/project-preview.webp)

Actual command output with synthetic Markdown sample.

Batch and single-file conversion tools based on [MarkItDown](https://github.com/microsoft/markitdown) and [pangu.py](https://github.com/vinta/pangu.py). UTF-8, directory structure preserved.

```sh
uv venv --python=3.12 .venv
uv pip install 'markitdown[all]' pangu
uv run docx2md.py docs/reports target/reports
uv run md2pangu.py target/reports pangu/reports
uv run raw2md.py pangu/diary.md final/diary.md
```

- `docx2md.py`: convert Word DOCX to Markdown.
- `md2pangu.py`: add spacing between CJK characters and Latin letters/numbers.
- `raw2md.py`: format diary-style content as Markdown, using the first line as H1, date lines as H2, Markdown line breaks and preserved blank lines.

Each tool accepts a source file/directory and destination file/directory. [MIT License](LICENSE).
