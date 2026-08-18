import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

# ============================================================
# FIX 1: Table 9 - Replace "01-May" with "0.2"
# ============================================================
t9 = doc.tables[9]
for ri, row in enumerate(t9.rows):
    for ci, cell in enumerate(row.cells):
        if '01-May' in cell.text or '01-may' in cell.text.lower():
            # Clear old text and set new
            for p in cell.paragraphs:
                for r in p.runs:
                    if '01-May' in r.text:
                        r.text = r.text.replace('01-May', '0.2')
                    if '01-may' in r.text.lower():
                        r.text = r.text.replace('01-may', '0.2')
print('Fix 1: "01-May" → "0.2" done')
print(f'  Table 9 row 2 col 0: {t9.rows[2].cells[0].text}')  # verify

# ============================================================
# FIX 2: Add keterangan singkatan (PG, KD, SL, KS, KK, ER) before Tabel 3.1
# Insert after paragraph "Hasil selengkapnya disajikan pada Tabel 3.1." (idx=411)
# ============================================================
singkatan_text = (
    "Keterangan singkatan kriteria: PG = Pendapatan Gym, KD = Kedisiplinan, "
    "SL = Standar Layanan, KS = Kepatuhan SOP, KK = Kualitas Kerja, ER = Eror."
)

# Find paragraph with "Hasil selengkapnya disajikan pada Tabel 3.1." (idx=411)
target_elem = None
for i, p in enumerate(doc.paragraphs):
    if 'Hasil selengkapnya disajikan pada Tabel 3.1' in p.text:
        target_elem = p._element
        break

if target_elem is not None:
    # Create keterangan paragraph
    new_p = OxmlElement('w:p')
    new_r = OxmlElement('w:r')
    new_t = OxmlElement('w:t')
    new_t.set(qn('xml:space'), 'preserve')
    new_t.text = singkatan_text
    new_r.append(new_t)
    new_p.append(new_r)
    target_elem.addnext(new_p)
    print('Fix 2: Keterangan singkatan added before Tabel 3.1')
else:
    print('Fix 2: Target paragraph not found!')

# ============================================================
# FIX 3: Rekapitulasi Bobot AHP per Divisi
# Remove paragraphs 449-459, insert table
# ============================================================

# Collect division data from paragraphs
division_data = []
for i in range(449, 460):
    p = doc.paragraphs[i]
    t = p.text.strip()
    if t:
        # Parse "Division Name: Kriteria1 Bobot1%, Kriteria2 Bobot2%, ..."
        parts = t.split(': ', 1)
        if len(parts) == 2:
            div_name = parts[0].strip()
            rest = parts[1].strip()
        else:
            div_name = f"Divisi {i-448}"
            rest = t
        
        division_data.append((div_name, rest))

print(f'\nFix 3: Collected {len(division_data)} divisions')

# Get parent elements for paragraph removal
first_para = doc.paragraphs[449]._element
last_para = doc.paragraphs[459]._element
parent = first_para.getparent()

# Remove paragraphs 449-459
for i in range(459, 448, -1):
    elem = doc.paragraphs[i]._element
    if elem.getparent() is not None:
        elem.getparent().remove(elem)

print('  Removed 11 paragraphs')

# Insert a paragraph saying the data is in the table
new_p = OxmlElement('w:p')
new_r = OxmlElement('w:r')
new_t = OxmlElement('w:t')
new_t.set(qn('xml:space'), 'preserve')
new_t.text = "Rekapitulasi bobot AHP seluruh divisi disajikan pada Tabel 3.4 berikut."
new_r.append(new_t)
new_p.append(new_r)
last_para.addnext(new_p)

print('  Inserted intro paragraph')

# Now create the table
table = doc.add_table(rows=len(division_data) + 1, cols=3)
table.style = 'Table Grid'

# Header
table.rows[0].cells[0].text = 'No'
table.rows[0].cells[1].text = 'Divisi'
table.rows[0].cells[2].text = 'Kriteria dan Bobot'

# Data rows
for idx, (div_name, rest) in enumerate(division_data, 1):
    table.rows[idx].cells[0].text = str(idx)
    table.rows[idx].cells[1].text = div_name
    table.rows[idx].cells[2].text = rest

# Move table element to after the intro paragraph
tbl_elem = table._element
new_p.addnext(tbl_elem)

print('  Inserted table with divisions')

# ============================================================
# FIX 4: Logika Decision Tree di Sistem
# Remove idx=485, update surrounding content
# ============================================================

# Find and remove "Bab ini membahas hasil implementasi" paragraph
for i, p in enumerate(doc.paragraphs):
    if 'Bab ini membahas hasil implementasi sistem pendukung keputusan' in p.text:
        elem = p._element
        if elem.getparent() is not None:
            elem.getparent().remove(elem)
        print(f'\nFix 4: Removed Bab 4 intro paragraph at idx={i}')
        break

# Also update idx=484 (if-else sentence) - add more context
# and update idx=488-490 to be specific about Decision Tree, not AHP
for i in range(483, 492):
    p = doc.paragraphs[i]
    t = p.text.strip()
    if 'Mengintegrasikan perhitungan AHP dan Decision Tree' in t:
        for r in p.runs:
            if 'Mengintegrasikan perhitungan AHP dan Decision Tree' in r.text:
                r.text = r.text.replace(
                    'Mengintegrasikan perhitungan AHP dan Decision Tree',
                    'Logika Decision Tree di sistem bekerja'
                )
    if 'perhitungan dilakukan secara otomatis oleh sistem' in t:
        for r in p.runs:
            if 'perhitungan dilakukan secara otomatis oleh sistem' in r.text:
                r.text = r.text.replace(
                    'perhitungan dilakukan secara otomatis oleh sistem sehingga meminimalkan kesalahan manusia dan mempercepat proses evaluasi. Hasil perhitungan disimpan dalam database untuk keperluan pela',
                    'klasifikasi dilakukan secara otomatis oleh sistem berdasarkan threshold yang telah ditentukan. Sistem membandingkan total skor dengan ambang batas A/B/C/D dan menentukan grade'
                )
    if 'menyediakan mekanisme validasi data' in t:
        for r in p.runs:
            if 'menyediakan mekanisme validasi data' in r.text:
                r.text = r.text.replace(
                    'menyediakan mekanisme validasi data untuk memastikan bahwa data yang dimasukkan sesuai dengan format dan rentang nilai yang ditentukan. Validasi dilakukan baik pada sisi frontend maupun ba',
                    'memastikan bahwa data skor yang akan diklasifikasikan telah sesuai dengan rentang nilai yang ditentukan sebelum diteruskan ke proses penentuan grade'
                )

print('  Updated Decision Tree explanation paragraphs')

# ============================================================
# Save
# ============================================================
doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')
print('\n=== All fixes saved! ===')
