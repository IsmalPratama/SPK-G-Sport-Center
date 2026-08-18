<template>
    <div>
        <div style="display:flex; justify-content:space-between; align-items:flex-end; margin-bottom: 2rem; flex-wrap: wrap; gap: 1rem;">
            <h1 class="heading text-gradient" style="margin:0;">Dashboard Analytics</h1>
            
            <div style="display: flex; gap: 1rem; align-items: flex-end;">
                <div style="display: flex; flex-direction: column;">
                    <label style="color: var(--text-main); margin-bottom: 0.5rem; font-size: 0.9rem;">Bulan:</label>
                    <select v-model="bulan" @change="fetchDashboardData" class="form-control" style="min-width: 100px;">
                        <option v-for="m in 12" :key="m" :value="m">{{ m }}</option>
                    </select>
                </div>
                <div style="display: flex; flex-direction: column;">
                    <label style="color: var(--text-main); margin-bottom: 0.5rem; font-size: 0.9rem;">Tahun:</label>
                    <select v-model="tahun" @change="fetchDashboardData" class="form-control" style="min-width: 100px;">
                        <option v-for="y in [2024, 2025, 2026, 2027, 2028]" :key="y" :value="y">{{ y }}</option>
                    </select>
                </div>
            </div>
        </div>

        <div v-if="loading" style="padding: 2rem; color: var(--text-muted);">Memuat statistik dashboard...</div>

        <div v-else style="display: grid; grid-template-columns: repeat(auto-fit, minmax(350px, 1fr)); gap: 1.5rem; align-items: stretch;">
            
            <!-- Karyawan Terbaik Card -->
            <div class="glass-panel" style="padding: 2rem; display:flex; flex-direction: column; position: relative; overflow: hidden; max-height: 500px; overflow-y: auto;">
                <!-- Replaced emoji with a minimal icon or nothing for a serious tone -->
                <h3 style="color:var(--text-muted); font-size:1.1rem; margin-bottom:1.5rem; z-index: 1;">Karyawan Terbaik Bulan Ini</h3>
                
                <div v-if="topEmployees && topEmployees.length > 0" style="z-index: 1;">
                    <div v-for="(emp, index) in topEmployees" :key="index" style="margin-bottom: 1.5rem; border-bottom: 1px solid var(--border-glass); padding-bottom: 1rem;">
                        <h1 style="font-size:2rem; margin:0; color: var(--primary);" class="text-gradient">{{ emp.nama }}</h1>
                        <p style="color:var(--text-main); font-size:1.1rem; margin-top:0.3rem; font-weight: 500;">
                            Divisi: {{ emp.nama_divisi }}
                        </p>
                        <div style="margin-top: 0.5rem; display: inline-block; background: var(--badge-bg-primary); padding: 0.4rem 0.8rem; border-radius: 6px;">
                            <span style="color: var(--primary); font-weight: bold; font-size: 1.2rem;">{{ Number(emp.skor_total).toFixed(2) }}%</span>
                            <span style="color: var(--text-muted); margin-left: 0.5rem;">(Kelas {{ emp.kategori }})</span>
                        </div>
                    </div>
                    <p v-if="topEmployees.length > 1" style="color: var(--success); font-size: 0.9rem; margin-top: 0.5rem;">
                        Ada {{ topEmployees.length }} karyawan dengan nilai tertinggi 
                    </p>
                </div>
                <div v-else style="color: var(--danger); margin-top: 1rem; z-index: 1;">
                    Belum ada data penilaian pada bulan ini.
                </div>
            </div>

            <!-- Pie Chart Card -->
            <div class="glass-panel" style="padding: 2rem; display: flex; flex-direction: column; align-items: center; justify-content: center; min-height: 400px;">
                <h3 style="color:var(--text-muted); font-size:1.1rem; margin-bottom:2rem; width: 100%; text-align: left;">Jumlah Karyawan Per Divisi</h3>
                <div style="position: relative; width: 100%; flex-grow: 1; display: flex; justify-content: center; align-items: center; min-height: 300px;">
                    <canvas id="divisionChart" style="max-height: 350px;"></canvas>
                </div>
                <p v-if="!divisionStats || divisionStats.length === 0" style="color: var(--danger); margin-top: 1rem;">Data Kosong</p>
            </div>
            
        </div>
        
        <div class="glass-panel" style="padding: 1.5rem; margin-top: 2rem; display:flex; align-items:center; gap: 2rem; flex-wrap: wrap;">
             <div style="flex:1;">
                 <h2 class="text-gradient" style="margin-bottom:0.5rem;">Sistem Pendukung Keputusan</h2>
             </div>
             <button @click="$router.push('/penilaian')" class="btn btn-primary" style="white-space: nowrap;">Buka Form Penilaian</button>
        </div>
    </div>
</template>

<script setup>
/**
 * @file Dashboard.vue
 * @description Halaman Utama Dashboard Analytics SPK G-Sport / Q-BO Snow Wash.
 * Menampilkan ringkasan statistik karyawan terbaik bulan ini dan grafik distribusi karyawan per divisi.
 */

import { ref, onMounted, onUnmounted, nextTick } from 'vue';
import api from '../api';
import Chart from 'chart.js/auto';
import { CHART_COLORS } from '../constants/colors';

// --- STATE REAKTIF ---
/** @type {import('vue').Ref<boolean>} Status pemuatan data dari API */
const loading = ref(false);

/** @type {import('vue').Ref<number>} Periode bulan yang dipilih (1 - 12) */
const bulan = ref(new Date().getMonth() + 1);

/** @type {import('vue').Ref<number>} Periode tahun yang dipilih */
const tahun = ref(new Date().getFullYear());

/** @type {import('vue').Ref<Array<Object>>} Daftar karyawan terbaik hasil kalkulasi SPK */
const topEmployees = ref([]);

/** @type {import('vue').Ref<Array<Object>>} Statistik jumlah karyawan per divisi untuk diagram */
const divisionStats = ref([]);

/** @type {Chart|null} Instance Chart.js untuk diagram doughnut */
let chartInstance = null;

/** @type {MutationObserver|null} Pengamat perubahan class tema pada document.body */
let themeObserver = null;

// --- FUNGSI UTAMA ---

/**
 * Memvisualisasikan statistik divisi ke dalam diagram doughnut (Chart.js).
 * Mengatur warna diagram dan penyesuaian kontras teks legenda berdasarkan mode tema aktif.
 */
const renderChart = () => {
    const ctx = document.getElementById('divisionChart');
    if (!ctx) return;

    // Hancurkan instance grafik lama sebelum menggambar grafik baru
    if (chartInstance) {
        chartInstance.destroy();
    }

    if (divisionStats.value.length === 0) return;

    const labels = divisionStats.value.map(d => d.nama_divisi);
    const data = divisionStats.value.map(d => Number(d.jumlah));

    // Palet warna profesional kontras tinggi dari konstanta terpusat
    const colors = CHART_COLORS;

    // Cek apakah mode terang (light mode) sedang aktif
    const isLight = document.body.classList.contains('light-theme');
    const textColor = isLight ? '#111827' : '#F9FAFB';
    const borderColor = isLight ? '#FFFFFF' : '#171717';

    // Inisialisasi Chart.js Doughnut
    chartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: labels,
            datasets: [{
                label: 'Jumlah Karyawan',
                data: data,
                backgroundColor: colors.slice(0, labels.length),
                borderColor: borderColor,
                borderWidth: 2,
                hoverOffset: 6
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'right',
                    labels: { 
                        color: textColor, 
                        font: { family: "'Fira Sans', sans-serif", size: 13, weight: '500' },
                        padding: 12,
                        usePointStyle: true,
                        pointStyle: 'circle'
                    }
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            return ` ${context.label}: ${context.raw} Orang`;
                        }
                    }
                }
            },
            cutout: '65%'
        }
    });
};

/**
 * Mengambil data ringkasan dashboard (karyawan terbaik & statistik divisi) dari backend API.
 */
const fetchDashboardData = async () => {
    loading.value = true;
    try {
        const res = await api.get(`/penilaian/dashboard?m=${bulan.value}&y=${tahun.value}`);
        topEmployees.value = res.data.topEmployees;
        divisionStats.value = res.data.divisionStats;
    } catch (err) {
        console.error('Gagal mengambil data dashboard:', err);
    } finally {
        loading.value = false;
        // Tunggu hingga Vue selesai merender elemen DOM canvas
        await nextTick();
        renderChart();
    }
};

// --- LIFECYCLE HOOKS ---

onMounted(() => {
    // Muat data saat komponen dipasang
    fetchDashboardData();

    // Daftarkan MutationObserver untuk mendeteksi pergantian mode Dark/Light secara realtime
    themeObserver = new MutationObserver(() => {
        if (chartInstance && divisionStats.value.length > 0) {
            renderChart();
        }
    });
    themeObserver.observe(document.body, { attributes: true, attributeFilter: ['class'] });
});

onUnmounted(() => {
    // Bersihkan observer ketika komponen dilepas untuk mencegah memory leak
    if (themeObserver) {
        themeObserver.disconnect();
    }
});
</script>
