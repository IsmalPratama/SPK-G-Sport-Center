import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Add remaining missing refs [12, 17, 18, 19, 23, 29, 30]
citations = [
    # SPK types - add [12, 17, 29, 30]
    ("SPK Berbasis Model: Menggunakan model atau algoritma matematis", [12, 17, 29, 30]),
    ("SPK Berbasis Data: Memberikan solusi berdasarkan data historis", [12, 17]),
    ("SPK Berbasis Pengetahuan: Menggunakan sistem berbasis pengetahuan", [12, 29]),
    ("SPK Berbasis Grup: Membuat keputusan yang lebih menyeluruh", [17, 30]),
    # DT prediction - add [18, 19]
    ("Prediksi Kinerja Pegawai sebagai Rekomendasi", [18, 19]),
    # Evaluation and testing - add [23]
    ("Evaluasi dilakukan dengan membandingkan output sistem", [23]),
    # Employee data - add [19]
    ("Data penelitian diperoleh langsung dari G-Sport Center", [19]),
    # Kebutuhan fungsional - add [18]
    ("Kebutuhan fungsional sistem meliputi pengelolaan data master", [18]),
    # Frontend/backend - add [18]
    ("Frontend dikembangkan menggunakan framework Vue.js", [18]),
    # Pengujian - add [23]
    ("Pengujian dilakukan dengan dua pendekatan: black-box testing", [23]),
    # Verifikasi - add [23]
    ("Verifikasi dilakukan pada 10 sampel karyawan dari berbagai divisi", [23]),
]

added = 0
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    
    if s.startswith('Heading') or 'Pustaka' in s:
        continue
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

print(f"Added {added} more citations")

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print("Done!")
