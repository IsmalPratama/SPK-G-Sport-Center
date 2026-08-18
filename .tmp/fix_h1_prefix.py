import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

fixes_h1 = {
    'PENDAHULUAN': 'BAB I PENDAHULUAN',
    'TINJAUAN PUSTAKA': 'BAB II TINJAUAN PUSTAKA',
    'METODOLOGI PENELITIAN': 'BAB III METODOLOGI PENELITIAN',
    'IMPLEMENTASI DAN PENGUJIAN': 'BAB IV HASIL DAN PEMBAHASAN',
    'PENUTUP': 'BAB V PENUTUP',
}

fixed = 0
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 1' and t in fixes_h1:
        new_text = fixes_h1[t]
        if p.runs:
            p.runs[0].text = new_text
            for r in p.runs[1:]:
                r.text = ''
        fixed += 1
        print(f'Fixed: "{t}" -> "{new_text}"')

print(f'\nFixed {fixed} headings')
doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
