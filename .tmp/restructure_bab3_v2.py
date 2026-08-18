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

def set_text(paragraph, new_text):
    if paragraph.runs:
        paragraph.runs[0].text = new_text
        for r in paragraph.runs[1:]:
            r.text = ''

def change_style(paragraph, new_style_val):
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

def find_heading(text_contains):
    for p in doc.paragraphs:
        if text_contains in p.text and p.style.name.startswith('Heading'):
            return p
    return None

# Find BAB III
bab3 = find_heading('BAB III')
if bab3 is None:
    print('ERROR: BAB III not found')
    exit()

# === STEP 1: Insert 3.1 Deskripsi Solusi right after BAB III ===
p_h1 = make_heading('3.1 Deskripsi Solusi', 'Heading2')
p_content = make_normal('Proyek akhir ini bertujuan untuk mengembangkan Sistem Pendukung Keputusan (SPK) pemilihan karyawan terbaik di G-Sport Center yang mengintegrasikan metode Analytic Hierarchy Process (AHP) dan algoritma Decision Tree. Solusi yang ditawarkan berupa sistem berbasis web yang mampu memberikan rekomendasi objektif dalam proses penilaian karyawan dengan mempertimbangkan kriteria-kriteria yang telah ditetapkan oleh perusahaan. Sistem ini dirancang untuk mengatasi permasalahan subjektivitas yang sering terjadi dalam proses penilaian manual serta memberikan hasil yang lebih transparan dan dapat dipertanggungjawabkan. Fitur-fitur yang dikembangkan meliputi pengelolaan data karyawan dan kriteria, perhitungan bobot kriteria menggunakan AHP, klasifikasi karyawan menggunakan Decision Tree, serta visualisasi hasil dalam bentuk grafik dan laporan.')
bab3._element.addnext(p_content)
bab3._element.addnext(p_h1)
print('Inserted 3.1 Deskripsi Solusi')

# === STEP 2: Change 3.1 Metodologi → 3.2 Metodologi ===
m = find_heading('3.1 Metodologi Pelaksanaan Tugas Akhir')
if m:
    set_text(m, '3.2 Metodologi Pelaksanaan Tugas Akhir')
    print('3.1 Metodologi → 3.2 Metodologi')
    
    # Update its sub-headings: 3.1.x → 3.2.x
    for p in doc.paragraphs:
        t = p.text.strip()
        if t.startswith('3.1.') and p.style.name.startswith('Heading'):
            new_t = '3.2.' + t[4:]
            set_text(p, new_t)
            print(f'  {t} → {new_t}')

# === STEP 3: Check if "3.3 Desain Sistem" already exists ===
ds = find_heading('3.3 Desain Sistem')
if not ds:
    # Find the last 3.2.x sub-heading
    last_32 = None
    for p in doc.paragraphs:
        t = p.text.strip()
        if t.startswith('3.2.') and p.style.name.startswith('Heading'):
            last_32 = t
    
    if last_32:
        # Find the paragraph element of the last 3.2.x content
        insert_after = None
        found_last = False
        for p in doc.paragraphs:
            t = p.text.strip()
            if t == last_32 and p.style.name.startswith('Heading'):
                found_last = True
                continue
            if found_last:
                if p.style.name.startswith('Heading'):
                    break
                insert_after = p._element
        
        if insert_after is not None:
            p_ds = make_heading('3.3 Desain Sistem', 'Heading2')
            insert_after.addnext(p_ds)
            print('Inserted 3.3 Desain Sistem')
else:
    print('3.3 Desain Sistem already exists')

# === STEP 4: Renumber H2 items and change their style to H3 ===
# Map old 3.X to new 3.3.(X-1)
old_h2_nums = {}
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 2' and t.startswith('3.'):
        match = re.match(r'^3\.(\d+)\s+(.*)', t)
        if match:
            num = int(match.group(1))
            title = match.group(2)
            old_h2_nums[num] = (p, title)

# Renumber items 3.2 to 3.11 as 3.3.1 to 3.3.10
counter = 0
for num in sorted(old_h2_nums.keys()):
    if num < 2:  # Skip 3.1 (already changed to 3.2)
        continue
    p, title = old_h2_nums[num]
    counter += 1
    new_text = f'3.3.{counter} {title}'
    change_style(p, 'Heading3')
    set_text(p, new_text)
    print(f'  3.{num} → 3.3.{counter}')

# === STEP 5: Update sub-sub-headings (3.7.1 → 3.3.6.1, etc.) ===
# Mapping: old parent num → new sub-num under 3.3
# 3.2 → counter=1, 3.3 → 2, ..., 3.11 → 10
old_to_new_parent = {}
cnt = 0
for num in sorted(old_h2_nums.keys()):
    if num < 2:
        continue
    cnt += 1
    old_to_new_parent[num] = cnt

for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if s.startswith('Heading') and t.startswith('3.'):
        match = re.match(r'^3\.(\d+)\.(\d+)\s+(.*)', t)
        if match:
            parent = int(match.group(1))
            child = int(match.group(2))
            title = match.group(3)
            
            if parent in old_to_new_parent:
                new_p = old_to_new_parent[parent]
                new_text = f'3.3.{new_p}.{child} {title}'
                set_text(p, new_text)
                print(f'  {t} → {new_text}')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('\nBab 3 restructuring complete!')
