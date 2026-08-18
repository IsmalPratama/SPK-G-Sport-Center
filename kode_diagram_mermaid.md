# Kode Diagram untuk Mermaid

Buka **https://mermaid.live** atau **https://mermaid.js.org**, paste kode di bawah, lalu export sebagai PNG/SVG.

---

## 1. Flowchart Tahapan Penelitian (Bab 3.1.1)

```mermaid
graph TD
    A[Mulai] --> B[Studi Literatur]
    B --> C[Pengumpulan Data]
    C --> D[Analisis Kebutuhan]
    D --> E[Perancangan Sistem]
    E --> F[Implementasi Sistem]
    F --> G[Pengujian Sistem]
    G --> H{Hasil Sesuai?}
    H -->|Ya| I[Evaluasi Hasil]
    H -->|Tidak| F
    I --> J[Selesai]
```

---

## 2. Diagram Arsitektur Sistem 3 Layer (Bab 3.2)

```mermaid
graph TB
    subgraph Client["Presentation Layer (Vue.js)"]
        A1[Halaman Login]
        A2[Halaman Dashboard]
        A3[Halaman Data Karyawan]
        A4[Halaman Data Kriteria]
        A5[Halaman Input Penilaian]
        A6[Halaman Hasil Klasifikasi]
    end

    subgraph Server["Application Layer (Node.js / Express.js)"]
        B1[REST API Endpoints]
        B2[Logika AHP]
        B3[Logika Decision Tree]
        B4[Autentikasi JWT]
    end

    subgraph DB["Data Layer (MySQL)"]
        C1[(Database SPK)]
    end

    Client -->|HTTP Request JSON| Server
    Server -->|SQL Query| DB
    DB -->|Result Set| Server
    Server -->|HTTP Response JSON| Client
```

---

## 3. Entity Relationship Diagram (Bab 3.3)

```mermaid
erDiagram
    divisi ||--o{ karyawan : "memiliki"
    divisi ||--o{ kriteria : "memiliki"
    karyawan ||--o{ penilaian : "mendapat"
    kriteria ||--o{ penilaian : "dinilai"
    karyawan ||--o{ hasil_klasifikasi : "memiliki"

    users {
        int id PK
        varchar nama
        varchar email UK
        varchar password
        datetime created_at
    }

    divisi {
        int id PK
        varchar nama_divisi
        datetime created_at
    }

    karyawan {
        int id PK
        varchar nama
        int divisi_id FK
        varchar jabatan
        bool aktif
        datetime created_at
    }

    kriteria {
        int id PK
        int divisi_id FK
        varchar nama
        decimal target
        decimal bobot
        bool is_locked
        datetime created_at
    }

    penilaian {
        int id PK
        int karyawan_id FK
        int kriteria_id FK
        decimal realisasi
        int periode_bulan
        int periode_tahun
        datetime created_at
    }

    hasil_klasifikasi {
        int id PK
        int karyawan_id FK
        int periode_bulan
        int periode_tahun
        decimal skor_total
        char kategori
        bool is_best
        datetime created_at
    }
```

---

## 4. Use Case Diagram (Bab 3.4)

```mermaid
graph TB
    A[Admin] --> B[Login]
    A --> C[Kelola Divisi]
    A --> D[Kelola Karyawan]
    A --> E[Kelola Kriteria]
    A --> F[Input Penilaian]
    A --> G[Lihat Hasil Klasifikasi]
    A --> H[Logout]

    E --> I[Tentukan Bobot AHP]
    E --> J[Tentukan Target]
    F --> K[Hitung Skor Otomatis]
    G --> L[Filter Berdasarkan Divisi]
```

---

## 5. Sequence Diagram Login (Bab 3.5)

```mermaid
sequenceDiagram
    actor Admin
    participant LoginPage as "Halaman Login"
    participant AuthAPI as "Auth API"
    participant Database as "Database"

    Admin->>LoginPage: Input username & password
    LoginPage->>AuthAPI: POST /api/login
    AuthAPI->>Database: Cari user
    Database-->>AuthAPI: Data user
    AuthAPI->>AuthAPI: Verifikasi password & Generate JWT
    AuthAPI-->>LoginPage: Token JWT
    LoginPage-->>Admin: Redirect ke Dashboard
```

---

## 6. Sequence Diagram Input Penilaian (Bab 3.5)

```mermaid
sequenceDiagram
    actor Admin
    participant FormPenilaian as "Halaman Penilaian"
    participant AssessmentAPI as "Assessment API"
    participant Database as "Database"

    Admin->>FormPenilaian: Pilih divisi
    FormPenilaian->>AssessmentAPI: GET /api/employees?divisi_id
    AssessmentAPI->>Database: Query karyawan
    Database-->>AssessmentAPI: Daftar karyawan
    AssessmentAPI-->>FormPenilaian: Data karyawan

    Admin->>FormPenilaian: Input realisasi per kriteria
    FormPenilaian->>FormPenilaian: Hitung skor sementara
    Admin->>FormPenilaian: Simpan penilaian
    FormPenilaian->>AssessmentAPI: POST /api/assessments
    AssessmentAPI->>Database: Insert penilaian
    AssessmentAPI->>AssessmentAPI: Hitung total skor & grade
    AssessmentAPI->>Database: Simpan hasil
    Database-->>AssessmentAPI: Konfirmasi
    AssessmentAPI-->>FormPenilaian: Sukses
    FormPenilaian-->>Admin: Notifikasi berhasil
```

---

## 7. Sequence Diagram Klasifikasi Decision Tree (Bab 3.5)

```mermaid
sequenceDiagram
    actor Admin
    participant HasilPage as "Halaman Hasil"
    participant ResultAPI as "Result API"
    participant Database as "Database"

    Admin->>HasilPage: Buka halaman hasil
    HasilPage->>ResultAPI: GET /api/results
    ResultAPI->>Database: Ambil seluruh hasil
    Database-->>ResultAPI: Data skor & grade
    ResultAPI-->>HasilPage: Data lengkap
    HasilPage->>HasilPage: Render tabel & grafik
    HasilPage-->>Admin: Tampilkan hasil klasifikasi

    Admin->>HasilPage: Filter berdasarkan divisi
    HasilPage->>ResultAPI: GET /api/results?divisi_id
    ResultAPI->>Database: Filter data
    Database-->>ResultAPI: Data terfilter
    ResultAPI-->>HasilPage: Data divisi
    HasilPage-->>Admin: Tampilkan filter
```

---

## 8. Activity Diagram Login (Bab 3.6)

```mermaid
graph TD
    A[Mulai] --> B[Tampilkan Halaman Login]
    B --> C[Input Username & Password]
    C --> D[Kirim ke Server]
    D --> E{Valid?}
    E -->|Ya| F[Generate JWT Token]
    F --> G[Redirect ke Dashboard]
    E -->|Tidak| H[Tampilkan Error]
    H --> C
    G --> I[Selesai]
```

---

## 9. Activity Diagram CRUD Karyawan (Bab 3.6)

```mermaid
graph TD
    A[Mulai] --> B[Tampilkan Daftar Karyawan]
    B --> C{Pilih Aksi}
    C -->|Tambah| D[Form Tambah]
    C -->|Ubah| E[Form Ubah]
    C -->|Hapus| F[Konfirmasi Hapus]
    D --> G[Isi Data Karyawan]
    G --> H{Data Valid?}
    H -->|Ya| I[Simpan ke Database]
    H -->|Tidak| D
    E --> J[Ubah Data]
    J --> K{Data Valid?}
    K -->|Ya| L[Update Database]
    K -->|Tidak| J
    F --> M{Hapus?}
    M -->|Ya| N[Hapus dari Database]
    M -->|Tidak| B
    I --> B
    L --> B
    N --> B
```

---

## 10. Activity Diagram Perhitungan Skor dan Klasifikasi (Bab 3.6)

```mermaid
graph TD
    A[Mulai] --> B[Ambil Data Penilaian]
    B --> C[Loop Setiap Kriteria]
    C --> D["Hitung Skor = Realisasi / Target"]
    D --> E{Nilai lebih 100 persen?}
    E -->|Ya| F[Set ke 100%]
    E -->|Tidak| G[Hitung Skor x Bobot]
    F --> G
    G --> H[Akumulasi Total Skor]
    H --> I{Ada Kriteria Lain?}
    I -->|Ya| C
    I -->|Tidak| J[Tentukan Grade]
    J --> K{Skor >= 100%?}
    K -->|Ya| L[Grade A]
    K -->|Tidak| M{Skor >= 90%?}
    M -->|Ya| N[Grade B]
    M -->|Tidak| O{Skor >= 80%?}
    O -->|Ya| P[Grade C]
    O -->|Tidak| Q[Grade D]
    L --> R[Simpan Hasil]
    N --> R
    P --> R
    Q --> R
    R --> S[Selesai]
```

---

## 11. Diagram Decision Tree Threshold (Bab 3.10.1)

```mermaid
graph TD
    A[Total Skor Karyawan] --> B{Skor >= 100%?}
    B -->|Ya| C[Grade A - Sangat Baik]
    B -->|Tidak| D{Skor >= 90%?}
    D -->|Ya| E[Grade B - Baik]
    D -->|Tidak| F{Skor >= 80%?}
    F -->|Ya| G[Grade C - Cukup]
    F -->|Tidak| H[Grade D - Perlu Perbaikan]
```

---

## 12. Flowchart Logika AHP di Sistem (Bab 3.11.1)

```mermaid
graph TD
    A[Mulai] --> B[Admin Input Penilaian]
    B --> C[Ambil Bobot AHP dari Database]
    C --> D[Loop Setiap Kriteria]
    D --> E["Hitung: Skor = (Realisasi/Target) x Bobot"]
    E --> F[Cap Skor Maksimal 100%]
    F --> G[Total += Skor]
    G --> H{Ada Kriteria Lain?}
    H -->|Ya| D
    H -->|Tidak| I[Tampilkan Total Skor]
    I --> J[Selesai]
```

---

## 13. Flowchart Logika Decision Tree di Sistem (Bab 3.11.2)

```mermaid
graph TD
    A[Total Skor dari AHP] --> B{Skor >= 100}
    B -->|Ya| C[Grade = A]
    B -->|Tidak| D{Skor >= 90}
    D -->|Ya| E[Grade = B]
    D -->|Tidak| F{Skor >= 80}
    F -->|Ya| G[Grade = C]
    F -->|Tidak| H[Grade = D]
    C --> I[Simpan Grade ke Database]
    E --> I
    G --> I
    H --> I
    I --> J[Tampilkan Hasil]
```

---

## 14. Grafik Distribusi Bobot AHP (Bab 4.1)

```mermaid
pie title Distribusi Bobot AHP per Kriteria
    "Pendapatan" : 50
    "Kedisiplinan" : 10
    "Standar Layanan" : 10
    "Kepatuhan SOP" : 10
    "Kualitas Kerja" : 10
    "Eror/Komplain" : 10
```

---

## 15. Grafik Distribusi Grade Karyawan (Bab 4.6)

```mermaid
pie title Distribusi Grade Karyawan
    "A (Sangat Baik)" : 7.41
    "B (Baik)" : 66.67
    "C (Cukup)" : 22.22
    "D (Perlu Perbaikan)" : 3.70
```

---

## Cara Penggunaan:

1. Buka **https://mermaid.live**
2. Paste kode di panel kiri
3. Diagram akan muncul otomatis di panel kanan
4. Klik **Export** → pilih **PNG** atau **SVG**
5. Simpan file, lalu insert ke Word dengan replace `[GAMBAR: ...]`

> Atau bisa juga pakai **https://app.diagrams.net** (draw.io) untuk GUI-based, tinggal drag-and-drop.
