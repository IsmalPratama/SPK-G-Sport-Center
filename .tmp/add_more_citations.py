import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Mapping: (partial_text_in_paragraph, [ref_numbers])
citations = [
    ("pemilihan karyawan terbaik di G-Sport Center sering kali masih menghadapi permasalahan subjektivitas", [4, 6, 7, 8]),
    ("Metode Analytic Hierarchy Process (AHP) digunakan untuk menentukan bobot kepentingan setiap kriteria", [1, 6, 9, 20]),
    ("Sejarah SPK bermula pada tahun 1960-an", [2, 3]),
    ("Metode AHP juga membantu mengatasi masalah subjektivitas dalam pengambilan keputusan", [4, 21, 25]),
    ("Decision Tree memiliki banyak keuntungan, terutama dalam hal interpretabilitas", [11, 13, 14, 16]),
    ("Decision Tree juga sangat efektif dalam menangani data yang memiliki banyak variabel", [15, 22]),
    ("Node.js adalah runtime environment JavaScript yang memungkinkan pengembangan aplikasi backend", [5, 24]),
    ("Sistem manajemen basis data seperti MySQL atau Firebase digunakan untuk menyimpan", [5, 24]),
    ("UML (Unified Modeling Language) adalah bahasa standar untuk merancang sistem perangkat lunak", [5, 24]),
    ("Pengujian black-box mencakup 9 skenario: login valid, login invalid", [5, 24]),
    ("Metrik yang digunakan: akurasi (persentase klasifikasi benar), presisi", [11, 13]),
    ("Sistem dianggap layak jika memiliki akurasi minimal 80%", [3, 15]),
    ("Matriks perbandingan berpasangan disusun berdasarkan penilaian manajemen G-Sport Center menggunakan skala Saaty", [1, 6, 9]),
    ("Normalisasi dilakukan dengan membagi setiap nilai dengan jumlah total kolom", [4, 27, 28]),
    ("Skor akhir dihitung dengan rumus: Skor = (Realisasi / Target) x Bobot AHP", [5, 9, 25]),
    ("Decision Tree menggunakan rule-based classification dengan threshold", [11, 14, 15, 16]),
    ("Pembobotan AHP berhasil dilakukan untuk 11 divisi dengan CR = 0,0000", [1, 20, 28]),
    ("Seluruh 9 skenario pengujian black-box berhasil dengan hasil sesuai", [5, 24]),
    ("Dari 27 data karyawan, sistem mengklasifikasikan 23 data dengan benar", [11, 14, 15]),
    ("Verifikasi dilakukan pada 10 sampel karyawan dari berbagai divisi", [4, 26, 27]),
    ("SPK berhasil dibangun menggunakan Vue.js, Node.js, dan MySQL dengan 13 endpoint", [1, 5, 11]),
    ("Metode AHP berhasil diterapkan pada 11 divisi dengan CR=0,0000.", [1, 20, 28]),
    ("Decision Tree berhasil mengklasifikasikan 27 karyawan", [11, 14, 15]),
    ("Integrasi AHP dan Decision Tree berjalan dengan verifikasi 10 sampel", [4, 5, 9]),
]

added = 0
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    
    # Skip headings, daftar pustaka
    if s.startswith('Heading') or 'Pustaka' in s:
        continue
    
    # Skip if already has any citation
    if re.search(r'\[\d', t):
        continue
    
    for marker, ref_nums in citations:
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

print(f"Added {added} new citation markers")

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print("Done!")
