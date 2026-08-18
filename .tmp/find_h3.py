import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Find all H3 headings in Bab 3
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if 'BAB III' in t and s == 'Heading 1':
        in_bab3 = True
        continue
    if 'BAB IV' in t and s == 'Heading 1':
        break
    if s == 'Heading 3' and t:
        # Check if it has the Studien text
        for j in range(i, min(i+5, len(doc.paragraphs))):
            pp = doc.paragraphs[j]
            tt = pp.text.strip()
            ss = pp.style.name
            print(f'  [{ss}] idx={j}: "{tt[:80]}"')
        print('---')
