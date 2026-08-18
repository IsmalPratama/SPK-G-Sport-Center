import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Show structure around 3.1 heading
for i in range(245, 260):
    p = doc.paragraphs[i]
    t = p.text.strip()
    s = p.style.name
    print(f'  idx={i} [{s}] "{t[:100]}"')
