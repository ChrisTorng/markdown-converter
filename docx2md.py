"""
將 docx 檔案轉換為 markdown 檔案的工具

使用方式:
1. 轉換整個資料夾（含子資料夾）:
   python docx2md.py <來源資料夾> <目標資料夾>
   
2. 轉換單一檔案:
   python docx2md.py <來源檔案.docx> <目標檔案.md>
"""

import sys
import os
from pathlib import Path
from markitdown import MarkItDown


def convert_docx_to_md(source_file: Path, target_file: Path, md_converter: MarkItDown):
    """
    將單一 docx 檔案轉換為 markdown 檔案
    
    Args:
        source_file: 來源 docx 檔案路徑
        target_file: 目標 md 檔案路徑
        md_converter: MarkItDown 轉換器實例
    """
    try:
        print(f"轉換中: {source_file} -> {target_file}")
        
        # 轉換檔案
        result = md_converter.convert(str(source_file))
        
        # 確保目標資料夾存在
        target_file.parent.mkdir(parents=True, exist_ok=True)
        
        # 寫入 markdown 檔案
        with open(target_file, 'w', encoding='utf-8') as f:
            f.write(result.text_content)
        
        print(f"✓ 完成: {target_file}")
        return True
        
    except Exception as e:
        print(f"✗ 錯誤: 無法轉換 {source_file}")
        print(f"  原因: {str(e)}")
        return False


def convert_folder(source_dir: Path, target_dir: Path):
    """
    轉換資料夾內所有 docx 檔案（含子資料夾）
    
    Args:
        source_dir: 來源資料夾路徑
        target_dir: 目標資料夾路徑
    """
    # 初始化 MarkItDown 轉換器
    md = MarkItDown(enable_plugins=False)
    
    # 找出所有 docx 檔案
    docx_files = list(source_dir.rglob("*.docx"))
    
    if not docx_files:
        print(f"在 {source_dir} 中找不到任何 .docx 檔案")
        return
    
    print(f"找到 {len(docx_files)} 個 docx 檔案")
    print("-" * 60)
    
    success_count = 0
    fail_count = 0
    
    # 轉換每個檔案
    for source_file in docx_files:
        # 計算相對路徑
        relative_path = source_file.relative_to(source_dir)
        
        # 建立目標檔案路徑（保留資料夾結構，更改副檔名）
        target_file = target_dir / relative_path.with_suffix('.md')
        
        # 轉換檔案
        if convert_docx_to_md(source_file, target_file, md):
            success_count += 1
        else:
            fail_count += 1
    
    print("-" * 60)
    print(f"轉換完成: {success_count} 成功, {fail_count} 失敗")


def convert_single_file(source_file: Path, target_file: Path):
    """
    轉換單一檔案
    
    Args:
        source_file: 來源檔案路徑
        target_file: 目標檔案路徑
    """
    # 初始化 MarkItDown 轉換器
    md = MarkItDown(enable_plugins=False)
    
    # 轉換檔案
    if convert_docx_to_md(source_file, target_file, md):
        print("✓ 轉換成功")
    else:
        print("✗ 轉換失敗")


def main():
    """主程式"""
    if len(sys.argv) != 3:
        print(__doc__)
        print("\n錯誤: 需要提供 2 個參數")
        sys.exit(1)
    
    source_path = Path(sys.argv[1])
    target_path = Path(sys.argv[2])
    
    # 檢查來源是否存在
    if not source_path.exists():
        print(f"錯誤: 來源路徑不存在: {source_path}")
        sys.exit(1)
    
    # 判斷是檔案還是資料夾
    if source_path.is_file():
        # 單一檔案轉換
        if not source_path.suffix.lower() == '.docx':
            print(f"錯誤: 來源檔案必須是 .docx 格式: {source_path}")
            sys.exit(1)
        
        convert_single_file(source_path, target_path)
        
    elif source_path.is_dir():
        # 資料夾轉換
        convert_folder(source_path, target_path)
        
    else:
        print(f"錯誤: 無效的來源路徑: {source_path}")
        sys.exit(1)


if __name__ == "__main__":
    main()
