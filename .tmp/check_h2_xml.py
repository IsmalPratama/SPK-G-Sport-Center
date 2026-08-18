import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from lxml import etree
from docx import Document
from docx.oxml.ns import qn
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
# Show XML of a real Heading 2
for p in doc.paragraphs:
    if p.style.name == 'Heading 2' and '1.5' in p.text:
        print(etree.tostring(p._element, pretty_print=True).decode())
        break
