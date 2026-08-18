import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

in_b2 = False
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 1' and 'TINJAUAN PUSTAKA' in t:
        in_b2 = True
        continue
    if in_b2:
        if s == 'Heading 1':
            break
        if t and not s.startswith('Heading'):
            has_cite = bool(re.search(r'\[', t))
            flag = 'Y' if has_cite else 'N'
            short = t[:150]
            print('Cite=' + flag + ' | ' + short)
