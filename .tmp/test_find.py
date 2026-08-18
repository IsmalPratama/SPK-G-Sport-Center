import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Test find_heading function
def find_heading(doc, search_text, style='Heading 2'):
    for i, p in enumerate(doc.paragraphs):
        t = p.text.strip()
        s = p.style.name
        if search_text in t and s == style:
            return i, p
    return None, None

tests = [
    ("3.1 Deskripsi Solusi", "Heading 2"),
    ("3.2 Metodologi Pelaksanaan Tugas Akhir", "Heading 2"),
    ("3.2.1 Studi Literatur", "Heading 3"),
    ("3.2.2 Pengumpulan Data", "Heading 3"),
    ("3.2.3 Analisis Kebutuhan", "Heading 3"),
]

for txt, sty in tests:
    i, p = find_heading(doc, txt, sty)
    if p:
        print(f'  FOUND: search="{txt}" style="{sty}" → idx={i}')
    else:
        print(f'  MISS: search="{txt}" style="{sty}"')
        
        # Debug: search without style filter
        for j, pp in enumerate(doc.paragraphs):
            if txt in pp.text.strip():
                print(f'    Found in text at idx={j} style="{pp.style.name}"')
