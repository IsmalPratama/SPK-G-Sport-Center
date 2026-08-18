import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement, parse_xml

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

# Parse division criteria from existing table 12
t = doc.tables[12]
divisions = []
for ri in range(1, len(t.rows)):
    cells = [c.text.strip() for c in t.rows[ri].cells]
    div_name = cells[1]
    criteria_text = cells[2]
    
    # Parse "Kriteria X%, Kriteria Y%, ..." into list of (kriteria, bobot)
    # Split by comma, but handle "Badminton & Pickleball" cases
    parts = re.split(r',\s*(?=[A-Za-z&])', criteria_text)
    criteria_list = []
    for part in parts:
        part = part.strip()
        # Match "Kriteria XX%" or "Kriteria X,X%"
        m = re.match(r'(.+?)\s+(\d+(?:[.,]\d+)?%)\s*$', part)
        if m:
            krit = m.group(1).strip()
            bobot = m.group(2).strip()
            criteria_list.append((krit, bobot))
        # else try "Kriteria: X%"
        m2 = re.match(r'(.+?):\s*(\d+(?:[.,]\d+)?%)\s*$', part)
        if m2:
            krit = m2.group(1).strip()
            bobot = m2.group(2).strip()
            criteria_list.append((krit, bobot))
        elif not m and not m2 and part:
            # fallback - use whole text
            criteria_list.append((part, ''))
    
    divisions.append((div_name, criteria_list))

# Print parsed data for verification
for div_name, crits in divisions:
    print(f'{div_name}:')
    for k, b in crits:
        print(f'  {k}: {b}')
    print()

# ============================================================
# Remove old table from XML
# ============================================================
tbl_elem = t._element
tbl_parent = tbl_elem.getparent()
if tbl_parent is not None:
    tbl_parent.remove(tbl_elem)
print('Old table removed')

# Also remove the intro paragraph before the table
for i, p in enumerate(doc.paragraphs):
    if 'Rekapitulasi bobot AHP seluruh divisi disajikan pada tabel berikut' in p.text:
        elem = p._element
        if elem.getparent() is not None:
            elem.getparent().remove(elem)
        print(f'Intro paragraph removed at idx={i}')
        break

# ============================================================
# Build new table structure
# Calculate total rows needed
# ============================================================
total_rows = 1  # header
for div_name, crits in divisions:
    total_rows += len(crits)

def make_cell(text, bold=False, width=2000, merge_h=None):
    tc = OxmlElement('w:tc')
    tcPr = OxmlElement('w:tcPr')
    tcW = OxmlElement('w:tcW')
    tcW.set(qn('w:w'), str(width))
    tcW.set(qn('w:type'), 'dxa')
    tcPr.append(tcW)
    tc.append(tcPr)
    p = OxmlElement('w:p')
    r = OxmlElement('w:r')
    if bold:
        rPr = OxmlElement('w:rPr')
        b = OxmlElement('w:b')
        rPr.append(b)
        r.append(rPr)
    t = OxmlElement('w:t')
    t.set(qn('xml:space'), 'preserve')
    t.text = str(text)
    r.append(t)
    p.append(r)
    tc.append(p)
    return tc

def build_table(divs):
    tbl = OxmlElement('w:tbl')
    
    tblPr = OxmlElement('w:tblPr')
    tblW = OxmlElement('w:tblW')
    tblW.set(qn('w:w'), '5000')
    tblW.set(qn('w:type'), 'pct')
    tblPr.append(tblW)
    tblBorders = parse_xml(
        '<w:tblBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:top w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:left w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '</w:tblBorders>'
    )
    tblPr.append(tblBorders)
    tblLook = OxmlElement('w:tblLook')
    tblLook.set(qn('w:val'), '04A0')
    tblPr.append(tblLook)
    tbl.append(tblPr)
    
    # Header row
    tr_h = OxmlElement('w:tr')
    tr_h.append(make_cell('No', bold=True, width=600))
    tr_h.append(make_cell('Divisi', bold=True, width=2000))
    tr_h.append(make_cell('Kriteria', bold=True, width=3000))
    tr_h.append(make_cell('Bobot', bold=True, width=1000))
    tbl.append(tr_h)
    
    # Data rows
    for div_idx, (div_name, crits) in enumerate(divs, 1):
        for crit_idx, (krit, bobot) in enumerate(crits):
            tr = OxmlElement('w:tr')
            
            # No column - only show for first criterion of each division
            if crit_idx == 0:
                tr.append(make_cell(str(div_idx), width=600))
            else:
                tr.append(make_cell('', width=600))
            
            # Divisi column
            if crit_idx == 0:
                tr.append(make_cell(div_name, width=2000))
            else:
                tr.append(make_cell('', width=2000))
            
            # Kriteria column
            tr.append(make_cell(krit, width=3000))
            
            # Bobot column
            tr.append(make_cell(bobot, width=1000))
            
            tbl.append(tr)
    
    return tbl

new_table = build_table(divisions)

# Find the heading "Rekapitulasi Bobot AHP per Divisi" and insert table after it
for i, p in enumerate(doc.paragraphs):
    if p.text.strip() == 'Rekapitulasi Bobot AHP per Divisi':
        heading_elem = p._element
        # Insert new intro paragraph
        intro_p = OxmlElement('w:p')
        intro_r = OxmlElement('w:r')
        intro_t = OxmlElement('w:t')
        intro_t.set(qn('xml:space'), 'preserve')
        intro_t.text = "Rekapitulasi bobot AHP per divisi disajikan pada tabel berikut."
        intro_r.append(intro_t)
        intro_p.append(intro_r)
        heading_elem.addnext(intro_p)
        # Insert table after intro
        intro_p.addnext(new_table)
        print(f'New table inserted after heading at idx={i}')
        break

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')
print('\nSaved!')
