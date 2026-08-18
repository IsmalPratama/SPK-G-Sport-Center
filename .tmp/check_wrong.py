import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Show paragraphs near BAB III and 3.1
print("=== Around BAB III ===")
for i in range(205, 235):
    if i < len(doc.paragraphs):
        p = doc.paragraphs[i]
        t = p.text.strip()
        s = p.style.name
        if t:
            print(f'{i:4d} [{s[:10]}] {t[:90]}')
        else:
            print(f'{i:4d} [{s[:10]}] (empty)')

# Check 3.6 area (where wrong para might be)
print("\n=== Around 3.6 ===")
for i in range(250, 270):
    if i < len(doc.paragraphs):
        p = doc.paragraphs[i]
        t = p.text.strip()
        s = p.style.name
        if t:
            print(f'{i:4d} [{s[:10]}] {t[:90]}')
        else:
            print(f'{i:4d} [{s[:10]}] (empty)')
