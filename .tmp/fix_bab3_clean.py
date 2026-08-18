import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

def set_text(paragraph, new_text):
    """Set text, clearing all runs and using a single one"""
    if paragraph.runs:
        paragraph.runs[0].text = new_text
        for r in paragraph.runs[1:]:
            r.text = ''

# Target structure for Bab 3:
bab3_headings = [
    ('Heading2', '3.1 Deskripsi Solusi'),
    ('Heading2', '3.2 Metodologi Pelaksanaan Tugas Akhir'),
    ('Heading3', '3.2.1 Studi Literatur'),
    ('Heading3', '3.2.2 Pengumpulan Data'),
    ('Heading3', '3.2.3 Analisis Kebutuhan'),
    ('Heading3', '3.2.4 Perancangan Sistem'),
    ('Heading3', '3.2.5 Implementasi Sistem'),
    ('Heading3', '3.2.6 Pengujian Sistem'),
    ('Heading3', '3.2.7 Evaluasi Hasil'),
    ('Heading3', '3.2.8 Jadwal Pelaksanaan TA'),
    ('Heading2', '3.3 Desain Sistem'),
    ('Heading3', '3.3.1 Arsitektur Sistem'),
    ('Heading3', '3.3.2 Perancangan Entity Relationship Diagram (ERD)'),
    ('Heading3', '3.3.3 Perancangan Use Case Diagram'),
    ('Heading3', '3.3.4 Perancangan Sequence Diagram'),
    ('Heading3', '3.3.5 Perancangan Activity Diagram'),
    ('Heading3', '3.3.6 Rancangan Desain Antarmuka'),
    ('Heading4', '3.3.6.1 Halaman Login'),
    ('Heading4', '3.3.6.2 Halaman Dashboard'),
    ('Heading4', '3.3.6.3 Halaman Data Karyawan'),
    ('Heading4', '3.3.6.4 Halaman Input Penilaian'),
    ('Heading4', '3.3.6.5 Halaman Hasil Klasifikasi'),
    ('Heading3', '3.3.7 Rancangan Pengujian'),
    ('Heading4', '3.3.7.1 Skenario Black-box'),
    ('Heading4', '3.3.7.2 Metrik Akurasi Decision Tree'),
    ('Heading4', '3.3.7.3 Kriteria Kelayakan Akurasi'),
    ('Heading3', '3.3.8 Perhitungan Manual AHP (Berdasarkan Excel)'),
    ('Heading4', '3.3.8.1 Tahap 1: Matriks Perbandingan Berpasangan'),
    ('Heading4', '3.3.8.2 Tahap 2: Matriks Normalisasi'),
    ('Heading4', '3.3.8.3 Tahap 3: Uji Konsistensi'),
    ('Heading4', '3.3.8.4 Tahap 4: Perhitungan Skor Karyawan'),
    ('Heading4', '3.3.8.5 Rekapitulasi Bobot AHP per Divisi'),
    ('Heading3', '3.3.9 Perancangan Perhitungan Decision Tree'),
    ('Heading4', '3.3.9.1 Threshold Kategori'),
    ('Heading4', '3.3.9.2 Contoh Manual Klasifikasi'),
    ('Heading3', '3.3.10 Rancangan Logika Sistem'),
    ('Heading4', '3.3.10.1 Logika AHP di Sistem'),
    ('Heading4', '3.3.10.2 Logika Decision Tree di Sistem'),
]

# Collect all headings in Bab 3
in_bab3 = False
bab3_h_idx = []

for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if 'BAB III' in t and s == 'Heading 1':
        in_bab3 = True
        continue
    if 'BAB IV' in t and s == 'Heading 1':
        break
    if in_bab3 and s.startswith('Heading') and t:
        bab3_h_idx.append(i)

print(f'Found {len(bab3_h_idx)} headings in Bab 3')
print(f'Target {len(bab3_headings)} headings')

# Map each existing heading to its target by matching title text
# (ignore current prefix, match by base title)
import re

target_lines = {}
for style, text in bab3_headings:
    # Extract just the title part (after number)
    base = re.sub(r'^[\d.]+[.\s]*', '', text).strip()
    target_lines[base] = (style, text)

fixed = 0
not_found = []

for idx in bab3_h_idx:
    p = doc.paragraphs[idx]
    t = p.text.strip()
    # Get base title by stripping existing number
    base = re.sub(r'^[\d.]+[.\s]*', '', t).strip()
    
    if base in target_lines:
        new_style, new_text = target_lines[base]
        # Set text
        set_text(p, new_text)
        # Change style in XML
        pPr = p._element.find(qn('w:pPr'))
        if pPr is not None:
            pStyle = pPr.find(qn('w:pStyle'))
            if pStyle is not None:
                # Convert Heading4 style (not all docs have it - use Heading3 instead)
                actual_style = new_style
                if actual_style == 'Heading4':
                    # Check if Heading4 exists in document
                    pass  # Try to use it
                pStyle.set(qn('w:val'), actual_style)
        fixed += 1
        print(f'  [{new_style}] {t[:40]} -> {new_text}')
    else:
        not_found.append(t)

if not_found:
    print(f'\nNot matched ({len(not_found)}):')
    for n in not_found:
        print(f'  - "{n[:50]}"')

print(f'\nFixed {fixed} headings')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
