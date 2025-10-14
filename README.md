# Markitdown Converter

基於 [microsoft/markitdown](https://github.com/microsoft/markitdown) 建立的轉換工具集 - 一個用於將檔案和 Office 文件轉換為 Markdown 的 Python 工具。

## 安裝

```bash
uv venv --python=3.12 .venv
source .venv/bin/activate
# Windows: .venv\scripts\activate
uv pip install 'markitdown[all]'
uv pip install -U pangu
```

## 工具

### docx2md.py

將 Word 文件 (.docx) 轉換為 Markdown 檔案 (.md)。

**功能：**
- 批次轉換整個資料夾（含子資料夾）
- 轉換單一檔案
- 保留目標資料夾中的資料夾結構
- 維持原始檔案名稱（僅更改副檔名）
- 自動建立目標資料夾（如果不存在）
- UTF-8 編碼支援國際字元

**使用方式：**

```bash
# 轉換整個資料夾（含子資料夾）
uv run docx2md.py <來源資料夾> <目標資料夾>

# 轉換單一檔案
uv run docx2md.py <來源檔案.docx> <目標檔案.md>
```

**範例：**

```bash
# 將 docs/reports 中的所有 docx 檔案轉換到 target/reports
uv run docx2md.py docs/reports target/reports

# 轉換單一文件
uv run docx2md.py docs/report.docx target/report.md
```

### md2pangu.py

使用「盤古之白」格式化 Markdown 檔案 - 自動在中文、日文、韓文字元與英文字母/數字之間加入空格。

**功能：**
- 批次格式化整個資料夾（含子資料夾）
- 格式化單一檔案
- 保留目標資料夾中的資料夾結構
- 維持原始檔案名稱
- 自動建立目標資料夾（如果不存在）
- UTF-8 編碼支援國際字元
- 採用 [pangu.py](https://github.com/vinta/pangu.py) 技術

**使用方式：**

```bash
# 格式化整個資料夾（含子資料夾）
uv run md2pangu.py <來源資料夾> <目標資料夾>

# 格式化單一檔案
uv run md2pangu.py <來源檔案.md> <目標檔案.md>
```

**範例：**

```bash
# 將 target/reports 中的所有 md 檔案格式化到 pangu/reports
uv run md2pangu.py target/reports pangu/reports

# 格式化單一文件
uv run md2pangu.py target/report.md pangu/report.md
```

**格式化效果：**

- `當你凝視著bug，bug也凝視著你` → `當你凝視著 bug，bug 也凝視著你`
- `與PM戰鬥的人，應當小心自己不要成為PM` → `與 PM 戰鬥的人，應當小心自己不要成為 PM`
- `使用Python3.12版本` → `使用 Python3.12 版本`

### raw2md.py

將原始 Markdown 檔案轉換為更標準的 Markdown 格式 - 自動加入標題標記和段落換行標記。

**功能：**
- 批次轉換整個資料夾（含子資料夾）
- 轉換單一檔案
- 保留目標資料夾中的資料夾結構
- 維持原始檔案名稱
- 自動建立目標資料夾（如果不存在）
- UTF-8 編碼支援國際字元

**轉換規則：**
1. 文件第一行加上 `#` (H1 標題)
2. 每個日期行（格式：`數字/數字 星期`）加上 `##` (H2 標題)
3. 每一段內文最後加上兩個空格（Markdown 換行標記）
4. 空行保持不變

**使用方式：**

```bash
# 轉換整個資料夾（含子資料夾）
uv run raw2md.py <來源資料夾> <目標資料夾>

# 轉換單一檔案
uv run raw2md.py <來源檔案.md> <目標檔案.md>
```

**範例：**

```bash
# 將 pangu/Diary 中的所有 md 檔案轉換到 final/Diary
uv run raw2md.py pangu/Diary final/Diary

# 轉換單一文件
uv run raw2md.py pangu/diary.md final/diary.md
```

**轉換效果：**

原始格式：
```
日記 2025/10/1-31

10/1 三
第一段內文。
第二段內文。

10/2 四
第一段內文。
第二段內文。
```

轉換後：
```markdown
# 日記 2025/10/1-31

## 10/1 三
第一段內文。  
第二段內文。  

## 10/2 四
第一段內文。  
第二段內文。  
```

## 授權

MIT License