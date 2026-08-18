import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Extract daftar pustaka
in_ref = False
refs = []
for p in doc.paragraphs:
    t = p.text.strip()
    if 'DAFTAR PUSTAKA' in t.upper() and 'Heading' in p.style.name:
        in_ref = True
        continue
    if in_ref and t:
        refs.append(t)

for i, r in enumerate(refs):
    print(f'[{i+1}] {r[:120]}')
