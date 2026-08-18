import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Show content of 3.1, 3.2, 3.2.1, 3.2.2
sections = [(246, "3.1 Deskr Solusi", 264), 
            (264, "3.2 Metodologi", 272),
            (272, "3.2.1 Studi Liter", 274),
            (274, "3.2.2 Pengumpulan", 276)]

for start, name, end in sections:
    print(f'\n=== {name} (idx {start}-{end-1}) ===')
    for i in range(start, end):
        p = doc.paragraphs[i]
        t = p.text.strip()
        s = p.style.name
        if t:
            print(f'  [{s}] {t[:100]}')
