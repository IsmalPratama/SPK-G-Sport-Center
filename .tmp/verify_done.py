import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Check first 5 refs
in_ref = False
count = 0
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 1' and 'Pustaka' in t:
        in_ref = True
        continue
    if in_ref and s == 'Heading 1':
        break
    if in_ref and t and len(t) > 30:
        count += 1
        print(f'{t[:150]}')
        if count >= 5:
            break

# Count citations in body
cites = set()
for p in doc.paragraphs:
    found = re.findall(r'\[(\d+)\]', p.text)
    for f in found:
        n = int(f)
        if n <= 30:
            cites.add(n)
print(f'\nCitation numbers found in body: {sorted(cites)}')
print(f'Total: {len(cites)} unique references cited')
