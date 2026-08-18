const pool = require('../config/db');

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

exports.createKaryawan = async (req, res) => {
    const { nama, divisi_id, jabatan } = req.body;
    try {
        const [result] = await pool.query(
            'INSERT INTO karyawan (nama, divisi_id, jabatan, aktif) VALUES (?, ?, ?, 1)',
            [nama, divisi_id, jabatan || 'Staff']
        );
        res.json({ id: result.insertId, nama, divisi_id, jabatan });
    } catch (err) {
        res.status(500).json({ msg: err.message });
    }
};

exports.updateKaryawan = async (req, res) => {
    const { id } = req.params;
    const { nama, divisi_id, jabatan } = req.body;
    try {
        await pool.query(
            'UPDATE karyawan SET nama = ?, divisi_id = ?, jabatan = ? WHERE id = ?',
            [nama, divisi_id, jabatan || 'Staff', id]
        );
        res.json({ msg: 'Karyawan berhasil diperbarui' });
    } catch (err) {
        res.status(500).json({ msg: err.message });
    }
};

exports.deleteKaryawan = async (req, res) => {
    const { id } = req.params;
    try {
        // Soft delete: set aktif = 0
        await pool.query('UPDATE karyawan SET aktif = 0 WHERE id = ?', [id]);
        res.json({ msg: 'Karyawan berhasil dihapus (soft delete)' });
    } catch (err) {
        res.status(500).json({ msg: err.message });
    }
};
