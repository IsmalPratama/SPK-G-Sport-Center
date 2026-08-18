import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

# ============================================================
# 1. Find caption "Gambar 3. 16 Rekapitulasi Bobot AHP per Divisi"
#    and the recap table right after it. Move caption AFTER table.
# ============================================================
caption_elem = None
for i, p in enumerate(doc.paragraphs):
    if 'Rekapitulasi Bobot AHP per Divisi' in p.text and 'Gambar 3. 16' in p.text:
        caption_elem = p._element
        caption_p = p
        print(f'Found recap caption at idx={i}: "{p.text}"')
        break

if caption_elem is not None:
    # The table should be the next sibling
    next_el = caption_elem.getnext()
    tag = next_el.tag.split('}')[1] if '}' in next_el.tag else next_el.tag
    print(f'Next element after caption: {tag}')
    
    if tag == 'tbl':
        # Move caption after the table
        next_el.addnext(caption_elem)
        print('Moved caption after table')
    else:
        print('WARNING: next element is not a table!')

# ============================================================
# 2. Rename caption "Gambar 3. 16" -> "Tabel 3. 4"
# ============================================================
for i, p in enumerate(doc.paragraphs):
    if 'Rekapitulasi Bobot AHP per Divisi' in p.text and ('Gambar 3. 16' in p.text or 'Gambar 3.16' in p.text):
        for r in p.runs:
            if 'Gambar 3. 16' in r.text:
                r.text = r.text.replace('Gambar 3. 16', 'Tabel 3. 4')
            elif 'Gambar 3.16' in r.text:
                r.text = r.text.replace('Gambar 3.16', 'Tabel 3. 4')
        print(f'Renamed caption at idx={i}: "{p.text}"')

# ============================================================
# 3. Fix subsequent figure numbers: 3.17->3.16, 3.18->3.17, 3.19->3.18
# ============================================================
fixes = {
    'Gambar 3. 17 Diagram Decision Tree Threshold': 'Gambar 3. 16 Diagram Decision Tree Threshold',
    'Gambar 3. 18 Flowchart Logika AHP di Sistem': 'Gambar 3. 17 Flowchart Logika AHP di Sistem',
    'Gambar 3. 19 Flowchart Logika Decision Tree di Sistem': 'Gambar 3. 18 Flowchart Logika Decision Tree di Sistem',
    # also handle without space
    'Gambar 3.17 Diagram Decision Tree Threshold': 'Gambar 3.16 Diagram Decision Tree Threshold',
    'Gambar 3.18 Flowchart Logika AHP di Sistem': 'Gambar 3.17 Flowchart Logika AHP di Sistem',
    'Gambar 3.19 Flowchart Logika Decision Tree di Sistem': 'Gambar 3.18 Flowchart Logika Decision Tree di Sistem',
}

for i, p in enumerate(doc.paragraphs):
    for old, new in fixes.items():
        if old in p.text:
            for r in p.runs:
                if old in r.text:
                    r.text = r.text.replace(old, new)
            print(f'Fixed figure number at idx={i}: "{p.text}"')
            break

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')
print('\nSaved!')
