import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from lxml import etree
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
# Find PENDAHULUAN heading
for p in doc.paragraphs:
    if p.style.name == 'Heading 1' and 'PENDAHULUAN' in p.text:
        print(etree.tostring(p._element, pretty_print=True).decode())
        break
