<template>
    <div>
        <h1 class="heading text-gradient">Input KPI Bulanan</h1>
        
        <div v-if="!dataLoaded" class="glass-panel" style="padding: 2.5rem; text-align: center;">
            <p v-if="loading" style="color:var(--text-muted); font-size: 1.1rem;">Memuat kriteria & data karyawan dari server...</p>
            <div v-else-if="error">
                <p style="color:var(--danger); margin-bottom:1.5rem; font-weight: 500;">{{ error }}</p>
                <button @click="loadForm" class="btn btn-primary">
                    Coba Muat Ulang Form
                </button>
            </div>
            <div v-else>
                <p style="color:var(--text-muted); margin-bottom:1.5rem;">Memuat form penilaian...</p>
                <button @click="loadForm" class="btn btn-primary" :disabled="loading">
                    Generate Form Penilaian
                </button>
            </div>
        </div>

        <div v-else class="glass-panel table-container">
            <div style="padding: 1.5rem; display:flex; justify-content:space-between; align-items:center; border-bottom: 1px solid var(--border-glass)">
                <div style="display: flex; gap: 1rem; flex-wrap: wrap;">
                    <div style="display: flex; flex-direction: column;">
                        <label style="font-weight: bold; color: var(--text-main); margin-bottom: 0.5rem;">Bulan:</label>
                        <select v-model="bulan" @change="loadForm" class="form-control" style="min-width: 100px;">
                            <option v-for="m in availableMonths" :key="m" :value="m">{{ m }}</option>
                        </select>
                    </div>
                    <div style="display: flex; flex-direction: column;">
                        <label style="font-weight: bold; color: var(--text-main); margin-bottom: 0.5rem;">Tahun:</label>
                        <select v-model="tahun" @change="handleYearChange" class="form-control" style="min-width: 100px;">
                            <option v-for="y in availableYears" :key="y" :value="y">{{ y }}</option>
                        </select>
                    </div>
                    <div style="display: flex; flex-direction: column;">
                        <label style="font-weight: bold; color: var(--text-main); margin-bottom: 0.5rem;">Pilih Divisi:</label>
                        <select v-model="selectedDivisiId" class="form-control" style="min-width: 200px;">
                            <option value="">-- Pilih Divisi Karyawan --</option>
                            <option v-for="d in divisiList" :key="d.id" :value="d.id">{{ d.nama_divisi }}</option>
                        </select>
                    </div>
                </div>
                <button @click="submitPenilaian" class="btn btn-primary" :disabled="saving" v-if="selectedDivisiId">
                    {{ saving ? 'Mengkomputasi...' : 'SIMPAN DATA DIVISI INI' }}
                </button>
            </div>
            
            <div v-if="!selectedDivisiId" style="padding: 3rem; text-align: center; color: var(--text-muted);">
                Silakan pilih divisi pada dropdown di atas untuk memunculkan tabel input penilaian spesifik divisi tersebut.
            </div>

            <table v-if="selectedDivisiId">
                <thead>
                    <tr>
                        <th style="min-width: 150px">Nama Karyawan</th>
                        <th v-for="k in filteredKriteria" :key="k.id">
                            {{ k.nama }} 
                            <br><small style="color:var(--primary); font-weight:normal">Tgt: {{ k.target }}, Bobot: {{ k.bobot }}%</small>
                        </th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-if="filteredKaryawan.length === 0">
                        <td :colspan="filteredKriteria.length + 1" style="text-align: center; padding: 2rem; color: var(--text-muted);">Belum ada karyawan di divisi ini.</td>
                    </tr>
                    <tr v-for="(kar, i) in filteredKaryawan" :key="kar.id">
                        <td style="color:var(--text-main); font-weight:500;">
                            {{ kar.nama }} <br>
                            <small style="color:var(--text-muted); font-weight:normal">{{ kar.nama_divisi }}</small>
                        </td>
                        <td v-for="(krit, j) in filteredKriteria" :key="krit.id">
                            <!-- Input Finansial Berformat Ribuan (Hanya jika target > 10) -->
                            <input v-if="krit.target > 10" 
                                type="text"
                                class="form-control" 
                                style="min-width: 130px; padding: 0.5rem;"
                                :value="formatCurrency(formScores[kar.id][krit.id])" 
                                @input="e => updateCurrency(kar.id, krit.id, e.target.value)" 
                                @blur="enforceBounds(kar.id, krit.id, krit.target)" />
                            
                            <!-- Input Angka Biasa -->
                            <input v-else
                                type="number" step="1"
                                class="form-control" 
                                style="max-width: 80px; padding: 0.5rem;"
                                v-model="formScores[kar.id][krit.id]" 
                                @change="enforceBounds(kar.id, krit.id, krit.target)" />
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>

        <!-- Custom Success Popup (Modal) -->
        <div v-if="showModal" class="modal-overlay">
            <div class="modal-content glass-panel" style="text-align: center; padding: 3rem;">
                <h2 class="text-gradient" style="margin-bottom: 1rem; font-size: 2rem;">Berhasil!</h2>
                <p style="color: var(--text-main); font-size: 1.1rem; margin-bottom: 2rem;">Penilaian Divisi sukses disimpan</p>
                <button @click="showModal = false" class="btn btn-primary" style="padding: 0.8rem 3rem; font-size: 1.1rem;">OK, Mengerti</button>
            </div>
        </div>
    </div>
</template>

<script setup>
/**
 * @file Penilaian.vue
 * @description Halaman Form Input Penilaian KPI Bulanan per Divisi.
 * Mengelola penginputan nilai realisasi KPI bulanan karyawan per divisi dengan dukungan validasi rentang nilai,
 * pengformatan ribuan otomatis (rupiah/finansial), dan pemicu otomatis kalkulasi matriks AHP & Decision Tree di backend.
 */

import { ref, computed, onMounted } from 'vue';
import api from '../api';
import { usePeriod } from '../utils/usePeriod';

// --- STATE REAKTIF ---
/** @type {import('vue').Ref<boolean>} Status loading pemuatan form awal */
const loading = ref(false);

/** @type {import('vue').Ref<boolean>} Status pengiriman data penilaian ke backend */
const saving = ref(false);

/** @type {import('vue').Ref<boolean>} Penanda apakah data kriteria dan karyawan sudah berhasil dimuat */
const dataLoaded = ref(false);

/** @type {import('vue').Ref<boolean>} Penanda visibilitas modal pop-up sukses */
const showModal = ref(false);

/** @type {import('vue').Ref<string>} Pesan kesalahan saat terjadi eror API */
const error = ref('');

/** @type {import('vue').Ref<Array<Object>>} Daftar opsi divisi */
const divisiList = ref([]);

/** @type {import('vue').Ref<Array<Object>>} Daftar karyawan */
const karyawanList = ref([]);

/** @type {import('vue').Ref<Array<Object>>} Daftar kriteria penilaian KPI */
const kriteriaList = ref([]);

/** @type {import('vue').Ref<Object<string, Object<string, number>>>} Matriks skor form penilaian [karyawan_id][kriteria_id] */
const formScores = ref({}); 

/** @type {import('vue').Ref<string|number>} ID divisi yang sedang dipilih di form */
const selectedDivisiId = ref('');

// --- COMPOSABLES ---
const { 
    bulan, 
    tahun, 
    availableYears, 
    availableMonths, 
    handleYearChange 
} = usePeriod(() => loadForm());

// --- COMPUTED PROPERTIES (RENDER DINAMIS) ---

/**
 * Menyaring karyawan sesuai divisi yang terpilih di dropdown.
 */
const filteredKaryawan = computed(() => {
    if (!selectedDivisiId.value) return [];
    return karyawanList.value.filter(k => k.divisi_id == selectedDivisiId.value);
});

/**
 * Menyaring kriteria KPI sesuai divisi yang terpilih di dropdown.
 */
const filteredKriteria = computed(() => {
    if (!selectedDivisiId.value) return [];
    return kriteriaList.value.filter(k => k.divisi_id == selectedDivisiId.value);
});

// --- FUNGSI UTAMA & FORMATTING ---

/**
 * Mengubah nilai angka menjadi string format ribuan Indonesia (misal: 1000000 -> "1.000.000").
 * @param {number|string} val - Nilai numerik
 * @returns {string} String terformat ribuan
 */
const formatCurrency = (val) => {
    if (val === undefined || val === null || val === '') return '';
    return Number(val).toLocaleString('id-ID');
};

/**
 * Mengonversi kembali string terformat ribuan menjadi angka murni murni.
 * @param {string} valString - String terformat dengan titik
 * @returns {number} Nilai numerik murni
 */
const parseCurrency = (valString) => {
    if (!valString) return 0;
    return Number(valString.toString().replace(/\./g, ''));
};

/**
 * Memperbarui nilai skor finansial pada form secara realtime saat diketik.
 * @param {number} karId - ID Karyawan
 * @param {number} kritId - ID Kriteria
 * @param {string} rawString - Input teks mentah
 */
const updateCurrency = (karId, kritId, rawString) => {
    let cleanString = rawString.replace(/[^0-9]/g, '');
    let numVal = parseCurrency(cleanString);
    formScores.value[karId][kritId] = numVal;
};

/**
 * Memvalidasi dan menegakkan batas minimum/maksimum nilai input kriteria sesuai aturan target TA.
 * @param {number} karId - ID Karyawan
 * @param {number} kritId - ID Kriteria
 * @param {number} targetValue - Nilai target kriteria sebagai acuan batas
 */
const enforceBounds = (karId, kritId, targetValue) => {
    let val = Number(formScores.value[karId][kritId]);
    let t = Number(targetValue);
    
    // Aturan khusus sesuai instruksi Excel TA:
    if (t === 5) {
        if (val > 5) formScores.value[karId][kritId] = 5;
        if (val < 0) formScores.value[karId][kritId] = 0;
    } else if (t === 2) {
        if (val > 2) formScores.value[karId][kritId] = 2;
        if (val < 1) formScores.value[karId][kritId] = 1;
    } else if (t === 1) {
        if (val > 1) formScores.value[karId][kritId] = 1;
        if (val < 0) formScores.value[karId][kritId] = 0;
    } else {
        // Untuk target finansial (Ratusan Juta), tidak ada batas maks, batas min 0
        if (val < 0) formScores.value[karId][kritId] = 0;
    }
};

/**
 * Memuat master divisi, kriteria, karyawan, serta data penilaian yang sudah pernah diinput sebelumnya dari API.
 */
const loadForm = async () => {
    loading.value = true;
    error.value = '';
    try {
        const resDiv = await api.get('/karyawan/divisi');
        const resKrit = await api.get('/kriteria');
        const resKar = await api.get('/karyawan');
        
        divisiList.value = resDiv.data;
        kriteriaList.value = resKrit.data;
        karyawanList.value = resKar.data;

        // Inisialisasi default array (semua kriteria diisi default sesuai target sempurna)
        formScores.value = {};
        karyawanList.value.forEach(kar => {
            formScores.value[kar.id] = {};
            const krits = kriteriaList.value.filter(k => k.divisi_id == kar.divisi_id);
            krits.forEach(krit => {
                formScores.value[kar.id][krit.id] = Number(krit.target);
            });
        });

        // Ambil data penilaian yang sudah ada di database untuk periode ini jika tersedia
        try {
            const raw = await api.get(`/penilaian/raw?m=${bulan.value}&y=${tahun.value}`);
            if (raw.data && raw.data.length > 0) {
                raw.data.forEach(item => {
                    if (formScores.value[item.karyawan_id] && formScores.value[item.karyawan_id][item.kriteria_id] !== undefined) {
                        formScores.value[item.karyawan_id][item.kriteria_id] = Number(item.realisasi);
                    }
                });
            }
        } catch (err) {
            console.warn("Belum ada data nilai tersimpan untuk periode ini.", err);
        }

        dataLoaded.value = true;
    } catch (e) {
        error.value = 'Gagal memuat API dari Backend.';
        console.error('Eror pemuatan form:', e);
    } finally {
        loading.value = false;
    }
};

/**
 * Mengirimkan data input penilaian divisi aktif ke server backend,
 * lalu memicu proses kalkulasi matriks AHP & Decision Tree secara otomatis.
 */
const submitPenilaian = async () => {
    saving.value = true;
    try {
        // Susun payload hanya untuk karyawan pada divisi yang sedang dipilih
        const payloadData = filteredKaryawan.value.map(kar => {
           const nilai_bulker = filteredKriteria.value.map(krit => ({
                kriteria_id: krit.id,
                realisasi: formScores.value[kar.id][krit.id]
           }));
           
           return {
               karyawan_id: kar.id,
               periode_bulan: bulan.value,
               periode_tahun: tahun.value,
               nilai: nilai_bulker
           };
        });

        // Kirim entri penilaian setiap karyawan
        for (let payload of payloadData) {
            await api.post('/penilaian/input', payload);
        }
        
        // Picu jalannya algoritma AHP & Decision Tree kalkulasi di backend
        await api.post('/penilaian/kalkulasi', { periode_bulan: bulan.value, periode_tahun: tahun.value });

        showModal.value = true;
    } catch (e) {
        alert('Gagal menyimpan penilaian');
        console.error('Gagal submit penilaian:', e);
    } finally {
        saving.value = false;
    }
};

// --- LIFECYCLE HOOKS ---
onMounted(() => {
    loadForm();
});
</script>

<style scoped>
/* Custom Popup Overlay */
.modal-overlay {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    background: rgba(0, 0, 0, 0.6);
    backdrop-filter: blur(5px);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 9999;
    animation: fadeIn 0.3s ease-out forwards;
}

.modal-content {
    animation: popIn 0.4s ease-out forwards;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

@keyframes popIn {
    from { opacity: 0; transform: scale(0.8); }
    to { opacity: 1; transform: scale(1); }
}
</style>
