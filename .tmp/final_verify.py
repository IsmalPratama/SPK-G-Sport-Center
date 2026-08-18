import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

in_bab3 = False
all_drawings = 0
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    has_drawing = len(p._element.findall('.//'+qn('w:drawing'))) > 0
    
    if 'BAB III' in t and s == 'Heading 1':
        in_bab3 = True
        continue
    if 'BAB IV' in t and s == 'Heading 1':
        break
    if not in_bab3:
        continue
    
    if has_drawing:
        all_drawings += 1

print(f'Total drawing paragraphs in Bab 3: {all_drawings}')
print(f'Expected: ~20 (all gambar restored)')

# Count paragaraphs per heading
in_bab3 = False
heading_count = {}
current_h = None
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
    
    if s.startswith('Heading') and t:
        current_h = t
        if current_h not in heading_count:
            heading_count[current_h] = 0
    elif s == 'Normal' and t and current_h:
        if not t.startswith(('Rumus ', 'Keterangan:', 'rId')):
            heading_count[current_h] = heading_count.get(current_h, 0) + 1

print('\n=== Section paragraph counts (Bab 3) ===')
for h, c in heading_count.items():
    status = '✅' if c >= 3 else '⚠️'
    if c < 3:
        print(f'  {status} [{c} para] {h[:65]}')
