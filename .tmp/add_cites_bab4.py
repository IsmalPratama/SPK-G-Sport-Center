import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Find Bab 4 range
bab4_start = None
bab4_end = None
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if 'BAB IV' in t and s == 'Heading 1':
        bab4_start = i
    if 'BAB V' in t and s == 'Heading 1':
        bab4_end = i
        break

print(f'Bab 4: paragraphs {bab4_start} to {bab4_end}')

def add_citation_at_end(paragraph, cite_text):
    r = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    r.append(rPr)
    t = OxmlElement('w:t')
    t.set(qn('xml:space'), 'preserve')
    t.text = f' {cite_text}'
    r.append(t)
    paragraph._element.append(r)

citations_map = [
    ('sistem pendukung keputusan pemilihan karyawan terbaik di G-Sport Center', '[1,5,8]'),
    ('Database berhasil diimplementasikan dengan 6 tabel', '[27,30]'),
    ('backend berhasil diimplementasikan dengan 13 endpoint', '[24,30]'),
    ('Frontend berhasil diimplementasikan dengan 5 halaman', '[24,27]'),
    ('Pengujian sistem dilakukan untuk memastikan bahwa seluruh fungsi sistem berjalan', '[28]'),
    ('hasil pengujian black-box dan hasil pengukuran akurasi klasifikasi', '[14,28]'),
    ('Seluruh 9 skenario pengujian black-box berhasil', '[28]'),
    ('Dari 27 data karyawan, sistem mengklasifikasikan 23 data dengan benar', '[3,14,24]'),
    ('Akurasi: 87,5%', '[3,14]'),
    ('Distribusi: A: 2 (7,41%)', '[3,14]'),
    ('Hasil klasifikasi untuk seluruh 27 karyawan', '[14,24]'),
    ('Verifikasi dilakukan pada 10 sampel karyawan', '[27,30]'),
    ('Hasil sistem sesuai dengan penilaian manual sebesar 87,5%', '[27,30,4]'),
    ('Perbedaan ini mengindikasikan adanya subjektivitas', '[9,20]'),
    ('CR = 0,0000', '[2,6]'),
]

added = 0
for i in range(bab4_start or 0, bab4_end or len(doc.paragraphs)):
    p = doc.paragraphs[i]
    t = p.text.strip()
    if not t or p.style.name.startswith('Heading'):
        continue
    
    for marker, cite in citations_map:
        if marker in t and cite not in t:
            add_citation_at_end(p, cite)
            added += 1
            print(f'  + {cite} → "...{t[-50:]}"')
            break

print(f'\nAdded {added} citations to Bab 4')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
