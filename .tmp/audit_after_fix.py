import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

# Find adjacent citations and show full context
adjacent_found = 0
for i, p in enumerate(doc.paragraphs):
    t = p.text
    for match in re.finditer(r'(\[\d+\])\s*(\[\d+\])', t):
        first = match.group(1)
        second = match.group(2)
        pos = t.index(first)
        # Show surrounding text
        start = max(0, pos - 40)
        end = min(len(t), pos + 40)
        context = t[start:end]
        print(f'  P{i}: ...{context}...')
        adjacent_found += 1

if adjacent_found == 0:
    print('No adjacent citations found')
    
# Also check for multi-number brackets
multi = 0
for i, p in enumerate(doc.paragraphs):
    for match in re.finditer(r'\[(\d+(?:\s*,\s*\d+)+\s*)\]', p.text):
        print(f'  P{i}: {match.group(0)} -> "...{p.text[max(0, match.start()-20):match.end()+20]}..."')
        multi += 1

if multi == 0:
    print('No multi-number brackets found')
