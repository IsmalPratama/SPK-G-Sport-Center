import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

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

def insert_after(para_idx, element):
    """Insert XML element after paragraph at given index"""
    p = doc.paragraphs[para_idx]
    p._element.addnext(element)

# ============================================================
# 2.2 Teori Penunjang (heading index 153)
# ============================================================
p = make_normal(
    'Teori penunjang merupakan landasan konseptual yang mendukung pemahaman dan penerapan metode yang digunakan dalam penelitian ini. '
    'Sub-bab ini menguraikan dasar-dasar teori yang relevan yang dijadikan acuan dalam merancang dan membangun sistem pendukung '
    'keputusan pemilihan karyawan terbaik di G-Sport Center, meliputi konsep sistem pendukung keputusan, metode Analytic Hierarchy '
    'Process (AHP), algoritma Decision Tree, penilaian kinerja karyawan, serta teknologi yang digunakan dalam pengembangan sistem.'
)
insert_after(153, p)
print('2.2 Teori Penunjang: inserted intro paragraph')

# ============================================================
# 3.1 Metodologi Pelaksanaan Tugas Akhir (heading index 208)
# ============================================================
p = make_normal(
    'Metodologi yang digunakan dalam penelitian ini dirancang secara sistematis untuk memastikan bahwa tujuan penelitian dapat '
    'tercapai dengan baik. Metode pengembangan sistem yang digunakan adalah model waterfall yang terdiri dari beberapa tahapan '
    'yang dilakukan secara berurutan. Proses metodologi terdiri dari beberapa tahapan yang meliputi studi literatur, pengumpulan '
    'data, analisis kebutuhan, perancangan sistem, implementasi, pengujian, dan evaluasi hasil. Adapun tahapan-tahapan tersebut '
    'adalah sebagai berikut:'
)
insert_after(208, p)
print('3.1 Metodologi Pelaksanaan TA: inserted intro paragraph')

# ============================================================
# 3.7 Rancangan Desain Antarmuka (heading index 259)
# ============================================================
p = make_normal(
    'Rancangan desain antarmuka bertujuan untuk memberikan gambaran visual mengenai tampilan sistem yang akan dibangun. '
    'Desain antarmuka dirancang dengan pendekatan yang sederhana dan intuitif agar mudah digunakan oleh pengguna. '
    'Berikut adalah rancangan antarmuka untuk setiap halaman utama sistem dalam bentuk wireframe:'
)
insert_after(259, p)
print('3.7 Rancangan Desain Antarmuka: inserted intro paragraph')

# ============================================================
# 3.8 Rancangan Pengujian (heading index 284)
# ============================================================
p = make_normal(
    'Rancangan pengujian dilakukan untuk memastikan bahwa sistem yang dikembangkan berfungsi sesuai dengan kebutuhan yang '
    'telah ditentukan. Pengujian dilakukan melalui dua pendekatan, yaitu pengujian black-box untuk memvalidasi fungsionalitas '
    'sistem dan pengukuran akurasi untuk mengevaluasi kinerja algoritma Decision Tree dalam mengklasifikasikan karyawan.'
)
insert_after(284, p)
print('3.8 Rancangan Pengujian: inserted intro paragraph')

# ============================================================
# 3.11 Rancangan Logika Sistem (heading index 353)
# ============================================================
p = make_normal(
    'Rancangan logika sistem menjelaskan alur proses dan algoritma yang akan diimplementasikan dalam sistem. '
    'Logika sistem mencakup dua bagian utama, yaitu logika perhitungan bobot kriteria menggunakan metode AHP dan '
    'logika klasifikasi karyawan menggunakan algoritma Decision Tree. Berikut adalah penjelasan dari masing-masing logika tersebut:'
)
insert_after(353, p)
print('3.11 Rancangan Logika Sistem: inserted intro paragraph')

# ============================================================
# 4.1 Implementasi (heading index 368)
# ============================================================
p = make_normal(
    'Bab ini membahas hasil implementasi sistem pendukung keputusan pemilihan karyawan terbaik di G-Sport Center. '
    'Implementasi dilakukan berdasarkan perancangan yang telah dijelaskan pada Bab III, mencakup implementasi pembobotan '
    'kriteria menggunakan metode AHP, implementasi database, implementasi backend, dan implementasi frontend. '
    'Setiap bagian implementasi dijelaskan beserta hasil yang telah dicapai.'
)
insert_after(368, p)
print('4.1 Implementasi: inserted intro paragraph')

# ============================================================
# 4.2 Pengujian (heading index 394)
# ============================================================
p = make_normal(
    'Pengujian sistem dilakukan untuk memastikan bahwa seluruh fungsi sistem berjalan dengan benar dan akurat sesuai '
    'dengan kebutuhan yang telah ditetapkan. Pengujian terdiri dari pengujian black-box untuk menguji fungsionalitas sistem '
    'serta pengukuran akurasi untuk mengevaluasi kinerja algoritma Decision Tree.'
)
insert_after(394, p)
print('4.2 Pengujian: inserted intro paragraph')

# ============================================================
# 4.2.1 Hasil Pengujian Sistem (heading index 396)
# ============================================================
p = make_normal(
    'Sub-bab ini menyajikan hasil pengujian sistem yang telah dilakukan, meliputi hasil pengujian black-box dan hasil '
    'pengukuran akurasi klasifikasi Decision Tree. Pengujian dilakukan menggunakan data karyawan G-Sport Center untuk '
    'memvalidasi bahwa sistem memberikan hasil yang sesuai dengan yang diharapkan.'
)
insert_after(396, p)
print('4.2.1 Hasil Pengujian Sistem: inserted intro paragraph')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('\nAll sections filled! Document saved.')
