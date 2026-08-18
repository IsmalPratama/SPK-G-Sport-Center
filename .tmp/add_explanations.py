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

def find_para(text_part):
    for i, p in enumerate(doc.paragraphs):
        if text_part in p.text:
            return p, i
    return None, None

def add_after(text_part, new_paras):
    p, idx = find_para(text_part)
    if p is None:
        print(f'  NOT FOUND: "{text_part}"')
        return
    for pt in reversed(new_paras):
        p._element.addnext(make_para(pt))
    print(f'  +{len(new_paras)} para setelah idx={idx}')

# ============================================================
# 3.3.8.1 Tahap 1 - Penjelasan asal angka
# ============================================================
print('=== 3.3.8.1 Tahap 1: Matriks Perbandingan Berpasangan ===')
add_after('Matriks perbandingan berpasangan disusun berdasarkan penilaian manajemen', [
    "Nilai-nilai pada matriks perbandingan berpasangan diperoleh dari penilaian subjektif manajemen G-Sport Center yang menerapkan skala Saaty 1 sampai 9. Skala tersebut merepresentasikan tingkat kepentingan relatif antara dua kriteria, di mana angka 1 berarti kedua kriteria sama pentingnya, angka 3 berarti sedikit lebih penting, angka 5 berarti lebih penting, angka 7 berarti sangat lebih penting, dan angka 9 berarti mutlak lebih penting [1].",
    "Nilai 1 pada diagonal utama (PG-PG, KD-KD, SL-SL, KS-KS, KK-KK, ER-ER) menunjukkan bahwa setiap kriteria dibandingkan dengan dirinya sendiri sehingga selalu bernilai sama penting [1].",
    "Nilai 5 pada posisi PG-KD, PG-SL, PG-KS, PG-KK, dan PG-ER berarti manajemen menilai kriteria Pendapatan Gym lima kali lebih penting dibandingkan kriteria Kedisiplinan, Standar Layanan, Kepatuhan SOP, Kualitas Kerja, dan Eror [1].",
    "Nilai 0,2 pada posisi KD-PG, SL-PG, KS-PG, KK-PG, dan ER-PG merupakan resiprokal (kebalikan) dari nilai 5, yaitu 1/5 = 0,2. Nilai resiprokal menunjukkan bahwa kriteria tersebut lima kali kurang penting dibandingkan Pendapatan Gym. Nilai resiprokal ini bersifat wajib agar matriks bersifat konsisten secara matematis [1].",
    "Sedangkan nilai 1 pada perbandingan antar kriteria non-pendapatan (misalnya KD-SL, KD-KS, SL-KK, dan sebagainya) berarti keenam kriteria tersebut dinilai sama penting oleh manajemen [1].",
])

# ============================================================
# 3.3.8.2 Tahap 2 - Penjelasan normalisasi
# ============================================================
print('=== 3.3.8.2 Tahap 2: Matriks Normalisasi ===')
add_after('Normalisasi dilakukan dengan membagi setiap nilai dengan jumlah total kolom', [
    "Proses normalisasi dimulai dengan menghitung jumlah setiap kolom pada matriks perbandingan berpasangan. Berdasarkan Tabel 3.1, jumlah kolom PG adalah 1 + 0,2 + 0,2 + 0,2 + 0,2 + 0,2 = 2, sedangkan jumlah kolom KD, SL, KS, KK, dan ER adalah 5 + 1 + 1 + 1 + 1 + 1 = 10 [4].",
    "Setiap nilai pada matriks kemudian dibagi dengan jumlah kolomnya masing-masing. Contohnya nilai 1 pada posisi PG-PG dibagi jumlah kolom PG (2) menghasilkan 0,5; nilai 0,2 pada posisi KD-PG dibagi 2 menghasilkan 0,1; nilai 5 pada posisi PG-KD dibagi jumlah kolom KD (10) menghasilkan 0,5; dan nilai 1 pada posisi KD-KD dibagi 10 menghasilkan 0,1 [4].",
    "Bobot prioritas (eigenvector) dihitung dengan merata-ratakan setiap baris matriks ternormalisasi. Baris PG memiliki nilai 0,5 pada keenam kolom sehingga bobotnya (0,5 + 0,5 + 0,5 + 0,5 + 0,5 + 0,5) / 6 = 0,5 atau 50%. Baris KD, SL, KS, KK, dan ER masing-masing memiliki nilai 0,1 pada keenam kolom sehingga bobotnya 0,1 atau 10% [4].",
    "Hasil ini menunjukkan bahwa Pendapatan Gym memiliki prioritas tertinggi (50%) disusul lima kriteria lain yang masing-masing bernilai 10%. Jumlah seluruh bobot prioritas sama dengan 1 (100%) yang menjadi syarat validnya perhitungan bobot AHP [4].",
])

# ============================================================
# 3.3.8.3 Tahap 3 - Penjelasan uji konsistensi
# ============================================================
print('=== 3.3.8.3 Tahap 3: Uji Konsistensi ===')
add_after('Uji konsistensi menggunakan Consistency Index', [
    "Uji konsistensi diawali dengan menghitung weighted sum (WS) yaitu hasil perkalian matriks perbandingan berpasangan dengan vektor bobot prioritas. Untuk baris PG: (1 x 0,5) + (5 x 0,1) + (5 x 0,1) + (5 x 0,1) + (5 x 0,1) + (5 x 0,1) = 0,5 + 2,5 = 3. Untuk baris KD: (0,2 x 0,5) + (1 x 0,1) + (1 x 0,1) + (1 x 0,1) + (1 x 0,1) + (1 x 0,1) = 0,1 + 0,5 = 0,6 [1].",
    "Lambda maksimum (λmaks) dihitung dengan membagi setiap nilai weighted sum dengan bobot prioritasnya, lalu dirata-ratakan. Baris PG: 3 / 0,5 = 6; baris KD: 0,6 / 0,1 = 6; begitu pula untuk baris lainnya sehingga λmaks = (6 + 6 + 6 + 6 + 6 + 6) / 6 = 6 [1].",
    "Consistency Index (CI) dihitung dengan rumus CI = (λmaks - n) / (n - 1). Dengan n = 6 (jumlah kriteria) dan λmaks = 6, diperoleh CI = (6 - 6) / (6 - 1) = 0 [1].",
    "Consistency Ratio (CR) dihitung dengan membagi CI dengan Random Index (RI). Nilai RI untuk matriks berukuran 6 adalah 1,24, sehingga CR = 0 / 1,24 = 0. Nilai CR sebesar 0,0000 ini jauh lebih kecil dari batas maksimal 0,1 (10%), sehingga matriks perbandingan berpasangan dinyatakan sangat konsisten dan seluruh bobot yang dihasilkan dapat diterima [1].",
])

# ============================================================
# 3.3.8.5 Rekapitulasi - Penjelasan tabel
# ============================================================
print('=== 3.3.8.5 Rekapitulasi Bobot AHP per Divisi ===')
add_after('Rekapitulasi bobot AHP per divisi disajikan pada tabel berikut', [
    "Tabel rekapitulasi menunjukkan hasil pembobotan AHP untuk seluruh 11 divisi di G-Sport Center. Kolom kriteria memuat kriteria penilaian yang digunakan pada setiap divisi, sedangkan kolom bobot memuat persentase prioritas masing-masing kriteria [1].",
    "Kriteria pendapatan mendominasi bobot pada divisi yang berhubungan langsung dengan penerimaan seperti GRO/Cashier, Cafe, dan Sports yang masing-masing memberikan bobot 50% pada kriteria pendapatan. Hal ini menunjukkan bahwa divisi tersebut diprioritaskan pada pencapaian target finansial [6].",
    "Pada divisi dengan fungsi pendukung seperti Security, Housekeeping, dan Maintenance, bobot lebih tersebar merata di antara kriteria pendapatan (30%) dan kriteria non-finansial seperti kualitas kerja, kecepatan respon, dan frekuensi patroli. Khusus divisi pengawas (SPV Sports, SPV Cafe, SPV Housekeeping) terdapat kriteria tambahan Leadership dengan bobot 15% sampai 20% yang tidak dimiliki divisi pelaksana [6].",
    "Seluruh bobot pada setiap divisi berjumlah 100% dan digunakan sebagai dasar perhitungan skor kinerja karyawan pada tahap berikutnya [1].",
])

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')
print('\nSaved!')
