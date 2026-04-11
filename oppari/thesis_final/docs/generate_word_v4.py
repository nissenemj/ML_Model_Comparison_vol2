#!/usr/bin/env python3
"""
Markdown to Word converter for thesis document.
Converts oppari_lab_final_v4.md to Word format.
"""

import re
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def setup_styles(doc):
    """Setup document styles for thesis."""
    styles = doc.styles

    # Normal style
    style = styles['Normal']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(12)
    style.paragraph_format.line_spacing = 1.5
    style.paragraph_format.space_after = Pt(6)

    # Heading 1
    style = styles['Heading 1']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(16)
    style.font.bold = True
    style.paragraph_format.space_before = Pt(24)
    style.paragraph_format.space_after = Pt(12)

    # Heading 2
    style = styles['Heading 2']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(14)
    style.font.bold = True
    style.paragraph_format.space_before = Pt(18)
    style.paragraph_format.space_after = Pt(6)

    # Heading 3
    style = styles['Heading 3']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(12)
    style.font.bold = True
    style.paragraph_format.space_before = Pt(12)
    style.paragraph_format.space_after = Pt(6)

def add_table_from_markdown(doc, table_lines):
    """Parse markdown table and add to document."""
    rows = []
    for line in table_lines:
        if '|' in line and not line.strip().startswith('|--') and not re.match(r'^\|[\s\-:]+\|$', line.strip()):
            cells = [c.strip() for c in line.split('|')[1:-1]]
            if cells:
                rows.append(cells)

    if not rows:
        return

    num_cols = len(rows[0])
    table = doc.add_table(rows=len(rows), cols=num_cols)
    table.style = 'Table Grid'

    for i, row_data in enumerate(rows):
        row = table.rows[i]
        for j, cell_text in enumerate(row_data):
            if j < len(row.cells):
                cell = row.cells[j]
                cell.text = cell_text
                # Bold header row
                if i == 0:
                    for paragraph in cell.paragraphs:
                        for run in paragraph.runs:
                            run.bold = True

    doc.add_paragraph()

def parse_inline_formatting(paragraph, text):
    """Parse inline markdown formatting (bold, italic, code)."""
    # Pattern for bold, italic, code
    pattern = r'(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`|[^*`]+)'
    parts = re.findall(pattern, text)

    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            run = paragraph.add_run(part[2:-2])
            run.bold = True
        elif part.startswith('*') and part.endswith('*') and not part.startswith('**'):
            run = paragraph.add_run(part[1:-1])
            run.italic = True
        elif part.startswith('`') and part.endswith('`'):
            run = paragraph.add_run(part[1:-1])
            run.font.name = 'Consolas'
            run.font.size = Pt(10)
        else:
            paragraph.add_run(part)

def convert_md_to_docx(md_path, docx_path):
    """Convert markdown file to Word document."""

    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()

    doc = Document()
    setup_styles(doc)

    # Set margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(3)
        section.right_margin = Cm(2.5)

    lines = content.split('\n')
    i = 0
    in_code_block = False
    code_block_content = []
    table_lines = []
    in_table = False

    while i < len(lines):
        line = lines[i]

        # Code blocks
        if line.strip().startswith('```'):
            if in_code_block:
                # End code block
                p = doc.add_paragraph()
                p.style = 'Normal'
                for code_line in code_block_content:
                    run = p.add_run(code_line + '\n')
                    run.font.name = 'Consolas'
                    run.font.size = Pt(9)
                code_block_content = []
                in_code_block = False
            else:
                in_code_block = True
            i += 1
            continue

        if in_code_block:
            code_block_content.append(line)
            i += 1
            continue

        # Tables
        if '|' in line and line.strip().startswith('|'):
            if not in_table:
                in_table = True
                table_lines = []
            table_lines.append(line)
            i += 1
            continue
        elif in_table:
            add_table_from_markdown(doc, table_lines)
            table_lines = []
            in_table = False

        # Headings
        if line.startswith('# '):
            p = doc.add_paragraph(line[2:].strip(), style='Heading 1')
        elif line.startswith('## '):
            p = doc.add_paragraph(line[3:].strip(), style='Heading 2')
        elif line.startswith('### '):
            p = doc.add_paragraph(line[4:].strip(), style='Heading 3')
        elif line.startswith('#### '):
            p = doc.add_paragraph(line[5:].strip(), style='Heading 3')
            p.runs[0].italic = True

        # Horizontal rule
        elif line.strip() == '---':
            doc.add_paragraph('_' * 50)

        # List items
        elif line.strip().startswith('- ') or line.strip().startswith('* '):
            text = line.strip()[2:]
            p = doc.add_paragraph(style='List Bullet')
            parse_inline_formatting(p, text)

        # Numbered list
        elif re.match(r'^\d+\.\s', line.strip()):
            text = re.sub(r'^\d+\.\s', '', line.strip())
            p = doc.add_paragraph(style='List Number')
            parse_inline_formatting(p, text)

        # Regular paragraph
        elif line.strip():
            p = doc.add_paragraph()
            parse_inline_formatting(p, line.strip())

        i += 1

    # Handle any remaining table
    if in_table and table_lines:
        add_table_from_markdown(doc, table_lines)

    doc.save(docx_path)
    print(f"Document saved to: {docx_path}")

if __name__ == '__main__':
    script_dir = Path(__file__).parent
    md_path = script_dir / 'oppari_lab_final_v4.md'
    docx_path = script_dir / 'oppari_lab_final_v4.docx'

    convert_md_to_docx(md_path, docx_path)
