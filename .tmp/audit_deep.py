import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
import re
from collections import Counter

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Check citation distribution per bab
bab_text = {}
current_bab = 'Pre'
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 1' and ('BAB' in t or 'Daftar' in t or 'ABSTRAK' in t):
        current_bab = t[:30]
    bab_text.setdefault(current_bab, '')
    bab_text[current_bab] += ' ' + t

print('=== Citation distribution per section ===')
for bab, text in bab_text.items():
    cites = re.findall(r'\[\d+(?:,\s*\d+)*\]', text)
    print(f'  {bab:30s}: {len(cites)} citations')

# Check if flowchart/gambar exist in Bab 3
print('\n=== Gambar references in text ===')
gambar_refs = re.findall(r'Gambar\s+[\d.]+', ' '.join(p.text for p in doc.paragraphs))
table_refs = re.findall(r'Tabel\s+[\d.]+', ' '.join(p.text for p in doc.paragraphs))
print(f'  Gambar references: {len(gambar_refs)} found')
print(f'  Table references: {len(table_refs)} found')

# Check for daftar pustaka completeness
print('\n=== Daftar Pustaka sample (first 3, last 3) ===')
in_refs = False
refs = []
for p in doc.paragraphs:
    if 'Daftar Pustaka' in p.text and p.style.name == 'Heading 1':
        in_refs = True
        continue
    if in_refs and p.text.strip():
        refs.append(p.text.strip())

for r in refs[:3]:
    print(f'  {r[:100]}')
print('  ...')
for r in refs[-3:]:
    print(f'  {r[:100]}')

# Check DOI presence
doi_count = sum(1 for r in refs if 'doi.org' in r.lower() or 'doi:' in r.lower() or 'DOI' in r)
print(f'\n  References with DOI: {doi_count}/{len(refs)}')

# Check for gambar/table captions
print('\n=== Captions found ===')
for p in doc.paragraphs:
    t = p.text.strip()
    if p.style.name in ('Caption', 'table of figures') or t.startswith('Gambar') or t.startswith('Tabel'):
        print(f'  [{p.style.name}] {t[:70]}')
