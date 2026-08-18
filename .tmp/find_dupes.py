import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Find all paragraphs with "Rancangan desain antarmuka"
target = 'Rancangan desain antarmuka bertujuan'
for i, p in enumerate(doc.paragraphs):
    if target in p.text:
        prev_text = doc.paragraphs[i-1].text.strip()[:80] if i > 0 else '(start)'
        next_text = doc.paragraphs[i+1].text.strip()[:80] if i+1 < len(doc.paragraphs) else '(end)'
        print(f'Index {i}:')
        print(f'  Text: {p.text.strip()[:80]}')
        print(f'  Prev: "{prev_text}" [{doc.paragraphs[i-1].style.name}]')
        print(f'  Next: "{next_text}" [{doc.paragraphs[i+1].style.name}]')
        print()
