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

def add_after_para(text_part, new_paras):
    """Insert paragraphs after the paragraph containing text_part."""
    for i, p in enumerate(doc.paragraphs):
        if text_part in p.text:
            for pt in reversed(new_paras):
                p._element.addnext(make_para(pt))
            print(f'  +{len(new_paras)} para setelah idx={i}: {text_part[:40]}')
            return True
    print(f'  NOT FOUND: {text_part[:40]}')
    return False

# ============================================================
# 1. Gambar 4.2 - Penjelasan screenshot tabel database
# ============================================================
print('=== Gambar 4.2 (Tabel pada database) ===')
add_after_para('Gambar 4. 2 Tabel pada database', [
    "Gambar 4.2 menampilkan daftar tabel yang tersimpan di dalam database sistem. Database adalah tempat penyimpanan data yang terstruktur, dan setiap tabel berfungsi menyimpan satu jenis data secara terpisah. Enam tabel tersebut adalah tabel user untuk data pengguna, tabel divisi untuk daftar 11 divisi, tabel karyawan untuk data 27 karyawan, tabel kriteria untuk kriteria penilaian beserta bobot AHP-nya, tabel penilaian untuk hasil penilaian kinerja, serta tabel hasil klasifikasi untuk hasil penentuan grade [27].",
])

# ============================================================
# 2. Gambar 4.3 - Penjelasan relasi antar tabel
# ============================================================
print('=== Gambar 4.3 (Relasi Antar Tabel Basis Data) ===')
add_after_para('Gambar 4. 3 Relasi Antar Tabel Basis Data', [
    "Gambar 4.3 memperlihatkan hubungan (relasi) antar tabel di dalam database. Garis yang menghubungkan antar tabel menunjukkan keterkaitan data antara satu tabel dengan tabel lainnya. Misalnya, satu divisi dapat memiliki banyak karyawan, dan satu karyawan dapat memiliki banyak catatan penilaian [27].",
    "Adanya relasi ini memastikan data antar tabel tetap konsisten. Sebagai contoh, seorang karyawan hanya dapat dimasukkan ke divisi yang benar-benar terdaftar, dan hasil penilaiannya selalu mengacu pada kriteria serta bobot yang sudah ditetapkan. Dengan demikian, sistem tidak akan menyimpan data yang saling bertentangan [27].",
])

# ============================================================
# 3. Tabel 4.2 - Penjelasan endpoint API untuk pembaca awam
# ============================================================
print('=== Tabel 4.2 (Daftar Endpoint REST API) ===')
add_after_para('Backend berhasil diimplementasikan dengan 13 endpoint REST API yang meliputi', [
    "Sebelum membaca tabel, perlu dipahami terlebih dahulu bahwa endpoint REST API adalah alamat layanan yang disediakan oleh sistem untuk menerima perintah dari pengguna. Setiap alamat memiliki tugas yang berbeda, misalnya alamat untuk masuk ke sistem, alamat untuk mengelola data karyawan, hingga alamat untuk menghitung skor dan menentukan grade. Tabel berikut merangkum 13 alamat layanan tersebut beserta fungsinya masing-masing [24].",
])

# ============================================================
# 4. Gambar 4.4 - Penjelasan kode backend
# ============================================================
print('=== Gambar 4.4 (Kode Backend - Controller/Service) ===')
add_after_para('Gambar 4. 4 Kode Backend - Controller/Service', [
    "Gambar 4.4 menampilkan potongan kode program pada sisi backend yang menjadi otak di balik layar sistem. Kode ini berisi logika perhitungan, mulai dari menghitung skor karyawan menggunakan bobot AHP hingga mengklasifikasikan grade menggunakan Decision Tree. Bagian controller bertugas menerima permintaan dari halaman web, sedangkan bagian service berisi logika perhitungannya [27].",
    "Kode ini tidak terlihat oleh pengguna akhir ketika menggunakan sistem, tetapi berperan penting dalam memastikan setiap perhitungan berjalan dengan benar dan menghasilkan skor serta grade yang akurat [27].",
])

# ============================================================
# 5. Tabel 4.4 - Penjelasan confusion matrix untuk pembaca awam
# ============================================================
print('=== Tabel 4.4 (Confusion Matrix) ===')
add_after_para('Dari 27 data karyawan, sistem mengklasifikasikan 23 data dengan benar', [
    "Sebelum membaca tabel, perlu dijelaskan bahwa Confusion Matrix adalah tabel yang digunakan untuk mengevaluasi seberapa akurat sistem dalam mengklasifikasikan karyawan. Baris pada tabel menunjukkan grade sebenarnya menurut penilaian manual, sedangkan kolom menunjukkan grade yang diprediksi oleh sistem [3].",
    "Angka yang berada pada diagonal tabel (dari kiri atas ke kanan bawah) menunjukkan jumlah karyawan yang diprediksi dengan benar, sedangkan angka di luar diagonal menunjukkan prediksi yang keliru. Semakin besar angka pada diagonal, semakin akurat sistem dalam mengklasifikasikan karyawan [14].",
])

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')
print('\nSaved!')
