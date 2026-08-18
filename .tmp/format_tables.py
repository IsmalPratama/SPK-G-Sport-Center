import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

def set_cell_border(cell, **kwargs):
    tc = cell._tc
    tcPr = tc.find(qn('w:tcPr'))
    if tcPr is None:
        tcPr = OxmlElement('w:tcPr')
        tc.insert(0, tcPr)
    tcBorders = OxmlElement('w:tcBorders')
    for edge in ('top', 'left', 'bottom', 'right'):
        element = OxmlElement(f'w:{edge}')
        for attr, val in kwargs.items():
            element.set(qn(f'w:{attr}'), str(val))
        tcBorders.append(element)
    tcPr.append(tcBorders)

def set_table_borders(tbl):
    tblPr = tbl._tbl.find(qn('w:tblPr'))
    if tblPr is None:
        tblPr = OxmlElement('w:tblPr')
        tbl._tbl.insert(0, tblPr)
    tblBorders = OxmlElement('w:tblBorders')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        element = OxmlElement(f'w:{edge}')
        element.set(qn('w:val'), 'single')
        element.set(qn('w:sz'), '4')
        element.set(qn('w:space'), '0')
        element.set(qn('w:color'), '000000')
        tblBorders.append(element)
    tblPr.append(tblBorders)

def shade_cell(cell, color):
    tc = cell._tc
    tcPr = tc.find(qn('w:tcPr'))
    if tcPr is None:
        tcPr = OxmlElement('w:tcPr')
        tc.insert(0, tcPr)
    shading = OxmlElement('w:shd')
    shading.set(qn('w:fill'), color)
    shading.set(qn('w:val'), 'clear')
    tcPr.append(shading)

def format_cell(cell, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER, size=Pt(10)):
    for p in cell.paragraphs:
        p.alignment = align
        for r in p.runs:
            r.font.size = size
            r.font.name = 'Times New Roman'
            r.bold = bold

def set_col_width(cell, width_cm):
    tc = cell._tc
    tcPr = tc.find(qn('w:tcPr'))
    if tcPr is None:
        tcPr = OxmlElement('w:tcPr')
        tc.insert(0, tcPr)
    tcW = OxmlElement('w:tcW')
    tcW.set(qn('w:w'), str(int(width_cm * 567)))
    tcW.set(qn('w:type'), 'dxa')
    tcPr.append(tcW)

# Process all tables
for tbl in doc.tables:
    rows = len(tbl.rows)
    cols = len(tbl.columns)
    
    if rows == 0 or cols == 0:
        continue
    
    # Add table borders
    set_table_borders(tbl)
    
    # Style header row (first row) with bold + shading
    for cell in tbl.rows[0].cells:
        shade_cell(cell, 'D9E2F3')
        format_cell(cell, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    
    # Style data rows
    for r_idx in range(1, rows):
        for c_idx, cell in enumerate(tbl.rows[r_idx].cells):
            # Alternate row shading
            if r_idx % 2 == 0:
                shade_cell(cell, 'F2F2F2')
            format_cell(cell, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER)
            
            # Left-align first column if it contains text labels
            if c_idx == 0:
                t = cell.text.strip()
                if len(t) > 5:  # text labels, not numbers
                    format_cell(cell, align=WD_ALIGN_PARAGRAPH.LEFT)
    
    # Set cell borders for all cells
    for row in tbl.rows:
        for cell in row.cells:
            set_cell_border(cell, val='single', sz='4', space='0', color='000000')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print(f"Formatted {len(doc.tables)} tables with borders and styling!")
