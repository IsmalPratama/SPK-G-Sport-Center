import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

in_ref = False
cites = set()
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 1' and 'Pustaka' in t:
        in_ref = True
        continue
    if in_ref:
        continue  # skip ref list
    
    # Only count citations that appear BEFORE a period or at end of sentence
    found = re.findall(r'\[(\d+)\]', t)
    for f in found:
        n = int(f)
        if 1 <= n <= 30:
            cites.add(n)

# Also check headings
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if s.startswith('Heading'):
        found = re.findall(r'\[(\d+)\]', t)
        for f in found:
            n = int(f)
            if 1 <= n <= 30:
                cites.add(n)

print(f"Unique citations in body text (excl. daftar pustaka): {sorted(cites)}")
print(f"Count: {len(cites)}/30")
