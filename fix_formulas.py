#!/usr/bin/env python3
"""
Markdown Formula Fixer - 自动修正公式格式
将 $ 公式 $ 格式转换为标准的 $$公式$$ 或 $公式$ 格式
"""

import re
import sys
from pathlib import Path

def fix_formulas(content):
    """
    Fix formula formats in markdown content
    """
    changes = []
    
    # Pattern 1: Fix $ \n formula \n $ -> $$\nformula\n$$
    # 匹配跨行的公式（单个 $ 开头和结尾，中间有换行）
    pattern1 = r'\$\s*\n((?:(?!\$)[\s\S])*?)\n\s*\$'
    
    def replace1(match):
        formula = match.group(1).strip()
        changes.append(f"Fixed block formula: {formula[:50]}...")
        return f'$$\n{formula}\n$$'
    
    content = re.sub(pattern1, replace1, content)
    
    # Pattern 2: Fix $ formula $ (with spaces) -> $formula$ (inline)
    # 但要小心不要影响 $$ 格式
    pattern2 = r'(?<!\$)\$\s+([^\$\n]+?)\s+\$(?!\$)'
    
    def replace2(match):
        formula = match.group(1).strip()
        # 如果公式很长，可能是独立公式，应该用 $$
        if len(formula) > 50 or '\n' in formula:
            changes.append(f"Fixed long formula to block: {formula[:50]}...")
            return f'$$\n{formula}\n$$'
        else:
            changes.append(f"Fixed inline formula: {formula[:30]}...")
            return f'${formula}$'
    
    content = re.sub(pattern2, replace2, content)
    
    return content, changes

def main():
    if len(sys.argv) < 2:
        print("Markdown Formula Fixer")
        print("=" * 50)
        print("\n自动修正 Markdown 文件中的公式格式")
        print("\n用法:")
        print(f"  {sys.argv[0]} <input.md> [output.md]")
        print("\n示例:")
        print(f"  {sys.argv[0]} input.md              # 覆盖原文件")
        print(f"  {sys.argv[0]} input.md fixed.md     # 保存到新文件")
        print("\n修正内容:")
        print("  • $ \\n formula \\n $ → $$\\nformula\\n$$")
        print("  • $ formula $ → $formula$")
        print("  • 保留已正确格式的公式")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else input_file
    
    input_path = Path(input_file)
    output_path = Path(output_file)
    
    if not input_path.exists():
        print(f"✗ 错误: 文件不存在: {input_file}")
        sys.exit(1)
    
    # 读取文件
    print(f"📖 Reading: {input_file}")
    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            original_content = f.read()
    except Exception as e:
        print(f"✗ 读取文件错误: {e}")
        sys.exit(1)
    
    # 修正公式
    print(f"🔧 Fixing formulas...")
    fixed_content, changes = fix_formulas(original_content)
    
    # 报告变更
    if changes:
        print(f"\n✓ Made {len(changes)} changes:")
        for i, change in enumerate(changes[:10], 1):  # 只显示前10个
            print(f"   {i}. {change}")
        if len(changes) > 10:
            print(f"   ... and {len(changes) - 10} more changes")
    else:
        print("ℹ️  No formulas needed fixing")
    
    # 保存文件
    if input_file == output_file:
        # 备份原文件
        backup_path = input_path.with_suffix(input_path.suffix + '.backup')
        print(f"\n💾 Creating backup: {backup_path}")
        with open(backup_path, 'w', encoding='utf-8') as f:
            f.write(original_content)
    
    print(f"💾 Saving to: {output_file}")
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(fixed_content)
        print(f"✓ Success! File saved: {output_file}")
        
        if changes:
            print(f"\n💡 Next step:")
            print(f"   python3 md2docx_enhanced.py {output_file}")
    except Exception as e:
        print(f"✗ 保存文件错误: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
