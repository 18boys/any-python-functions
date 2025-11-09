"""
Markdown processor module - Parse and structure Markdown content
"""

import re
from typing import List, Dict, Any
from enum import Enum


class BlockType(Enum):
    """Markdown block types"""
    HEADING = "heading"
    PARAGRAPH = "paragraph"
    CODE_BLOCK = "code_block"
    LIST_ITEM = "list_item"
    ORDERED_LIST = "ordered_list"
    UNORDERED_LIST = "unordered_list"
    BLOCKQUOTE = "blockquote"
    TABLE = "table"
    FORMULA_BLOCK = "formula_block"
    HORIZONTAL_RULE = "horizontal_rule"


class MarkdownParser:
    """Parse Markdown into structured blocks"""

    def __init__(self):
        self.blocks = []

    def parse(self, markdown: str) -> List[Dict[str, Any]]:
        """
        Parse markdown content into structured blocks

        Args:
            markdown: Markdown content string

        Returns:
            List of block dictionaries
        """
        lines = markdown.split('\n')
        self.blocks = []
        i = 0

        while i < len(lines):
            line = lines[i]

            # Skip empty lines
            if not line.strip():
                i += 1
                continue

            # Block formula ($$...$$)
            if line.strip().startswith('$$'):
                i = self._parse_formula_block(lines, i)
                continue

            # Code block (```...```)
            if line.strip().startswith('```'):
                i = self._parse_code_block(lines, i)
                continue

            # Heading (# ## ###)
            if line.startswith('#'):
                self._parse_heading(line)
                i += 1
                continue

            # Horizontal rule (---, ***, ___)
            if re.match(r'^(\*\*\*|---|___)$', line.strip()):
                self.blocks.append({'type': BlockType.HORIZONTAL_RULE})
                i += 1
                continue

            # Unordered list (-, *, +)
            if re.match(r'^[\s]*[-*+]\s+', line):
                i = self._parse_list(lines, i, ordered=False)
                continue

            # Ordered list (1. 2. 3.)
            if re.match(r'^[\s]*\d+\.\s+', line):
                i = self._parse_list(lines, i, ordered=True)
                continue

            # Blockquote (>)
            if line.startswith('>'):
                i = self._parse_blockquote(lines, i)
                continue

            # Table (| ... |)
            if '|' in line:
                i = self._parse_table(lines, i)
                continue

            # Default: paragraph
            i = self._parse_paragraph(lines, i)

        return self.blocks

    def _parse_heading(self, line: str):
        """Parse heading line"""
        match = re.match(r'^(#{1,6})\s+(.+)$', line)
        if match:
            level = len(match.group(1))
            text = match.group(2).strip()
            self.blocks.append({
                'type': BlockType.HEADING,
                'level': level,
                'text': text
            })

    def _parse_paragraph(self, lines: List[str], start: int) -> int:
        """Parse paragraph (one or more lines)"""
        text_lines = []
        i = start

        while i < len(lines):
            line = lines[i]

            # Stop at empty line or special markers
            if not line.strip():
                break
            if line.startswith('#') or line.startswith('```') or line.startswith('$$'):
                break
            if re.match(r'^[\s]*[-*+]\s+', line) or re.match(r'^[\s]*\d+\.\s+', line):
                break
            if line.startswith('>'):
                break
            if '|' in line and i + 1 < len(lines) and '|' in lines[i + 1]:
                break

            text_lines.append(line)
            i += 1

        if text_lines:
            self.blocks.append({
                'type': BlockType.PARAGRAPH,
                'text': ' '.join(text_lines).strip()
            })

        return i

    def _parse_code_block(self, lines: List[str], start: int) -> int:
        """Parse code block (```...```)"""
        first_line = lines[start].strip()
        language = first_line[3:].strip() if len(first_line) > 3 else ''

        code_lines = []
        i = start + 1

        while i < len(lines):
            if lines[i].strip().startswith('```'):
                i += 1
                break
            code_lines.append(lines[i])
            i += 1

        self.blocks.append({
            'type': BlockType.CODE_BLOCK,
            'language': language,
            'code': '\n'.join(code_lines)
        })

        return i

    def _parse_formula_block(self, lines: List[str], start: int) -> int:
        """Parse formula block ($$...$$)"""
        formula_lines = []
        i = start + 1

        while i < len(lines):
            if lines[i].strip() == '$$':
                i += 1
                break
            formula_lines.append(lines[i])
            i += 1

        self.blocks.append({
            'type': BlockType.FORMULA_BLOCK,
            'formula': '\n'.join(formula_lines).strip()
        })

        return i

    def _parse_list(self, lines: List[str], start: int, ordered: bool) -> int:
        """Parse list (ordered or unordered)"""
        items = []
        i = start

        pattern = r'^[\s]*\d+\.\s+(.+)$' if ordered else r'^[\s]*[-*+]\s+(.+)$'

        while i < len(lines):
            line = lines[i]
            match = re.match(pattern, line)

            if not match:
                if not line.strip():  # Empty line ends list
                    break
                if not line.startswith('  '):  # Not indented continuation
                    break

            if match:
                items.append(match.group(1).strip())
            i += 1

        if items:
            list_type = BlockType.ORDERED_LIST if ordered else BlockType.UNORDERED_LIST
            self.blocks.append({
                'type': list_type,
                'items': items
            })

        return i

    def _parse_blockquote(self, lines: List[str], start: int) -> int:
        """Parse blockquote (> ...)"""
        quote_lines = []
        i = start

        while i < len(lines):
            line = lines[i]
            if not line.startswith('>'):
                break
            quote_lines.append(line[1:].strip())
            i += 1

        if quote_lines:
            self.blocks.append({
                'type': BlockType.BLOCKQUOTE,
                'text': ' '.join(quote_lines)
            })

        return i

    def _parse_table(self, lines: List[str], start: int) -> int:
        """Parse table (| col1 | col2 |)"""
        table_lines = []
        i = start

        # Collect all table lines
        while i < len(lines) and '|' in lines[i]:
            table_lines.append(lines[i])
            i += 1

        if len(table_lines) < 2:
            # Not a valid table, treat as paragraph
            return self._parse_paragraph(lines, start)

        # Parse header
        header = [cell.strip() for cell in table_lines[0].split('|')[1:-1]]

        # Skip separator line
        # Parse rows
        rows = []
        for line in table_lines[2:]:
            row = [cell.strip() for cell in line.split('|')[1:-1]]
            if row:
                rows.append(row)

        self.blocks.append({
            'type': BlockType.TABLE,
            'header': header,
            'rows': rows
        })

        return i
