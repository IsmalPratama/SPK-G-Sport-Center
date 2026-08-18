const pool = require('../config/db');
const AHP = require('../utils/ahp');
const DecisionTree = require('../utils/dt');

exports.inputPenilaian = async (req, res) => {
    // req.body form: { karyawan_id: 1, periode_bulan: 4, periode_tahun: 2026, nilai: [{kriteria_id: 1, realisasi: 5}, ...] }
    const { karyawan_id, periode_bulan, periode_tahun, nilai } = req.body;
    
    // Default dummy logic untuk bypass saat testing API
    const bulan = periode_bulan || new Date().getMonth() + 1;
    const tahun = periode_tahun || new Date().getFullYear();

    try {
        let conn = await pool.getConnection();
        await conn.beginTransaction();

        try {
            // Hapus nilai lama jika ada
            await conn.query(
                'DELETE FROM penilaian WHERE karyawan_id = ? AND periode_bulan = ? AND periode_tahun = ?',
                [karyawan_id, bulan, tahun]
            );

            // Insert new scores
            for (let item of nilai) {
                await conn.query(
                    'INSERT Into penilaian (karyawan_id, kriteria_id, realisasi, periode_bulan, periode_tahun) VALUES (?, ?, ?, ?, ?)',
                    [karyawan_id, item.kriteria_id, item.realisasi, bulan, tahun]
                );
            }

            await conn.commit();
            conn.release();
            res.json({ msg: 'Penilaian tersimpan' });
        } catch (e) {
            await conn.rollback();
            conn.release();
            throw e;
        }
    } catch (err) {
        res.status(500).json({ msg: err.message });
    }
};

exports.calculateHasil = async (req, res) => {
    const { periode_bulan, periode_tahun } = req.body;
    try {
        // Ambil kriteria dan bobot
        const [kriteria] = await pool.query('SELECT * FROM kriteria');
        // Ambil penilaian di bulan tertentu
        const [penilaian] = await pool.query('SELECT * FROM penilaian WHERE periode_bulan=? AND periode_tahun=?', [periode_bulan, periode_tahun]);
        
        let processedEmployees = [];
        let groupedByKaryawan = {};
        
        penilaian.forEach(p => {
            if (!groupedByKaryawan[p.karyawan_id]) groupedByKaryawan[p.karyawan_id] = [];
            groupedByKaryawan[p.karyawan_id].push(p);
        });

        // Loop per karyawan -> Hitung AHP skor -> Tentukan Decision Tree kategori
        let conn = await pool.getConnection();
        await conn.beginTransaction();
        
        try {
            for (let kId in groupedByKaryawan) {
                let pData = groupedByKaryawan[kId];
                
                // Ambil info divisi karyawan
                const [empInfo] = await conn.query('SELECT divisi_id FROM karyawan WHERE id=?', [kId]);
                let dId = empInfo[0].divisi_id;
                
                // Filter kriteria KHUSUS untuk divisi karyawan ini saja
                let divisiKriteria = kriteria.filter(k => k.divisi_id === dId);

                let ahpResult = AHP.calculateKaryawanScore(pData, divisiKriteria);
                
                // Karena kita sudah pakai bobot dinamis per divisi yang totalnya 100%,
                // kita langsung ambil score utuhnya tanpa dikali pengali statis
                let normScore = ahpResult.totalScore;
                
                let dtCategory = DecisionTree.classify(normScore);

                // Insert / Update hasil
                await conn.query(`
                    INSERT INTO hasil_klasifikasi (karyawan_id, periode_bulan, periode_tahun, skor_total, kategori)
                    VALUES (?, ?, ?, ?, ?)
                    ON DUPLICATE KEY UPDATE skor_total=?, kategori=?
                `, [kId, periode_bulan, periode_tahun, normScore, dtCategory, normScore, dtCategory]);
            }
            await conn.commit();
            conn.release();
            res.json({ msg: 'Kalkulasi AHP & Decision Tree Berhasil' });

        } catch (e) {
            await conn.rollback();
            conn.release();
            throw e;
        }

    } catch (err) {
        res.status(500).json({ msg: err.message });
    }
};

exports.getHasilKlasifikasi = async (req, res) => {
    const { m, y } = req.query;
    try {
        const [rows] = await pool.query(`
            SELECT h.*, k.nama, d.nama_divisi 
            FROM hasil_klasifikasi h
            JOIN karyawan k ON h.karyawan_id = k.id
            JOIN divisi d ON k.divisi_id = d.id
            WHERE h.periode_bulan = ? AND h.periode_tahun = ?
            ORDER BY h.skor_total DESC
        `, [m, y]);
        res.json(rows);
    } catch (err) {
         res.status(500).json({ msg: err.message });
    }
};

exports.getPenilaianRaw = async (req, res) => {
    const { m, y } = req.query;
    try {
        const [rows] = await pool.query('SELECT * FROM penilaian WHERE periode_bulan=? AND periode_tahun=?', [m, y]);
        res.json(rows);
    } catch (err) {
        res.status(500).json({ msg: err.message });
    }
};

exports.getDashboardStats = async (req, res) => {
    const { m, y } = req.query;
    try {
        // Cari skor tertinggi di bulan tersebut
        const [maxResult] = await pool.query(`
            SELECT MAX(skor_total) as max_score 
            FROM hasil_klasifikasi 
            WHERE periode_bulan = ? AND periode_tahun = ?
        `, [m, y]);

        let topEmployees = [];
        if (maxResult.length > 0 && maxResult[0].max_score !== null) {
            const maxScore = maxResult[0].max_score;
            // Ambil semua karyawan yang memiliki skor sama dengan skor tertinggi
            const [topList] = await pool.query(`
                SELECT k.nama, d.nama_divisi, h.skor_total, h.kategori
                FROM hasil_klasifikasi h
                JOIN karyawan k ON h.karyawan_id = k.id
                JOIN divisi d ON k.divisi_id = d.id
                WHERE h.periode_bulan = ? AND h.periode_tahun = ? AND h.skor_total = ?
            `, [m, y, maxScore]);
            topEmployees = topList;
        }

        // Hitung jumlah karyawan aktif per divisi (Tidak terpengaruh bulan/tahun)
        const [divisionStats] = await pool.query(`
            SELECT d.nama_divisi, COUNT(k.id) as jumlah
            FROM divisi d
            LEFT JOIN karyawan k ON d.id = k.divisi_id AND k.aktif = 1
            GROUP BY d.id, d.nama_divisi
            HAVING jumlah > 0
            ORDER BY jumlah DESC
        `);

        res.json({
            topEmployees: topEmployees,
            divisionStats: divisionStats
        });
    } catch (err) {
        res.status(500).json({ msg: err.message });
    }
};
