import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Find ALL Heading 3 in the document
for i, p in enumerate(doc.paragraphs):
    if 'Heading' in p.style.name:
        t = p.text.strip()
        if 'Studi' in t or 'Pengumpulan' in t or 'Analisis' in t:
            print(f'  idx={i} style="{p.style.name}" text="{t}"')
