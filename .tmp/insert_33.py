import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

def make_heading(text, style_val):
    new_p = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    pStyle = OxmlElement('w:pStyle')
    pStyle.set(qn('w:val'), style_val)
    pPr.append(pStyle)
    new_p.append(pPr)
    r = OxmlElement('w:r')
    t = OxmlElement('w:t')
    t.text = text
    t.set(qn('xml:space'), 'preserve')
    r.append(t)
    new_p.append(r)
    return new_p

# Find "3.2.8 Jadwal Pelaksanaan TA" heading and "3.3.1 Arsitektur Sistem"
idx_32_8 = None
idx_33_1 = None
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if '3.2.8 Jadwal' in t or '3.2.8 Jadwal' in t:
        idx_32_8 = i
    if '3.3.1 Arsitektur' in t:
        idx_33_1 = i

print(f'3.2.8 Jadwal at: {idx_32_8}')
print(f'3.3.1 Arsitektur at: {idx_33_1}')

if idx_32_8 is not None:
    # Find the last content paragraph after 3.2.8 heading
    insert_after = idx_32_8
    for j in range(idx_32_8 + 1, idx_33_1 if idx_33_1 else len(doc.paragraphs)):
        if doc.paragraphs[j].style.name.startswith('Heading'):
            break
        insert_after = j
    
    ref = doc.paragraphs[insert_after]
    h = make_heading('3.3 Desain Sistem', 'Heading2')
    ref._element.addnext(h)
    print('Inserted 3.3 Desain Sistem after index', insert_after)

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
