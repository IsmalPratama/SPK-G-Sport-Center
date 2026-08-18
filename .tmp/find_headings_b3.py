import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Find all headings in Bab 3 and 4
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if 'BAB III' in t and s == 'Heading 1':
        # Print all headings in Bab 3
        for j in range(i, min(i + 60, len(doc.paragraphs))):
            pp = doc.paragraphs[j]
            tt = pp.text.strip()
            ss = pp.style.name
            if ss in ['Heading 1', 'Heading 2', 'Heading 3', 'Heading 4']:
                print(f'  [{ss}] idx={j}: "{tt[:80]}"')
        break
