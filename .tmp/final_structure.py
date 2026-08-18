import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

in_b3 = False
in_b4 = False
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    
    if 'BAB III' in t and s == 'Heading 1':
        in_b3 = True
        print(f'\n========== BAB III ==========')
        continue
    if 'BAB IV' in t and s == 'Heading 1':
        in_b3 = False
        in_b4 = True
        print(f'\n========== BAB IV ==========')
        continue
    if 'BAB V' in t and s == 'Heading 1':
        in_b4 = False
        break
    
    if (in_b3 or in_b4) and t:
        if s.startswith('Heading') and 'BAB' not in t:
            print(f'  [{s}] {t}')
