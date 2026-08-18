import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Extract Bab 4 text and count citations
in_bab4 = False
bab4_paras = []
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if 'BAB IV' in t and s == 'Heading 1':
        in_bab4 = True
        continue
    if 'BAB V' in t and s == 'Heading 1':
        break
    if in_bab4 and t and not s.startswith('Heading'):
        bab4_paras.append(t)

print(f'Bab 4 has {len(bab4_paras)} content paragraphs')

# Count citations
cite_count = 0
para_with_cite = 0
for pt in bab4_paras:
    cites = re.findall(r'\[\d+(?:,\s*\d+)*\]', pt)
    if cites:
        cite_count += len(cites)
        para_with_cite += 1

print(f'Total citations in Bab 4: {cite_count}')
print(f'Paragraphs with citations: {para_with_cite}/{len(bab4_paras)}')

# Show paragraphs without citations
print('\n--- Paragraphs WITHOUT citations ---')
for i, pt in enumerate(bab4_paras):
    if not re.findall(r'\[\d+(?:,\s*\d+)*\]', pt):
        print(f'  P{i}: "{pt[:80]}..."')
