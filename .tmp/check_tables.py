import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Check all tables and their positions
for i, table in enumerate(doc.tables):
    # Find the paragraph before this table
    prev_para = ''
    prev_style = ''
    body = doc.element.body
    tbl_elem = table._element
    prev = tbl_elem.getprevious()
    if prev is not None:
        # Check if prev is a paragraph
        texts = prev.findall('.//'+qn('w:t'))
        prev_para = ''.join(t.text for t in texts if t.text)[:80]
    print(f'Table {i}: {len(table.rows)}r x {len(table.columns)}c | prev: "{prev_para}"')
    if 'Penelitian' in prev_para or 'Terkait' in prev_para:
        print(f'  >>> FOUND - this is the inserted table!')
