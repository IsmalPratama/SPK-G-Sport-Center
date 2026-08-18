import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
capture = False
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if 'BAB III' in t and s == 'Heading 1':
        capture = True
    if 'BAB IV' in t and s == 'Heading 1':
        break
    if capture and s.startswith('Heading') and t:
        print(f'  [{s}] {t}')
