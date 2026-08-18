import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Current bab tracking
current_bab = 'Pre'
bab_num = 0

print("=== ALL GAMBAR & TABEL REFERENCES ===")
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    
    if s == 'Heading 1':
        if 'BAB I' in t: bab_num = 1
        elif 'BAB II' in t: bab_num = 2
        elif 'BAB III' in t: bab_num = 3
        elif 'BAB IV' in t: bab_num = 4
        elif 'BAB V' in t: bab_num = 5
    
    if t.startswith('Gambar') or t.startswith('Tabel'):
        # Check if it has Caption style
        is_caption = s in ('Caption',)
        has_num = any(c.isdigit() for c in t[:10])
        print(f'{i:4d} [{s:15s}] bab={bab_num} caption={is_caption} num={has_num:5} {t[:80]}')

print("\n\n=== TABLES IN DOCUMENT ===")
for i, table in enumerate(doc.tables):
    prev = table._element.getprevious()
    prev_text = ''
    if prev is not None:
        texts = prev.findall('.//'+qn('w:t'))
        prev_text = ''.join(t.text for t in texts if t.text)[:60]
    print(f'Table {i}: {len(table.rows)}r x {len(table.columns)}c | prev: "{prev_text}"')

# Check for inline images in runs
print("\n\n=== DRAWINGS / IMAGES IN PARAGRAPHS ===")
for i, p in enumerate(doc.paragraphs):
    drawings = p._element.findall('.//'+qn('w:drawing'))
    if drawings:
        print(f'  Index {i}: {len(drawings)} drawing(s) | text: "{p.text.strip()[:40]}"')
