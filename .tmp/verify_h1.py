import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
for p in doc.paragraphs:
    if p.style.name == 'Heading 1' and p.text.strip():
        print(f'"{p.text.strip()}"')
