const express = require('express');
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
