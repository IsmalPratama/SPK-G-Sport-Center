import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Find all caption elements (Gambar X.Y, Tabel X.Y) with Caption style
# And find the drawing/image paragraphs before them

captions = []
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    
    # Match Gambar X.Y or Tabel X.Y
    match = re.match(r'(Gambar|Tabel)\s+(\d+\.\s*\d+)', t)
    if match:
        captions.append((i, match.group(1), match.group(2).replace(' ', ''), t[:60]))

print(f'Found {len(captions)} captions')
for idx, type_, num, text in captions:
    # Check the previous paragraph
    prev_text = ''
    prev_has_ref = False
    prev_style = ''
    has_image_before = False
    
    # Check if there's a drawing before this caption
    for j in range(idx - 1, max(idx - 5, -1), -1):
        pp = doc.paragraphs[j]
        drawings = pp._element.findall('.//'+qn('w:drawing'))
        if drawings:
            has_image_before = True
            prev_para = doc.paragraphs[j - 1] if j > 0 else None
            if prev_para:
                prev_text = prev_para.text.strip()[:80]
                prev_style = prev_para.style.name
                # Check if it already references this gambar/tabel
                if num.replace('.', '') in prev_para.text or f'{num[0]}' in prev_para.text:
                    prev_has_ref = True
            break
    
    ref_status = '✅' if prev_has_ref else '❌'
    print(f'  {ref_status} [{type_}] {num:8s} | prev: "{prev_text[:50]}" [style={prev_style}] | img_before={has_image_before}')
