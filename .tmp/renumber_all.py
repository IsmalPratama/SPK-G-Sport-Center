import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Strategy: iterate paragraphs sequentially, track current bab, and number H2/H3 properly
bab_num = 0
h2_counters = {}
h3_counters = {}
h2_order = []  # track H2 items per bab for proper numbering

for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    
    if s == 'Heading 1':
        if 'BAB I' in t: bab_num = 1
        elif 'BAB II' in t: bab_num = 2
        elif 'BAB III' in t: bab_num = 3
        elif 'BAB IV' in t: bab_num = 4
        elif 'BAB V' in t: bab_num = 5
        else: bab_num = 0
        h2_counters[bab_num] = 0
        h3_counters = {}
        h2_order = []
        continue
    
    if bab_num == 0:
        continue
    
    # Clean the text - remove existing number prefix
    base = re.sub(r'^[\d.]+[.\s]*', '', t).strip()
    if not base:
        continue
    
    if s == 'Heading 2':
        h2_counters[bab_num] = h2_counters.get(bab_num, 0) + 1
        h2_num = h2_counters[bab_num]
        h2_order.append(base)
        h3_counters[base] = 0
        
        new_text = f'{bab_num}.{h2_num} {base}'
        if p.runs:
            p.runs[0].text = new_text
            for r in p.runs[1:]:
                r.text = ''
        print(f'H2: {t[:50]} -> {new_text}')
    
    elif s == 'Heading 3':
        # Find which H2 this belongs to (last H2 before this H3)
        parent_h2 = h2_order[-1] if h2_order else None
        if parent_h2:
            h3_counters[parent_h2] = h3_counters.get(parent_h2, 0) + 1
            h3_num = h3_counters[parent_h2]
            
            # Get parent H2 number
            parent_h2_num = h2_counters.get(bab_num, 0)
            
            new_text = f'{bab_num}.{parent_h2_num}.{h3_num} {base}'
            if p.runs:
                p.runs[0].text = new_text
                for r in p.runs[1:]:
                    r.text = ''
            print(f'H3: {t[:50]} -> {new_text}')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('\nAll headings properly numbered!')
