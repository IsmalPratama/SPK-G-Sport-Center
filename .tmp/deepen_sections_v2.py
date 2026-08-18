import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

def insert_para_after_elem(ref_element, text):
    new_p = OxmlElement('w:p')
    new_r = OxmlElement('w:r')
    new_t = OxmlElement('w:t')
    new_t.set(qn('xml:space'), 'preserve')
    new_t.text = text
    new_r.append(new_t)
    new_p.append(new_r)
    ref_element.addnext(new_p)

def find_heading_idx(doc, text, style='Heading 2'):
    for i, p in enumerate(doc.paragraphs):
        t = p.text.strip()
        s = p.style.name
        if t == text and s == style:
            return i, p
        # Also try partial match
        if text in t and s == style:
            return i, p
    return None, None

# ============================
# Fix heading numbering
# ============================
fixes = [
    ("Heading 2", "3.1 Deskripsi Solusi", "3.1 Deskripsi Solusi"),
    ("Heading 2", "3.2 Metodologi Pelaksanaan Tugas Akhir", "3.2 Metodologi Pelaksanaan Tugas Akhir"),
    ("Heading 3", "3.2.1 Studi Literatur", "3.2.1 Studi Literatur"),
    ("Heading 3", "3.2.2 Pengumpulan Data", "3.2.2 Pengumpulan Data"),
    ("Heading 3", "3.2.3 Analisis Kebutuhan", "3.2.3 Analisis Kebutuhan"),
]

for style, search_text, new_text in fixes:
    idx, p = find_heading_idx(doc, search_text, style)
    if p and p.text.strip() != new_text:
        if p.runs:
            p.runs[0].text = new_text
            for r in p.runs[1:]:
                r.text = ''
        print(f'  Fixed idx={idx}: "{p.text.strip()}" → "{new_text}"')

# ============================
# Find current heading positions for content insertion
# ============================
h31_idx, h31_p = find_heading_idx(doc, "3.1 Deskripsi Solusi")
h32_idx, h32_p = find_heading_idx(doc, "3.2 Metodologi Pelaksanaan Tugas Akhir")
h321_idx, h321_p = find_heading_idx(doc, "3.2.1 Studi Literatur")

print(f'Found: 3.1@{h31_idx}, 3.2@{h32_idx}, 3.2.1@{h321_idx}')

# Capture element references BEFORE any insertions
ref_31 = h31_p._element if h31_p else None
ref_32 = h32_p._element if h32_p else None
ref_321 = h321_p._element if h321_p else None

# ============================
# Deepen 3.1 Deskripsi Solusi - find the LAST para in the section (the original existing para)
# ============================
# First find the last Normal paragraph before the 3.2 heading
last_31_para = ref_31
if h31_idx is not None and h32_idx is not None:
    for i in range(h31_idx + 1, h32_idx):
        p = doc.paragraphs[i]
        if p.style.name == 'Normal' and p.text.strip():
            last_31_para = p._element

# Also check if there's an existing para that was pushed further
# Actually, let's just insert after the LAST element before 3.2 heading
existing_31_paras = []
if h31_idx is not None and h32_idx is not None:
    for i in range(h31_idx + 1, h32_idx):
        existing_31_paras.append(doc.paragraphs[i])
    print(f'  Existing content between 3.1 and 3.2: {len(existing_31_paras)} elements')

# Capture the element to insert after (the last existing para, or heading if none)
insert_after_31 = ref_31
for p in existing_31_paras:
    if p.style.name == 'Normal' and p.text.strip():
        insert_after_31 = p._element

d31_paras = [
    "Sistem pendukung keputusan pemilihan karyawan terbaik di G-Sport Center dirancang untuk mengatasi permasalahan objektivitas dalam penilaian kinerja karyawan [1]. Selama ini proses penilaian dilakukan secara manual oleh masing-masing supervisor tanpa kriteria yang terstandarisasi, sehingga hasil yang diperoleh cenderung subjektif [5].",
    "Solusi yang ditawarkan menggabungkan metode AHP untuk pembobotan kriteria dan Decision Tree untuk klasifikasi grade karyawan [2][3]. AHP dipilih karena mampu menangani perbandingan berpasangan dengan tingkat konsistensi terukur melalui Consistency Ratio [6]. Decision Tree memberikan hasil klasifikasi yang transparan dan mudah diinterpretasikan [14].",
    "Arsitektur sistem dibangun berbasis web dengan model client-server [8]. Frontend menggunakan Vue.js untuk antarmuka responsif, sedangkan backend menggunakan Node.js dengan Express untuk logika bisnis dan komunikasi database MySQL [24][27].",
    "Sistem memiliki tiga peran pengguna: admin mengelola data master, supervisor melakukan input penilaian, dan pimpinan melihat hasil klasifikasi. Setiap peran memiliki hak akses berbeda sesuai kebutuhannya [28][30].",
    "Dengan sistem ini, proses penilaian menjadi lebih objektif, transparan, dan efisien. Manajemen dapat mengambil keputusan tepat dalam menentukan karyawan terbaik, pemberian bonus, dan pengembangan karir berdasarkan data yang akurat [9]."
]

for pt in reversed(d31_paras):
    insert_para_after_elem(insert_after_31, pt)
print(f'  Added {len(d31_paras)} paras after 3.1')

# ============================
# Deepen 3.2 Metodologi Pelaksanaan TA
# ============================
# Find last para before 3.2.1
existing_32_paras = []
if h32_idx is not None and h321_idx is not None:
    for i in range(h32_idx + 1, h321_idx):
        existing_32_paras.append(doc.paragraphs[i])
    print(f'  Existing content between 3.2 and 3.2.1: {len(existing_32_paras)} elements')

insert_after_32 = ref_32
for p in existing_32_paras:
    if p.style.name == 'Normal' and p.text.strip():
        insert_after_32 = p._element

d32_paras = [
    "Metodologi pelaksanaan tugas akhir ini disusun secara sistematis untuk memastikan setiap tahap penelitian berjalan sesuai tujuan yang diharapkan [1]. Tahapan yang dilakukan meliputi studi literatur, pengumpulan data, analisis kebutuhan, perancangan sistem, implementasi, pengujian, hingga evaluasi hasil.",
    "Pendekatan yang digunakan adalah pendekatan pengembangan sistem Waterfall, di mana setiap tahap dilakukan secara berurutan dan bergantung pada hasil tahap sebelumnya [8]. Pemilihan metode ini didasarkan pada kebutuhan sistem yang jelas dan spesifik sesuai dengan kondisi G-Sport Center.",
    "Seluruh tahapan dirancang untuk menghasilkan SPK yang mampu membantu manajemen dalam melakukan evaluasi kinerja karyawan secara objektif dan terukur [5]. Setiap tahap melibatkan validasi dari pihak terkait untuk memastikan kesesuaian hasil dengan kebutuhan lapangan [28]."
]

for pt in reversed(d32_paras):
    insert_para_after_elem(insert_after_32, pt)
print(f'  Added {len(d32_paras)} paras after 3.2')

# ============================
# Deepen 3.2.1 Studi Literatur
# ============================
# Find next heading after 3.2.1
h322_idx, _ = find_heading_idx(doc, "3.2.2 Pengumpulan Data")
existing_321_paras = []
if h321_idx is not None and h322_idx is not None:
    for i in range(h321_idx + 1, h322_idx):
        existing_321_paras.append(doc.paragraphs[i])
    print(f'  Existing content between 3.2.1 and 3.2.2: {len(existing_321_paras)} elements')

insert_after_321 = ref_321
for p in existing_321_paras:
    if p.style.name == 'Normal' and p.text.strip():
        insert_after_321 = p._element

d321_paras = [
    "Studi literatur dilakukan dengan mengkaji berbagai sumber pustaka yang relevan dengan topik penelitian, meliputi sistem pendukung keputusan, metode AHP, algoritma Decision Tree, serta penelitian terkait pemilihan karyawan terbaik [1][2][3].",
    "Sumber literatur diperoleh dari jurnal internasional bereputasi, prosiding konferensi, dan buku teks yang diterbitkan dalam rentang tahun 2022 hingga 2026. Total terdapat 30 referensi yang digunakan sebagai landasan teori dalam penelitian ini.",
    "Hasil studi literatur menunjukkan bahwa kombinasi metode AHP dan Decision Tree telah banyak digunakan dalam berbagai kasus pengambilan keputusan multi-kriteria, termasuk penilaian kinerja karyawan [6][14]. Penelitian-penelitian sebelumnya menjadi acuan dalam merancang metodologi yang tepat untuk G-Sport Center [24][27]."
]

for pt in reversed(d321_paras):
    insert_para_after_elem(insert_after_321, pt)
print(f'  Added {len(d321_paras)} paras after 3.2.1')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
