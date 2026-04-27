#!/usr/bin/env python3
"""
Markdown to Word converter for LAB thesis document.
Converts oppari_lab_final_v4.md to Word format with figures.
"""

import re
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SCRIPT_DIR = Path(__file__).parent
FIG_DIR = SCRIPT_DIR / 'figures'

# Map figure insertion points: heading substring -> [(figure file, caption)]
# Figures are inserted AFTER the heading that matches.
FIGURE_MAP = {
    '5.2 Mallien suorituskyky': [
        ('fig_model_comparison.png', 'Kuvio 5.1. Mallien suorituskykyvertailu (5-fold panel-aikasarjaristvalidointi, R² ja RMSE keskiarvo ± keskihajonta).'),
    ],
    '5.3.2 Mallien sijoitukset': [
        ('fig_cv_folds.png', 'Kuvio 5.2. R² fold-kohtaisesti (testivuodet 2018–2022). COVID-vuosi 2020 tuottaa negatiivisia R²-arvoja lähes kaikille malleille.'),
        ('fig_sanity_check.png', 'Kuvio 5.3. Sanity check: Ridge Lag1 (R² = 0.498) vs. täysfeature-mallit vs. global shuffle -placebo (R² = -0.002).'),
    ],
    '5.4.1 SHAP-arvot': [
        ('fig_shap_importance.png', 'Kuvio 5.4. SHAP-piirretärkeys (Random Forest, Koe A). rolling_mean_3 dominoi, koska se kaappaa lag1-signaalin ja tasoittaa vaihtelua.'),
    ],
    '5.4.2 Tulkinta': [
        ('fig_mean_reversion.png', 'Kuvio 5.5. Mean reversion -rakenne: Ridge Lag1 (ŷ = 24.26 + 0.80·y(t-1)). Punainen viiva: ennustettu, musta katko: ei muutosta, harmaa: tasapainotaso ~121.'),
    ],
    '5.5.2 Tulokset hyvinvointialueittain': [
        ('fig_hva_forecasts.png', 'Kuvio 5.6. HVA-ennusteet: ennustettu muutos 2023→2026 (%). Uudenmaan kehyskunnat nousevat voimakkaimmin (mean reversion).'),
    ],
    'D.2 Kaikki analysoidut muuttujat': [
        ('fig_appendix_correlation.png', 'Kuvio D.1. Korrelaatiomatriisi: yllättävät muuttujat ja ESH-indikaattorit.'),
        ('fig_appendix_partial_corr.png', 'Kuvio D.2. Osittaiskorrelaatio vs. alkuperäinen korrelaatio (Lag1 kontrolloitu).'),
    ],
    'D.3 Piirrevalinnan konsensus': [
        ('fig_appendix_lasso.png', 'Kuvio D.3. LASSO-kertoimet (standardoidut). target_lag1 dominoi; pitkäaikaistyöttömyys (ind_180) on vahvin yllättävä muuttuja.'),
        ('fig_appendix_mi.png', 'Kuvio D.4. Mutual Information -arvot. Ei-lineaaristen riippuvuuksien tarkistus.'),
    ],
    'D.4 Mallin parannus': [
        ('fig_appendix_shap.png', 'Kuvio D.5. SHAP-arvot: Ridge Lag1 + 4 yllättävää muuttujaa.'),
    ],
}


def setup_styles(doc: Document) -> None:
    """Setup document styles for LAB thesis."""
    styles = doc.styles

    # Normal
    style = styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    pf = style.paragraph_format
    pf.line_spacing = 1.5
    pf.space_after = Pt(6)
    pf.space_before = Pt(0)

    # Heading 1 — chapter level
    style = styles['Heading 1']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(16)
    font.bold = True
    font.color.rgb = RGBColor(0, 0, 0)
    pf = style.paragraph_format
    pf.space_before = Pt(36)
    pf.space_after = Pt(12)
    pf.page_break_before = False  # controlled by \newpage

    # Heading 2
    style = styles['Heading 2']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(14)
    font.bold = True
    font.color.rgb = RGBColor(0, 0, 0)
    pf = style.paragraph_format
    pf.space_before = Pt(18)
    pf.space_after = Pt(6)

    # Heading 3
    style = styles['Heading 3']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    font.bold = True
    font.color.rgb = RGBColor(0, 0, 0)
    pf = style.paragraph_format
    pf.space_before = Pt(12)
    pf.space_after = Pt(6)


def set_cell_shading(cell, color: str) -> None:
    """Set cell background color."""
    shading = OxmlElement('w:shd')
    shading.set(qn('w:fill'), color)
    shading.set(qn('w:val'), 'clear')
    cell._tc.get_or_add_tcPr().append(shading)


def add_table_from_markdown(doc: Document, table_lines: list[str]) -> None:
    """Parse markdown table and add to document with formatting."""
    rows = []
    for line in table_lines:
        if '|' in line and not re.match(r'^\|[\s\-:|]+\|$', line.strip()):
            cells = [c.strip() for c in line.split('|')[1:-1]]
            if cells:
                rows.append(cells)

    if not rows:
        return

    num_cols = len(rows[0])
    table = doc.add_table(rows=len(rows), cols=num_cols)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    for i, row_data in enumerate(rows):
        row = table.rows[i]
        for j, cell_text in enumerate(row_data):
            if j < len(row.cells):
                cell = row.cells[j]
                cell.text = ''
                p = cell.paragraphs[0]
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.0

                # Parse bold within cells
                parse_inline_formatting(p, cell_text)

                for run in p.runs:
                    run.font.size = Pt(10)
                    run.font.name = 'Times New Roman'

                # Header row styling
                if i == 0:
                    set_cell_shading(cell, 'D9E2F3')
                    for run in p.runs:
                        run.bold = True

    # Set column widths proportionally
    total_width = Cm(15.5)
    col_width = total_width / num_cols
    for row in table.rows:
        for cell in row.cells:
            cell.width = col_width

    doc.add_paragraph()


def parse_inline_formatting(paragraph, text: str) -> None:
    """Parse inline markdown formatting (bold, italic, code, subscript)."""
    # Handle special subscript patterns first
    text = text.replace('y_{t-1}', 'y(t-1)')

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


def add_figure(doc: Document, fig_name: str, caption: str) -> None:
    """Add a figure with caption to the document."""
    fig_path = FIG_DIR / fig_name
    if not fig_path.exists():
        p = doc.add_paragraph(f'[KUVA PUUTTUU: {fig_name}]')
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        return

    # Add figure
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(str(fig_path), width=Inches(5.5))

    # Add caption
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(4)
    cap.paragraph_format.space_after = Pt(12)
    run = cap.add_run(caption)
    run.font.size = Pt(10)
    run.font.name = 'Times New Roman'
    run.italic = True


def add_page_break(doc: Document) -> None:
    """Add a page break."""
    from docx.enum.text import WD_BREAK
    p = doc.add_paragraph()
    run = p.add_run()
    run.add_break(WD_BREAK.PAGE)


def convert_md_to_docx(md_path: Path, docx_path: Path) -> None:
    """Convert markdown file to Word document with figures."""

    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()

    doc = Document()
    setup_styles(doc)

    # Set margins (LAB standard)
    for section in doc.sections:
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(3.0)
        section.right_margin = Cm(2.5)
        section.header_distance = Cm(1.25)
        section.footer_distance = Cm(1.25)

    lines = content.split('\n')
    i = 0
    in_code_block = False
    code_block_content: list[str] = []
    table_lines: list[str] = []
    in_table = False

    while i < len(lines):
        line = lines[i]

        # Page break
        if line.strip() == '\\newpage':
            if in_table and table_lines:
                add_table_from_markdown(doc, table_lines)
                table_lines = []
                in_table = False
            add_page_break(doc)
            i += 1
            continue

        # Code blocks
        if line.strip().startswith('```'):
            if in_code_block:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(1)
                p.paragraph_format.space_before = Pt(6)
                p.paragraph_format.space_after = Pt(6)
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

        # Headings — also check for figure insertion
        heading_text = None
        if line.startswith('#### '):
            heading_text = line[5:].strip()
            p = doc.add_paragraph(heading_text, style='Heading 3')
            p.runs[0].italic = True
        elif line.startswith('### '):
            heading_text = line[4:].strip()
            doc.add_paragraph(heading_text, style='Heading 3')
        elif line.startswith('## '):
            heading_text = line[3:].strip()
            doc.add_paragraph(heading_text, style='Heading 2')
        elif line.startswith('# '):
            heading_text = line[2:].strip()
            doc.add_paragraph(heading_text, style='Heading 1')

        # Check figure insertion after heading
        if heading_text:
            for trigger, figs in FIGURE_MAP.items():
                if trigger in heading_text:
                    for fig_name, caption in figs:
                        add_figure(doc, fig_name, caption)

        # Horizontal rule (skip, handled by \newpage)
        elif line.strip() == '---':
            pass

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

        # Block quote (Huom: etc.)
        elif line.strip().startswith('>'):
            text = line.strip()[1:].strip()
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1)
            run = p.add_run(text)
            run.italic = True
            run.font.size = Pt(11)

        # Regular paragraph
        elif line.strip():
            p = doc.add_paragraph()
            parse_inline_formatting(p, line.strip())

        i += 1

    # Handle any remaining table
    if in_table and table_lines:
        add_table_from_markdown(doc, table_lines)

    doc.save(str(docx_path))
    print(f"Document saved to: {docx_path}")


if __name__ == '__main__':
    md_path = SCRIPT_DIR / 'oppari_lab_final_v4.md'
    docx_path = SCRIPT_DIR / 'oppari_lab_final_v4.docx'

    convert_md_to_docx(md_path, docx_path)
