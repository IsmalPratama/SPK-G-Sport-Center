import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement, parse_xml

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

# Find section start
start = None
for i, p in enumerate(doc.paragraphs):
    if 'Hasil Klasifikasi Decision Tree' in p.text:
        start = i
        break

# Collect data lines (idx 572-601 based on earlier read)
data_lines = []
idx_range = []
for j in range(start+2, start+33):
    p = doc.paragraphs[j]
    t = p.text.strip()
    if t and ' | ' in t:
        parts = [x.strip() for x in t.split('|')]
        if len(parts) == 4:
            divisi, nama, skor, grade = parts
            data_lines.append((divisi, nama, skor, grade))
            idx_range.append(j)
        else:
            break
    elif not t:
        continue
    else:
        break

print(f'Parsed {len(data_lines)} data rows')

# Remove data paragraphs (from last to first to keep indices valid)
for j in reversed(idx_range):
    elem = doc.paragraphs[j]._element
    if elem.getparent() is not None:
        elem.getparent().remove(elem)

print(f'Removed {len(idx_range)} paragraphs')

# ============================================================
# Build table
# ============================================================
def make_cell(text, bold=False, width=1500, center=False):
    tc = OxmlElement('w:tc')
    tcPr = OxmlElement('w:tcPr')
    tcW = OxmlElement('w:tcW')
    tcW.set(qn('w:w'), str(width))
    tcW.set(qn('w:type'), 'dxa')
    tcPr.append(tcW)
    if center:
        tcMar = parse_xml(
            '<w:tcMar xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            '<w:top w:w="0" w:type="dxa"/><w:start w:w="80" w:type="dxa"/><w:bottom w:w="0" w:type="dxa"/><w:end w:w="80" w:type="dxa"/>'
            '</w:tcMar>'
        )
        tcPr.append(tcMar)
    tc.append(tcPr)
    p = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    if center:
        jc = OxmlElement('w:jc')
        jc.set(qn('w:val'), 'center')
        pPr.append(jc)
    p.append(pPr)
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

# Header
tr_h = OxmlElement('w:tr')
tr_h.append(make_cell('No', bold=True, width=600, center=True))
tr_h.append(make_cell('Karyawan', bold=True, width=2000))
tr_h.append(make_cell('Divisi', bold=True, width=2500))
tr_h.append(make_cell('Skor Akhir', bold=True, width=1500, center=True))
tr_h.append(make_cell('Grade', bold=True, width=1000, center=True))
tbl.append(tr_h)

# Data
for i, (divisi, nama, skor, grade) in enumerate(data_lines, 1):
    tr = OxmlElement('w:tr')
    tr.append(make_cell(str(i), width=600, center=True))
    tr.append(make_cell(nama, width=2000))
    tr.append(make_cell(divisi, width=2500))
    tr.append(make_cell(skor, width=1500, center=True))
    tr.append(make_cell(grade, width=1000, center=True))
    tbl.append(tr)

# Insert table after intro paragraph "Berikut adalah hasil klasifikasi..."
intro_elem = doc.paragraphs[start+1]._element
intro_elem.addnext(tbl)
print('Table inserted')

# Add caption paragraph after table
cap_p = OxmlElement('w:p')
cap_r = OxmlElement('w:r')
cap_t = OxmlElement('w:t')
cap_t.set(qn('xml:space'), 'preserve')
cap_t.text = 'Tabel 4. 5 Hasil Klasifikasi Decision Tree untuk Seluruh Karyawan'
cap_r.append(cap_t)
cap_p.append(cap_r)
tbl.addnext(cap_p)
print('Caption added')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')
print('Saved!')
