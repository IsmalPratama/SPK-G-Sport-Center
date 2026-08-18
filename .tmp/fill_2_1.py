import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import Pt, Cm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

def make_normal(text):
    new_p = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    pStyle = OxmlElement('w:pStyle')
    pStyle.set(qn('w:val'), 'Normal')
    pPr.append(pStyle)
    new_p.append(pPr)
    r = OxmlElement('w:r')
    t = OxmlElement('w:t')
    t.text = text
    t.set(qn('xml:space'), 'preserve')
    r.append(t)
    new_p.append(r)
    return new_p

# ============================================================
# 1. INSERT 2.1 PENELITIAN TERKAIT
# ============================================================
# Heading "2.1 Penelitian Terkait" is at index 150
# Insert paragraph after it (at index 151 or before 152)

# First, find the paragraph elements around the heading
h2_1 = doc.paragraphs[150]  # "2.1 Penelitian Terkait"
ref_el = h2_1._element

# Paragraph 1 - intro text
p1_text = "Penelitian terkait bertujuan untuk membandingkan hasil penelitian pihak lain yang memiliki permasalahan serupa dengan penelitian ini, yaitu pemilihan atau penilaian kinerja karyawan menggunakan sistem pendukung keputusan. Perbandingan dilakukan terhadap metode, objek, dan hasil yang diperoleh dari masing-masing penelitian untuk menunjukkan posisi penelitian ini di antara penelitian-penelitian yang telah ada. Tabel 2.1 menyajikan ringkasan penelitian terkait yang menjadi acuan dalam penelitian ini."
p1 = make_normal(p1_text)

# Insert paragraph after heading
ref_el.addnext(p1)

# Now insert a table after the paragraph
# Get the body element
body = doc.element.body

# Find the position right after the paragraph we just inserted
p1_element = p1

# Create table
table = OxmlElement('w:tbl')

# Table properties
tblPr = OxmlElement('w:tblPr')
tblStyle = OxmlElement('w:tblStyle')
tblStyle.set(qn('w:val'), 'TableGrid')
tblPr.append(tblStyle)
tblW = OxmlElement('w:tblW')
tblW.set(qn('w:type'), 'pct')
tblW.set(qn('w:w'), '5000')
tblPr.append(tblW)
table.append(tblPr)

# Table grid (column widths: 0.5, 2.5, 3.0, 1.5, 2.5 inches = 10 col total)
tblGrid = OxmlElement('w:tblGrid')
grid_cols = [600, 2600, 3200, 1600, 2000]  # in twips (1/1440 inch), total ~10000
for w in grid_cols:
    col = OxmlElement('w:gridCol')
    col.set(qn('w:w'), str(w))
    tblGrid.append(col)
table.append(tblGrid)

# Data rows
header = ['No', 'Penulis', 'Judul', 'Metode', 'Hasil']
rows_data = [
    ['1', 'Fu\'adi & Diana [4]', 'SPK Pemilihan Karyawan Tetap dengan AHP', 'AHP', 'Menghasilkan rekomendasi karyawan tetap berdasarkan kriteria penilaian'],
    ['2', 'Suprapto dkk. [5]', 'SPK Penilaian Kinerja Karyawan dengan AHP', 'AHP', 'Sistem berhasil menilai kinerja karyawan secara objektif'],
    ['3', 'Handika & Satwika [6]', 'SPK Pemilihan Karyawan Terbaik dengan AHP', 'AHP', 'AHP efektif memilihkaryawan terbaik multikriteria'],
    ['4', 'Novianti dkk. [8]', 'The Best Employee DSS with AHP', 'AHP', 'DSS membantu manajemen dalam evaluasi karyawan'],
    ['5', 'Novendy [11]', 'Decision Tree untuk Bonus Kinerja Karyawan', 'Decision Tree C5.0', 'Decision Tree mampu mengklasifikasikan bonus kinerja'],
    ['6', 'Pasaribu & Irawan [14]', 'Implementasi Decision Tree C4.5 pada Kinerja Karyawan', 'Decision Tree C4.5', 'Akurasi tinggi dalam klasifikasi kinerja'],
    ['7', 'Sreejith [20]', 'Continuous Performance Evaluation using AHP', 'AHP & Pugh Matrix', 'Integrasi AHP memberikan evaluasi berkelanjutan'],
    ['8', 'Warahmah dkk. [24]', 'SPK Pemilihan Karyawan Terbaik', 'AHP', 'AHP sesuai untuk seleksi karyawan multikriteria'],
]

def make_cell(text, bold=False):
    cell = OxmlElement('w:tc')
    tcPr = OxmlElement('w:tcPr')
    tcW = OxmlElement('w:tcW')
    tcW.set(qn('w:w'), '2000')
    tcW.set(qn('w:type'), 'dxa')
    tcPr.append(tcW)
    cell.append(tcPr)
    p = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    pStyle = OxmlElement('w:pStyle')
    pStyle.set(qn('w:val'), 'Normal')
    pPr.append(pStyle)
    p.append(pPr)
    r = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    if bold:
        rPr.append(OxmlElement('w:b'))
    r.append(rPr)
    t = OxmlElement('w:t')
    t.text = text
    t.set(qn('xml:space'), 'preserve')
    r.append(t)
    p.append(r)
    cell.append(p)
    return cell

# Header row
tr_h = OxmlElement('w:tr')
for h in header:
    tr_h.append(make_cell(h, bold=True))
table.append(tr_h)

# Data rows
for row in rows_data:
    tr = OxmlElement('w:tr')
    for cell_text in row:
        tr.append(make_cell(cell_text))
    table.append(tr)

# Insert table after the paragraph
p1_element.addnext(table)

print('Inserted 2.1 Penelitian Terkait (paragraph + table)')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
