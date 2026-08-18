import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 1' and t:
        print(f'Found Heading 1: "{t}"')
        print(f'  "BAB III" in "{t}": {"BAB III" in t}')
        print(f'  style.startswith Heading: {s.startswith("Heading")}')
