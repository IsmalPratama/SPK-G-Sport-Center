const pool = require('../config/db');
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
