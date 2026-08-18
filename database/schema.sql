-- Schema for G-Sport Center SPK

CREATE DATABASE IF NOT EXISTS gsport_spk;
USE gsport_spk;

-- 1. Users (Admin)
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Default Admin: admin@gsport.com / admin123
-- (akan kita isi saat backend berjalan dengan hashed password, namun untuk dev bisa isi manual nanti)

-- 2. Divisi
CREATE TABLE IF NOT EXISTS divisi (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama_divisi VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Referensi Divisi berdasar data TA:
INSERT IGNORE INTO divisi (id, nama_divisi) VALUES 
(1, 'Maintenance General'),
(2, 'Cashier'),
(3, 'Entertainment'),
(4, 'Sports'),
(5, 'Cafe'),
(6, 'Housekeeping'),
(7, 'Security'),
(8, 'SPV Sports'),
(9, 'SPV Cafe'),
(10, 'SPV Housekeeping'),
(11, 'Maintenance Pool');

-- 3. Karyawan
CREATE TABLE IF NOT EXISTS karyawan (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    divisi_id INT NOT NULL,
    jabatan VARCHAR(50) DEFAULT 'Staff',
    aktif BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (divisi_id) REFERENCES divisi(id) ON DELETE RESTRICT
);

-- Insert Data Karyawan dari TA:
INSERT IGNORE INTO karyawan (nama, divisi_id) VALUES
('Arfenadi', 1), ('Reynaldi', 11),
('Valda', 2), ('Selvi', 2), ('Rara', 2), ('Mayang', 2), ('Ade', 2),
('Iqbal', 3), ('Fira', 3), ('Anggun', 3),
('Aldi', 4), ('Ilfan', 4), ('Fadhil', 4), ('Akgra', 4), ('Rahmat', 4), ('Syarief', 4),
('Intan', 5), ('Tika', 5), ('Atha', 5),
('Azis', 6), ('Dayat', 6), ('Rama', 6), ('Fitri', 6), ('Al Aksar', 6),
('Delbi', 7), ('Dike', 7), ('Bambang', 7),
('Ibnu', 8), ('Rina', 9), ('Yudha', 10);

-- 4. Kriteria
CREATE TABLE IF NOT EXISTS kriteria (
    id INT AUTO_INCREMENT PRIMARY KEY,
    divisi_id INT NOT NULL,
    nama VARCHAR(150) NOT NULL,
    target DECIMAL(15,2) NOT NULL,
    bobot DECIMAL(5,2) NOT NULL, -- persentase misal 25.00
    is_locked BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (divisi_id) REFERENCES divisi(id) ON DELETE CASCADE
);

-- Kriteria Dinamis Berbasis Divisi Sesuai Data Asli Gambar TA
INSERT IGNORE INTO kriteria (divisi_id, nama, target, bobot) VALUES
-- Divisi 1: Maintenance General
(1, 'Pendapatan Keseluruhan', 440278500, 50.00),
(1, 'Kecepatan Respon', 2.00, 15.00),
(1, 'Tanggung Jawab', 2.00, 15.00),
(1, 'Ketepatan Pengerjaan Perbaikan', 2.00, 20.00),

-- Divisi 11: Maintenance Pool
(11, 'Pendapatan Swimming', 50600000, 50.00),
(11, 'Kecepatan Respon', 2.00, 15.00),
(11, 'Tanggung Jawab', 2.00, 15.00),
(11, 'Kebersihan Air Kolam', 2.00, 20.00),

-- Divisi 2: GRO / Cashier
(2, 'Pendapatan Gym', 15000000, 50.00),
(2, 'Kedisiplinan', 5.00, 10.00),
(2, 'Standar Layanan', 2.00, 10.00),
(2, 'Kepatuhan SOP', 2.00, 10.00),
(2, 'Kualitas Kerja', 2.00, 10.00),
(2, 'Eror', 1.00, 10.00),

-- Divisi 3: Entertainment/Billiard
(3, 'Pendapatan Billiard', 25000000, 44.00),
(3, 'Pendapatan PS', 5000000, 6.00),
(3, 'Kedisiplinan', 5.00, 10.00),
(3, 'Standar Layanan', 2.00, 10.00),
(3, 'Kepatuhan SOP', 2.00, 10.00),
(3, 'Kualitas Kerja', 2.00, 10.00),
(3, 'Eror', 1.00, 10.00),

-- Divisi 4: Sports
(4, 'Pendapatan Futsal', 20000000, 18.00),
(4, 'Pendapatan Badminton & Pickleball', 15000000, 13.00),
(4, 'Pendapatan Swimming', 50600000, 19.00),
(4, 'Kedisiplinan', 5.00, 10.00),
(4, 'Standar Layanan', 2.00, 10.00),
(4, 'Kepatuhan SOP', 2.00, 10.00),
(4, 'Kualitas Kerja', 2.00, 10.00),
(4, 'Eror', 1.00, 10.00),

-- Divisi 5: Cafe
(5, 'Pendapatan Cafe', 42567000, 50.00),
(5, 'Kedisiplinan', 5.00, 10.00),
(5, 'Standar Layanan', 2.00, 10.00),
(5, 'Kepatuhan SOP', 2.00, 10.00),
(5, 'Kualitas Kerja', 2.00, 10.00),
(5, 'Eror', 1.00, 10.00),

-- Divisi 6: Housekeeping
(6, 'Pendapatan Keseluruhan', 440278500, 30.00),
(6, 'Kedisiplinan', 5.00, 10.00),
(6, 'Standar Kebersihan Fasilitas', 2.00, 15.00),
(6, 'Kepatuhan SOP', 2.00, 10.00),
(6, 'Kualitas Kerja', 2.00, 10.00),
(6, 'Kecepatan Respon', 2.00, 10.00),
(6, 'Standar Perlengkapan Pakaian', 2.00, 5.00),
(6, 'Komplen', 5.00, 10.00),

-- Divisi 7: Security
(7, 'Pendapatan Keseluruhan', 440278500, 30.00),
(7, 'Kedisiplinan', 5.00, 10.00),
(7, 'Standar Layanan', 2.00, 15.00),
(7, 'Kepatuhan SOP', 2.00, 10.00),
(7, 'Kualitas Kerja', 2.00, 10.00),
(7, 'Kecepatan Respon', 2.00, 10.00),
(7, 'Frekuensi Patroli', 2.00, 5.00),
(7, 'Komplen', 5.00, 10.00),

-- Divisi 8: SPV Sports
(8, 'Pendapatan Futsal', 45000000, 18.00),
(8, 'Pendapatan Badminton', 26000000, 13.00),
(8, 'Pendapatan Swimming', 50600000, 19.00),
(8, 'Kedisiplinan', 5.00, 5.00),
(8, 'Leadership', 4.00, 20.00),
(8, 'Kualitas Kerja', 4.00, 15.00),
(8, 'Kepatuhan SOP Karyawan', 3.00, 10.00),

-- Divisi 9: SPV Cafe
(9, 'Pendapatan Café', 42567000, 50.00),
(9, 'Kedisiplinan', 5.00, 5.00),
(9, 'Leadership', 4.00, 20.00),
(9, 'Kualitas Kerja', 3.00, 15.00),
(9, 'Kepatuhan SOP Karyawan', 3.00, 10.00),

-- Divisi 10: SPV Housekeeping
(10, 'Pendapatan Keseluruhan', 440278500, 30.00),
(10, 'Kedisiplinan', 5.00, 5.00),
(10, 'Leadership', 4.00, 15.00),
(10, 'Kualitas Kerja', 2.00, 20.00),
(10, 'Kebersihan dan Penataan Area', 2.00, 20.00),
(10, 'Responsif', 2.00, 10.00);

-- 5. Penilaian
CREATE TABLE IF NOT EXISTS penilaian (
    id INT AUTO_INCREMENT PRIMARY KEY,
    karyawan_id INT NOT NULL,
    kriteria_id INT NOT NULL,
    realisasi DECIMAL(15,2) NOT NULL,
    periode_bulan INT NOT NULL,
    periode_tahun INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (karyawan_id) REFERENCES karyawan(id) ON DELETE CASCADE,
    FOREIGN KEY (kriteria_id) REFERENCES kriteria(id) ON DELETE CASCADE,
    UNIQUE KEY (karyawan_id, kriteria_id, periode_bulan, periode_tahun)
);

-- 6. Hasil Klasifikasi (Decision Tree Out)
CREATE TABLE IF NOT EXISTS hasil_klasifikasi (
    id INT AUTO_INCREMENT PRIMARY KEY,
    karyawan_id INT NOT NULL,
    periode_bulan INT NOT NULL,
    periode_tahun INT NOT NULL,
    skor_total DECIMAL(5,2) NOT NULL,
    kategori CHAR(1) NOT NULL, -- A, B, C
    is_best BOOLEAN DEFAULT FALSE, -- Ditandai sebagai karyawan terbaik
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (karyawan_id) REFERENCES karyawan(id) ON DELETE CASCADE,
    UNIQUE KEY (karyawan_id, periode_bulan, periode_tahun)
);