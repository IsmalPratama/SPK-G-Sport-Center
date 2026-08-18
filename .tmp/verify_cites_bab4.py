import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

in_bab4 = False
bab4_paras = []
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if 'BAB IV' in t and s == 'Heading 1':
        in_bab4 = True
        continue
    if 'BAB V' in t and s == 'Heading 1':
        break
    if in_bab4 and t and not s.startswith('Heading'):
        bab4_paras.append((i, t))

# Count citations per para
total_cites = 0
for pidx, pt in bab4_paras:
    cites = re.findall(r'\[\d[\d,\s]*\]', pt)
    if cites:
        total_cites += len(cites)
        print(f'P{pidx}: {len(cites)} cites: {", ".join(cites)}')

print(f'\nTotal citation instances in Bab 4: {total_cites}')
print(f'Total paragraphs: {len(bab4_paras)}')
