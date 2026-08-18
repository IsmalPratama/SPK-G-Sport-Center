import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Find ALL Caption style paragraphs and drawing elements
in_bab3 = False
drawings_found = []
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
    
    if t:
        if has_drawing:
            drawings_found.append((i, s, t[:60]))
        elif s == 'Caption':
            drawings_found.append((i, s, t[:60]))

print(f'In Bab 3 - Elements with drawings or captions:')
for idx, style, text in drawings_found:
    print(f'  idx={idx} [{style}] {text}')
