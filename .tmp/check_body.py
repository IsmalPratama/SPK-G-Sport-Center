import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from lxml import etree

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Find where tables 0-3 are in the document by checking their position
print("=== Document body children (first 30) ===")
body = doc.element.body
for i, child in enumerate(body):
    tag = child.tag.split('}')[1] if '}' in child.tag else child.tag
    text = ''
    if tag == 'p':
        texts = child.findall('.//'+qn('w:t'))
        text = ''.join(t.text for t in texts if t.text is not None)[:60]
    elif tag == 'tbl':
        text = f'[TABLE: {len(child.findall(".//"+qn("w:tr")))} rows]'
    print(f'{i:4d} {tag:10s} {text}')
    if i >= 30:
        break
