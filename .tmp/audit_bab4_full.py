import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Extract Bab 4 with full text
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

for i, (pidx, pt) in enumerate(bab4_paras):
    cites = re.findall(r'\[\d+(?:,\s*\d+)*\]', pt)
    cite_str = f" [CITES: {', '.join(cites)}]" if cites else " [NO CITES]"
    print(f'P{i} (idx={pidx}):{cite_str}')
    print(f'  {pt[:150]}')
    print()
