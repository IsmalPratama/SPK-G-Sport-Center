import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn

# Check the COPY version for front matter
doc2 = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center - Copy.docx')

print("=== Copy version - Full paragraph list (front matter) ===")
for i, p in enumerate(doc2.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if i < 100:
        if t:
            print(f'{i:4d} [{s:12s}] {t[:120]}')
        else:
            print(f'{i:4d} [{s:12s}] (empty)')

print("\n\n=== Copy version - Tables ===")
for i, table in enumerate(doc2.tables[:6]):
    print(f'\nTable {i}: {len(table.rows)}r x {len(table.columns)}c')
    for r_idx, row in enumerate(table.rows):
        cells = [cell.text.strip()[:40] for cell in row.cells]
        print(f'  Row {r_idx}: {cells}')
