import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement, parse_xml
from lxml import etree
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

nsmap = {
    'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
    'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
}

# ============================================================
# First, find the section "Rekapitulasi Bobot AHP per Divisi" heading
# and the section "Logika Decision Tree di Sistem"
# and the "Bab ini membahas hasil implementasi" paragraph
# ============================================================
recaps_heading_elem = None
recaps_heading_idx = None
dt_section_elem = None
dt_section_idx = None
bab4_intro_elem_bab4 = None
bab4_intro_idx_bab4 = None

for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    t_clean = re.sub(r'^[\d.\s]+', '', t).strip()
    
    if t_clean == 'Rekapitulasi Bobot AHP per Divisi' and s.startswith('Heading'):
        recaps_heading_elem = p._element
        recaps_heading_idx = i
    
    if t_clean == 'Logika Decision Tree di Sistem' and s == 'List Paragraph':
        dt_section_elem = p._element
        dt_section_idx = i
    
    if 'Bab ini membahas hasil implementasi sistem pendukung keputusan' in t:
        # Check if we're in Bab 3 (before HASIL DAN PEMBAHASAN) or Bab 4
        bab4_intro_idx_bab4 = i
        bab4_intro_elem_bab4 = p._element
    
    if 'HASIL DAN PEMBAHASAN' in t and s.startswith('Heading'):
        # This is the Bab 4 heading - anything after this is Bab 4
        pass

print(f'Rekapitulasi heading idx={recaps_heading_idx}')
print(f'Decision Tree section idx={dt_section_idx}')
print(f'Bab 4 intro paragraph idx={bab4_intro_idx_bab4}')

# ============================================================
# FIX 3: Create table and insert after heading
# ============================================================
# Collect division data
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

# Build table XML manually
tbl = OxmlElement('w:tbl')
# Table properties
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
def make_cell(text, bold=False, width=None):
    tc = OxmlElement('w:tc')
    tcPr = OxmlElement('w:tcPr')
    tcW = OxmlElement('w:tcW')
    tcW.set(qn('w:w'), str(width or 2000))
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

def make_row(cells_data, bold=False):
    tr = OxmlElement('w:tr')
    for i, (text, width) in enumerate(cells_data):
        tc = make_cell(text, bold, width)
        tr.append(tc)
    return tr

header = make_row([
    ('No', 600),
    ('Divisi', 2000),
    ('Kriteria dan Bobot', 5000),
], bold=True)
tbl.append(header)

for idx, (div, rest) in enumerate(division_data, 1):
    row = make_row([
        (str(idx), 600),
        (div, 2000),
        (rest, 5000),
    ])
    tbl.append(row)

# Insert table after heading element
if recaps_heading_elem is not None:
    recaps_heading_elem.addnext(tbl)
    print('Inserted table after recaps heading')

    # Also insert intro paragraph before the table
    intro_p = OxmlElement('w:p')
    intro_r = OxmlElement('w:r')
    intro_t = OxmlElement('w:t')
    intro_t.set(qn('xml:space'), 'preserve')
    intro_t.text = "Rekapitulasi bobot AHP seluruh divisi disajikan pada tabel berikut."
    intro_r.append(intro_t)
    intro_p.append(intro_r)
    recaps_heading_elem.addnext(intro_p)
    print('Inserted intro paragraph')

# ============================================================
# FIX 3b: Remove the old division paragraphs (they should still exist)
# and the old Caption line
# ============================================================
# The paragraphs were removed in the first script, let me check
# if they need to be removed again
for i in range(449, 460):
    try:
        p = doc.paragraphs[i]
        t = p.text.strip()
        if t and not p.style.name.startswith('Heading'):
            # Check if it's a division line
            for div_name, _ in division_data:
                if t.startswith(div_name):
                    elem = p._element
                    if elem.getparent() is not None:
                        elem.getparent().remove(elem)
                    break
    except:
        pass

# Remove the old caption "Tabel 3. 4 Rekapitulasi Bobot AHP per Divisi"
for i, p in enumerate(doc.paragraphs):
    if 'Tabel 3. 4 Rekapitulasi Bobot AHP per Divisi' in p.text:
        elem = p._element
        if elem.getparent() is not None:
            elem.getparent().remove(elem)
        print(f'Removed old caption at idx={i}')
        break

# ============================================================
# FIX 4: Find and remove the "Bab ini membahas" paragraph 
# that is WITHIN Bab 3 section (before HASIL DAN PEMBAHASAN)
# ============================================================
# Find the HASIL DAN PEMBAHASAN heading to know Bab 3 boundary
bab4_start = None
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if 'HASIL DAN PEMBAHASAN' in t and s.startswith('Heading'):
        bab4_start = i
        break

# Find "Bab ini membahas" paragraphs BEFORE Bab 4
if bab4_start:
    for i in range(0, bab4_start):
        p = doc.paragraphs[i]
        if 'Bab ini membahas hasil implementasi sistem pendukung keputusan' in p.text:
            elem = p._element
            if elem.getparent() is not None:
                elem.getparent().remove(elem)
            print(f'Removed Bab 4 intro paragraph from Bab 3 at idx={i}')
            break

# ============================================================
# FIX 4b: Update Decision Tree explanation paragraphs
# Fix the content to be about Decision Tree, not general integration
# ============================================================
# Find and update paragraphs in the Decision Tree section
in_dt_section = False
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    t_clean = re.sub(r'^[\d.\s]+', '', t).strip()
    
    if t_clean == 'Logika Decision Tree di Sistem' and s == 'List Paragraph':
        in_dt_section = True
        continue
    
    if in_dt_section:
        if s.startswith('Heading') or (s == 'List Paragraph' and t):
            # Next section - stop
            break
        
        # Update "mengintegrasikan perhitungan AHP dan Decision Tree"
        if 'mengintegrasikan perhitungan AHP dan Decision Tree' in t:
            for r in p.runs:
                if 'mengintegrasikan perhitungan AHP dan Decision Tree' in r.text:
                    r.text = r.text.replace(
                        'mengintegrasikan perhitungan AHP dan Decision Tree',
                        'Decision Tree di sistem bekerja'
                    )
        
        # Update "perhitungan dilakukan secara otomatis oleh sistem"
        if 'perhitungan dilakukan secara otomatis oleh sistem sehingga meminimalkan' in t:
            for r in p.runs:
                if 'perhitungan dilakukan secara otomatis oleh sistem sehingga meminimalkan' in r.text:
                    r.text = r.text.replace(
                        'perhitungan dilakukan secara otomatis oleh sistem sehingga meminimalkan kesalahan manusia dan mempercepat proses evaluasi. Hasil perhitungan disimpan dalam database untuk keperluan pelaporan dan analisis lebih lanjut',
                        'klasifikasi dengan Decision Tree dilakukan secara otomatis berdasarkan threshold grade yang telah ditentukan. Sistem membandingkan total skor dengan ambang batas A/B/C/D tanpa intervensi manual'
                    )
        
        # Update "menyediakan mekanisme validasi data"
        if 'menyediakan mekanisme validasi data untuk memastikan bahwa data yang dimasukkan' in t:
            for r in p.runs:
                if 'menyediakan mekanisme validasi data untuk memastikan bahwa data yang dimasukkan' in r.text:
                    r.text = r.text.replace(
                        'menyediakan mekanisme validasi data untuk memastikan bahwa data yang dimasukkan sesuai dengan format dan rentang nilai yang ditentukan. Validasi dilakukan baik pada sisi frontend maupun backend untuk menjaga integritas data',
                        'memastikan data skor yang akan diklasifikasikan telah melalui proses perhitungan yang benar dan berada dalam rentang yang valid sebelum ditentukan grade-nya'
                    )

print('Updated Decision Tree explanation paragraphs')

# Save
doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')
print('\n=== All fixes saved! ===')
