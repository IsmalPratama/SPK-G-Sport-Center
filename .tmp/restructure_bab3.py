import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

def make_normal(text):
    new_p = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    pStyle = OxmlElement('w:pStyle')
    pStyle.set(qn('w:val'), 'Normal')
    pPr.append(pStyle)
    new_p.append(pPr)
    r = OxmlElement('w:r')
    t = OxmlElement('w:t')
    t.text = text
    t.set(qn('xml:space'), 'preserve')
    r.append(t)
    new_p.append(r)
    return new_p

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

def change_style(paragraph, new_style_val):
    """Change paragraph style"""
    pPr = paragraph._element.find(qn('w:pPr'))
    if pPr is None:
        pPr = OxmlElement('w:pPr')
        paragraph._element.insert(0, pPr)
    old_style = pPr.find(qn('w:pStyle'))
    if old_style is not None:
        old_style.set(qn('w:val'), new_style_val)
    else:
        pStyle = OxmlElement('w:pStyle')
        pStyle.set(qn('w:val'), new_style_val)
        pPr.append(pStyle)

# Find BAB III heading
bab3_idx = None
for i, p in enumerate(doc.paragraphs):
    if p.style.name == 'Heading 1' and 'BAB III' in p.text:
        bab3_idx = i
        break

if bab3_idx is None:
    print('ERROR: BAB III heading not found!')
    exit()

print(f'BAB III at index {bab3_idx}')

# === STEP 1: Insert 3.1 Deskripsi Solusi after BAB III ===
ref = doc.paragraphs[bab3_idx]
p_content = make_normal('Proyek akhir ini bertujuan untuk mengembangkan Sistem Pendukung Keputusan (SPK) pemilihan karyawan terbaik di G-Sport Center yang mengintegrasikan metode Analytic Hierarchy Process (AHP) dan algoritma Decision Tree. Solusi yang ditawarkan berupa sistem berbasis web yang mampu memberikan rekomendasi objektif dalam proses penilaian karyawan dengan mempertimbangkan kriteria-kriteria yang telah ditetapkan oleh perusahaan. Sistem ini dirancang untuk mengatasi permasalahan subjektivitas yang sering terjadi dalam proses penilaian manual serta memberikan hasil yang lebih transparan dan dapat dipertanggungjawabkan.')
p_h1 = make_heading('3.1 Deskripsi Solusi', 'Heading2')
ref._element.addnext(p_content)
ref._element.addnext(p_h1)
print('Inserted 3.1 Deskripsi Solusi')

# === STEP 2: Insert paragraph for 3.1 (already done above) ===

# === STEP 3: Process all headings in Bab 3 ===
# Collect all heading entries after BAB III until next H1
headings_in_bab3 = []
start_idx = bab3_idx + 1
for j in range(start_idx, len(doc.paragraphs)):
    p = doc.paragraphs[j]
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 1':
        break
    if s.startswith('Heading'):
        headings_in_bab3.append((j, s, t))

print(f'\nFound {len(headings_in_bab3)} headings in Bab 3')

for idx, style, text in headings_in_bab3:
    p = doc.paragraphs[idx]
    print(f'  Before: [{style}] {text}')

# Now renumber:

# Phase 1: Change "3.1 Metodologi Pelaksanaan Tugas Akhir" → "3.2 Metodologi Pelaksanaan Tugas Akhir"
# Phase 2: Insert "3.3 Desain Sistem" heading after the last 3.2.x sub-section
# Phase 3: Change 3.2→3.3.1, 3.3→3.3.2, ..., 3.11→3.3.10 (H2→H3 style)
# Phase 4: Update sub-headings (3.7.1→3.3.7.1, etc.)

# Find "3.1 Metodologi" heading index
metodologi_idx = None
for idx, style, text in headings_in_bab3:
    if 'Metodologi Pelaksanaan Tugas Akhir' in text:
        metodologi_idx = idx
        break

if metodologi_idx is not None:
    # Change to 3.2
    p = doc.paragraphs[metodologi_idx]
    if p.runs:
        p.runs[0].text = '3.2 Metodologi Pelaksanaan Tugas Akhir'
        for r in p.runs[1:]:
            r.text = ''
    print(f'\nChanged 3.1 Metodologi → 3.2 Metodologi')

# Find last heading under 3.2 (the last 3.2.x sub-section)
last_32_idx = metodologi_idx
for idx, style, text in headings_in_bab3:
    if idx <= metodologi_idx:
        continue
    if text.startswith('3.2.'):
        last_32_idx = idx
    else:
        break

# Insert 3.3 Desain Sistem after last 3.2.x sub-section
# Find the last content paragraph before the next section
insert_after_idx = last_32_idx
# Scan forward to find the last content para before next heading
for j in range(last_32_idx + 1, len(doc.paragraphs)):
    p = doc.paragraphs[j]
    if p.style.name.startswith('Heading'):
        break
    insert_after_idx = j

p_ds = make_heading('3.3 Desain Sistem', 'Heading2')
ref = doc.paragraphs[insert_after_idx]
ref._element.addnext(p_ds)
print('Inserted 3.3 Desain Sistem')

# Now renumber 3.2→3.3.1, 3.3→3.3.2, etc.
# Mapping: old number → new number
h2_count = 0
for idx, style, text in headings_in_bab3:
    if idx <= metodologi_idx:
        continue
    
    p = doc.paragraphs[idx]
    t = p.text.strip()
    s = p.style.name
    
    # Skip "3.2.*" items (sub-sections of Metodologi)
    if t.startswith('3.2.'):
        continue
    
    # Skip headings before "3.3 Desain Sistem" (which we just inserted)
    if 'Desain Sistem' in t:
        continue
    
    # These are 3.2→3.11, renumber as 3.3.1→3.3.10
    match = re.match(r'^3\.(\d+)\s+(.*)', t)
    if match:
        old_num = int(match.group(1))
        title = match.group(2)
        h2_count += 1
        new_text = f'3.3.{h2_count} {title}'
        
        # Change style from H2 to H3 for sub-sections of 3.3
        change_style(p, 'Heading3')
        
        if p.runs:
            p.runs[0].text = new_text
            for r in p.runs[1:]:
                r.text = ''
        print(f'  {t[:40]:40s} → {new_text}')

# Update sub-headings (3.7.1 → 3.3.7.1, etc.)
# These are already H3, just need number prefix update
for idx, style, text in headings_in_bab3:
    if idx <= metodologi_idx:
        continue
    
    p = doc.paragraphs[idx]
    t = p.text.strip()
    
    # Match patterns like 3.7.1, 3.8.1, 3.9.1, 3.10.1, 3.11.1
    match = re.match(r'^3\.(\d+)\.(\d+)\s+(.*)', t)
    if match:
        parent = int(match.group(1))
        child = int(match.group(2))
        title = match.group(3)
        
        # parent 7→3.3.7, 8→3.3.8, etc.
        # parent 2 = metodologi sub-sections, don't change
        # But wait - after restructuring, the h2 was renumbered
        # 3.7 → now at h2_count position... 
        # Actually we need to track the mapping
        
        # Hmm, this is getting complex. Let me just check:
        # The original 3.7 was the 6th H2 item after 3.2 Metodologi (which is at h2_count=0)
        # So 3.7 is now at position 6
        # Sub-headings of 3.7 (3.7.1) should become 3.3.6.1 (since 3.7 was 6th)
        # Wait that's not right either.
        
        # Let me map by parent number:
        # 3.2 → 3.3.1 (h2_count=1)
        # 3.3 → 3.3.2 (h2_count=2)
        # ...
        # 3.7 → 3.3.6 (h2_count=6) → so 3.7.1 → 3.3.6.1
        # But I don't have a mapping from old H2 number to new H3 number
        # Let me rebuild the mapping
        
        # Actually, parent numbers after restructuring:
        # 3.7 became parent_7_mapped = (parent - 2) for parent >= 2?
        # No: 3.2→3.3.1 (parent 2→3.3.1), 3.3→3.3.2 (3→2), ...
        # mapped_num = parent - 1 (since 3.2→3.3.1, 3.3→3.3.2, ..., 3.11→3.3.10)
        # So mapped = parent - 1
        if parent >= 2:
            mapped = parent - 1
            new_text = f'3.3.{mapped}.{child} {title}'
            if p.runs:
                p.runs[0].text = new_text
                for r in p.runs[1:]:
                    r.text = ''
            print(f'  {t[:40]:40s} → {new_text}')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('\nBab 3 restructuring complete!')
