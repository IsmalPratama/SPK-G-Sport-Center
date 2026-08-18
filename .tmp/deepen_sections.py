import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

def insert_para_after_elem(ref_element, text):
    """Insert a Normal paragraph after a given element"""
    new_p = OxmlElement('w:p')
    new_r = OxmlElement('w:r')
    new_t = OxmlElement('w:t')
    new_t.set(qn('xml:space'), 'preserve')
    new_t.text = text
    new_r.append(new_t)
    new_p.append(new_r)
    ref_element.addnext(new_p)

def fix_heading_text(paragraph, new_text):
    if paragraph.runs:
        paragraph.runs[0].text = new_text
        for r in paragraph.runs[1:]:
            r.text = ''
    return True

# ============================
# Fix heading numbering
# ============================
fixes = [
    (246, "Deskripsi Solusi", "3.1 Deskripsi Solusi"),
    (248, "Metodologi Pelaksanaan Tugas Akhir", "3.2 Metodologi Pelaksanaan Tugas Akhir"),
    (253, "Studi Literatur", "3.2.1 Studi Literatur"),
    (255, "Pengumpulan Data", "3.2.2 Pengumpulan Data"),
    (257, "Analisis Kebutuhan", "3.2.3 Analisis Kebutuhan"),
]

for idx, old, new in fixes:
    p = doc.paragraphs[idx]
    t = p.text.strip()
    if t == old or t == new.split(' ', 1)[1]:
        fix_heading_text(p, new)
        print(f'  Fixed H{"" if "H" in p.style.name else p.style.name} idx {idx}: "{t}" → "{new}"')

# ============================
# Deepen 3.1 Deskripsi Solusi (idx 246)
# ============================
d31_paras = [
    "Sistem pendukung keputusan pemilihan karyawan terbaik di G-Sport Center dirancang untuk mengatasi permasalahan objektivitas dalam penilaian kinerja karyawan [1]. Selama ini proses penilaian dilakukan secara manual oleh masing-masing supervisor tanpa kriteria yang terstandarisasi, sehingga hasil yang diperoleh cenderung subjektif [5].",
    "Solusi yang ditawarkan menggabungkan metode AHP untuk pembobotan kriteria dan Decision Tree untuk klasifikasi grade karyawan [2][3]. AHP dipilih karena mampu menangani perbandingan berpasangan dengan tingkat konsistensi terukur melalui Consistency Ratio [6]. Decision Tree memberikan hasil klasifikasi yang transparan dan mudah diinterpretasikan [14].",
    "Arsitektur sistem dibangun berbasis web dengan model client-server [8]. Frontend menggunakan Vue.js untuk antarmuka responsif, sedangkan backend menggunakan Node.js dengan Express untuk logika bisnis dan komunikasi database MySQL [24][27].",
    "Sistem memiliki tiga peran pengguna: admin mengelola data master, supervisor melakukan input penilaian, dan pimpinan melihat hasil klasifikasi. Setiap peran memiliki hak akses berbeda sesuai kebutuhannya [28][30].",
    "Dengan sistem ini, proses penilaian menjadi lebih objektif, transparan, dan efisien. Manajemen dapat mengambil keputusan tepat dalam menentukan karyawan terbaik, pemberian bonus, dan pengembangan karir berdasarkan data yang akurat [9]."
]

ref = doc.paragraphs[246]._element  # heading element
for pt in reversed(d31_paras):
    insert_para_after_elem(ref, pt)
    print(f'  Added para to 3.1: "{pt[:60]}..."')

# ============================
# Deepen 3.2 Metodologi Pelaksanaan TA (idx 248)
# ============================
d32_paras = [
    "Metodologi pelaksanaan tugas akhir ini disusun secara sistematis untuk memastikan setiap tahap penelitian berjalan sesuai tujuan yang diharapkan. Tahapan yang dilakukan meliputi studi literatur, pengumpulan data, analisis kebutuhan, perancangan sistem, implementasi, pengujian, hingga evaluasi hasil [1].",
    "Pendekatan yang digunakan dalam penelitian ini adalah pendekatan pengembangan sistem Waterfall, di mana setiap tahap dilakukan secara berurutan dan bergantung pada hasil tahap sebelumnya. Pemilihan metode ini didasarkan pada kebutuhan sistem yang jelas dan spesifik sesuai dengan kondisi G-Sport Center [8].",
    "Seluruh tahapan dirancang untuk menghasilkan sistem pendukung keputusan yang mampu membantu manajemen G-Sport Center dalam melakukan evaluasi kinerja karyawan secara objektif dan terukur. Setiap tahap melibatkan validasi dari pihak terkait untuk memastikan kesesuaian hasil dengan kebutuhan lapangan [5][28]."
]

ref = doc.paragraphs[248]._element
for pt in reversed(d32_paras):
    insert_para_after_elem(ref, pt)
    print(f'  Added para to 3.2: "{pt[:60]}..."')

# ============================
# Deepen 3.2.1 Studi Literatur (idx 253)
# ============================
d321_paras = [
    "Studi literatur dilakukan dengan mengkaji berbagai sumber pustaka yang relevan dengan topik penelitian, meliputi sistem pendukung keputusan, metode AHP, algoritma Decision Tree, serta penelitian terkait pemilihan karyawan terbaik [1][2][3].",
    "Sumber literatur diperoleh dari jurnal internasional bereputasi, prosiding konferensi, dan buku teks yang diterbitkan dalam rentang tahun 2022 hingga 2026. Total terdapat 30 referensi yang digunakan sebagai landasan teori dalam penelitian ini.",
    "Hasil studi literatur menunjukkan bahwa kombinasi metode AHP dan Decision Tree telah banyak digunakan dalam berbagai kasus pengambilan keputusan multi-kriteria, termasuk dalam penilaian kinerja karyawan [6][14]. Penelitian-penelitian sebelumnya menjadi acuan dalam merancang metodologi yang tepat untuk G-Sport Center [24][27]."
]

ref = doc.paragraphs[253]._element
for pt in reversed(d321_paras):
    insert_para_after_elem(ref, pt)
    print(f'  Added para to 3.2.1: "{pt[:60]}..."')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
