import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# ====== STEP 1: Number daftar pustaka with [N] ======
in_ref = False
ref_paras = []
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 1' and 'Pustaka' in t:
        in_ref = True
        continue
    if in_ref and s == 'Heading 1':
        break
    if in_ref and t and len(t) > 30:
        ref_paras.append(p)

for i, p in enumerate(ref_paras):
    t = p.text.strip()
    t_clean = re.sub(r'^\[\d+\]\s*', '', t)
    new_text = f'[{i+1}] {t_clean}'
    
    for r in p._element.findall(qn('w:r')):
        for t_elem in r.findall(qn('w:t')):
            t_elem.text = ''
    
    first_runs = p._element.findall(qn('w:r'))
    if first_runs:
        t_elems = first_runs[0].findall(qn('w:t'))
        if t_elems:
            t_elems[0].text = new_text

print(f"Numbered {len(ref_paras)} references [1]-[{len(ref_paras)}]")

# ====== STEP 2: Find paragraphs with NO existing citations and add new ones ======
# Check full body for existing citation patterns
existing_citations = set()
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 1' and 'Pustaka' in t:
        break
    found = re.findall(r'\[(\d+)\]', t)
    for f in found:
        existing_citations.add(int(f))

print(f"Existing citation numbers in text: {sorted(existing_citations) if existing_citations else 'none found'}")

# Citations to add (section_context, [list of ref numbers])
# Only add to paragraphs that have no existing citation markers
citations_map = [
    # BAB 2 - decision support system
    ("Sistem Pendukung Keputusan (SPK) adalah sistem berbasis komputer yang memberikan", [1, 2, 4]),
    ("Sejarah SPK bermula pada tahun 1960-an", [3, 12]),
    ("Pada tahun 1970-an", [17]),
    
    # BAB 2 - AHP  
    ("AHP memiliki beberapa keuntungan, seperti memberikan cara yang sistematis", [6, 7, 9, 20]),
    ("Penilaian kinerja karyawan merupakan proses sistematis untuk mengevaluasi kinerja individu", [8, 18, 19]),
    ("Metode AHP juga membantu mengatasi masalah subjektivitas", [21, 25, 27, 28]),
    
    # BAB 2 - Decision Tree
    ("Decision Tree memiliki banyak keuntungan, terutama dalam hal interpretabilitas", [3, 15, 22]),
    ("Decision Tree juga sangat efektif dalam menangani data", [13, 14, 16]),
    
    # BAB 2 - combination
    ("Penggunaan AHP dan Decision Tree berpotensi membantu pengambilan keputusan", [10, 17, 29]),
    
    # BAB 2 - technology
    ("Node.js adalah runtime environment JavaScript", [5, 24]),
    ("UML (Unified Modeling Language) adalah bahasa standar", [5, 24]),
    
    # BAB 3
    ("Matriks perbandingan berpasangan disusun berdasarkan penilaian manajemen G-Sport Center menggunakan skala Saaty", [1, 6]),
    ("Uji konsistensi menggunakan Consistency Index (CI) dan Consistency Ratio (CR). Seluruh 11 divisi", [1, 2, 20]),
    ("Perhitungan bobot AHP dilakukan secara manual", [4, 26, 28]),
    ("Skor akhir dihitung dengan rumus: Skor = (Realisasi / Target) x Bobot AHP", [5, 9, 25]),
    ("Decision Tree menggunakan rule-based classification", [11, 14, 15, 16]),
    ("Metrik yang digunakan: akurasi (persentase klasifikasi benar), presisi", [11, 13]),
    ("Sistem dianggap layak jika memiliki akurasi minimal 80%", [3, 15]),
    
    # BAB 4 - Hasil
    ("Pembobotan AHP berhasil dilakukan untuk 11 divisi dengan CR = 0,0000", [20, 28]),
    ("Verifikasi dilakukan pada 10 sampel karyawan", [4, 26, 27]),
    ("Confusion Matrix Klasifikasi Decision Tree", [11, 13, 14]),
    ("Pengujian black-box mencakup 9 skenario", [24, 5]),
]

added = 0
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if not t or s.startswith('Heading'):
        continue
    
    # Skip if paragraph already has any citation
    if re.search(r'\[\d+(?:[,\s]*\d+)*\]', t):
        continue
    
    # Skip if paragraph is part of daftar pustaka
    if any(ref.text.strip().startswith(f'[{i+1}]') for i, ref in enumerate(ref_paras)):
        continue
    
    for marker, ref_nums in citations_map:
        if marker in t:
            cite = '[' + ', '.join(str(n) for n in ref_nums) + ']'
            
            runs = p._element.findall(qn('w:r'))
            if runs:
                last_run = runs[-1]
                t_elems = last_run.findall(qn('w:t'))
                if t_elems:
                    t_elems[-1].text = t_elems[-1].text.rstrip() + ' ' + cite
                else:
                    t_elem = OxmlElement('w:t')
                    t_elem.text = ' ' + cite
                    last_run.append(t_elem)
                added += 1
            break

print(f"Added {added} new citation markers in body text")

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print("Done!")
