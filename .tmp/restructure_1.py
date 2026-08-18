import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

changes = []

# === 1. Fix Heading 1: BAB prefixes ===
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    
    if s != 'Heading 1':
        continue
    
    if t == 'PENDAHULUAN':
        changes.append(('Heading 1', t, 'BAB I PENDAHULUAN'))
        for r in p.runs:
            r.text = r.text.replace('PENDAHULUAN', 'BAB I PENDAHULUAN')
    elif t == 'TINJAUAN PUSTAKA':
        changes.append(('Heading 1', t, 'BAB II TINJAUAN PUSTAKA'))
        for r in p.runs:
            r.text = r.text.replace('TINJAUAN PUSTAKA', 'BAB II TINJAUAN PUSTAKA')
    elif t == 'METODOLOGI PENELITIAN':
        changes.append(('Heading 1', t, 'BAB III METODOLOGI PENELITIAN'))
        for r in p.runs:
            r.text = r.text.replace('METODOLOGI PENELITIAN', 'BAB III METODOLOGI PENELITIAN')
    elif t == 'IMPLEMENTASI DAN PENGUJIAN':
        changes.append(('Heading 1', t, 'BAB IV HASIL DAN PEMBAHASAN'))
        for r in p.runs:
            r.text = r.text.replace('IMPLEMENTASI DAN PENGUJIAN', 'BAB IV HASIL DAN PEMBAHASAN')
    elif t == 'PENUTUP':
        changes.append(('Heading 1', t, 'BAB V PENUTUP'))
        for r in p.runs:
            r.text = r.text.replace('PENUTUP', 'BAB V PENUTUP')

for c in changes:
    print(f'{c[0]}: "{c[1]}" -> "{c[2]}"')

# === 2. Add heading numbering to sub-headings ===
bab_map = {}
current_bab = None
bab_num = 0
sub_counter = {}
sub_sub_counter = {}

for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 1':
        if 'BAB I' in t: current_bab = 1; bab_num = 1
        elif 'BAB II' in t: current_bab = 2; bab_num = 2
        elif 'BAB III' in t: current_bab = 3; bab_num = 3
        elif 'BAB IV' in t: current_bab = 4; bab_num = 4
        elif 'BAB V' in t: current_bab = 5; bab_num = 5
        else: current_bab = None
        sub_counter = {}
        sub_sub_counter = {}
        continue
    
    if s == 'Heading 2' and current_bab and t:
        # Extract base name (remove existing number prefix)
        import re
        base = re.sub(r'^[\d.]+\s*', '', t)
        if not base: continue
        
        sub_counter[base] = sub_counter.get(base, 0) + 1
        num = max(sub_counter.values()) if sub_counter else 1
        
        new_text = f'{bab_num}.{num} {base}'
        if t != new_text:
            print(f'  H2: "{t}" -> "{new_text}"')
            for r in p.runs:
                r.text = r.text.replace(t, new_text) if t in r.text else r.text
            # Also handle the first run
            if p.runs:
                p.runs[0].text = new_text
                # Clear subsequent runs
                for r in p.runs[1:]:
                    r.text = ''
    
    elif s == 'Heading 3' and current_bab and t:
        import re
        base = re.sub(r'^[\d.]+', '', t).strip()
        if not base: continue
        
        # Find the parent Heading 2 to get its number
        sub_sub_counter[base] = sub_sub_counter.get(base, 0) + 1
        # Actually a simpler approach
        new_text = t  # Keep as is for now - complex to auto-number

print("\nDone restructuring headings!")

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print("Saved!")
