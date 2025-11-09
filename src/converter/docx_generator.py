"""
DOCX Generator module - Convert Markdown to DOCX using python-docx (Pure Python)
"""

import re
import io
from typing import Optional
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

from .formula_fixer import fix_formulas
from .markdown_processor import MarkdownParser, BlockType


class MarkdownToDocxConverter:
    """Convert Markdown content to DOCX document using python-docx"""

    def __init__(self):
        self.document = None
        self.parser = MarkdownParser()

    def convert(self, markdown_content: str) -> bytes:
        """
        Convert markdown content to DOCX bytes

        Args:
            markdown_content: Markdown string

        Returns:
            DOCX file as bytes

        Raises:
            Exception: If conversion fails
        """
        # Fix formulas first
        fixed_content, _ = fix_formulas(markdown_content)

        # Create document
        self.document = Document()
        self._set_document_styles()

        # Parse markdown
        blocks = self.parser.parse(fixed_content)

        # Render blocks to document
        for block in blocks:
            self._render_block(block)

        # Save to bytes
        docx_bytes = io.BytesIO()
        self.document.save(docx_bytes)
        docx_bytes.seek(0)

        return docx_bytes.getvalue()

    def _set_document_styles(self):
        """Set default document styles"""
        # Set default font
        style = self.document.styles['Normal']
        font = style.font
        font.name = 'Arial'
        font.size = Pt(11)

    def _render_block(self, block: dict):
        """Render a single block to the document"""
        block_type = block['type']

        if block_type == BlockType.HEADING:
            self._render_heading(block)
        elif block_type == BlockType.PARAGRAPH:
            self._render_paragraph(block)
        elif block_type == BlockType.CODE_BLOCK:
            self._render_code_block(block)
        elif block_type == BlockType.FORMULA_BLOCK:
            self._render_formula_block(block)
        elif block_type == BlockType.UNORDERED_LIST:
            self._render_list(block, ordered=False)
        elif block_type == BlockType.ORDERED_LIST:
            self._render_list(block, ordered=True)
        elif block_type == BlockType.BLOCKQUOTE:
            self._render_blockquote(block)
        elif block_type == BlockType.TABLE:
            self._render_table(block)
        elif block_type == BlockType.HORIZONTAL_RULE:
            self._render_horizontal_rule()

    def _render_heading(self, block: dict):
        """Render heading"""
        level = block['level']
        text = block['text']

        # Use built-in heading styles
        heading_style = f'Heading {level}'
        paragraph = self.document.add_heading(level=level)
        paragraph.text = ''  # Clear default text
        self._add_formatted_text(paragraph, text)

    def _render_paragraph(self, block: dict):
        """Render paragraph with inline formatting"""
        text = block['text']
        paragraph = self.document.add_paragraph()
        self._add_formatted_text(paragraph, text)

    def _add_formatted_text(self, paragraph, text: str):
        """
        Add text with inline formatting (bold, italic, code, formulas)
        """
        # Pattern for inline elements
        # Matches: **bold**, *italic*, `code`, $formula$, [link](url)
        pattern = r'(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`|\$[^$\n]+\$|\[([^\]]+)\]\(([^)]+)\))'

        last_end = 0
        for match in re.finditer(pattern, text):
            # Add text before match
            if match.start() > last_end:
                paragraph.add_run(text[last_end:match.start()])

            matched_text = match.group(0)

            # Bold: **text**
            if matched_text.startswith('**') and matched_text.endswith('**'):
                run = paragraph.add_run(matched_text[2:-2])
                run.bold = True

            # Italic: *text*
            elif matched_text.startswith('*') and matched_text.endswith('*'):
                run = paragraph.add_run(matched_text[1:-1])
                run.italic = True

            # Code: `text`
            elif matched_text.startswith('`') and matched_text.endswith('`'):
                run = paragraph.add_run(matched_text[1:-1])
                run.font.name = 'Courier New'
                run.font.size = Pt(10)
                run.font.color.rgb = RGBColor(220, 50, 47)

            # Formula: $text$
            elif matched_text.startswith('$') and matched_text.endswith('$'):
                formula_text = matched_text[1:-1]
                run = paragraph.add_run(formula_text)
                run.italic = True
                run.font.name = 'Cambria Math'

            # Link: [text](url)
            elif matched_text.startswith('['):
                link_text = match.group(2)
                url = match.group(3)
                self._add_hyperlink(paragraph, link_text, url)

            last_end = match.end()

        # Add remaining text
        if last_end < len(text):
            paragraph.add_run(text[last_end:])

    def _add_hyperlink(self, paragraph, text: str, url: str):
        """
        Add a hyperlink to a paragraph
        This is a workaround since python-docx doesn't have built-in hyperlink support
        """
        # For now, just add the text with the URL in parentheses
        run = paragraph.add_run(f'{text} ({url})')
        run.font.color.rgb = RGBColor(0, 0, 255)
        run.font.underline = True

    def _render_code_block(self, block: dict):
        """Render code block"""
        code = block['code']
        language = block.get('language', '')

        # Add language label if present
        if language:
            label_para = self.document.add_paragraph()
            label_run = label_para.add_run(f'[{language}]')
            label_run.font.size = Pt(9)
            label_run.font.color.rgb = RGBColor(128, 128, 128)

        # Add code with monospace font
        code_para = self.document.add_paragraph()
        code_run = code_para.add_run(code)
        code_run.font.name = 'Courier New'
        code_run.font.size = Pt(10)

        # Add background color (light gray)
        # Note: Background shading is limited in python-docx
        paragraph_format = code_para.paragraph_format
        paragraph_format.left_indent = Inches(0.25)

    def _render_formula_block(self, block: dict):
        """Render block formula"""
        formula = block['formula']

        para = self.document.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER

        run = para.add_run(formula)
        run.font.name = 'Cambria Math'
        run.font.size = Pt(12)
        run.italic = True

    def _render_list(self, block: dict, ordered: bool):
        """Render list (ordered or unordered)"""
        items = block['items']

        for i, item in enumerate(items):
            para = self.document.add_paragraph()

            if ordered:
                # Ordered list: 1. 2. 3.
                prefix = f'{i + 1}. '
            else:
                # Unordered list: •
                prefix = '• '

            para.add_run(prefix).bold = True
            self._add_formatted_text(para, item)

            # Indent
            para.paragraph_format.left_indent = Inches(0.25)

    def _render_blockquote(self, block: dict):
        """Render blockquote"""
        text = block['text']

        para = self.document.add_paragraph()
        self._add_formatted_text(para, text)

        # Style as blockquote
        para.paragraph_format.left_indent = Inches(0.5)
        run = para.runs[0] if para.runs else para.add_run()
        run.font.italic = True
        run.font.color.rgb = RGBColor(100, 100, 100)

    def _render_table(self, block: dict):
        """Render table"""
        header = block['header']
        rows = block['rows']

        # Create table
        table = self.document.add_table(rows=len(rows) + 1, cols=len(header))
        table.style = 'Light Grid Accent 1'

        # Add header
        header_cells = table.rows[0].cells
        for i, cell_text in enumerate(header):
            cell = header_cells[i]
            cell.text = cell_text
            # Make header bold
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.bold = True

        # Add rows
        for row_idx, row_data in enumerate(rows):
            row_cells = table.rows[row_idx + 1].cells
            for col_idx, cell_text in enumerate(row_data):
                if col_idx < len(row_cells):
                    row_cells[col_idx].text = cell_text

        # Add spacing after table
        self.document.add_paragraph()

    def _render_horizontal_rule(self):
        """Render horizontal rule"""
        para = self.document.add_paragraph()
        para.add_run('_' * 50)
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER


def check_pandoc() -> bool:
    """
    Placeholder for compatibility - pure python version doesn't need pandoc

    Returns:
        True always
    """
    return True


def convert_markdown_to_docx(markdown_content: str) -> bytes:
    """
    Convenience function to convert markdown to docx

    Args:
        markdown_content: Markdown string

    Returns:
        DOCX file as bytes
    """
    converter = MarkdownToDocxConverter()
    return converter.convert(markdown_content)
