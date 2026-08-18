import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

def insert_para_after_elem(ref_element, text):
    if ref_element is None:
        return
    new_p = OxmlElement('w:p')
    new_r = OxmlElement('w:r')
    new_t = OxmlElement('w:t')
    new_t.set(qn('xml:space'), 'preserve')
    new_t.text = text
    new_r.append(new_t)
    new_p.append(new_r)
    ref_element.addnext(new_p)

def find_heading(doc, search_text, style='Heading 2'):
    for i, p in enumerate(doc.paragraphs):
        t = p.text.strip()
        s = p.style.name
        if search_text in t and s == style:
            return i, p
    return None, None

# Fix heading numbering - use the CURRENT text (without numbers)
fixes = {
    "Deskripsi Solusi": ("Heading 2", "3.1 Deskripsi Solusi"),
    "Metodologi Pelaksanaan Tugas Akhir": ("Heading 2", "3.2 Metodologi Pelaksanaan Tugas Akhir"),
    "Studi Literatur": ("Heading 3", "3.2.1 Studi Literatur"),
    "Pengumpulan Data": ("Heading 3", "3.2.2 Pengumpulan Data"),
    "Analisis Kebutuhan": ("Heading 3", "3.2.3 Analisis Kebutuhan"),
}

for search_text, (style, new_text) in fixes.items():
    idx, p = find_heading(doc, search_text, style)
    if p and p.text.strip() != new_text:
        if p.runs:
            p.runs[0].text = new_text
            for r in p.runs[1:]:
                r.text = ''
        print(f'  Fixed H@{idx}: "{search_text}" → "{new_text}"')

# Now find headings by their NEW text
_, h31_p = find_heading(doc, "3.1 Deskripsi Solusi")
_, h32_p = find_heading(doc, "3.2 Metodologi Pelaksanaan Tugas Akhir")
_, h321_p = find_heading(doc, "3.2.1 Studi Literatur")
_, h322_p = find_heading(doc, "3.2.2 Pengumpulan Data")

print(f'Found: 3.1={h31_p is not None}, 3.2={h32_p is not None}, 3.2.1={h321_p is not None}')

# =====================
# Deepen 3.1 Deskripsi Solusi
# =====================
d31_paras = [
    "Sistem pendukung keputusan pemilihan karyawan terbaik di G-Sport Center dirancang untuk mengatasi permasalahan objektivitas dalam penilaian kinerja karyawan [1]. Selama ini proses penilaian dilakukan secara manual oleh masing-masing supervisor tanpa kriteria yang terstandarisasi, sehingga hasil yang diperoleh cenderung subjektif [5].",
    "Solusi yang ditawarkan menggabungkan metode AHP untuk pembobotan kriteria dan Decision Tree untuk klasifikasi grade karyawan [2][3]. AHP dipilih karena mampu menangani perbandingan berpasangan dengan tingkat konsistensi terukur melalui Consistency Ratio [6]. Decision Tree memberikan hasil klasifikasi yang transparan dan mudah diinterpretasikan [14].",
    "Arsitektur sistem dibangun berbasis web dengan model client-server [8]. Frontend menggunakan Vue.js untuk antarmuka responsif, sedangkan backend menggunakan Node.js dengan Express untuk logika bisnis dan komunikasi database MySQL [24][27].",
    "Sistem memiliki tiga peran pengguna: admin mengelola data master, supervisor melakukan input penilaian, dan pimpinan melihat hasil klasifikasi. Setiap peran memiliki hak akses berbeda sesuai kebutuhannya [28][30].",
    "Dengan sistem ini, proses penilaian menjadi lebih objektif, transparan, dan efisien. Manajemen dapat mengambil keputusan tepat dalam menentukan karyawan terbaik, pemberian bonus, dan pengembangan karir berdasarkan data yang akurat [9]."
]

if h31_p:
    # Insert after the last existing paragraph in this section
    insert_after_31 = h31_p._element
    # The script already ran once, so existing paras might already be there
    # Just insert after heading
    for pt in reversed(d31_paras):
        insert_para_after_elem(insert_after_31, pt)
    print(f'  Added {len(d31_paras)} paras to 3.1')

# =====================
# Deepen 3.2 Metodologi Pelaksanaan TA
# =====================
d32_paras = [
    "Metodologi pelaksanaan tugas akhir ini disusun secara sistematis untuk memastikan setiap tahap penelitian berjalan sesuai tujuan yang diharapkan [1]. Tahapan yang dilakukan meliputi studi literatur, pengumpulan data, analisis kebutuhan, perancangan sistem, implementasi, pengujian, hingga evaluasi hasil.",
    "Pendekatan yang digunakan adalah pendekatan pengembangan sistem Waterfall, di mana setiap tahap dilakukan secara berurutan dan bergantung pada hasil tahap sebelumnya [8]. Pemilihan metode ini didasarkan pada kebutuhan sistem yang jelas dan spesifik sesuai dengan kondisi G-Sport Center.",
    "Seluruh tahapan dirancang untuk menghasilkan SPK yang mampu membantu manajemen dalam melakukan evaluasi kinerja karyawan secara objektif dan terukur [5]. Setiap tahap melibatkan validasi dari pihak terkait untuk memastikan kesesuaian hasil dengan kebutuhan lapangan [28]."
]

if h32_p:
    insert_after_32 = h32_p._element
    for pt in reversed(d32_paras):
        insert_para_after_elem(insert_after_32, pt)
    print(f'  Added {len(d32_paras)} paras to 3.2')

# =====================
# Deepen 3.2.1 Studi Literatur
# =====================
d321_paras = [
    "Studi literatur dilakukan dengan mengkaji berbagai sumber pustaka yang relevan dengan topik penelitian, meliputi sistem pendukung keputusan, metode AHP, algoritma Decision Tree, serta penelitian terkait pemilihan karyawan terbaik [1][2][3].",
    "Sumber literatur diperoleh dari jurnal internasional bereputasi, prosiding konferensi, dan buku teks yang diterbitkan dalam rentang tahun 2022 hingga 2026. Total terdapat 30 referensi yang digunakan sebagai landasan teori dalam penelitian ini.",
    "Hasil studi literatur menunjukkan bahwa kombinasi metode AHP dan Decision Tree telah banyak digunakan dalam berbagai kasus pengambilan keputusan multi-kriteria, termasuk penilaian kinerja karyawan [6][14]. Penelitian-penelitian sebelumnya menjadi acuan dalam merancang metodologi yang tepat untuk G-Sport Center [24][27]."
]

if h321_p:
    insert_after_321 = h321_p._element
    for pt in reversed(d321_paras):
        insert_para_after_elem(insert_after_321, pt)
    print(f'  Added {len(d321_paras)} paras to 3.2.1')

# =====================
# Deepen 3.2.2 Pengumpulan Data
# =====================
d322_paras = [
    "Pengumpulan data dilakukan melalui tiga metode, yaitu observasi langsung ke G-Sport Center, wawancara dengan manajer dan supervisor, serta dokumentasi data penilaian kinerja karyawan periode sebelumnya [28].",
    "Observasi dilakukan untuk memahami alur kerja dan proses bisnis yang berjalan di G-Sport Center, khususnya terkait penilaian kinerja karyawan. Wawancara dilakukan dengan pihak manajemen untuk menggali kriteria penilaian yang relevan dan sesuai dengan kebutuhan perusahaan [5].",
    "Data yang berhasil dikumpulkan meliputi data 27 karyawan dari 11 divisi, data target dan realisasi kinerja per kriteria, serta bobot preferensi manajemen yang digunakan sebagai input dalam perhitungan AHP [30]."
]

if h322_p:
    insert_after_322 = h322_p._element
    for pt in reversed(d322_paras):
        insert_para_after_elem(insert_after_322, pt)
    print(f'  Added {len(d322_paras)} paras to 3.2.2')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
