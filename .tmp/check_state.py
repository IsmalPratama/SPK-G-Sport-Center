import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Check around BAB III area
print("=== Around BAB III ===")
for i in range(206, 215):
    if i < len(doc.paragraphs):
        p = doc.paragraphs[i]
        print(f'{i:4d} [{p.style.name:12s}] {p.text.strip()[:80] or "(empty)"}')

print("\n=== Around 3.6-3.7 area ===")
for i in range(258, 270):
    if i < len(doc.paragraphs):
        p = doc.paragraphs[i]
        print(f'{i:4d} [{p.style.name:12s}] {p.text.strip()[:80] or "(empty)"}')
