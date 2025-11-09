#!/usr/bin/env python3
"""
Test script for the Markdown to DOCX converter
"""

from src.converter import MarkdownToDocxConverter

# Test markdown content
test_markdown = """# Test Document

## Introduction

This is a **test document** with *italic* text and `inline code`.

## Lists

### Ordered List
1. First item
2. Second item
3. Third item

### Unordered List
- Item A
- Item B
- Item C

## Formulas

Inline formula: The famous equation $E=mc^2$ by Einstein.

Block formula:

$$
x = \\frac{-b \\pm \\sqrt{b^2-4ac}}{2a}
$$

## Code Block

```python
def hello_world():
    print("Hello, World!")
    return True
```

## Table

| Name | Age | City |
|------|-----|------|
| Alice | 25 | NYC |
| Bob | 30 | LA |

## Blockquote

> This is a quote.
> It can span multiple lines.

---

**End of test document**
"""

def main():
    print("=" * 60)
    print("Testing Markdown to DOCX Converter")
    print("=" * 60)

    try:
        print("\n1. Creating converter...")
        converter = MarkdownToDocxConverter()
        print("   ✓ Converter created")

        print("\n2. Converting markdown to DOCX...")
        docx_bytes = converter.convert(test_markdown)
        print(f"   ✓ Conversion successful ({len(docx_bytes)} bytes)")

        print("\n3. Saving to file...")
        output_file = "test_output.docx"
        with open(output_file, 'wb') as f:
            f.write(docx_bytes)
        print(f"   ✓ File saved: {output_file}")

        print("\n" + "=" * 60)
        print("✓ All tests passed!")
        print("=" * 60)
        print(f"\nOpen {output_file} to verify the conversion.")

    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0

if __name__ == '__main__':
    exit(main())
