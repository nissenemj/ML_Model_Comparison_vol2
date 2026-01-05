"""
LAB-opinnäytetyön Word-dokumentin generointi.

LAB-muotoiluvaatimukset:
- Fontti: Times New Roman 12pt
- Riviväli: 1.5
- Marginaalit: 2.5cm
- Otsikkotasot: max 3
"""

from docx import Document
from docx.shared import Pt, Cm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re
from pathlib import Path


def set_document_margins(doc, margin_cm=2.5):
    """Aseta dokumentin marginaalit."""
    for section in doc.sections:
        section.top_margin = Cm(margin_cm)
        section.bottom_margin = Cm(margin_cm)
        section.left_margin = Cm(margin_cm)
        section.right_margin = Cm(margin_cm)


def configure_styles(doc):
    """Konfiguroi LAB-tyylit."""
    # Normal style
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    style.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    style.paragraph_format.space_after = Pt(6)

    # Heading 1
    h1 = doc.styles['Heading 1']
    h1.font.name = 'Times New Roman'
    h1.font.size = Pt(14)
    h1.font.bold = True
    h1.paragraph_format.space_before = Pt(18)
    h1.paragraph_format.space_after = Pt(12)

    # Heading 2
    h2 = doc.styles['Heading 2']
    h2.font.name = 'Times New Roman'
    h2.font.size = Pt(12)
    h2.font.bold = True
    h2.paragraph_format.space_before = Pt(12)
    h2.paragraph_format.space_after = Pt(6)

    # Heading 3
    h3 = doc.styles['Heading 3']
    h3.font.name = 'Times New Roman'
    h3.font.size = Pt(12)
    h3.font.bold = True
    h3.font.italic = True
    h3.paragraph_format.space_before = Pt(12)
    h3.paragraph_format.space_after = Pt(6)


def add_page_break(doc):
    """Lisää sivunvaihto."""
    doc.add_page_break()


def process_markdown_line(doc, line, in_code_block, in_table, table_rows):
    """Käsittele yksittäinen markdown-rivi."""
    line = line.rstrip()

    # Sivunvaihto
    if line.strip() == '\\newpage':
        add_page_break(doc)
        return in_code_block, in_table, table_rows

    # Koodilohkon alku/loppu
    if line.startswith('```'):
        if not in_code_block:
            in_code_block = True
        else:
            in_code_block = False
        return in_code_block, in_table, table_rows

    # Koodilohkon sisältö
    if in_code_block:
        p = doc.add_paragraph(line)
        p.style = 'Normal'
        run = p.runs[0] if p.runs else p.add_run()
        run.font.name = 'Courier New'
        run.font.size = Pt(10)
        return in_code_block, in_table, table_rows

    # Tyhjä rivi
    if not line.strip():
        if in_table and table_rows:
            # Luo taulukko
            create_table(doc, table_rows)
            table_rows = []
            in_table = False
        return in_code_block, in_table, table_rows

    # Taulukko
    if '|' in line and line.strip().startswith('|'):
        # Ohita erotinrivi
        if set(line.replace('|', '').replace('-', '').replace(':', '').strip()) == set():
            return in_code_block, True, table_rows

        # Parsii taulukon rivi
        cells = [c.strip() for c in line.split('|')[1:-1]]
        if cells:
            table_rows.append(cells)
            in_table = True
        return in_code_block, in_table, table_rows

    # Jos oltiin taulukossa mutta rivi ei ole taulukkoa
    if in_table and table_rows:
        create_table(doc, table_rows)
        table_rows = []
        in_table = False

    # Otsikot
    if line.startswith('# '):
        doc.add_heading(line[2:], level=1)
    elif line.startswith('## '):
        doc.add_heading(line[3:], level=2)
    elif line.startswith('### '):
        doc.add_heading(line[4:], level=3)
    elif line.startswith('> '):
        # Lainaus
        p = doc.add_paragraph(line[2:])
        p.style = 'Normal'
        p.paragraph_format.left_indent = Cm(1)
        p.paragraph_format.first_line_indent = Cm(0)
        for run in p.runs:
            run.italic = True
    elif line.startswith('- ') or line.startswith('* '):
        # Lista
        p = doc.add_paragraph(line[2:], style='List Bullet')
    elif re.match(r'^\d+\. ', line):
        # Numeroitu lista
        text = re.sub(r'^\d+\. ', '', line)
        p = doc.add_paragraph(text, style='List Number')
    elif line.startswith('**') and line.endswith('**'):
        # Lihavoitu kappale
        p = doc.add_paragraph()
        run = p.add_run(line[2:-2])
        run.bold = True
    else:
        # Normaali kappale - käsittele inline-muotoilut
        p = doc.add_paragraph()
        add_formatted_text(p, line)

    return in_code_block, in_table, table_rows


def add_formatted_text(paragraph, text):
    """Lisää muotoiltu teksti kappaleeseen."""
    # Yksinkertainen käsittely: **bold** ja *italic*
    parts = re.split(r'(\*\*.*?\*\*|\*.*?\*|`.*?`)', text)

    for part in parts:
        if not part:
            continue
        if part.startswith('**') and part.endswith('**'):
            run = paragraph.add_run(part[2:-2])
            run.bold = True
        elif part.startswith('*') and part.endswith('*') and not part.startswith('**'):
            run = paragraph.add_run(part[1:-1])
            run.italic = True
        elif part.startswith('`') and part.endswith('`'):
            run = paragraph.add_run(part[1:-1])
            run.font.name = 'Courier New'
            run.font.size = Pt(10)
        else:
            paragraph.add_run(part)


def create_table(doc, rows):
    """Luo taulukko rivitiedoista."""
    if not rows:
        return

    num_cols = max(len(row) for row in rows)
    table = doc.add_table(rows=len(rows), cols=num_cols)
    table.style = 'Table Grid'

    for i, row_data in enumerate(rows):
        row = table.rows[i]
        for j, cell_text in enumerate(row_data):
            if j < num_cols:
                cell = row.cells[j]
                cell.text = cell_text
                # Ensimmäinen rivi lihavoitu (otsikkorivi)
                if i == 0:
                    for paragraph in cell.paragraphs:
                        for run in paragraph.runs:
                            run.bold = True

    # Lisää tyhjä rivi taulukon jälkeen
    doc.add_paragraph()


def markdown_to_docx(md_path, docx_path):
    """Muunna markdown Word-dokumentiksi."""
    # Lue markdown
    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Luo dokumentti
    doc = Document()

    # Konfiguroi
    set_document_margins(doc)
    configure_styles(doc)

    # Käsittele rivit
    lines = content.split('\n')
    in_code_block = False
    in_table = False
    table_rows = []

    for line in lines:
        in_code_block, in_table, table_rows = process_markdown_line(
            doc, line, in_code_block, in_table, table_rows
        )

    # Tallenna
    doc.save(docx_path)
    print(f"Word-dokumentti luotu: {docx_path}")


if __name__ == '__main__':
    # Polut
    script_dir = Path(__file__).parent
    md_path = script_dir / 'oppari_lab_final.md'
    docx_path = script_dir / 'oppari_lab_final_v3.docx'

    # Muunna
    markdown_to_docx(md_path, docx_path)
