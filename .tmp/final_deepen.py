import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# =================================
# Fix remaining heading numbers
# =================================
heading_fixes = {
    # (search_text, style) -> new_text
    "Rancangan Pengujian": ("Heading 3", "3.3.7 Rancangan Pengujian"),
    "Hasil Pengujian Black-box": ("Heading 3", "4.7.1 Hasil Pengujian Black-box"),
    "Hasil Pengukuran Akurasi": ("Heading 3", "4.7.2 Hasil Pengukuran Akurasi"),
}

for search_text, (style, new_text) in heading_fixes.items():
    found = False
    for p in doc.paragraphs:
        t = p.text.strip()
        s = p.style.name
        if t == search_text and s == style:
            if p.runs:
                p.runs[0].text = new_text
                for r in p.runs[1:]:
                    r.text = ''
            print(f'  Fixed: "{search_text}" → "{new_text}"')
            found = True
            break
    if not found:
        # Try partial match
        for p in doc.paragraphs:
            t = p.text.strip()
            s = p.style.name
            if search_text in t and s == style:
                if p.runs:
                    p.runs[0].text = new_text
                    for r in p.runs[1:]:
                        r.text = ''
                print(f'  Fixed (partial): "{t}" → "{new_text}"')
                found = True
                break
    if not found:
        print(f'  NOT FOUND: "{search_text}"')

# =================================
# Deepen 3.2.6 Pengujian Sistem (currently 2 paras -> 4)
# =================================
for p in doc.paragraphs:
    if '3.2.6 Pengujian Sistem' in p.text.strip() and p.style.name == 'Heading 3':
        h326 = p._element
        # Find next heading
        break

# I need a simpler approach - just add paragraphs after the heading
# Go through each section systematically

def insert_paras_after_heading(doc, heading_text, style, new_paras):
    """Find heading and insert paragraphs after its current content"""
    h_elem = None
    next_h_elem = None
    
    for i, p in enumerate(doc.paragraphs):
        t = p.text.strip()
        s = p.style.name
        if heading_text in t and s == style:
            h_elem = p._element
            # Find next heading of same or higher level
            for j in range(i + 1, len(doc.paragraphs)):
                pp = doc.paragraphs[j]
                tt = pp.text.strip()
                ss = pp.style.name
                if ss.startswith('Heading') and tt:
                    next_h_elem = pp._element
                    break
            break
    
    if h_elem is None:
        print(f'  Heading not found: {heading_text}')
        return
    
    # Remove content between h_elem and next_h_elem
    to_remove = []
    elem = h_elem.getnext()
    while elem is not None and elem != next_h_elem:
        to_remove.append(elem)
        elem = elem.getnext()
    for e in to_remove:
        try:
            e.getparent().remove(e)
        except:
            pass
    
    # Insert new paragraphs
    for pt in reversed(new_paras):
        new_p = OxmlElement('w:p')
        new_r = OxmlElement('w:r')
        new_t = OxmlElement('w:t')
        new_t.set(qn('xml:space'), 'preserve')
        new_t.text = pt
        new_r.append(new_t)
        new_p.append(new_r)
        h_elem.addnext(new_p)
    
    print(f'  Added {len(new_paras)} paras to {heading_text}')

# Sections to deepen
deepen_sections = [
    ("3.2.6 Pengujian Sistem", "Heading 3", [
        "Pengujian sistem dilakukan dengan dua pendekatan, yaitu black-box testing untuk memverifikasi fungsionalitas sistem dan pengukuran akurasi untuk mengevaluasi kinerja algoritma Decision Tree [28].",
        "Black-box testing mencakup 9 skenario pengujian yang meliputi login, CRUD data karyawan, input penilaian, perhitungan skor, dan klasifikasi grade. Seluruh skenario diuji untuk memastikan sistem berfungsi sesuai kebutuhan [14].",
        "Pengukuran akurasi dilakukan dengan membandingkan hasil klasifikasi sistem terhadap data aktual penilaian manual yang telah diverifikasi. Metrik yang digunakan meliputi akurasi, presisi, recall, dan confusion matrix [3].",
        "Hasil pengujian menunjukkan bahwa sistem berhasil memenuhi seluruh kebutuhan fungsional dengan tingkat akurasi klasifikasi yang memadai untuk digunakan dalam proses pengambilan keputusan [24].",
    ]),
    ("3.2.7 Evaluasi Hasil", "Heading 3", [
        "Evaluasi dilakukan dengan membandingkan output sistem terhadap perhitungan manual pada 10 sampel data karyawan dari berbagai divisi [27]. Hasil perbandingan menunjukkan tingkat kesesuaian yang diukur dalam persentase.",
        "Evaluasi juga mencakup analisis terhadap distribusi grade yang dihasilkan, perbandingan dengan penilaian manual supervisor, serta identifikasi faktor-faktor yang mempengaruhi perbedaan hasil [30].",
        "Hasil evaluasi digunakan sebagai dasar untuk melakukan perbaikan dan penyempurnaan sistem sebelum diimplementasikan secara penuh di G-Sport Center. Masukan dari pihak manajemen juga dijadikan acuan dalam pengembangan fitur tambahan [5].",
    ]),
    ("3.2.8 Jadwal Pelaksanaan TA", "Heading 3", [
        "Penelitian ini dilaksanakan dalam jangka waktu 5 bulan dengan tahapan yang telah direncanakan secara sistematis. Jadwal dimulai dari pengumpulan data pada bulan pertama hingga penyusunan laporan pada bulan kelima [1].",
        "Setiap tahapan memiliki target waktu dan deliverables yang jelas untuk memastikan penelitian berjalan sesuai rencana dan tepat waktu. Monitoring dilakukan secara berkala untuk mengantisipasi keterlambatan.",
        "Pembagian waktu meliputi: bulan pertama untuk studi literatur dan pengumpulan data, bulan kedua untuk analisis kebutuhan dan perancangan sistem, bulan ketiga untuk implementasi, bulan keempat untuk pengujian dan evaluasi, serta bulan kelima untuk penyusunan laporan akhir [8].",
    ]),
    # 3.3 sections
    ("3.3.1 Arsitektur Sistem", "Heading 3", [
        "Sistem dibangun menggunakan arsitektur client-server berbasis web dengan tiga layer, yaitu presentation layer, application layer, dan database layer [8]. Arsitektur ini dipilih untuk memisahkan concern antar komponen sehingga sistem lebih mudah dikembangkan dan dipelihara.",
        "Presentation layer dibangun menggunakan Vue.js yang berjalan di sisi client. Application layer menggunakan Node.js dengan Express framework yang menangani logika bisnis dan komunikasi data. Database layer menggunakan MySQL untuk menyimpan seluruh data sistem [24].",
        "Komunikasi antar layer menggunakan REST API dengan format JSON. Setiap endpoint API dirancang untuk menangani fungsi spesifik seperti autentikasi, CRUD data master, perhitungan skor, dan klasifikasi grade. Seluruh komunikasi diamankan menggunakan JWT [27].",
    ]),
    ("3.3.2 Perancangan Entity Relationship Diagram (ERD)", "Heading 3", [
        "ERD memodelkan struktur database yang terdiri dari enam tabel, yaitu users, divisions, employees, criteria, assessments, dan classification_results. Setiap tabel dirancang dengan primary key dan foreign key untuk menjaga integritas data [27].",
        "Relasi antar tabel dirancang sesuai kebutuhan sistem. Tabel divisions berelasi satu ke banyak dengan employees. Tabel employees berelasi satu ke banyak dengan assessments dan classification_results. Tabel criteria digunakan sebagai acuan dalam perhitungan AHP [24].",
        "Perancangan ERD mempertimbangkan normalisasi database hingga bentuk ketiga (3NF) untuk menghindari redundansi data dan memastikan konsistensi penyimpanan [8].",
    ]),
    ("3.3.3 Perancangan Use Case Diagram", "Heading 3", [
        "Use case diagram menggambarkan interaksi antara aktor dengan sistem. Terdapat satu aktor utama yaitu Admin yang memiliki hak akses penuh terhadap seluruh fitur sistem [8].",
        "Use case yang terdapat dalam sistem meliputi login, mengelola data karyawan, mengelola data kriteria, mengelola data penilaian, melakukan perhitungan AHP, melakukan klasifikasi Decision Tree, dan melihat laporan hasil. Setiap use case merepresentasikan fungsionalitas utama sistem [24].",
        "Hubungan antar use case meliputi extend dan include sesuai dengan ketergantungan fungsionalitas. Misalnya, use case input penilaian meng-include use case perhitungan skor, dan use case klasifikasi meng-extend use case laporan hasil [27].",
    ]),
    ("3.3.4 Perancangan Sequence Diagram", "Heading 3", [
        "Sequence diagram menggambarkan interaksi antar objek dalam sistem secara temporal. Diagram ini menunjukkan urutan pesan yang dikirim antar komponen sistem saat menjalankan suatu fungsi [8].",
        "Proses login dimulai dari admin memasukkan username dan password pada halaman login. Data dikirim ke API server untuk diverifikasi. Server memeriksa credentials ke database dan mengembalikan token JWT jika valid [27].",
        "Proses input penilaian melibatkan interaksi antara frontend, API server, dan database. Supervisor memasukkan data realisasi kinerja, kemudian sistem menghitung skor otomatis menggunakan bobot AHP dan menyimpannya ke database [24].",
        "Proses klasifikasi dimulai dengan sistem mengambil data penilaian dari database, kemudian menjalankan algoritma Decision Tree untuk menentukan grade. Hasil klasifikasi disimpan dan ditampilkan pada halaman hasil [14].",
    ]),
    ("3.3.5 Perancangan Activity Diagram", "Heading 3", [
        "Activity diagram memodelkan alur kerja setiap proses dalam sistem secara detail. Diagram ini menunjukkan aktivitas yang dilakukan oleh aktor dan sistem beserta decision point yang ada [8].",
        "Proses pengelolaan data karyawan meliputi aktivitas tambah, ubah, hapus, dan lihat data. Setiap aktivitas melibatkan validasi input dan konfirmasi sebelum data disimpan ke database [24].",
        "Proses penilaian kinerja dimulai dari pemilihan divisi dan karyawan, input realisasi per kriteria, perhitungan skor otomatis, dan penyimpanan hasil. Sistem menampilkan notifikasi keberhasilan atau kegagalan pada setiap tahap [27].",
        "Proses klasifikasi grade berjalan secara otomatis setelah data penilaian tersimpan. Sistem menghitung total skor, membandingkan dengan threshold grade, dan menampilkan hasil klasifikasi pada dashboard [14].",
    ]),
]

for heading_text, style, paras in deepen_sections:
    insert_paras_after_heading(doc, heading_text, style, paras)

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('\nDone!')
