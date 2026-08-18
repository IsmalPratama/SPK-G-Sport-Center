import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Check for gambar/tabel captions under 3.3.1-3.3.5
sections_to_check = ['3.3.1', '3.3.2', '3.3.3', '3.3.4', '3.3.5', '3.3.6']
found_captions = []

in_bab3 = False
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    
    if 'BAB III' in t and s == 'Heading 1':
        in_bab3 = True
        continue
    if 'BAB IV' in t and s == 'Heading 1':
        break
    if not in_bab3:
        continue
    
    if s == 'Caption' and t.startswith(('Gambar', 'Tabel')):
        found_captions.append(t)

print(f'Found {len(found_captions)} captions in Bab 3:')
for c in found_captions:
    print(f'  {c}')
