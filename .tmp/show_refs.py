import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

capture = False
for p in doc.paragraphs:
    t = p.text.strip()
    if 'Daftar Pustaka' in t and p.style.name == 'Heading 1':
        capture = True
        continue
    if capture and t:
        print(t[:120])
