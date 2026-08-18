<template>
    <div>
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem;">
            <div>
                <h1 class="heading text-gradient">Data Karyawan</h1>
                <p style="color:var(--text-muted);">Total {{ karyawanList.length }} Karyawan G-Sport Terdaftar</p>
            </div>
            <button @click="showForm = !showForm" class="btn btn-primary">
                {{ showForm ? 'Batal' : '+ Tambah Karyawan' }}
            </button>
        </div>

        <!-- Form Tambah/Edit Karyawan -->
        <div v-if="showForm" class="glass-panel" style="padding: 2rem; margin-bottom: 2rem;">
            <h3 style="margin-bottom: 1.5rem; font-size: 1.2rem; color: var(--primary);">
                {{ isEditing ? 'Edit Karyawan' : 'Tambah Karyawan Baru' }}
            </h3>
            <form @submit.prevent="submitKaryawan" style="display: flex; gap: 1rem; align-items: flex-end; flex-wrap: wrap;">
                <div style="flex: 1; min-width: 200px;">
                    <label style="display: block; margin-bottom: 0.5rem; color: var(--text-muted);">Nama Lengkap</label>
                    <input v-model="form.nama" type="text" required class="form-control" style="width: 100%;">
                </div>
                <div style="flex: 1; min-width: 200px;">
                    <label style="display: block; margin-bottom: 0.5rem; color: var(--text-muted);">Divisi</label>
                    <select v-model="form.divisi_id" required class="form-control" style="width: 100%;">
                        <option value="" disabled>Pilih Divisi</option>
                        <option v-for="d in divisiList" :key="d.id" :value="d.id">{{ d.nama_divisi }}</option>
                    </select>
                </div>
                <div style="flex: 1; min-width: 200px;">
                    <label style="display: block; margin-bottom: 0.5rem; color: var(--text-muted);">Jabatan</label>
                    <input v-model="form.jabatan" type="text" class="form-control" style="width: 100%;" placeholder="Staff">
                </div>
                <div>
                    <button type="submit" class="btn btn-primary" :disabled="isSubmitting">
                        {{ isEditing ? 'Update Data' : 'Simpan' }}
                    </button>
                    <button type="button" @click="cancelEdit" v-if="isEditing" class="btn" style="margin-left: 0.5rem; border: 1px solid var(--border-glass);">Batal</button>
                </div>
            </form>
        </div>
        
        <div class="glass-panel table-container">
            <template v-if="loading">
                <p style="padding:2rem;">Loading data...</p>
            </template>
            <table v-else>
                <thead>
                    <tr><th>ID</th><th>Nama Lengkap</th><th>Divisi (Kategori)</th><th>Jabatan</th><th style="text-align:center;">Aksi</th></tr>
                </thead>
                <tbody>
                    <tr v-for="(k, idx) in karyawanList" :key="k.id">
                        <td>{{ k.id }}</td>
                        <td style="color:var(--text-main)">{{ k.nama }}</td>
                        <td><span class="badge">{{ k.nama_divisi }}</span></td>
                        <td>{{ k.jabatan }}</td>
                        <td style="text-align:center; display: flex; gap: 0.5rem; justify-content: center;">
                            <button @click="editKaryawan(k)" class="btn" style="padding: 0.3rem 0.6rem; font-size: 0.8rem; background: var(--badge-bg-warning); color: var(--warning); border: none;">Edit</button>
                            <button @click="deleteKaryawan(k.id)" class="btn" style="padding: 0.3rem 0.6rem; font-size: 0.8rem; background: var(--badge-bg-danger); color: var(--danger); border: none;">Hapus</button>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</template>

<script setup>
/**
 * @file Karyawan.vue
 * @description Halaman Manajemen Data Karyawan Q-BO Snow Wash / G-Sport.
 * Menyediakan antarmuka CRUD (Create, Read, Update, Delete) untuk mengelola data karyawan dan penetapan divisi/jabatan.
 */

import { ref, onMounted } from 'vue';
import api from '../api';
import { useDivisi } from '../utils/useDivisi';

// --- STATE REAKTIF ---
/** @type {import('vue').Ref<Array<Object>>} Daftar seluruh karyawan terdaftar */
const karyawanList = ref([]);

/** @type {import('vue').Ref<boolean>} Status pemuatan tabel karyawan */
const loading = ref(true);

/** @type {import('vue').Ref<boolean>} Status visibilitas form tambah/edit karyawan */
const showForm = ref(false);

/** @type {import('vue').Ref<boolean>} Status proses pengiriman data form (submitting) */
const isSubmitting = ref(false);

/** @type {import('vue').Ref<boolean>} Penanda apakah form sedang dalam mode edit */
const isEditing = ref(false);

/** @type {import('vue').Ref<number|null>} ID karyawan yang sedang diedit */
const editId = ref(null);

// --- COMPOSABLES ---
const { divisiList, loadDivisi } = useDivisi();

/** @type {import('vue').Ref<{nama: string, divisi_id: string|number, jabatan: string}>} Model data form karyawan */
const form = ref({
    nama: '',
    divisi_id: '',
    jabatan: 'Staff'
});

// --- FUNGSI MANAJEMEN FORM & CRUD ---

/**
 * Mengosongkan data pada form dan mengembalikan status form ke mode awal (tambah baru).
 */
const resetForm = () => {
    form.value.nama = '';
    form.value.divisi_id = '';
    form.value.jabatan = 'Staff';
    isEditing.value = false;
    editId.value = null;
    showForm.value = false;
};

/**
 * Membatalkan proses pengeditan data karyawan.
 */
const cancelEdit = () => {
    resetForm();
};

/**
 * Mengisi form dengan data karyawan yang dipilih untuk melakukan update (edit).
 * @param {Object} k - Data objek karyawan yang dipilih
 */
const editKaryawan = (k) => {
    form.value.nama = k.nama;
    form.value.divisi_id = k.divisi_id;
    form.value.jabatan = k.jabatan;
    isEditing.value = true;
    editId.value = k.id;
    showForm.value = true;
    window.scrollTo({ top: 0, behavior: 'smooth' });
};

/**
 * Menghapus data karyawan berdasarkan ID (setelah konfirmasi pengguna).
 * @param {number} id - ID karyawan yang akan dihapus
 */
const deleteKaryawan = async (id) => {
    if (confirm('Yakin ingin menghapus karyawan ini? Seluruh riwayat akan disembunyikan.')) {
        try {
            await api.delete(`/karyawan/${id}`);
            await loadKaryawan();
        } catch (e) {
            console.error('Gagal menghapus karyawan:', e);
            alert('Gagal menghapus karyawan');
        }
    }
};

/**
 * Mengambil daftar seluruh karyawan dari backend API.
 */
const loadKaryawan = async () => {
    try {
        const { data } = await api.get('/karyawan');
        karyawanList.value = data;
    } catch (e) {
        console.error('Gagal memuat data karyawan:', e);
    } finally {
        loading.value = false;
    }
};

/**
 * Menyimpan data karyawan baru (POST) atau memperbarui data karyawan yang ada (PUT).
 */
const submitKaryawan = async () => {
    if (!form.value.nama || !form.value.divisi_id) return;
    
    isSubmitting.value = true;
    try {
        if (isEditing.value) {
            await api.put(`/karyawan/${editId.value}`, form.value);
            alert('Karyawan berhasil diperbarui!');
        } else {
            await api.post('/karyawan', form.value);
            alert('Karyawan berhasil ditambahkan!');
        }
        
        resetForm();
        await loadKaryawan();
    } catch (e) {
        console.error('Gagal menyimpan karyawan:', e);
        alert(isEditing.value ? 'Gagal memperbarui karyawan.' : 'Gagal menambahkan karyawan.');
    } finally {
        isSubmitting.value = false;
    }
};

// --- LIFECYCLE HOOKS ---

onMounted(() => {
    loadKaryawan();
    loadDivisi();
});
</script>

<style scoped>
.badge {
    background: var(--badge-bg-primary);
    color: var(--primary);
    padding: 0.2rem 0.6rem;
    border-radius: 99px;
    font-size: 0.8rem;
    font-weight: 500;
}
</style>
