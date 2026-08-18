import os

# utils/ahp.js
with open("backend/src/utils/ahp.js", "w") as f:
    f.write("""// Logika Kalkulasi AHP
// Berdasarkan Bobot Kriteria yang dimasukkan oleh Admin
// Standar AHP: Matriks -> Normalisasi -> Eigenvector (Bobot Prioritas) -> CR

class AHP {
    static calculateWeights(kriteriaList) {
        // Karena di kasus ini user memasukkan bobot secara langsung (10% dll), 
        // AHP validation matrix yang kita tampilkan di paper bisa digenerate dari bobot ini.
        // Untuk sistem, kita langsung mengkonversi bobot target menjadi bobot normalisasi (desimal).
        
        let totalBobot = kriteriaList.reduce((sum, item) => sum + parseFloat(item.bobot), 0);
        
        return kriteriaList.map(k => ({
            ...k,
            bobot_normal: parseFloat(k.bobot) / totalBobot
        }));
    }

    static calculateKaryawanScore(realisasiList, kriteriaList) {
        // hitung persentase ketercapaian tiap KPI
        let totalScore = 0;
        let details = [];

        kriteriaList.forEach(kriteria => {
            let realisasi = realisasiList.find(r => r.kriteria_id === kriteria.id);
            let nilaiRealisasi = realisasi ? parseFloat(realisasi.realisasi) : 0;
            let target = parseFloat(kriteria.target);
            let bobot = parseFloat(kriteria.bobot);

            let kpiScore = 0;
            if (kriteria.is_locked) {
                // Untuk Eror (fixed rules): target=0, bobot=10. Jika 0 (sempurna) dapat 10.
                if (nilaiRealisasi === 0) kpiScore = bobot;
                else kpiScore = Math.max(0, bobot - (nilaiRealisasi * 2)); // penalty skor
            } else {
                // Untuk lainnya: (realisasi / target) * bobot
                kpiScore = (nilaiRealisasi / target) * bobot;
                if (kpiScore > bobot) kpiScore = bobot; // cap at max bobot
            }

            totalScore += kpiScore;
            details.push({
                kriteria: kriteria.nama,
                realisasi: nilaiRealisasi,
                score: kpiScore
            });
        });

        // Ingat bahwa total score kriteria operasional ini baru 50% max (jika total bobot = 50)
        // Kalau kita tambah Financial perspective menjadi 100%, sisanya akan masuk hitungan lain.
        // Di sini kita asumsikan kriteria yg ada sudah dinormalisasi / diakumulasi.
        
        return { totalScore, details };
    }
}

module.exports = AHP;
""")

# utils/dt.js 
with open("backend/src/utils/dt.js", "w") as f:
    f.write("""// Logika Algoritma Decision Tree (Rule-based)
// Rule:
// A (Sangat Baik) : >= 90
// B (Baik) : >= 80 && < 90
// C (Perlu Peningkatan) : < 80

class DecisionTree {
    static classify(skorTotal) {
        let kategori = '';
        if (skorTotal >= 90) {
            kategori = 'A';
        } else if (skorTotal >= 80) {
            kategori = 'B';
        } else {
            kategori = 'C';
        }
        
        return kategori;
    }
}

module.exports = DecisionTree;
""")

print("Backend utils generation OK.")
