import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\LAPORAN PA GITHANI RIZKYKA PASYA.docx')

in_bab2 = False
count = 0
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if 'TINJAUAN' in t and 'Heading' in s:
        in_bab2 = True
        continue
    if in_bab2 and 'Heading' in s and ('METODE' in t or 'BAB' in t):
        break
    if in_bab2 and t and not s.startswith('Heading'):
        cites = re.findall(r'\[\d+\]', t)
        if cites and count < 30:
            cite_str = ' '.join(cites)
            print(f'Cites: {cite_str}')
            print(f'Text: {t[:200]}')
            print()
            count += 1
