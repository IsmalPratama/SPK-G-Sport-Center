import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement, parse_xml

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

# ============================================================
# Create table manually and insert after caption idx=448
# ============================================================
division_data = [
    ("Maintenance General", "Pendapatan Keseluruhan 50%, Kecepatan Respon 15%, Tanggung Jawab 15%, Ketepatan Pengerjaan Perbaikan 20%"),
    ("GRO/Cashier", "Pendapatan Gym 50%, Kedisiplinan 10%, Standar Layanan 10%, Kepatuhan SOP 10%, Kualitas Kerja 10%, Eror 10%"),
    ("Billiard/Entertainment", "Pendapatan Billiard 44%, Pendapatan PS 6%, Kedisiplinan 10%, Standar Layanan 10%, Kepatuhan SOP 10%, Kualitas Kerja 10%, Eror 10%"),
    ("Sports", "Pendapatan Futsal 18%, Pendapatan Badminton & Pickleball 13%, Pendapatan Swimming 19%, Kedisiplinan 10%, Standar Layanan 10%, Kepatuhan SOP 10%, Kualitas Kerja 10%, Eror 10%"),
    ("Cafe", "Pendapatan Cafe 50%, Kedisiplinan 10%, Standar Layanan 10%, Kepatuhan SOP 10%, Kualitas Kerja 10%, Eror 10%"),
    ("Housekeeping", "Pendapatan Keseluruhan 30%, Kedisiplinan 10%, Standar Kebersihan Fasilitas 15%, Kepatuhan SOP 10%, Kualitas Kerja 10%, Kecepatan Respon 10%, Frekuensi Patroli 15%"),
    ("Security", "Pendapatan Keseluruhan 30%, Kedisiplinan 10%, Standar Layanan 15%, Kepatuhan SOP 10%, Kualitas Kerja 10%, Kecepatan Respon 10%, Frekuensi Patroli 15%"),
    ("SPV Sports", "Pendapatan Futsal 18%, Pendapatan Badminton 13%, Pendapatan Swimming 19%, Kedisiplinan 5%, Leadership 20%, Kualitas Kerja 15%, Kepatuhan SOP Karyawan 10%"),
    ("SPV Cafe", "Pendapatan Cafe 50%, Kedisiplinan 5%, Leadership 20%, Kualitas Kerja 15%, Kepatuhan SOP Karyawan 10%"),
    ("SPV Housekeeping", "Pendapatan Keseluruhan 30%, Kedisiplinan 5%, Leadership 15%, Kualitas Kerja 20%, Kebersihan & Penataan 20%, Responsif 10%"),
    ("Maintenance Pool", "Pendapatan Swimming 50%, Kecepatan Respon 15%, Tanggung Jawab 15%, Kebersihan Air Kolam 20%"),
]

def build_table(rows_data):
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
    
    for row_data in rows_data:
        tr = OxmlElement('w:tr')
        for cell_text in row_data:
            tc = OxmlElement('w:tc')
            tcPr = OxmlElement('w:tcPr')
            tcW = OxmlElement('w:tcW')
            tcW.set(qn('w:w'), '2000')
            tcW.set(qn('w:type'), 'dxa')
            tcPr.append(tcW)
            tc.append(tcPr)
            p = OxmlElement('w:p')
            r = OxmlElement('w:r')
            t = OxmlElement('w:t')
            t.set(qn('xml:space'), 'preserve')
            t.text = cell_text
            r.append(t)
            p.append(r)
            tc.append(p)
            tr.append(tc)
        tbl.append(tr)
    
    return tbl

# Build header row + data rows
rows = []
rows.append(('No', 'Divisi', 'Kriteria dan Bobot'))
for idx, (div, rest) in enumerate(division_data, 1):
    rows.append((str(idx), div, rest))

table_elem = build_table(rows)

# Insert after old caption (idx=448)
caption_elem = doc.paragraphs[448]._element

# First, add a heading paragraph before the table
heading_p = OxmlElement('w:p')
heading_r = OxmlElement('w:r')
heading_rPr = OxmlElement('w:rPr')
heading_b = OxmlElement('w:b')
heading_rPr.append(heading_b)
heading_r.append(heading_rPr)
heading_t = OxmlElement('w:t')
heading_t.set(qn('xml:space'), 'preserve')
heading_t.text = 'Rekapitulasi Bobot AHP per Divisi'
heading_r.append(heading_t)
heading_p.append(heading_r)

# Insert heading, then intro, then table, then remove old caption
caption_elem.addprevious(heading_p)
heading_p.addnext(table_elem)

# Add intro paragraph between heading and table
intro_p = OxmlElement('w:p')
intro_r = OxmlElement('w:r')
intro_t = OxmlElement('w:t')
intro_t.set(qn('xml:space'), 'preserve')
intro_t.text = "Rekapitulasi bobot AHP seluruh divisi disajikan pada tabel berikut."
intro_r.append(intro_t)
intro_p.append(intro_r)
heading_p.addnext(intro_p)

# Remove old caption
caption_parent = caption_elem.getparent()
if caption_parent is not None:
    caption_parent.remove(caption_elem)

print('Table and heading inserted, old caption removed')

# Save
doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')
print('Saved!')
