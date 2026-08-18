# Prompt untuk ChatGPT/biar Dibuatkan Diagram

Copy-paste prompt di bawah ke ChatGPT atau AI gambar (DALL-E, Midjourney, dll). Minta output berupa gambar/diagram.

---

## 1. Flowchart Tahapan Penelitian (Bab 3.1.1)

> Buatkan flowchart diagram tahapan penelitian tugas akhir dengan judul "Sistem Pendukung Keputusan Penentuan Karyawan Terbaik dengan Metode AHP dan Decision Tree". Tahapan: Mulai -> Studi Literatur -> Pengumpulan Data -> Analisis Kebutuhan -> Perancangan Sistem -> Implementasi Sistem -> Pengujian Sistem -> Keputusan (Ya/Tidak) -> Jika Ya ke Evaluasi Hasil -> Selesai, jika Tidak kembali ke Implementasi Sistem. Gunakan bentuk persegi panjang untuk proses, belah ketupat untuk keputusan, oval untuk mulai/selesai. Beri warna biru gradasi.

---

## 2. Diagram Arsitektur Sistem 3 Layer (Bab 3.2)

> Buatkan diagram arsitektur sistem 3 layer untuk aplikasi web SPK. Layer 1 (Presentation Layer): Kotak besar berisi Halaman Login, Dashboard, Data Karyawan, Data Kriteria, Input Penilaian, Hasil Klasifikasi dengan label Vue.js. Layer 2 (Application Layer): Kotak besar berisi REST API, Logika AHP, Logika Decision Tree, Autentikasi JWT dengan label Node.js Express. Layer 3 (Data Layer): Gambar database dengan label MySQL. Hubungkan dengan panah dari client ke server (HTTP JSON) dan server ke database (SQL Query). Beri gradasi biru-ungu.

---

## 3. Entity Relationship Diagram (Bab 3.3)

> Buatkan Entity Relationship Diagram (ERD) untuk database SPK dengan 6 tabel: 
> - users (id, nama, email, password, created_at)
> - divisi (id, nama_divisi, created_at) 
> - karyawan (id, nama, divisi_id FK, jabatan, aktif, created_at)
> - kriteria (id, divisi_id FK, nama, target, bobot, is_locked, created_at)
> - penilaian (id, karyawan_id FK, kriteria_id FK, realisasi, periode_bulan, periode_tahun, created_at) UNIQUE(karyawan_id, kriteria_id, periode_bulan, periode_tahun)
> - hasil_klasifikasi (id, karyawan_id FK, periode_bulan, periode_tahun, skor_total, kategori, is_best, created_at) UNIQUE(karyawan_id, periode_bulan, periode_tahun)
> Tampilkan relasi: divisi one-to-many karyawan, divisi one-to-many kriteria, karyawan one-to-many penilaian, kriteria one-to-many penilaian, karyawan one-to-many hasil_klasifikasi. Gunakan notasi crow's foot.

---

## 4. Use Case Diagram (Bab 3.4)

> Buatkan use case diagram untuk sistem SPK dengan satu aktor bernama "Admin". Use case yang tersedia: Login, Kelola Divisi, Kelola Karyawan, Kelola Kriteria, Input Penilaian, Lihat Hasil Klasifikasi, Logout. Actor Admin digambar sebagai stick figure di sebelah kiri, use case sebagai oval di sebelah kanan, hubungkan dengan garis. Untuk Kelola Kriteria ada include ke Tentukan Bobot AHP dan Tentukan Target. Untuk Input Penilaian ada include ke Hitung Skor Otomatis. Untuk Lihat Hasil Klasifikasi ada include ke Filter Divisi.

---

## 5-7. Sequence Diagram (Bab 3.5)

### 5. Sequence Diagram Login

> Buatkan sequence diagram untuk proses login: Actor Admin mengirim username dan password ke Halaman Login, Halaman Login mengirim POST /api/login ke Auth API, Auth API mencari user ke Database, Database mengembalikan data user, Auth API memverifikasi password dan generate JWT, Auth API mengembalikan token ke Halaman Login, Halaman Login redirect Admin ke Dashboard. Gunakan format UML sequence diagram dengan garis vertikal dan panah.

### 6. Sequence Diagram Input Penilaian

> Buatkan sequence diagram untuk input penilaian: Admin pilih divisi di Halaman Penilaian, Halaman Penilaian GET /api/employees ke Assessment API, Assessment API query ke Database, Database return data karyawan. Admin input realisasi per kriteria, sistem hitung skor sementara. Admin simpan, Halaman Penilaian POST /api/assessments, Assessment API insert ke Database, hitung total skor & grade, simpan hasil, return sukses ke Admin.

### 7. Sequence Diagram Klasifikasi

> Buatkan sequence diagram untuk melihat hasil klasifikasi: Admin buka Halaman Hasil, Halaman Hasil GET /api/results ke Result API, Result API ambil data dari Database, return data skor dan grade. Halaman Hasil render tabel dan grafik. Admin filter divisi, Halaman Hasil GET /api/results?divisi_id, Result API filter data, return data terfilter, tampilkan ke Admin.

---

## 8-10. Activity Diagram (Bab 3.6)

### 8. Activity Diagram Login

> Buatkan activity diagram untuk proses login: Mulai (lingkaran hitam) -> Tampilkan Halaman Login -> Input Username & Password -> Kirim ke Server -> Validasi (diamond) -> Jika valid: Generate JWT -> Redirect Dashboard -> Selesai (lingkaran hitam dengan lingkaran luar). Jika tidak valid: Tampilkan Error -> kembali ke Input Username & Password.

### 9. Activity Diagram CRUD Karyawan

> Buatkan activity diagram untuk CRUD data karyawan: Mulai -> Tampilkan Daftar Karyawan -> Pilih Aksi (Tambah/Ubah/Hapus). Percabangan ke 3 jalur: (1) Tambah -> Form Tambah -> Isi Data -> Validasi -> Jika valid simpan ke DB, jika tidak kembali ke form. (2) Ubah -> Form Ubah -> Ubah Data -> Validasi -> Jika valid update DB, jika tidak kembali. (3) Hapus -> Konfirmasi -> Jika ya hapus dari DB, jika tidak kembali ke daftar. Semua kembali ke Tampilkan Daftar Karyawan.

### 10. Activity Diagram Perhitungan Skor & Klasifikasi

> Buatkan activity diagram untuk perhitungan skor AHP dan klasifikasi Decision Tree: Mulai -> Ambil Data Penilaian -> Loop Setiap Kriteria -> Hitung Skor = Realisasi dibagi Target -> Cek apakah lebih dari 100 persen -> jika ya set ke 100 persen -> Hitung Skor dikali Bobot -> Akumulasi Total Skor -> Jika masih ada kriteria loop lagi. Setelah selesai: Cek grade -> jika >=100 grade A, >=90 grade B, >=80 grade C, <80 grade D -> Simpan Hasil -> Selesai.

---

## 11. Diagram Decision Tree Threshold (Bab 3.10.1)

> Buatkan diagram decision tree untuk klasifikasi karyawan: Akar "Total Skor Karyawan" -> percabangan pertama "Skor >= 100%?" jika Ya ke "Grade A - Sangat Baik", jika Tidak ke "Skor >= 90%?" jika Ya ke "Grade B - Baik", jika Tidak ke "Skor >= 80%?" jika Ya ke "Grade C - Cukup", jika Tidak ke "Grade D - Perlu Perbaikan". Gunakan bentuk pohon keputusan dengan warna hijau untuk A, biru untuk B, kuning untuk C, merah untuk D.

---

## 12. Flowchart Logika AHP (Bab 3.11.1)

> Buatkan flowchart untuk logika perhitungan AHP di sistem: Mulai -> Admin Input Penilaian -> Ambil Bobot AHP dari Database -> Loop Setiap Kriteria -> Hitung Skor = (Realisasi / Target) x Bobot -> Cap Skor Maksimal 100% -> Total += Skor -> Cek masih ada kriteria? Jika ya loop lagi. Jika tidak -> Tampilkan Total Skor -> Selesai.

---

## 13. Flowchart Logika Decision Tree (Bab 3.11.2)

> Buatkan flowchart untuk logika Decision Tree di sistem: Mulai -> Total Skor dari AHP -> Cek Skor >= 100? Jika ya Grade = A. Jika tidak cek Skor >= 90? Jika ya Grade = B. Jika tidak cek Skor >= 80? Jika ya Grade = C. Jika tidak Grade = D. Setelah dapat grade -> Simpan Grade ke Database -> Tampilkan Hasil -> Selesai.

---

## 14. Grafik Distribusi Bobot AHP (Bab 4.1)

> Buatkan diagram lingkaran (pie chart) distribusi bobot AHP dengan data: Pendapatan 50%, Kedisiplinan 10%, Standar Layanan 10%, Kepatuhan SOP 10%, Kualitas Kerja 10%, Eror/Komplain 10%. Beri warna yang berbeda untuk setiap bagian. Tambahkan label persentase.

---

## 15. Grafik Distribusi Grade Karyawan (Bab 4.6)

> Buatkan diagram lingkaran (pie chart) distribusi grade karyawan: Grade A (Sangat Baik) 7.41%, Grade B (Baik) 66.67%, Grade C (Cukup) 22.22%, Grade D (Perlu Perbaikan) 3.70%. Gunakan warna hijau untuk A, biru untuk B, kuning untuk C, merah untuk D. Tampilkan persentase di setiap bagian.

---

## Cara Pakai:

1. Copy prompt yang kamu butuhkan
2. Paste ke ChatGPT / Gemini / Claude, minta "Buatkan gambar diagram ini"
3. Atau paste ke DALL-E / Midjourney jika ingin gambar style realistis
4. Simpan hasil gambar, insert ke Word replace `[GAMBAR: ...]`
