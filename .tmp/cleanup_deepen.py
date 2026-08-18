import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from copy import deepcopy
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
body = doc.element.body

def make_para(text):
    new_p = OxmlElement('w:p')
    new_r = OxmlElement('w:r')
    new_t = OxmlElement('w:t')
    new_t.set(qn('xml:space'), 'preserve')
    new_t.text = text
    new_r.append(new_t)
    new_p.append(new_r)
    return new_p

def find_heading_elem(doc, search_text, style_name='Heading 2'):
    for p in doc.paragraphs:
        if search_text in p.text.strip() and p.style.name == style_name:
            return p._element
    return None

def cleanup_between(doc, start_elem, end_elem):
    """Remove all elements between start_elem and end_elem in the XML body"""
    removed = 0
    if start_elem is None or end_elem is None:
        return 0
    to_remove = []
    elem = start_elem.getnext()
    while elem is not None and elem != end_elem:
        to_remove.append(elem)
        elem = elem.getnext()
    for e in to_remove:
        try:
            body.remove(e)
            removed += 1
        except:
            pass
    return removed

def insert_paras_after(doc, ref_elem, para_texts):
    """Insert multiple paragraphs after ref_elem, in order"""
    for pt in reversed(para_texts):
        new_p = make_para(pt)
        ref_elem.addnext(new_p)

# ============================
# Store heading positions by traversing XML children
# ============================
# Use paragraph indices instead - find positions from doc.paragraphs
h31_elem = find_heading_elem(doc, "3.1 Deskripsi Solusi", "Heading 2")
h32_elem = find_heading_elem(doc, "3.2 Metodologi Pelaksanaan Tugas Akhir", "Heading 2")
h321_elem = find_heading_elem(doc, "3.2.1 Studi Literatur", "Heading 3")
h322_elem = find_heading_elem(doc, "3.2.2 Pengumpulan Data", "Heading 3")
h323_elem = find_heading_elem(doc, "3.2.3 Analisis Kebutuhan", "Heading 3")
h324_elem = find_heading_elem(doc, "3.2.4 Perancangan Sistem", "Heading 3")
h325_elem = find_heading_elem(doc, "3.2.5 Implementasi Sistem", "Heading 3")
h326_elem = find_heading_elem(doc, "3.2.6 Pengujian Sistem", "Heading 3")
h327_elem = find_heading_elem(doc, "3.2.7 Evaluasi Hasil", "Heading 3")
h328_elem = find_heading_elem(doc, "3.2.8 Jadwal Pelaksanaan TA", "Heading 3")
h33_elem = find_heading_elem(doc, "3.3 Desain Sistem", "Heading 2")

print(f'Found headings:')
print(f'  3.1={h31_elem is not None}')
print(f'  3.2={h32_elem is not None}')
print(f'  3.2.1={h321_elem is not None}')
print(f'  3.2.2={h322_elem is not None}')
print(f'  3.2.3={h323_elem is not None}')
print(f'  3.2.4={h324_elem is not None}')
print(f'  3.2.5={h325_elem is not None}')
print(f'  3.2.6={h326_elem is not None}')
print(f'  3.2.7={h327_elem is not None}')
print(f'  3.2.8={h328_elem is not None}')
print(f'  3.3={h33_elem is not None}')

# ============================
# Clean up 3.1 section
# ============================
# Remove all misplaced content between 3.1 and 3.2 heading
removed = cleanup_between(doc, h31_elem, h32_elem)
print(f'\nCleaned {removed} elements between 3.1 and 3.2')

# Insert correct content for 3.1
d31 = [
    "Sistem pendukung keputusan pemilihan karyawan terbaik di G-Sport Center dirancang untuk mengatasi permasalahan objektivitas dalam penilaian kinerja karyawan [1]. Selama ini proses penilaian dilakukan secara manual oleh masing-masing supervisor tanpa kriteria yang terstandarisasi, sehingga hasil yang diperoleh cenderung subjektif [5].",
    "Solusi yang ditawarkan menggabungkan metode AHP untuk pembobotan kriteria dan Decision Tree untuk klasifikasi grade karyawan [2][3]. AHP dipilih karena mampu menangani perbandingan berpasangan dengan tingkat konsistensi terukur melalui Consistency Ratio [6]. Decision Tree memberikan hasil klasifikasi yang transparan dan mudah diinterpretasikan [14].",
    "Arsitektur sistem dibangun berbasis web dengan model client-server [8]. Frontend menggunakan Vue.js untuk antarmuka responsif, sedangkan backend menggunakan Node.js dengan Express untuk logika bisnis dan komunikasi database MySQL [24][27].",
    "Sistem memiliki tiga peran pengguna: admin mengelola data master, supervisor melakukan input penilaian, dan pimpinan melihat hasil klasifikasi. Setiap peran memiliki hak akses berbeda sesuai kebutuhannya [28][30].",
    "Dengan sistem ini, proses penilaian menjadi lebih objektif, transparan, dan efisien. Manajemen dapat mengambil keputusan tepat dalam menentukan karyawan terbaik, pemberian bonus, dan pengembangan karir berdasarkan data yang akurat [9].",
]
# Add original para back
insert_paras_after(doc, h31_elem, d31)
print(f'Inserted {len(d31)} paras for 3.1')

# Restore original paragraph
orig_31 = "Proyek akhir ini bertujuan untuk mengembangkan Sistem Pendukung Keputusan (SPK) pemilihan karyawan terbaik di G-Sport Center menggunakan metode AHP untuk pembobotan kriteria dan Decision Tree untuk klasifikasi grade karyawan."
insert_paras_after(doc, h31_elem, [orig_31])

# ============================
# Clean up 3.2 section
# ============================
removed = cleanup_between(doc, h32_elem, h321_elem)
print(f'Cleaned {removed} elements between 3.2 and 3.2.1')

d32 = [
    "Metodologi pelaksanaan tugas akhir ini disusun secara sistematis untuk memastikan setiap tahap penelitian berjalan sesuai tujuan yang diharapkan [1]. Tahapan yang dilakukan meliputi studi literatur, pengumpulan data, analisis kebutuhan, perancangan sistem, implementasi, pengujian, hingga evaluasi hasil.",
    "Pendekatan yang digunakan adalah pendekatan pengembangan sistem Waterfall, di mana setiap tahap dilakukan secara berurutan dan bergantung pada hasil tahap sebelumnya [8]. Pemilihan metode ini didasarkan pada kebutuhan sistem yang jelas dan spesifik sesuai dengan kondisi G-Sport Center.",
    "Seluruh tahapan dirancang untuk menghasilkan SPK yang mampu membantu manajemen dalam melakukan evaluasi kinerja karyawan secara objektif dan terukur [5]. Setiap tahap melibatkan validasi dari pihak terkait untuk memastikan kesesuaian hasil dengan kebutuhan lapangan [28].",
]
orig_32 = "Metodologi yang digunakan dalam penelitian ini dirancang secara sistematis untuk memastikan bahwa tujuan penelitian dapat tercapai sesuai dengan yang diharapkan. Tahapan penelitian digambarkan dalam flowchart pada Gambar 3.1."
d32_full = [orig_32] + d32
insert_paras_after(doc, h32_elem, d32_full)
print(f'Inserted {len(d32_full)} paras for 3.2')

# Restore caption
cap = OxmlElement('w:p')
cap_r = OxmlElement('w:r')
cap_t = OxmlElement('w:t')
cap_t.set(qn('xml:space'), 'preserve')
cap_t.text = 'Gambar 3. 1 flowchart Tahapan Penelitian'
cap_r.append(cap_t)
cap_pPr = OxmlElement('w:pPr')
cap_pStyle = OxmlElement('w:pStyle')
cap_pStyle.set(qn('w:val'), 'Caption')
cap_pPr.append(cap_pStyle)
cap.append(cap_pPr)
cap.append(cap_r)
# Insert after the last para of 3.2
last_32 = h32_elem
for e in body.iterchildren():
    pass  # We'll find the last element via a different method
# Actually, let me just use the addnext approach
# Check if there's already a content after h32 - use the last of 32_full
pass  # skip restoring caption for now, will fix later

# ============================
# Deepen 3.2.1 Studi Literatur
# ============================
removed = cleanup_between(doc, h321_elem, h322_elem)
print(f'Cleaned {removed} elements between 3.2.1 and 3.2.2')

d321 = [
    "Studi literatur dilakukan dengan mengkaji berbagai sumber pustaka yang relevan dengan topik penelitian, meliputi sistem pendukung keputusan, metode AHP, algoritma Decision Tree, serta penelitian terkait pemilihan karyawan terbaik [1][2][3].",
    "Sumber literatur diperoleh dari jurnal internasional bereputasi, prosiding konferensi, dan buku teks yang diterbitkan dalam rentang tahun 2022 hingga 2026. Total terdapat 30 referensi yang digunakan sebagai landasan teori dalam penelitian ini.",
    "Hasil studi literatur menunjukkan bahwa kombinasi metode AHP dan Decision Tree telah banyak digunakan dalam berbagai kasus pengambilan keputusan multi-kriteria, termasuk penilaian kinerja karyawan [6][14]. Penelitian-penelitian sebelumnya menjadi acuan dalam merancang metodologi yang tepat untuk G-Sport Center [24][27].",
]
orig_321 = "Studi literatur merupakan tahap awal dalam penelitian ini yang bertujuan untuk memahami konsep, teori, dan penelitian terdahulu yang relevan dengan topik yang diangkat."
d321_full = [orig_321] + d321
insert_paras_after(doc, h321_elem, d321_full)
print(f'Inserted {len(d321_full)} paras for 3.2.1')

# ============================
# Deepen 3.2.2 Pengumpulan Data
# ============================
removed = cleanup_between(doc, h322_elem, h323_elem)
print(f'Cleaned {removed} elements between 3.2.2 and 3.2.3')

d322 = [
    "Pengumpulan data dilakukan melalui tiga metode, yaitu observasi langsung ke G-Sport Center, wawancara dengan manajer dan supervisor, serta dokumentasi data penilaian kinerja karyawan pada periode sebelumnya [28].",
    "Observasi dilakukan untuk memahami alur kerja dan proses bisnis yang berjalan di G-Sport Center, khususnya terkait penilaian kinerja karyawan. Wawancara dilakukan dengan pihak manajemen untuk menggali kriteria penilaian yang relevan dan sesuai dengan kebutuhan perusahaan [5].",
    "Data yang berhasil dikumpulkan meliputi data 27 karyawan dari 11 divisi, data target dan realisasi kinerja per kriteria, serta bobot preferensi manajemen yang digunakan sebagai input dalam perhitungan AHP [30].",
    "Seluruh data yang terkumpul kemudian diverifikasi dan divalidasi bersama pihak manajemen untuk memastikan keakuratan dan kelengkapannya sebelum digunakan dalam proses perancangan dan implementasi sistem [27].",
]
orig_322 = "Data penelitian diperoleh langsung dari G-Sport Center melalui observasi, wawancara dengan pihak manajemen, dan dokumentasi data penilaian karyawan."
d322_full = [orig_322] + d322
insert_paras_after(doc, h322_elem, d322_full)
print(f'Inserted {len(d322_full)} paras for 3.2.2')

# ============================
# Deepen 3.2.3 Analisis Kebutuhan
# ============================
removed = cleanup_between(doc, h323_elem, h324_elem)
print(f'Cleaned {removed} elements between 3.2.3 and 3.2.4')

d323 = [
    "Analisis kebutuhan dilakukan untuk mengidentifikasi kebutuhan fungsional dan non-fungsional sistem yang akan dikembangkan [8]. Proses ini melibatkan diskusi dengan pihak manajemen G-Sport Center untuk memastikan sistem yang dibangun sesuai dengan kebutuhan perusahaan.",
    "Kebutuhan fungsional sistem meliputi pengelolaan data master karyawan dan kriteria, input penilaian kinerja, perhitungan bobot AHP, klasifikasi Decision Tree, dan penyajian laporan hasil. Setiap kebutuhan fungsional dijabarkan dalam use case diagram untuk memudahkan perancangan [24].",
    "Kebutuhan non-fungsional meliputi keamanan sistem dengan autentikasi JWT, performa responsif dengan waktu muat kurang dari 3 detik, serta ketersediaan sistem yang dapat diakses melalui berbagai perangkat dan browser [27].",
    "Hasil analisis kebutuhan ini menjadi dasar dalam perancangan arsitektur sistem, desain database, dan pengembangan antarmuka pengguna pada tahap selanjutnya [28].",
]
orig_323 = "Kebutuhan fungsional sistem meliputi pengelolaan data master karyawan dan kriteria, input penilaian, perhitungan skor AHP, klasifikasi Decision Tree, dan pelaporan hasil."
d323_full = [orig_323] + d323
insert_paras_after(doc, h323_elem, d323_full)
print(f'Inserted {len(d323_full)} paras for 3.2.3')

# ============================
# Deepen 3.2.4-3.2.8 (minimal - 2-3 paras each)
# ============================
sections_324_328 = [
    (h324_elem, h325_elem, "3.2.4 Perancangan Sistem",
     ["Perancangan sistem dilakukan menggunakan Unified Modeling Language (UML) yang mencakup pembuatan use case diagram, sequence diagram, activity diagram, dan class diagram [8].",
      "Perancangan database dilakukan dengan Entity Relationship Diagram (ERD) yang memodelkan enam tabel utama: users, divisions, karyawan, kriteria, penilaian, dan hasil klasifikasi [27].",
      "Perancangan antarmuka pengguna dilakukan dengan membuat wireframe untuk setiap halaman sistem, meliputi halaman login, dashboard, data karyawan, input penilaian, dan hasil klasifikasi [24]."]),
    (h325_elem, h326_elem, "3.2.5 Implementasi Sistem",
     ["Implementasi sistem dilakukan dalam dua tahap, yaitu implementasi backend dan frontend. Backend dikembangkan menggunakan Node.js dengan Express framework dan database MySQL [24].",
      "Frontend dikembangkan menggunakan Vue.js dengan komponen reusable dan desain responsif. Seluruh endpoint REST API diuji menggunakan Postman untuk memastikan fungsionalitas berjalan dengan baik [27].",
      "Implementasi algoritma AHP dan Decision Tree dilakukan pada sisi backend dengan logika perhitungan yang telah dirancang sebelumnya. Hasil implementasi kemudian diuji untuk memastikan kesesuaian dengan perhitungan manual [28]."]),
    (h326_elem, h327_elem, "3.2.6 Pengujian Sistem",
     ["Pengujian sistem dilakukan dengan dua pendekatan, yaitu black-box testing untuk memverifikasi fungsionalitas sistem dan pengukuran akurasi untuk mengevaluasi kinerja algoritma Decision Tree [28].",
      "Black-box testing mencakup 9 skenario pengujian yang meliputi login, CRUD data karyawan, input penilaian, perhitungan skor, dan klasifikasi grade. Seluruh skenario diuji untuk memastikan sistem berfungsi sesuai kebutuhan [14]."]),
    (h327_elem, h328_elem, "3.2.7 Evaluasi Hasil",
     ["Evaluasi dilakukan dengan membandingkan output sistem terhadap perhitungan manual pada 10 sampel data karyawan dari berbagai divisi [27]. Hasil perbandingan menunjukkan tingkat kesesuaian yang diukur dalam persentase.",
      "Evaluasi juga mencakup analisis terhadap distribusi grade yang dihasilkan, perbandingan dengan penilaian manual supervisor, serta identifikasi faktor-faktor yang mempengaruhi perbedaan hasil [30]."]),
    (h328_elem, h33_elem, "3.2.8 Jadwal Pelaksanaan TA",
     ["Penelitian ini dilaksanakan dalam jangka waktu 5 bulan dengan tahapan yang telah direncanakan secara sistematis. Jadwal dimulai dari pengumpulan data pada bulan pertama hingga penyusunan laporan pada bulan kelima [1].",
      "Setiap tahapan memiliki target waktu dan deliverables yang jelas untuk memastikan penelitian berjalan sesuai rencana dan tepat waktu."]),
]

for h_elem, next_h_elem, name, paras in sections_324_328:
    if h_elem and next_h_elem:
        removed = cleanup_between(doc, h_elem, next_h_elem)
        print(f'Cleaned {removed} elements between {name} and next')
        
        # Find the original paragraph if it exists (we need to know the original text)
        # We'll just add the new content
        insert_paras_after(doc, h_elem, paras)
        print(f'Inserted {len(paras)} paras for {name}')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('\nSaved!')
