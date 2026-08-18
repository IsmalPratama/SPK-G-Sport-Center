import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

in_ref = False
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 1' and 'Pustaka' in t:
        break
    if s.startswith('Heading'):
        continue
    
    # Find all citation groups
    matches = list(re.finditer(r'\[\d+(?:[,\s]*\d+)*\]', t))
    if len(matches) > 1:
        print(f'[{i}] {len(matches)} cites | ...{t[-200:]}')
