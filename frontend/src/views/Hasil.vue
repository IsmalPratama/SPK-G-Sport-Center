<template>
    <div>
        <div style="display:flex; justify-content:space-between; align-items:flex-end; margin-bottom: 2rem; flex-wrap: wrap; gap: 1rem;">
            <h1 class="heading text-gradient" style="margin:0;">Hasil Klasifikasi</h1>
            
            <div style="display: flex; gap: 1rem; align-items: flex-end; flex-wrap: wrap;">
                <div style="display: flex; flex-direction: column;">
                    <label style="color: var(--text-main); margin-bottom: 0.5rem; font-size: 0.9rem;">Bulan:</label>
                    <select v-model="bulan" @change="loadHasil" class="form-control" style="min-width: 100px;">
                        <option v-for="m in availableMonths" :key="m" :value="m">{{ m }}</option>
                    </select>
                </div>
                <div style="display: flex; flex-direction: column;">
                    <label style="color: var(--text-main); margin-bottom: 0.5rem; font-size: 0.9rem;">Tahun:</label>
                    <select v-model="tahun" @change="handleYearChange" class="form-control" style="min-width: 100px;">
                        <option v-for="y in availableYears" :key="y" :value="y">{{ y }}</option>
                    </select>
                </div>
                <div style="display: flex; flex-direction: column;">
                    <label style="color: var(--text-main); margin-bottom: 0.5rem; font-size: 0.9rem;">Filter Divisi:</label>
                    <select v-model="selectedDivisi" class="form-control" style="min-width: 150px;">
                        <option value="">Semua Divisi</option>
                        <option v-for="d in divisiList" :key="d.id" :value="d.nama_divisi">{{ d.nama_divisi }}</option>
                    </select>
                </div>
                <div style="display: flex; gap: 0.5rem;">
                    <button @click="loadHasil" class="btn" style="border-color: var(--border-glass); height: 42px;">Refresh</button>
                    <button @click="exportExcel" class="btn btn-primary" style="height: 42px;">Export Excel</button>
                </div>
            </div>
        </div>
        
        <div v-if="loading" style="padding: 2rem;">Loading Analysis Matrix...</div>
        
        <div v-else class="glass-panel table-container">
            <div v-if="hasil.length === 0" style="padding:2rem;">Belum ada hasil untuk bulan ini. Lakukan input penilaian dulu.</div>
            <table v-else>
                <thead>
                    <tr>
                        <th>Peringkat</th>
                        <th @click="toggleSort" style="cursor: pointer; user-select: none; transition: color 0.2s;" title="Klik untuk mengurutkan Nama">
                            Karyawan (Divisi)
                            <span v-if="sortOrder === 'default'" style="opacity: 0.3; margin-left: 5px; font-size: 0.8rem;">↕</span>
                            <span v-else-if="sortOrder === 'asc'" style="margin-left: 5px; color: var(--primary); font-size: 0.8rem;">▼ (A-Z)</span>
                            <span v-else style="margin-left: 5px; color: var(--primary); font-size: 0.8rem;">▲ (Z-A)</span>
                        </th>
                        <th>Total Skor (%)</th>
                        <th>Kategori Sistem (G-Sport)</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="h in sortedHasil" :key="h.id">
                        <td style="color:var(--text-main)">#{{ h.rank }}</td>
                        <td>
                            <strong style="color:var(--text-main)">{{ h.nama }}</strong> <br>
                            <small>{{ h.nama_divisi }}</small>
                        </td>
                        <td><strong>{{ Number(h.skor_total).toFixed(2) }}%</strong></td>
                        <td>
                            <span :class="['badge-kategori', 'badge-' + h.kategori]">Kelas {{ h.kategori }}</span>
                        </td>
                    </tr>
                    <tr v-if="sortedHasil.length === 0">
                        <td colspan="4" style="text-align: center; padding: 2rem; color: var(--text-muted);">Tidak ada karyawan di divisi ini pada bulan tersebut.</td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</template>

<script setup>
/**
 * @file Hasil.vue
 * @description Halaman Hasil Klasifikasi Decision Tree & Pemeringkatan SPK.
 * Menampilkan matriks pemeringkatan karyawan berdasarkan skor total AHP/Decision Tree per periode bulan/tahun,
 * dilengkapi fitur pengurutan (sorting), penyaringan divisi (filter), dan ekspor data ke file Excel/CSV.
 */

import { ref, onMounted, computed } from 'vue';
import api from '../api';
import { usePeriod } from '../utils/usePeriod';
import { useDivisi } from '../utils/useDivisi';

// --- STATE REAKTIF ---
/** @type {import('vue').Ref<Array<Object>>} List data hasil ranking & klasifikasi dari backend */
const hasil = ref([]);

/** @type {import('vue').Ref<string>} Divisi yang sedang dipilih pada dropdown filter */
const selectedDivisi = ref('');

/** @type {import('vue').Ref<boolean>} Status pemuatan data dari API */
const loading = ref(false);

/** @type {import('vue').Ref<'default'|'asc'|'desc'>} Status urutan penyortiran nama karyawan */
const sortOrder = ref('default');

// --- COMPOSABLES ---
const { 
    bulan, 
    tahun, 
    availableYears, 
    availableMonths, 
    handleYearChange 
} = usePeriod(() => loadHasil());

const { divisiList, loadDivisi } = useDivisi();

// --- COMPUTED PROPERTIES ---

/**
 * Mengolah dan mengembalikan daftar hasil yang sudah difilter berdasarkan divisi
 * dan diurutkan berdasarkan nama (Alphabetical A-Z / Z-A).
 */
const sortedHasil = computed(() => {
    // 1. Filter berdasarkan divisi terlebih dahulu
    let filtered = hasil.value;
    if (selectedDivisi.value) {
        filtered = filtered.filter(h => h.nama_divisi === selectedDivisi.value);
    }
    
    // 2. Lakukan pengurutan nama jika opsi sort aktif
    if (sortOrder.value === 'default') return filtered;
    return [...filtered].sort((a, b) => {
        if (sortOrder.value === 'asc') return a.nama.localeCompare(b.nama);
        return b.nama.localeCompare(a.nama);
    });
});

// --- FUNGSI UTAMA ---

/**
 * Mengubah status pengurutan nama karyawan (default -> A-Z -> Z-A -> default).
 */
const toggleSort = () => {
    if (sortOrder.value === 'default') sortOrder.value = 'asc';
    else if (sortOrder.value === 'asc') sortOrder.value = 'desc';
    else sortOrder.value = 'default';
};

/**
 * Mengambil data hasil pemeringkatan Decision Tree dari backend API.
 */
const loadHasil = async () => {
    loading.value = true;
    try {
        const { data } = await api.get(`/penilaian/hasil?m=${bulan.value}&y=${tahun.value}`);
        // Sisipkan properti peringkat (rank) sebelum sorting agar urutan asli algoritma terjaga
        data.forEach((item, index) => { item.rank = index + 1; });
        hasil.value = data;
    } catch (e) {
        console.error('Gagal memuat hasil klasifikasi:', e);
    } finally {
        loading.value = false;
    }
};

/**
 * Mengekspor data tabel pemeringkatan aktif ke dalam format file .CSV (bisa dibuka di Microsoft Excel).
 */
const exportExcel = () => {
    if (sortedHasil.value.length === 0) {
        alert("Tidak ada data untuk diexport!");
        return;
    }
    
    // Header Kolom CSV
    let csvContent = "Peringkat,Nama Karyawan,Divisi,Total Skor (%),Kategori Sistem\n";
    
    // Iterasi setiap baris data hasil
    sortedHasil.value.forEach(row => {
        let nama = `"${row.nama.replace(/"/g, '""')}"`;
        let divisi = `"${row.nama_divisi}"`;
        let skor = Number(row.skor_total).toFixed(2);
        let kategori = `"${row.kategori}"`;
        
        csvContent += `${row.rank},${nama},${divisi},${skor},${kategori}\n`;
    });
    
    // Trigger download file di browser
    const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
    const link = document.createElement("a");
    const url = URL.createObjectURL(blob);
    link.setAttribute("href", url);
    link.setAttribute("download", `Hasil_Klasifikasi_Bulan${bulan.value}_Tahun${tahun.value}.csv`);
    link.style.visibility = 'hidden';
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
};

// --- LIFECYCLE HOOKS ---

onMounted(() => {
    loadHasil();
    loadDivisi();
});
</script>

<style scoped>
.badge-kategori {
    padding: 0.4rem 0.8rem;
    border-radius: 6px;
    font-weight: 600;
}
.badge-A { background: var(--badge-bg-success); color: var(--success); }
.badge-B { background: var(--badge-bg-primary); color: var(--primary); }
.badge-C { background: var(--badge-bg-danger); color: var(--danger); }
.badge-D { background: var(--badge-bg-warning); color: var(--warning); }
</style>
