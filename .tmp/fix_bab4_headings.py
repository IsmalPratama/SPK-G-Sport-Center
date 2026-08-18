import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# ========== 1. Fix H2 heading numbering in Bab 4 ==========
bab4_start = None
bab4_end = None
bab5_start = None
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if 'BAB IV' in t and s == 'Heading 1':
        bab4_start = i
    if 'BAB V' in t and s == 'Heading 1':
        bab4_end = i
        break

print(f'Bab 4: H1 at {bab4_start}, H1 BAB V at {bab4_end}')

# Renumber H2 in Bab 4
h2_counter = 0
for i in range(bab4_start or 0, bab4_end or len(doc.paragraphs)):
    p = doc.paragraphs[i]
    t = p.text.strip()
    s = p.style.name
    
    if s == 'Heading 2':
        h2_counter += 1
        prefix = f'4.{h2_counter}'
        
        # Remove any existing number prefix
        cleaned = re.sub(r'^\d+\.\s*', '', t).strip()
        
        new_text = f'{prefix}. {cleaned}'
        if new_text != t:
            # Replace the run text
            if p.runs:
                p.runs[0].text = new_text
                for r in p.runs[1:]:
                    r.text = ''
            print(f'  H2 [{i}]: "{t[:50]}" → "{new_text[:50]}"')

# ========== 2. Fix missing backend citation ==========
for i in range(bab4_start or 0, bab4_end or len(doc.paragraphs)):
    p = doc.paragraphs[i]
    t = p.text.strip()
    
    if 'Backend berhasil diimplementasikan dengan 13 endpoint' in t and '[24,30]' not in t:
        r = OxmlElement('w:r')
        rPr = OxmlElement('w:rPr')
        r.append(rPr)
        te = OxmlElement('w:t')
        te.set(qn('xml:space'), 'preserve')
        te.text = ' [24,30]'
        r.append(te)
        p._element.append(r)
        print(f'Fixed backend citation at idx {i}')

# ========== 3. Fix duplicate paragraphs ==========
# Check if P446 is identical to P438
p438_text = ''
p446_text = ''
p440_text = ''
p449_text = ''
for i, p in enumerate(doc.paragraphs):
    if i == 438:
        p438_text = p.text.strip()
    elif i == 446:
        p446_text = p.text.strip()
    elif i == 440:
        p440_text = p.text.strip()
    elif i == 449:
        p449_text = p.text.strip()

if p438_text == p446_text:
    print(f'P438 == P446 are identical')
if p440_text == p449_text:
    print(f'P440 == P449 are identical')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
