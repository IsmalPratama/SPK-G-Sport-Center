const pool = require('./backend/src/config/db');
const bcrypt = require('bcryptjs');

async function seed() {
    try {
        const [users] = await pool.query('SELECT * FROM users');
        console.log(`Users in DB: ${users.length}`);
        if (users.length === 0) {
            const salt = await bcrypt.genSalt(10);
            const hashed = await bcrypt.hash('admin123', salt);
            await pool.query('INSERT INTO users (nama, email, password) VALUES (?, ?, ?)', ['Administrator', 'admin@gsport.com', hashed]);
            console.log('Admin user seeded: admin@gsport.com / admin123');
        }
        process.exit(0);
    } catch(e) {
        console.error(e);
        process.exit(1);
    }
}
seed();
