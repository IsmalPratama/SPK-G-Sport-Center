import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Fix paragraphs with multiple citations - keep only the LAST one
in_ref = False
fixed = 0
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    
    if s == 'Heading 1' and 'Pustaka' in t:
        break
    if s.startswith('Heading'):
        continue
    
    # Find ALL citation groups
    all_matches = list(re.finditer(r'\[\d+(?:[,\s]*\d+)*\]', t))
    
    if len(all_matches) > 1:
        # Keep only the LAST citation
        last_cite = all_matches[-1].group()
        last_start = all_matches[-1].start()
        last_end = all_matches[-1].end()
        
        # Build new text: everything except earlier citations
        text_before_last = t[:last_start]
        # Remove all earlier citations from text_before_last
        for m in reversed(all_matches[:-1]):
            text_before_last = text_before_last[:m.start()] + text_before_last[m.end():]
        
        # Clean up extra spaces
        text_before_last = re.sub(r'\s+', ' ', text_before_last).strip()
        new_text = text_before_last + ' ' + last_cite
        
        # Update the paragraph
        for r in p._element.findall(qn('w:r')):
            for te in r.findall(qn('w:t')):
                te.text = ''
        
        first = p._element.findall(qn('w:r'))
        if first:
            te = first[0].findall(qn('w:t'))
            if te:
                te[0].text = new_text
        fixed += 1
        print(f"Fixed paragraph with {len(all_matches)} citations")

print(f"\nFixed {fixed} paragraphs with multiple citations")

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print("Saved!")
