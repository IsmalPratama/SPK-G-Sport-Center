import os

# Create controllers and routes files for the G-Sport SPK Backend

middleware_auth_content = """const jwt = require('jsonwebtoken');

const authMiddleware = (req, res, next) => {
    const authHeader = req.header('Authorization');
    if (!authHeader) return res.status(401).json({ msg: 'No token, authorization denied' });

    const token = authHeader.split(' ')[1];
    if (!token) return res.status(401).json({ msg: 'Token format invalid' });

    try {
        const decoded = jwt.verify(token, process.env.JWT_SECRET || 'supersecretgsport2026');
        req.user = decoded;
        next();
    } catch (e) {
        res.status(400).json({ msg: 'Token is not valid' });
    }
};

module.exports = authMiddleware;
"""

auth_controller_content = """const pool = require('../config/db');
const bcrypt = require('bcryptjs');
const jwt = require('jsonwebtoken');

exports.login = async (req, res) => {
    const { email, password } = req.body;
    try {
        const [rows] = await pool.query('SELECT * FROM users WHERE email = ?', [email]);
        if (rows.length === 0) {
            // Jika admin default belum ada, kita bisa langsung 'bypass' / generate untuk memudahkan testing TA
            if (email === 'admin@gsport.com' && password === 'admin123') {
                const salt = await bcrypt.genSalt(10);
                const hashed = await bcrypt.hash(password, salt);
                await pool.query('INSERT INTO users (nama, email, password) VALUES (?, ?, ?)', ['Admin', email, hashed]);
                
                const token = jwt.sign({ id: 1, email: email }, process.env.JWT_SECRET, { expiresIn: '1d' });
                return res.json({ token, user: { id: 1, email: email, nama: 'Admin' } });
            }
            return res.status(400).json({ msg: 'Invalid credentials' });
        }

        const user = rows[0];
        const isMatch = await bcrypt.compare(password, user.password);
        if (!isMatch) return res.status(400).json({ msg: 'Invalid credentials' });

        const token = jwt.sign({ id: user.id }, process.env.JWT_SECRET, { expiresIn: '1d' });
        res.json({ token, user: { id: user.id, nama: user.nama, email: user.email } });
    } catch (err) {
        console.error(err);
        res.status(500).json({ msg: 'Server Error' });
    }
};
"""

karyawan_controller_content = """const pool = require('../config/db');

exports.getAllKaryawan = async (req, res) => {
    try {
        const [rows] = await pool.query(`
            SELECT k.*, d.nama_divisi 
            FROM karyawan k 
            JOIN divisi d ON k.divisi_id = d.id 
            WHERE k.aktif = 1
            ORDER BY k.id ASC
        `);
        res.json(rows);
    } catch (err) {
        res.status(500).json({ msg: err.message });
    }
};

exports.getDivisi = async (req, res) => {
    try {
        const [rows] = await pool.query('SELECT * FROM divisi ORDER BY id ASC');
        res.json(rows);
    } catch (err) {
        res.status(500).json({ msg: err.message });
    }
};
"""

kriteria_controller_content = """const pool = require('../config/db');

exports.getKriteria = async (req, res) => {
    try {
        const [rows] = await pool.query('SELECT * FROM kriteria ORDER BY id ASC');
        res.json(rows);
    } catch (err) {
        res.status(500).json({ msg: err.message });
    }
};
"""

penilaian_controller_content = """const pool = require('../config/db');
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
                let ahpResult = AHP.calculateKaryawanScore(pData, kriteria);
                
                // Tambahkan sisa 50% finansial statis buat dummy atau bypass jika realisasi ada
                // Asumsikan total score full (ini dikali 2 buat normalisasi jadi 100 karena kriteria layanan total 50)
                let normScore = ahpResult.totalScore * (100 / kriteria.reduce((sum, k) => sum + parseFloat(k.bobot), 0));
                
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
}
"""

routes_content = {
    'auth.js': "const express = require('express');\nconst router = express.Router();\nconst authController = require('../controllers/authController');\nrouter.post('/login', authController.login);\nmodule.exports = router;",
    'karyawan.js': "const express = require('express');\nconst router = express.Router();\nconst kCtrl = require('../controllers/karyawanController');\nconst auth = require('../middleware/auth');\nrouter.get('/', auth, kCtrl.getAllKaryawan);\nrouter.get('/divisi', auth, kCtrl.getDivisi);\nmodule.exports = router;",
    'kriteria.js': "const express = require('express');\nconst router = express.Router();\nconst krCtrl = require('../controllers/kriteriaController');\nconst auth = require('../middleware/auth');\nrouter.get('/', auth, krCtrl.getKriteria);\nmodule.exports = router;",
    'penilaian.js': "const express = require('express');\nconst router = express.Router();\nconst pCtrl = require('../controllers/penilaianController');\nconst auth = require('../middleware/auth');\nrouter.post('/input', auth, pCtrl.inputPenilaian);\nrouter.post('/kalkulasi', auth, pCtrl.calculateHasil);\nrouter.get('/hasil', auth, pCtrl.getHasilKlasifikasi);\nmodule.exports = router;"
}


# Write middleware
with open("backend/src/middleware/auth.js", "w") as f:
    f.write(middleware_auth_content)

# Write controllers
with open("backend/src/controllers/authController.js", "w") as f:
    f.write(auth_controller_content)
with open("backend/src/controllers/karyawanController.js", "w") as f:
    f.write(karyawan_controller_content)
with open("backend/src/controllers/kriteriaController.js", "w") as f:
    f.write(kriteria_controller_content)
with open("backend/src/controllers/penilaianController.js", "w") as f:
    f.write(penilaian_controller_content)

# Write routes
for rname, rcontent in routes_content.items():
    with open(f"backend/src/routes/{rname}", "w") as f:
        f.write(rcontent)

# Update index.js
index_js_content = """const express = require('express');
const cors = require('cors');
require('dotenv').config();

const app = express();

app.use(cors());
app.use(express.json());

// Routes
app.use('/api/auth', require('./routes/auth'));
app.use('/api/karyawan', require('./routes/karyawan'));
app.use('/api/kriteria', require('./routes/kriteria'));
app.use('/api/penilaian', require('./routes/penilaian'));

app.get('/', (req, res) => {
    res.json({ message: 'Welcome to G-Sport Center SPK API' });
});

const PORT = process.env.PORT || 5000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}.`);
});
"""
with open("backend/src/index.js", "w") as f:
    f.write(index_js_content)

print("Backend API logic, controllers, and routes fully initialized!")
