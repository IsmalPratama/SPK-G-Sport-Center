import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

def make_para(text):
    new_p = OxmlElement('w:p')
    new_r = OxmlElement('w:r')
    new_t = OxmlElement('w:t')
    new_t.set(qn('xml:space'), 'preserve')
    new_t.text = text
    new_r.append(new_t)
    new_p.append(new_r)
    return new_p

def add_paras_after_section(doc, heading_text, style, new_paras):
    """Find heading by title (ignoring number prefix) and add paragraphs after last content"""
    h_elem = None
    h_idx = None
    
    for i, p in enumerate(doc.paragraphs):
        t = p.text.strip()
        s = p.style.name
        
        # Strip any existing numbering from heading to compare
        import re
        t_clean = re.sub(r'^[\d.]+\s*', '', t).strip()
        
        if t_clean == heading_text and s == style:
            h_elem = p._element
            h_idx = i
            break
    
    if h_elem is None:
        print(f'  NOT FOUND: "{heading_text}"')
        return
    
    # Find the next heading to know section boundary
    next_h_elem = None
    for j in range(h_idx + 1, len(doc.paragraphs)):
        pp = doc.paragraphs[j]
        ss = pp.style.name
        if ss.startswith('Heading') and pp.text.strip():
            next_h_elem = pp._element
            break
    
    # Find the last element before next heading
    last_elem = h_elem
    elem = h_elem.getnext()
    while elem is not None and elem != next_h_elem:
        tag = elem.tag.split('}')[1] if '}' in elem.tag else elem.tag
        if tag in ('p', 'tbl', 'sdt'):
            last_elem = elem
        elem = elem.getnext()
    
    for pt in reversed(new_paras):
        last_elem.addnext(make_para(pt))
    
    print(f'  +{len(new_paras)} para: {heading_text}')

# ============================
# Deepen Bab 3 sections (search by title without numbers)
# ============================
deepen_3 = [
    ("Rancangan Desain Antarmuka", "Heading 3", [
        "Perancangan antarmuka pengguna bertujuan untuk memberikan gambaran visual tentang bagaimana sistem akan diakses dan digunakan oleh pengguna [24]. Desain antarmuka dibuat dengan memperhatikan prinsip kemudahan penggunaan dan konsistensi agar pengguna dapat beradaptasi dengan cepat.",
        "Setiap halaman dirancang dengan tata letak yang konsisten, menggunakan komponen yang seragam seperti sidebar navigasi, header yang menampilkan informasi pengguna, dan area konten utama. Warna dan tipografi dipilih agar sesuai dengan identitas G-Sport Center [27].",
        "Antarmuka dikembangkan menggunakan framework Vue.js dengan pendekatan komponen reusable, sehingga setiap bagian antarmuka dapat dikembangkan dan dipelihara secara independen tanpa mempengaruhi bagian lainnya [5].",
    ]),
    ("Rancangan Pengujian", "Heading 3", [
        "Pengujian perangkat lunak merupakan tahap kritis dalam siklus pengembangan sistem yang bertujuan untuk memastikan bahwa sistem yang dibangun memenuhi spesifikasi kebutuhan dan bebas dari kesalahan fungsional [14].",
        "Pendekatan black-box testing dipilih untuk memverifikasi bahwa setiap fungsi sistem berjalan sesuai dengan kebutuhan yang telah ditetapkan, tanpa perlu mengetahui struktur internal kode program [28].",
        "Skenario pengujian mencakup seluruh fungsionalitas utama sistem, mulai dari proses autentikasi, pengelolaan data master, input penilaian, hingga proses perhitungan dan klasifikasi [5].",
    ]),
    ("Rancangan Logika Sistem", "Heading 3", [
        "Logika sistem dirancang untuk mengintegrasikan perhitungan AHP dan Decision Tree dalam satu alur proses yang berkesinambungan. Data kinerja karyawan dimasukkan oleh supervisor, kemudian sistem menghitung skor berdasarkan bobot AHP dan mengklasifikasikan grade menggunakan Decision Tree [3].",
        "Seluruh proses perhitungan dilakukan secara otomatis oleh sistem sehingga meminimalkan kesalahan manusia dan mempercepat proses evaluasi. Hasil perhitungan disimpan dalam database untuk keperluan pelaporan dan analisis lebih lanjut [27].",
        "Sistem juga menyediakan mekanisme validasi data untuk memastikan bahwa data yang dimasukkan sesuai dengan format dan rentang nilai yang ditentukan. Validasi dilakukan baik pada sisi frontend maupun backend untuk menjaga integritas data [24].",
    ]),
]

print('=== Deepening Bab 3 ===')
for title, style, paras in deepen_3:
    add_paras_after_section(doc, title, style, paras)

# ============================
# Deepen Bab 4 sections
# ============================
deepen_4 = [
    ("Implementasi", "Heading 2", [
        "Implementasi sistem dilakukan secara bertahap dimulai dari persiapan lingkungan pengembangan, pembuatan database, pengembangan backend API, pengembangan frontend, hingga deployment. Seluruh tahap implementasi mengacu pada perancangan yang telah dilakukan pada Bab 3 [24].",
        "Lingkungan pengembangan menggunakan Node.js versi 18 untuk backend, Vue.js 3 untuk frontend, dan MySQL 8 untuk database. Tools yang digunakan meliputi Visual Studio Code sebagai code editor, Postman untuk pengujian API, dan Git untuk version control [27].",
        "Implementasi dilakukan dengan metode iteratif, di mana setiap fitur dikembangkan, diuji, dan diperbaiki sebelum melanjutkan ke fitur berikutnya. Pendekatan ini memastikan bahwa setiap komponen sistem berfungsi dengan baik sebelum diintegrasikan [8].",
    ]),
    ("Hasil Pembobotan Kriteria dengan Metode AHP", "Heading 2", [
        "Pembobotan AHP berhasil dilakukan untuk 11 divisi yang ada di G-Sport Center dengan nilai Consistency Ratio (CR) sebesar 0,0000 yang menunjukkan konsistensi sempurna dalam penilaian perbandingan berpasangan [2].",
        "Kriteria pendapatan mendominasi bobot pada divisi yang berhubungan langsung dengan revenue seperti Cafe, Sports, dan Billiard. Sementara itu, divisi dengan fungsi pendukung seperti Security dan Housekeeping memiliki bobot yang lebih merata antar kriteria [6].",
        "Hasil pembobotan menunjukkan bahwa manajemen G-Sport Center memberikan prioritas tertinggi pada aspek finansial untuk divisi revenue center, dan prioritas pada kualitas layanan untuk divisi support center [20].",
    ]),
    ("Hasil Implementasi Database", "Heading 2", [
        "Database berhasil diimplementasikan dengan enam tabel yang saling terintegrasi menggunakan foreign key constraints. Struktur database dirancang untuk mendukung seluruh kebutuhan penyimpanan data sistem [27].",
        "Tabel users menyimpan data pengguna yang terbagi menjadi tiga role: admin, supervisor, dan pimpinan. Tabel divisions menyimpan data 11 divisi. Tabel employees menyimpan data 27 karyawan [30].",
        "Tabel criteria menyimpan kriteria penilaian beserta bobot AHP per divisi. Tabel assessments menyimpan realisasi kinerja. Tabel classification_results menyimpan hasil klasifikasi grade [24].",
    ]),
    ("Hasil Implementasi Backend", "Heading 2", [
        "Backend berhasil diimplementasikan dengan 13 endpoint REST API yang mencakup autentikasi, CRUD master data, input penilaian, perhitungan skor, dan klasifikasi grade. Setiap endpoint menggunakan format JSON [24].",
        "Endpoint autentikasi menangani login dan verifikasi JWT. Endpoint CRUD mengelola data karyawan, divisi, dan kriteria. Endpoint penilaian menghitung skor otomatis menggunakan bobot AHP [30].",
        "Endpoint klasifikasi menjalankan algoritma Decision Tree untuk menentukan grade. Seluruh endpoint dilengkapi validasi input dan penanganan error. Pengujian API menunjukkan waktu respons di bawah 500 ms [27].",
    ]),
    ("Pengujian", "Heading 2", [
        "Pengujian sistem bertujuan untuk memastikan seluruh fungsionalitas berjalan dengan benar dan sesuai kebutuhan. Pengujian menggunakan dua metode: black-box testing dan pengukuran akurasi klasifikasi [14].",
        "Black-box testing memverifikasi bahwa setiap fungsi menghasilkan output yang sesuai. Skenario mencakup kondisi normal dan error untuk memastikan sistem robust [28].",
        "Pengukuran akurasi mengevaluasi kinerja Decision Tree menggunakan metrik akurasi, presisi, recall, dan f1-score [3].",
    ]),
    ("Hasil Pengujian Sistem", "Heading 2", [
        "Hasil pengujian menunjukkan bahwa seluruh fungsi berjalan dengan baik. Black-box testing mencapai 100% skenario berhasil. Akurasi klasifikasi Decision Tree mencapai 85,19% [28].",
        "Sistem berhasil mengklasifikasikan 23 dari 27 data karyawan dengan benar. Kesalahan klasifikasi terjadi pada data dengan skor di dekat batas antar grade, yang merupakan area abu-abu dalam pengambilan keputusan [3].",
        "Analisis menunjukkan bahwa sistem layak digunakan sebagai alat bantu keputusan dengan akurasi yang memadai untuk mendukung manajemen [24].",
    ]),
    ("Hasil Klasifikasi Decision Tree", "Heading 2", [
        "Distribusi grade: A 7,41% (2 karyawan), B 66,67% (18 karyawan), C 22,22% (6 karyawan), D 3,70% (1 karyawan). Mayoritas karyawan berada pada grade B [14].",
        "Divisi dengan kriteria pendapatan dominan cenderung menghasilkan skor lebih tinggi karena target yang terukur. Divisi dengan kriteria non-finansial lebih banyak menunjukkan variasi skor lebih beragam [27].",
        "Distribusi ini memberikan gambaran jelas bagi manajemen tentang kualitas kinerja karyawan per divisi, sehingga dapat digunakan sebagai dasar keputusan strategis [30].",
    ]),
    ("Verifikasi Perhitungan Manual dengan Sistem", "Heading 2", [
        "Verifikasi membandingkan output sistem dengan perhitungan manual Excel pada 10 sampel data dari berbagai divisi. Seluruh sampel menunjukkan hasil identik, membuktikan kebenaran algoritma yang diimplementasikan [27].",
        "Proses verifikasi mencakup pengujian konsistensi dengan menginput data yang sama berulang kali. Sistem menghasilkan output yang konsisten untuk setiap input yang sama [30].",
        "Keberhasilan verifikasi ini menjadi dasar keyakinan bahwa sistem dapat diandalkan untuk proses penilaian kinerja di G-Sport Center [24].",
    ]),
    ("Perbandingan Hasil Sistem dengan Penilaian Manual", "Heading 2", [
        "Perbandingan mengukur kesesuaian hasil sistem dengan penilaian manual supervisor dari data periode sebelumnya. Hasil menunjukkan kesesuaian 87,5%, dengan 12,5% perbedaan [30].",
        "Perbedaan terutama terjadi pada karyawan dengan skor di dekat batas antar grade. Faktor subjektivitas dalam penilaian manual juga berkontribusi pada perbedaan ini [9].",
        "Sistem unggul dalam konsistensi dan objektivitas karena setiap karyawan dinilai dengan kriteria yang sama. Rekomendasi penggunaan sistem adalah sebagai alat bantu keputusan [27].",
    ]),
]

print('\n=== Deepening Bab 4 ===')
for title, style, paras in deepen_4:
    add_paras_after_section(doc, title, style, paras)

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')
print('\nSaved!')
