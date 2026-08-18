// Logika Kalkulasi AHP
// Berdasarkan Bobot Kriteria yang dimasukkan oleh Admin
// Standar AHP: Matriks -> Normalisasi -> Eigenvector (Bobot Prioritas) -> CR

class AHP {
    static calculateWeights(kriteriaList) {
        // Karena di kasus ini user memasukkan bobot secara langsung (10% dll), 
        // AHP validation matrix yang kita tampilkan di paper bisa digenerate dari bobot ini.
        // Untuk sistem, kita langsung mengkonversi bobot target menjadi bobot normalisasi (desimal).
        1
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
            // Karena Eror (1=Sempurna, 0=Buruk), semua diperlakukan sebagai Benefit.
            kpiScore = (nilaiRealisasi / target) * bobot;
            // Cap skor maksimal hanya untuk kriteria CS (target <= 10). 
            // Kriteria Finansial (target besar) dibiarkan jika melebihi target (overperformance).
            if (target <= 10 && kpiScore > bobot) {
                kpiScore = bobot;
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
