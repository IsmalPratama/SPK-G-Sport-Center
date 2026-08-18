import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

print("=== Tables around front matter ===")
for i, table in enumerate(doc.tables[:6]):
    # Find prev paragraph
    prev = table._element.getprevious()
    prev_text = ''
    if prev is not None:
        texts = prev.findall('.//'+qn('w:t'))
        prev_text = ''.join(t.text for t in texts if t.text)[:80]
    
    print(f'\nTable {i}: {len(table.rows)}r x {len(table.columns)}c')
    print(f'  Prev: "{prev_text}"')
    
    # Print table contents
    for r_idx, row in enumerate(table.rows):
        cells = [cell.text.strip()[:40] for cell in row.cells]
        print(f'  Row {r_idx}: {cells}')

# Also check what's between HALAMAN PERNYATAAN KEASLIAN and HALAMAN PENGESAHAN
print("\n\n=== Paragraphs around Keaslian-Pengesahan-Kata Pengantar ===")
for i in range(55, 75):
    if i < len(doc.paragraphs):
        p = doc.paragraphs[i]
        print(f'{i:4d} [{p.style.name:12s}] {p.text.strip()[:100] or "(empty)"}')
