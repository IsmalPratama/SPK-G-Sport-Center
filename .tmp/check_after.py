import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

for i in range(245, 270):
    p = doc.paragraphs[i]
    t = p.text.strip()
    s = p.style.name
    if t:
        print(f'  idx={i:3d} [{s:12s}] "{t[:100]}"')
