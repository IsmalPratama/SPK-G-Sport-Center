import os

dirs = [
    "backend/src/config",
    "backend/src/controllers",
    "backend/src/middleware",
    "backend/src/routes",
    "backend/src/utils"
]

for d in dirs:
    os.makedirs(d, exist_ok=True)

# index.js (Entry Point)
with open("backend/src/index.js", "w") as f:
    f.write("""const express = require('express');
const cors = require('cors');
require('dotenv').config();

const app = express();

app.use(cors());
app.use(express.json());

// Routes
// app.use('/api/auth', require('./routes/auth'));
// app.use('/api/karyawan', require('./routes/karyawan'));
// app.use('/api/penilaian', require('./routes/penilaian'));

app.get('/', (req, res) => {
    res.json({ message: 'Welcome to G-Sport Center SPK API' });
});

const PORT = process.env.PORT || 5000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}.`);
});
""")

# config/db.js
with open("backend/src/config/db.js", "w") as f:
    f.write("""const mysql = require('mysql2/promise');
require('dotenv').config();

const pool = mysql.createPool({
    host: process.env.DB_HOST || 'localhost',
    user: process.env.DB_USER || 'root',
    password: process.env.DB_PASSWORD || '',
    database: process.env.DB_NAME || 'gsport_spk',
    waitForConnections: true,
    connectionLimit: 10,
    queueLimit: 0
});

module.exports = pool;
""")

# .env
with open("backend/.env", "w") as f:
    f.write("""PORT=5000
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=
DB_NAME=gsport_spk
JWT_SECRET=supersecretgsport2026
""")

print("Backend initial structure created successfully!")
