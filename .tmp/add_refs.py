import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from lxml import etree
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

def add_text_to_para(paragraph, suffix_text):
    """Add text to the end of a paragraph"""
    if not paragraph.runs:
        # Create a new run
        r = OxmlElement('w:r')
        t = OxmlElement('w:t')
        t.text = ' ' + suffix_text
        t.set(qn('xml:space'), 'preserve')
        r.append(t)
        paragraph._element.append(r)
    else:
        last_run = paragraph.runs[-1]
        t_els = last_run._element.findall(qn('w:t'))
        if t_els:
            current = t_els[0].text or ''
            t_els[0].text = current + ' ' + suffix_text

# Strategy: for each caption (Gambar/Tabel X.Y), find the nearest preceding
# non-empty Normal paragraph and add a reference.

refs_added = 0
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    
    match = re.match(r'(Gambar|Tabel)\s+(\d+)\.\s*(\d+)', t)
    if not match or s != 'Caption':
        continue
    
    type_ = match.group(1)
    bab_num = match.group(2)
    item_num = match.group(3)
    caption_text = match.group(0)
    
    # Create reference text
    label = f'{type_} {bab_num}.{item_num}'
    
    # Scan backwards to find descriptive paragraph
    target_para = None
    for j in range(i - 1, max(i - 10, -1), -1):
        pp = doc.paragraphs[j]
        pt = pp.text.strip()
        ps = pp.style.name
        
        # Skip empty paragraphs and other captions
        if not pt:
            continue
        if ps == 'Caption':
            continue
        if ps.startswith('Heading'):
            break
        
        # Found a non-empty Normal paragraph
        target_para = pp
        break
    
    if target_para is None:
        continue
    
    pt = target_para.text.strip()
    
    # Check if already referenced
    ref_pattern = rf'{type_}\s+{bab_num}\.{item_num}'
    if re.search(ref_pattern, pt):
        continue  # Already referenced
    
    # Check if any gambar/tabel from same bab is referenced
    if type_ == 'Gambar':
        if re.search(rf'Gambar\s+{bab_num}', pt):
            continue  # A gambar from this bab is already mentioned
        ref_text = f'Adapun rancangannya dapat dilihat pada {label}.'
    else:
        if re.search(rf'Tabel\s+{bab_num}', pt):
            continue
        ref_text = f'Hasil selengkapnya disajikan pada {label}.'
    
    add_text_to_para(target_para, ref_text)
    refs_added += 1
    print(f'Added ref to {label:12s}: paragraph ends with "...{target_para.text.strip()[-40:]}"')

print(f'\nAdded {refs_added} references in body text')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
