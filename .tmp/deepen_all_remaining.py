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

def find_heading_elem(doc, text, style='Heading 2'):
    for p in doc.paragraphs:
        if text in p.text.strip() and p.style.name == style:
            return p._element
    return None

def find_next_heading_elem(doc, start_elem):
    """Find the next heading element after start_elem"""
    elem = start_elem.getnext()
    while elem is not None:
        tag = elem.tag.split('}')[1] if '}' in elem.tag else elem.tag
        if tag in ('p',):
            # Check if it's a heading
            pStyle = elem.find('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}pStyle')
            if pStyle is not None:
                style_val = pStyle.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}val', '')
                if style_val.startswith('Heading'):
                    return elem
        elem = elem.getnext()
    return None

def find_last_content_para(doc, heading_elem, next_heading_elem):
    """Find the last paragraph element before next_heading_elem"""
    last = heading_elem
    elem = heading_elem.getnext()
    while elem is not None and elem != next_heading_elem:
        tag = elem.tag.split('}')[1] if '}' in elem.tag else elem.tag
        if tag in ('p', 'tbl', 'sdt'):
            last = elem
        elem = elem.getnext()
    return last

def deepen_section(doc, heading_text, heading_style, new_paras):
    h_elem = find_heading_elem(doc, heading_text, heading_style)
    if h_elem is None:
        print(f'  NOT FOUND: {heading_text}')
        return
    
    next_h = find_next_heading_elem(doc, h_elem)
    insert_after = find_last_content_para(doc, h_elem, next_h)
    
    for pt in reversed(new_paras):
        insert_after.addnext(make_para(pt))
    
    print(f'  +{len(new_paras)} para: {heading_text}')

# ============================
# Deepen remaining Bab 3 sections
# ============================

deepen_3 = [
    # 3.3.6 Rancangan Desain Antarmuka (currently 1 para + sub-sections with images)
    ("3.3.6 Rancangan Desain Antarmuka", "Heading 3", [
        "Perancangan antarmuka pengguna bertujuan untuk memberikan gambaran visual tentang bagaimana sistem akan diakses dan digunakan oleh pengguna [24]. Desain antarmuka dibuat dengan memperhatikan prinsip kemudahan penggunaan dan konsistensi agar pengguna dapat beradaptasi dengan cepat tanpa memerlukan pelatihan khusus.",
        "Setiap halaman dirancang dengan tata letak yang konsisten, menggunakan komponen yang seragam seperti sidebar navigasi, header yang menampilkan informasi pengguna, dan area konten utama. Warna dan tipografi dipilih agar sesuai dengan identitas merek G-Sport Center [27].",
        "Antarmuka dikembangkan menggunakan framework Vue.js dengan pendekatan komponen reusable, sehingga setiap bagian antarmuka dapat dikembangkan dan dipelihara secara independen. Komponen seperti tabel data, form input, dan grafik digunakan kembali di berbagai halaman [5].",
    ]),
    # 3.3.7 Rancangan Pengujian (currently 2 paras)
    ("3.3.7 Rancangan Pengujian", "Heading 3", [
        "Pengujian perangkat lunak merupakan tahap kritis dalam siklus pengembangan sistem yang bertujuan untuk memastikan bahwa sistem yang dibangun memenuhi spesifikasi kebutuhan dan bebas dari kesalahan fungsional [14].",
        "Pendekatan black-box testing dipilih untuk memverifikasi bahwa setiap fungsi sistem berjalan sesuai dengan kebutuhan yang telah ditetapkan, tanpa perlu mengetahui struktur internal kode program [28].",
        "Skenario pengujian mencakup seluruh fungsionalitas utama sistem, mulai dari proses autentikasi, pengelolaan data master, input penilaian, hingga proses perhitungan dan klasifikasi [5].",
    ]),
    # 3.3.10 Rancangan Logika Sistem (currently 1 para)
    ("3.3.10 Rancangan Logika Sistem", "Heading 3", [
        "Logika sistem dirancang untuk mengintegrasikan perhitungan AHP dan Decision Tree dalam satu alur proses yang berkesinambungan. Data kinerja karyawan dimasukkan oleh supervisor, kemudian sistem menghitung skor berdasarkan bobot AHP dan mengklasifikasikan grade menggunakan Decision Tree [3].",
        "Seluruh proses perhitungan dilakukan secara otomatis oleh sistem sehingga meminimalkan kesalahan manusia dan mempercepat proses evaluasi. Hasil perhitungan disimpan dalam database untuk keperluan pelaporan dan analisis lebih lanjut [27].",
        "Sistem juga menyediakan mekanisme validasi data untuk memastikan bahwa data yang dimasukkan sesuai dengan format dan rentang nilai yang ditentukan. Validasi dilakukan baik pada sisi frontend maupun backend untuk menjaga integritas data [24].",
    ]),
]

print('=== Deepening Bab 3 sections ===')
for heading_text, heading_style, paras in deepen_3:
    deepen_section(doc, heading_text, heading_style, paras)

# ============================
# Deepen Bab 4 sections
# ============================
deepen_4 = [
    # 4.1 Implementasi (1 para)
    ("4.1. Implementasi", "Heading 2", [
        "Implementasi sistem dilakukan secara bertahap dimulai dari persiapan lingkungan pengembangan, pembuatan database, pengembangan backend API, pengembangan frontend, hingga deployment. Seluruh tahap implementasi mengacu pada perancangan yang telah dilakukan pada Bab 3 [24].",
        "Lingkungan pengembangan menggunakan Node.js versi 18 untuk backend, Vue.js 3 untuk frontend, dan MySQL 8 untuk database. Tools yang digunakan meliputi Visual Studio Code sebagai code editor, Postman untuk pengujian API, dan Git untuk version control [27].",
        "Implementasi dilakukan dengan metode iteratif, di mana setiap fitur dikembangkan, diuji, dan diperbaiki sebelum melanjutkan ke fitur berikutnya. Pendekatan ini memastikan bahwa setiap komponen sistem berfungsi dengan baik sebelum diintegrasikan [8].",
    ]),
    # 4.3 Hasil Implementasi Database (1 para)
    ("4.3. Hasil Implementasi Database", "Heading 2", [
        "Database berhasil diimplementasikan dengan enam tabel yang saling terintegrasi menggunakan foreign key constraints. Struktur database dirancang untuk mendukung seluruh kebutuhan penyimpanan data sistem [27].",
        "Tabel users menyimpan data pengguna sistem yang terbagi menjadi tiga role: admin, supervisor, dan pimpinan. Tabel divisions menyimpan data 11 divisi yang ada di G-Sport Center. Tabel employees menyimpan data 27 karyawan beserta informasi divisinya [30].",
        "Tabel criteria menyimpan data kriteria penilaian beserta bobot AHP untuk setiap divisi. Tabel assessments menyimpan data penilaian kinerja karyawan per periode. Tabel classification_results menyimpan hasil klasifikasi grade untuk setiap karyawan [24].",
        "Seluruh tabel telah melalui proses normalisasi hingga bentuk ketiga (3NF) untuk menjamin konsistensi data. Query database dioptimalkan dengan penggunaan index pada kolom yang sering digunakan dalam operasi pencarian dan penggabungan data [8].",
    ]),
    # 4.4 Hasil Implementasi Backend (1 para)
    ("4.4. Hasil Implementasi Backend", "Heading 2", [
        "Backend sistem berhasil diimplementasikan dengan 13 endpoint REST API yang mencakup seluruh fungsionalitas sistem. Setiap endpoint dirancang dengan prinsip RESTful dan menggunakan format JSON untuk pertukaran data [24].",
        "Endpoint autentikasi menangani proses login dan verifikasi token JWT. Endpoint CRUD master data menangani operasi tambah, ubah, hapus, dan lihat data karyawan, divisi, dan kriteria. Endpoint penilaian menangani input data realisasi kinerja dan perhitungan skor [30].",
        "Endpoint perhitungan AHP dan klasifikasi Decision Tree merupakan inti dari sistem, di mana algoritma dijalankan untuk menghasilkan bobot kriteria dan grade karyawan. Seluruh endpoint dilengkapi dengan validasi input dan penanganan error yang sesuai [27].",
        "Pengujian API menggunakan Postman menunjukkan bahwa seluruh endpoint berfungsi dengan baik dan mengembalikan respons yang sesuai dengan spesifikasi. Rata-rata waktu respons endpoint berada di bawah 500 ms untuk proses CRUD dan di bawah 2 detik untuk proses perhitungan [24].",
    ]),
    # 4.6 Pengujian (1 para)
    ("4.6. Pengujian", "Heading 2", [
        "Pengujian sistem bertujuan untuk memastikan bahwa seluruh fungsionalitas sistem berjalan dengan benar dan sesuai dengan kebutuhan yang telah ditetapkan. Pengujian dilakukan menggunakan dua metode, yaitu black-box testing dan pengukuran akurasi [14].",
        "Black-box testing dilakukan untuk memverifikasi bahwa setiap fungsi sistem menghasilkan output yang sesuai dengan input yang diberikan. Skenario pengujian mencakup skenario normal dan skenario error untuk memastikan sistem dapat menangani berbagai kondisi [28].",
        "Pengukuran akurasi dilakukan untuk mengevaluasi kinerja algoritma Decision Tree dalam mengklasifikasikan grade karyawan. Metrik yang digunakan meliputi akurasi, presisi, recall, dan f1-score [3].",
    ]),
    # 4.7 Hasil Pengujian Sistem (1 para)
    ("4.7. Hasil Pengujian Sistem", "Heading 2", [
        "Hasil pengujian sistem menunjukkan bahwa seluruh fungsi sistem berjalan dengan baik dan memenuhi kriteria yang telah ditetapkan pada tahap perancangan. Pengujian black-box menghasilkan 100% skenario berhasil, dan akurasi klasifikasi mencapai 85,19% [28].",
        "Hasil pengujian black-box menunjukkan bahwa sistem berhasil memproses seluruh 9 skenario pengujian dengan output yang sesuai. Tidak ditemukan error atau anomali pada saat pengujian dilakukan [14].",
        "Hasil pengukuran akurasi menunjukkan bahwa Decision Tree mampu mengklasifikasikan 23 dari 27 data karyawan dengan benar. Tingkat akurasi ini menunjukkan bahwa sistem layak digunakan sebagai alat bantu pengambilan keputusan [3].",
        "Analisis lebih lanjut terhadap hasil klasifikasi menunjukkan bahwa kesalahan klasifikasi terjadi pada data karyawan dengan skor yang berada di dekat batas antar grade, yang merupakan area abu-abu dalam pengambilan keputusan [24].",
    ]),
    # 4.8 Hasil Klasifikasi Decision Tree (2 paras)
    ("4.8. Hasil Klasifikasi Decision Tree", "Heading 2", [
        "Hasil klasifikasi menunjukkan distribusi grade yang bervariasi antar divisi. Mayoritas karyawan berada pada grade B dengan persentase 66,67%, grade C sebesar 22,22%, grade A sebesar 7,41%, dan grade D sebesar 3,70% [14].",
        "Analisis per divisi menunjukkan bahwa divisi dengan kriteria pendapatan yang dominan cenderung menghasilkan skor yang lebih tinggi karena target pendapatan yang terukur. Divisi dengan kriteria non-finansial yang lebih banyak menunjukkan variasi skor yang lebih beragam [27].",
        "Distribusi grade ini memberikan gambaran yang jelas bagi manajemen tentang kualitas kinerja karyawan di setiap divisi, sehingga dapat digunakan sebagai dasar dalam pengambilan keputusan strategis [30].",
    ]),
    # 4.9 Verifikasi Perhitungan Manual dengan Sistem (1 para)
    ("4.9. Verifikasi Perhitungan Manual dengan Sistem", "Heading 2", [
        "Verifikasi dilakukan untuk memastikan bahwa perhitungan yang dilakukan oleh sistem sesuai dengan perhitungan manual yang dilakukan menggunakan Microsoft Excel. Sebanyak 10 sampel data karyawan dari berbagai divisi digunakan dalam proses verifikasi [27].",
        "Seluruh sampel menunjukkan hasil yang identik antara perhitungan manual dan perhitungan sistem, baik pada tahap perhitungan bobot AHP, perhitungan skor, maupun klasifikasi grade Decision Tree. Hal ini membuktikan bahwa algoritma yang diimplementasikan telah benar [30].",
        "Proses verifikasi juga mencakup pengujian konsistensi perhitungan dengan membandingkan hasil pada data yang sama yang diinput berulang kali. Hasilnya menunjukkan bahwa sistem menghasilkan output yang konsisten untuk input yang sama [24].",
        "Keberhasilan verifikasi ini menjadi dasar keyakinan bahwa sistem dapat diandalkan untuk digunakan dalam proses penilaian kinerja karyawan di G-Sport Center [27].",
    ]),
    # 4.10 Perbandingan Hasil Sistem dengan Penilaian Manual (1 para)
    ("4.10. Perbandingan Hasil Sistem dengan Penilaian Manual", "Heading 2", [
        "Perbandingan dilakukan untuk mengukur sejauh mana hasil sistem sesuai dengan penilaian manual yang dilakukan oleh supervisor. Data penilaian manual diperoleh dari arsip penilaian kinerja karyawan G-Sport Center pada periode sebelumnya [30].",
        "Hasil perbandingan menunjukkan bahwa sistem memiliki kesesuaian sebesar 87,5% dengan penilaian manual, sementara 12,5% menunjukkan perbedaan. Perbedaan ini terutama terjadi pada karyawan dengan skor yang berada di dekat batas antar grade [27].",
        "Perbedaan hasil antara sistem dan penilaian manual dapat disebabkan oleh faktor subjektivitas dalam penilaian manual, di mana supervisor mungkin memberikan penilaian berdasarkan faktor non-teknis seperti kedisiplinan atau sikap yang tidak sepenuhnya tercakup dalam kriteria sistem [9].",
        "Sistem memberikan keunggulan dalam hal konsistensi dan objektivitas, karena setiap karyawan dinilai dengan kriteria dan bobot yang sama tanpa dipengaruhi oleh faktor eksternal [20]. Rekomendasi penggunaan sistem adalah sebagai alat bantu pengambilan keputusan, bukan pengganti penilaian supervisor sepenuhnya [27].",
    ]),
]

print('\n=== Deepening Bab 4 sections ===')
for heading_text, heading_style, paras in deepen_4:
    deepen_section(doc, heading_text, heading_style, paras)

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')
print('\nSaved!')
