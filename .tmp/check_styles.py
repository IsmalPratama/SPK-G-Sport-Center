import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
for p in doc.paragraphs:
    if p.style.name == 'Heading 2' and '1.5' in p.text:
        pPr = p._element.find(qn('w:pPr'))
        if pPr is not None:
            pStyle = pPr.find(qn('w:pStyle'))
            if pStyle is not None:
                print(f'Style ID: w:val="{pStyle.get(qn("w:val"))}"')
                print(f'Style name: "{p.style.name}"')
        break

for i in [137, 138]:
    p = doc.paragraphs[i]
    pPr = p._element.find(qn('w:pPr'))
    if pPr is not None:
        pStyle = pPr.find(qn('w:pStyle'))
        if pStyle is not None:
            print(f'Index {i} style: w:val="{pStyle.get(qn("w:val"))}"')
        else:
            print(f'Index {i}: no w:pStyle')
    # Show element XML
    from lxml import etree
    print(etree.tostring(p._element, pretty_print=True).decode())
