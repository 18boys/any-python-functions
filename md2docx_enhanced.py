#!/usr/bin/env python3
"""
Markdown to Word converter - Enhanced version with better formula support
"""

import subprocess
import sys
import os
from pathlib import Path

def check_pandoc():
    """Check pandoc version and capabilities"""
    try:
        result = subprocess.run(['pandoc', '--version'], 
                              capture_output=True, 
                              text=True, 
                              check=True)
        version_line = result.stdout.split('\n')[0]
        print(f"✓ {version_line}")
        
        # Check version number
        version = version_line.split()[1]
        major, minor = map(int, version.split('.')[:2])
        
        if major < 2 or (major == 2 and minor < 11):
            print("⚠️  Warning: Pandoc version is old. Recommend 2.11 or newer for best formula support")
            return True
        
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("✗ Error: pandoc is not installed")
        print("  Install from: https://pandoc.org/installing.html")
        return False

def diagnose_markdown(file_path):
    """Diagnose markdown file for common issues"""
    print("\n🔍 Diagnosing markdown file...")
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check for different formula formats
    single_dollar = content.count('$') - content.count('$$') * 2
    double_dollar = content.count('$$')
    
    print(f"   Found {single_dollar} single $ symbols")
    print(f"   Found {double_dollar // 2} $$ formula blocks")
    
    # Check for potential issues
    if '$ ' in content or ' $' in content:
        print("   ⚠️  Found formulas with spaces after $, which may cause issues")
        print("   💡 Tip: Use $formula$ (no spaces) or $$\\nformula\\n$$")
    
    # Check file encoding
    try:
        content.encode('utf-8')
        print("   ✓ File encoding is UTF-8")
    except UnicodeEncodeError:
        print("   ⚠️  File may have encoding issues")

def convert_md_to_docx(input_file, output_file=None, diagnose=True):
    """
    Convert markdown file to docx with enhanced formula support
    """
    input_path = Path(input_file)
    
    # Validate input file
    if not input_path.exists():
        print(f"✗ Error: Input file not found: {input_file}")
        return False
    
    if not input_path.suffix.lower() in ['.md', '.markdown']:
        print(f"✗ Error: Input file must be markdown (.md or .markdown)")
        return False
    
    # Run diagnostics
    if diagnose:
        diagnose_markdown(input_path)
    
    # Determine output file
    if output_file is None:
        output_path = input_path.with_suffix('.docx')
    else:
        output_path = Path(output_file)
        if output_path.suffix.lower() != '.docx':
            output_path = output_path.with_suffix('.docx')
    
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Enhanced pandoc command with explicit math support
    cmd = [
        'pandoc',
        str(input_path),
        '-o', str(output_path),
        '--from', 'markdown+tex_math_dollars+tex_math_double_backslash',
        '--to', 'docx',
        '--standalone',
        '--highlight-style=tango',
        '--reference-doc=' if False else '',  # Can add custom reference
    ]
    
    # Remove empty reference-doc parameter
    cmd = [c for c in cmd if c]
    
    print(f"\n📄 Converting: {input_path.name}")
    print(f"📝 Output to: {output_path}")
    print(f"⚙️  Running pandoc with enhanced formula support...")
    print(f"   Command: {' '.join(cmd[:5])}...")
    
    try:
        result = subprocess.run(cmd, 
                              capture_output=True, 
                              text=True, 
                              check=True)
        
        size = output_path.stat().st_size
        size_str = f"{size / 1024:.1f} KB" if size < 1024*1024 else f"{size / (1024*1024):.1f} MB"
        
        print(f"\n✓ Success! File created: {output_path}")
        print(f"  Size: {size_str}")
        print(f"\n💡 Tips:")
        print(f"   • Open in Word to verify formulas are correctly displayed")
        print(f"   • If formulas don't render, try updating Pandoc")
        print(f"   • Use $$\\nformula\\n$$ format for best results")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"\n✗ Error during conversion:")
        print(f"  {e.stderr}")
        print(f"\n🔧 Troubleshooting:")
        print(f"   1. Check if markdown syntax is valid")
        print(f"   2. Update Pandoc: https://pandoc.org/installing.html")
        print(f"   3. Run with --no-diagnose to skip diagnostics")
        return False

def main():
    """Main function"""
    # Parse arguments
    args = sys.argv[1:]
    diagnose = '--no-diagnose' not in args
    args = [a for a in args if not a.startswith('--')]
    
    if len(args) < 1:
        print("Markdown to Word Converter - Enhanced Edition")
        print("=" * 60)
        print("\nUsage:")
        print(f"  {sys.argv[0]} <input.md> [output.docx] [--no-diagnose]")
        print("\nExamples:")
        print(f"  {sys.argv[0]} report.md")
        print(f"  {sys.argv[0]} report.md output.docx")
        print(f"  {sys.argv[0]} report.md --no-diagnose")
        print("\nEnhancements:")
        print("  • Better formula support with explicit math extensions")
        print("  • File diagnostics to detect common issues")
        print("  • Version checking and recommendations")
        print("  • Detailed error reporting")
        print("\nFormula Format Tips:")
        print("  • Block formulas: $$\\nE=mc^2\\n$$ (double $$ with newlines)")
        print("  • Inline formulas: $E=mc^2$ (single $ without spaces)")
        print("  • Avoid: $ E=mc^2 $ (spaces after $)")
        sys.exit(1)
    
    # Check pandoc
    if not check_pandoc():
        sys.exit(1)
    
    # Get arguments
    input_file = args[0]
    output_file = args[1] if len(args) > 1 else None
    
    # Convert
    success = convert_md_to_docx(input_file, output_file, diagnose)
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()
