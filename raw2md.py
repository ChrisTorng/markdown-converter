"""
將原始 markdown 檔案轉換為更標準的 markdown 格式

轉換規則:
1. 文件第一行加上 # (h1)
2. 每個日期行加上 ## (h2)
3. 每個段落最後加上兩個空格 (br)，但空行不修改

使用方式:
1. 轉換整個資料夾（含子資料夾）:
   python raw2md.py <來源資料夾> <目標資料夾>
   
2. 轉換單一檔案:
   python raw2md.py <來源檔案.md> <目標檔案.md>
"""

import sys
import os
import re
from pathlib import Path


def is_date_line(line: str) -> bool:
    """
    判斷是否為日期行
    格式: 數字/數字 星期
    例如: 10/1 三, 1/1 三
    
    Args:
        line: 要檢查的行
        
    Returns:
        是否為日期行
    """
    # 匹配格式: 數字/數字 中文字（星期）
    pattern = r'^\d{1,2}/\d{1,2}\s+[一二三四五六日]'
    return bool(re.match(pattern, line.strip()))


def convert_content(content: str) -> str:
    """
    轉換內文格式
    
    Args:
        content: 原始內文
        
    Returns:
        轉換後的內文
    """
    lines = content.split('\n')
    result_lines = []
    is_first_line = True
    
    for i, line in enumerate(lines):
        # 空行直接保留
        if not line.strip():
            result_lines.append(line)
            continue
        
        # 第一行加上 # (h1)
        if is_first_line:
            result_lines.append(f"# {line}")
            is_first_line = False
            continue
        
        # 日期行加上 ## (h2)
        if is_date_line(line):
            result_lines.append(f"## {line}")
            continue
        
        # 一般內文行：所有內文行都加上兩個空格
        result_lines.append(f"{line}  ")
    
    return '\n'.join(result_lines)


def convert_md_file(source_file: Path, target_file: Path):
    """
    將單一 md 檔案轉換為標準 markdown 格式
    
    Args:
        source_file: 來源 md 檔案路徑
        target_file: 目標 md 檔案路徑
    """
    try:
        print(f"轉換中: {source_file} -> {target_file}")
        
        # 讀取原始檔案
        with open(source_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 轉換內文
        converted_content = convert_content(content)
        
        # 確保目標資料夾存在
        target_file.parent.mkdir(parents=True, exist_ok=True)
        
        # 寫入目標檔案
        with open(target_file, 'w', encoding='utf-8') as f:
            f.write(converted_content)
        
        print(f"✓ 完成: {target_file}")
        return True
        
    except Exception as e:
        print(f"✗ 錯誤: 無法轉換 {source_file}")
        print(f"  原因: {str(e)}")
        return False


def convert_folder(source_dir: Path, target_dir: Path):
    """
    轉換資料夾內所有 md 檔案（含子資料夾）
    
    Args:
        source_dir: 來源資料夾路徑
        target_dir: 目標資料夾路徑
    """
    # 找出所有 md 檔案
    md_files = list(source_dir.rglob("*.md"))
    
    if not md_files:
        print(f"在 {source_dir} 中找不到任何 .md 檔案")
        return
    
    print(f"找到 {len(md_files)} 個 md 檔案")
    print("-" * 60)
    
    success_count = 0
    fail_count = 0
    
    # 轉換每個檔案
    for source_file in md_files:
        # 計算相對路徑
        relative_path = source_file.relative_to(source_dir)
        
        # 建立目標檔案路徑（保留資料夾結構）
        target_file = target_dir / relative_path
        
        # 轉換檔案
        if convert_md_file(source_file, target_file):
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
    # 轉換檔案
    if convert_md_file(source_file, target_file):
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
        if not source_path.suffix.lower() == '.md':
            print(f"錯誤: 來源檔案必須是 .md 格式: {source_path}")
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
