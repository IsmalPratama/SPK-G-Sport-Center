import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from lxml import etree

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

h1_fixes = {
    'PENDAHULUAN': 'BAB I PENDAHULUAN',
    'TINJAUAN PUSTAKA': 'BAB II TINJAUAN PUSTAKA',
    'METODOLOGI PENELITIAN': 'BAB III METODOLOGI PENELITIAN',
    'HASIL DAN PEMBAHASAN': 'BAB IV HASIL DAN PEMBAHASAN',
    'PENUTUP': 'BAB V PENUTUP',
}

fixed = 0
for p in doc.paragraphs:
    if p.style.name != 'Heading 1':
        continue
    
    t = p.text.strip()
    
    if t in h1_fixes:
        new_text = h1_fixes[t]
        # Remove all runs
        for r in p._element.findall(qn('w:r')):
            # Keep only the first run
            pass
        
        # Find all runs, remove extras, set first
        runs = p._element.findall(qn('w:r'))
        if runs:
            # Remove all but first
            for r in runs[1:]:
                p._element.remove(r)
            # Set text of first
            t_els = runs[0].findall(qn('w:t'))
            if t_els:
                t_els[0].text = new_text
                for te in t_els[1:]:
                    te.text = ''
            else:
                new_t = OxmlElement('w:t')
                new_t.text = new_text
                new_t.set(qn('xml:space'), 'preserve')
                runs[0].append(new_t)
        
        fixed += 1
        print(f'Fixed: "{t}" -> "{new_text}"')

print(f'\nFixed {fixed} H1 headings')
doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
