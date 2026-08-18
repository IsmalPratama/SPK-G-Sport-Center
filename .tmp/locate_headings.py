import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if s.startswith('Heading') or ('Penelitian' in t and 'Terkait' in t):
        print(f'{i:4d} [{s:15s}] {t[:80]}')
