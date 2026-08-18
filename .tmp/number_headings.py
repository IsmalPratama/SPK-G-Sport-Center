import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Define the correct numbering for each Heading 2
# Format: (bab_num, heading_text_before, new_numbered_text)
h2_map = {
    # BAB 1
    'Latar Belakang': '1.1 Latar Belakang',
    'Rumusan Masalah': '1.2 Rumusan Masalah',
    'Tujuan': '1.3 Tujuan',
    'Manfaat': '1.4 Manfaat',
    'Batasan Masalah': '1.5 Batasan Masalah',
    # BAB 2
    'Penelitian Terkait': '2.1 Penelitian Terkait',
    'Teori Penunjang': '2.2 Teori Penunjang',
    'Sistem Pendukung Keputusan (SPK)': '2.2.1 Sistem Pendukung Keputusan (SPK)',
    'Analytic Hierarchy Process (AHP)': '2.2.2 Analytic Hierarchy Process (AHP)',
    'Penilaian Kinerja Karyawan': '2.2.3 Penilaian Kinerja Karyawan',
    'Decision Tree': '2.2.4 Decision Tree',
    'Penggunaan AHP dan Decision Tree dalam Pemilihan Karyawan': '2.2.5 Penggunaan AHP dan Decision Tree dalam Pemilihan Karyawan',
    'Teknologi dalam Pengembangan SPK': '2.2.6 Teknologi dalam Pengembangan SPK',
    'Fungsi dan Komponen UML (Unified Modeling Language)': '2.2.7 Fungsi dan Komponen UML (Unified Modeling Language)',
    # BAB 3
    'Metodologi Pelaksanaan Tugas Akhir': '3.1 Metodologi Pelaksanaan Tugas Akhir',
    'Arsitektur Sistem': '3.2 Arsitektur Sistem',
    'Perancangan Entity Relationship Diagram (ERD)': '3.3 Perancangan Entity Relationship Diagram (ERD)',
    'Perancangan Use Case Diagram': '3.4 Perancangan Use Case Diagram',
    'Perancangan Sequence Diagram': '3.5 Perancangan Sequence Diagram',
    'Perancangan Activity Diagram': '3.6 Perancangan Activity Diagram',
    'Rancangan Desain Antarmuka': '3.7 Rancangan Desain Antarmuka',
    'Rancangan Pengujian': '3.8 Rancangan Pengujian',
    'Perhitungan Manual AHP (Berdasarkan Excel)': '3.9 Perhitungan Manual AHP (Berdasarkan Excel)',
    'Perancangan Perhitungan Decision Tree': '3.10 Perancangan Perhitungan Decision Tree',
    'Rancangan Logika Sistem': '3.11 Rancangan Logika Sistem',
    # BAB 4
    'Implementasi': '4.1 Implementasi',
    'Hasil Pembobotan Kriteria dengan Metode AHP': '4.1.1 Hasil Pembobotan Kriteria dengan Metode AHP',
    'Hasil Implementasi Database': '4.1.2 Hasil Implementasi Database',
    'Hasil Implementasi Backend': '4.1.3 Hasil Implementasi Backend',
    'Hasil Implementasi Frontend': '4.1.4 Hasil Implementasi Frontend',
    'Pengujian': '4.2 Pengujian',
    'Hasil Pengujian Sistem': '4.2.1 Hasil Pengujian Sistem',
    'Hasil Klasifikasi Decision Tree': '4.2.2 Hasil Klasifikasi Decision Tree',
    'Verifikasi Perhitungan Manual dengan Sistem': '4.2.3 Verifikasi Perhitungan Manual dengan Sistem',
    'Perbandingan Hasil Sistem dengan Penilaian Manual': '4.2.4 Perbandingan Hasil Sistem dengan Penilaian Manual',
    # BAB 5
    'KESIMPULAN': '5.1 KESIMPULAN',
    'SARAN': '5.2 SARAN',
}

# Also map Heading 3
h3_map = {
    'Studi Literatur': '3.1.1 Studi Literatur',
    'Pengumpulan Data': '3.1.2 Pengumpulan Data',
    'Analisis Kebutuhan': '3.1.3 Analisis Kebutuhan',
    'Perancangan Sistem': '3.1.4 Perancangan Sistem',
    'Implementasi Sistem': '3.1.5 Implementasi Sistem',
    'Pengujian Sistem': '3.1.6 Pengujian Sistem',
    'Evaluasi Hasil': '3.1.7 Evaluasi Hasil',
    'Jadwal Pelaksanaan TA': '3.1.8 Jadwal Pelaksanaan TA',
    'Halaman Login': '3.7.1 Halaman Login',
    'Halaman Dashboard': '3.7.2 Halaman Dashboard',
    'Halaman Data Karyawan': '3.7.3 Halaman Data Karyawan',
    'Halaman Input Penilaian': '3.7.4 Halaman Input Penilaian',
    'Halaman Hasil Klasifikasi': '3.7.5 Halaman Hasil Klasifikasi',
    'Skenario Black-box': '3.8.1 Skenario Black-box',
    'Metrik Akurasi Decision Tree': '3.8.2 Metrik Akurasi Decision Tree',
    'Kriteria Kelayakan Akurasi': '3.8.3 Kriteria Kelayakan Akurasi',
    'Tahap 1: Matriks Perbandingan Berpasangan': '3.9.1 Tahap 1: Matriks Perbandingan Berpasangan',
    'Tahap 2: Matriks Normalisasi': '3.9.2 Tahap 2: Matriks Normalisasi',
    'Tahap 3: Uji Konsistensi': '3.9.3 Tahap 3: Uji Konsistensi',
    'Tahap 4: Perhitungan Skor Karyawan': '3.9.4 Tahap 4: Perhitungan Skor Karyawan',
    'Rekapitulasi Bobot AHP per Divisi': '3.9.5 Rekapitulasi Bobot AHP per Divisi',
    'Threshold Kategori': '3.10.1 Threshold Kategori',
    'Contoh Manual Klasifikasi': '3.10.2 Contoh Manual Klasifikasi',
    'Logika AHP di Sistem': '3.11.1 Logika AHP di Sistem',
    'Logika Decision Tree di Sistem': '3.11.2 Logika Decision Tree di Sistem',
    'Hasil Pengujian Black-box': '4.2.1.1 Hasil Pengujian Black-box',
    'Hasil Pengukuran Akurasi': '4.2.1.2 Hasil Pengukuran Akurasi',
    'Use Case Diagram': '2.2.7.1 Use Case Diagram',
    'Class Diagram': '2.2.7.2 Class Diagram',
    'Sequence Diagram': '2.2.7.3 Sequence Diagram',
}

for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if not t:
        continue
    
    if s == 'Heading 2' and t in h2_map:
        new_text = h2_map[t]
        if p.runs:
            p.runs[0].text = new_text
            for r in p.runs[1:]:
                r.text = ''
        print(f'H2: {t[:50]} -> {new_text[:50]}')
    
    elif s == 'Heading 3' and t in h3_map:
        new_text = h3_map[t]
        if p.runs:
            p.runs[0].text = new_text
            for r in p.runs[1:]:
                r.text = ''
        print(f'H3: {t[:50]} -> {new_text[:50]}')

# Now handle the "Hasil Pengujian Black-box" and "Hasil Pengukuran Akurasi" - they should be under 4.2.1
# I already mapped them above as 4.2.1.1 and 4.2.1.2

print('\nAll numbered!')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
