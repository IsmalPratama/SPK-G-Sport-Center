const express = require('express');
const router = express.Router();
const krCtrl = require('../controllers/kriteriaController');
const auth = require('../middleware/auth');
router.get('/', auth, krCtrl.getKriteria);
module.exports = router;