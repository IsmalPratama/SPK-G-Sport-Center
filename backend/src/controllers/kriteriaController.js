const pool = require('../config/db');

exports.getKriteria = async (req, res) => {
    try {
        const [rows] = await pool.query('SELECT * FROM kriteria ORDER BY id ASC');
        res.json(rows);
    } catch (err) {
        res.status(500).json({ msg: err.message });
    }
};
