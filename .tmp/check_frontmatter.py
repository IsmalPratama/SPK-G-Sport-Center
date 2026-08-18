import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from lxml import etree

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Show HALAMAN PENGESAHAN area (index 69-74)
print("=== HALAMAN PENGESAHAN area ===")
for i in range(67, 75):
    if i < len(doc.paragraphs):
        p = doc.paragraphs[i]
        print(f'{i:4d} [{p.style.name:12s}] {p.text.strip()[:100] or "(empty)"}')

print("\n=== KATA PENGANTAR area ===")
for i in range(72, 80):
    if i < len(doc.paragraphs):
        p = doc.paragraphs[i]
        print(f'{i:4d} [{p.style.name:12s}] {p.text.strip()[:100] or "(empty)"}')

# Also check Copy version
print("\n\n--- Copy version comparison ---")
doc2 = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center - Copy.docx')
for i in range(55, 82):
    if i < len(doc2.paragraphs):
        p = doc2.paragraphs[i]
        print(f'{i:4d} [{p.style.name:12s}] {p.text.strip()[:100] or "(empty)"}')
