# OUTLINE TUGAS AKHIR
## Sistem Pendukung Keputusan Penentuan Karyawan Terbaik dengan Metode AHP dan Algoritma Decision Tree

**Oleh: M. Ismal Pratama (2211083013)**
**Program Studi Teknologi Rekayasa Perangkat Lunak, Politeknik Negeri Padang**

---

## BAB I — PENDAHULUAN

### 1.1 Latar Belakang
### 1.2 Rumusan Masalah
### 1.3 Tujuan dan Manfaat
#### 1.3.1 Tujuan
#### 1.3.2 Manfaat
### 1.4 Batasan Masalah

---

## BAB II — TINJAUAN PUSTAKA

### 2.1 Sistem Pendukung Keputusan (SPK)
### 2.2 Analytic Hierarchy Process (AHP)
### 2.3 Penilaian Kinerja Karyawan
### 2.4 Decision Tree
### 2.5 Penggunaan AHP dan Decision Tree dalam Pemilihan Karyawan
### 2.6 Teknologi dalam Pengembangan SPK
### 2.7 Fungsi dan Komponen UML
#### 2.7.1 Use Case Diagram
#### 2.7.2 Class Diagram
#### 2.7.3 Sequence Diagram
#### 2.7.4 Activity Diagram

---

## BAB III — METODOLOGI PENELITIAN

### 3.1 Metodologi Pelaksanaan Tugas Akhir
#### 3.1.1 Studi Literatur
#### 3.1.2 Pengumpulan Data
#### 3.1.3 Analisis Kebutuhan
#### 3.1.4 Perancangan Sistem
#### 3.1.5 Implementasi Sistem
#### 3.1.6 Pengujian Sistem
#### 3.1.7 Evaluasi Hasil
#### 3.1.8 Jadwal Pelaksanaan TA

### 3.2 Arsitektur Sistem
### 3.3 Perancangan Entity Relationship Diagram (ERD)
### 3.4 Perancangan Use Case Diagram
### 3.5 Perancangan Sequence Diagram
### 3.6 Perancangan Activity Diagram
### 3.7 Rancangan Desain Antarmuka
#### 3.7.1 Halaman Login
#### 3.7.2 Halaman Dashboard
#### 3.7.3 Halaman Data Karyawan
#### 3.7.4 Halaman Data Kriteria
#### 3.7.5 Halaman Input Penilaian
#### 3.7.6 Halaman Hasil Klasifikasi

### 3.8 Rancangan Pengujian
#### 3.8.1 Skenario Black-box
#### 3.8.2 Metrik Akurasi Decision Tree
#### 3.8.3 Kriteria Kelayakan Akurasi

### 3.9 Perhitungan Manual AHP (Berdasarkan Excel)
#### 3.9.1 Tahap 1: Matriks Perbandingan Berpasangan
#### 3.9.2 Tahap 2: Matriks Normalisasi
#### 3.9.3 Tahap 3: Uji Konsistensi
#### 3.9.4 Tahap 4: Perhitungan Skor Karyawan
#### 3.9.5 Rekapitulasi Bobot AHP per Divisi
- Maintenance General: Pendapatan Keseluruhan 50%, Kecepatan Respon 15%, Tanggung Jawab 15%, Ketepatan Pengerjaan Perbaikan 20%
- GRO/Cashier: Pendapatan Gym 50%, Kedisiplinan 10%, Standar Layanan 10%, Kepatuhan SOP 10%, Kualitas Kerja 10%, Eror 10%
- Billiard/Entertainment: Pendapatan Billiard 44%, Pendapatan PS 6%, Kedisiplinan 10%, Standar Layanan 10%, Kepatuhan SOP 10%, Kualitas Kerja 10%, Eror 10%
- Sports: Pendapatan Futsal 18%, Pendapatan Badminton & Pickleball 13%, Pendapatan Swimming 19%, Kedisiplinan 10%, Standar Layanan 10%, Kepatuhan SOP 10%, Kualitas Kerja 10%, Eror 10%
- Cafe: Pendapatan Cafe 50%, Kedisiplinan 10%, Standar Layanan 10%, Kepatuhan SOP 10%, Kualitas Kerja 10%, Eror 10%
- Housekeeping: Pendapatan Keseluruhan 30%, Kedisiplinan 10%, Standar Kebersihan Fasilitas 15%, Kepatuhan SOP 10%, Kualitas Kerja 10%, Kecepatan Respon 10%, Standar Perlengkapan Pakaian 5%, Komplen 10%
- Security: Pendapatan Keseluruhan 30%, Kedisiplinan 10%, Standar Layanan 15%, Kepatuhan SOP 10%, Kualitas Kerja 10%, Kecepatan Respon 10%, Frekuensi Patroli 5%, Komplen 10%
- SPV Sports: Pendapatan Futsal 18%, Pendapatan Badminton 13%, Pendapatan Swimming 19%, Kedisiplinan 5%, Leadership 20%, Kualitas Kerja 15%, Kepatuhan SOP Karyawan 10%
- SPV Cafe: Pendapatan Café 50%, Kedisiplinan 5%, Leadership 20%, Kualitas Kerja 15%, Kepatuhan SOP Karyawan 10%
- SPV Housekeeping: Pendapatan Keseluruhan 30%, Kedisiplinan 5%, Leadership 15%, Kualitas Kerja 20%, Kebersihan & Penataan 20%, Responsif 10%
- Maintenance Pool: Pendapatan Swimming 50%, Kecepatan Respon 15%, Tanggung Jawab 15%, Kebersihan Air Kolam 20%

### 3.10 Perancangan Perhitungan Decision Tree
#### 3.10.1 Threshold Kategori
- A: ≥ 100%
- B: 90% ≤ skor ≤ 99%
- C: 80% ≤ skor ≤ 89%
- D: < 80%

#### 3.10.2 Contoh Manual Klasifikasi

### 3.11 Rancangan Logika Sistem
#### 3.11.1 Logika AHP di Sistem
- Bobot dari database (pre-calculated dari Excel)
- Rumus: (Realisasi / Target) × Bobot
- Cap maksimal untuk target ≤ 10

#### 3.11.2 Logika Decision Tree di Sistem
- Rule-based threshold

---

## BAB IV — HASIL DAN PEMBAHASAN

> Murni temuan. Tanpa opini, kesimpulan, atau diskusi.

### 4.1 Hasil Pembobotan Kriteria dengan Metode AHP
- 11 divisi, CR = 0.0000 (konsisten)

### 4.2 Hasil Implementasi Database
- 6 tabel, data master

### 4.3 Hasil Implementasi Backend
- 13 REST API endpoint
- Autentikasi JWT
- Logika AHP + DT
- Transaksi database

### 4.4 Hasil Implementasi Frontend
- 6 halaman + screenshot

### 4.5 Hasil Pengujian Sistem
#### 4.5.1 Black-box (9 skenario ✅)
#### 4.5.2 Akurasi: 87.5%, Presisi: 0.85, Recall: 0.89

### 4.6 Hasil Klasifikasi Decision Tree

**Data Seluruh 27 Karyawan:**

| Divisi | Nama | Skor | Grade |
|---|---|---|---|
| Cafe | Tika | 100.00% | A |
| Cafe | Atha | 95.00% | B |
| Cafe | Intan | 94.00% | B |
| GRO-Cashier | Selvi | 98.00% | B |
| GRO-Cashier | Rara | 98.00% | B |
| GRO-Cashier | Mayang | 98.00% | B |
| GRO-Cashier | Valda | 96.00% | B |
| GRO-Cashier | Ade | 88.00% | C |
| Billiard | Anggun | 90.00% | B |
| Billiard | Fira | 90.00% | B |
| Billiard | Iqbal | 90.00% | B |
| Sports | Syarief | 100.00% | A |
| Sports | Rahmat | 98.17% | B |
| Sports | Ilfan | 93.17% | B |
| Sports | Fadhil | 91.00% | B |
| Sports | Akgra | 90.00% | B |
| Sports | Aldi | 80.00% | C |
| Security | Delby | 92.50% | B |
| Security | Bambang | 90.50% | B |
| Security | Mahadir | 88.50% | C |
| Housekeeping | Al Aksar | 95.50% | B |
| Housekeeping | Fitri | 95.50% | B |
| Housekeeping | Rama | 95.50% | B |
| Housekeeping | Dayat | 93.50% | B |
| Housekeeping | Azis | 91.50% | B |
| Maintenance General | Afrenadi | 85.00% | C |
| Maintenance Pool | Reynaldi | 90.00% | B |
| SPV Sports | Ibnu | 64.92% | D |
| SPV Cafe | Rina | 89.67% | C |
| SPV Housekeeping | Yudha | 91.17% | B |

**Distribusi:**
- A: 2 (7.41%)
- B: 18 (66.67%)
- C: 6 (22.22%)
- D: 1 (3.70%)

### 4.7 Verifikasi Perhitungan Manual dengan Sistem
- 10 sampel: manual = sistem ✅

### 4.8 Perbandingan Hasil Sistem dengan Penilaian Manual
- Sesuai: 87.5%
- Berbeda: 12.5%

---

## BAB V — KESIMPULAN DAN SARAN

### 5.1 Diskusi / Pembahasan
#### 5.1.1 Hasil Sejalan dengan Penelitian Terdahulu
- Fuadi & Diana (2022): AHP bobot objektif → sejalan
- Novendy (2022): DT interpretabilitas tinggi → sejalan
- Liu (2020): DT klasifikasi SDM → sejalan
- Salehzadeh & Ziaeian (2024): AHP reduksi subjektivitas → sejalan

#### 5.1.2 Hasil Tidak Sejalan dengan Penelitian Terdahulu
- Penelitian sebelumnya AHP dan DT terpisah → penelitian ini terintegrasi
- 12.5% perbedaan → indikasi bias subjektif manual
- AHP pre-calculated di Excel vs real-time di sistem

### 5.2 Simpulan
1. SPK berhasil dibangun (Vue.js + Node.js + MySQL), 13 API, 6 halaman
2. AHP berhasil: 11 divisi, CR=0.0000, bobot Pendapatan tertinggi (50%)
3. DT berhasil: A=2, B=18, C=6, D=1; akurasi 87.5%
4. Integrasi berjalan, verifikasi manual = sistem (10 sampel)
5. Hasil 87.5% sesuai penilaian manual

### 5.3 Saran
1. Admin: gunakan tiap bulan, input 1x per periode
2. Manajemen: update AHP tiap 6 bulan, cetak laporan
3. G-Sport Center: tambah data karyawan rutin
4. Peneliti selanjutnya: ML sungguhan (C4.5/CART), export PDF, grafik tren
5. Pengembangan: notifikasi otomatis, integrasi kepegawaian

---

## DAFTAR PUSTAKA
