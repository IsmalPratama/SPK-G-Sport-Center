import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
# Check around 2.1 Penelitian Terkait
for i in range(148, 165):
    p = doc.paragraphs[i]
    t = p.text.strip()
    s = p.style.name
    if t:
        print(f'{i:4d} [{s:15s}] {t[:100]}')
    else:
        print(f'{i:4d} [{s:15s}] (empty)')
