<template>
  <div class="app-layout">
    <aside class="sidebar" style="display: flex; flex-direction: column;">
      <h2 class="text-gradient" style="margin-bottom: 2rem; font-weight: 700;">G-SPORT SPK</h2>
      <nav style="display: flex; flex-direction: column; gap: 0.5rem;">
        <router-link to="/dashboard" class="nav-link">Dashboard</router-link>
        <router-link to="/karyawan" class="nav-link">Data Karyawan</router-link>
        <router-link to="/penilaian" class="nav-link">Input Penilaian</router-link>
        <router-link to="/hasil" class="nav-link">Hasil Klasifikasi</router-link>
      </nav>
      <div style="margin-top: auto; padding-top: 2rem; display: flex; flex-direction: column; gap: 1rem;">
        <button @click="toggleTheme" class="btn" style="width: 100%; display: flex; justify-content: center; align-items: center;">
            <span v-if="isLightMode">Dark Mode</span>
            <span v-else>Light Mode</span>
        </button>
        <button @click="logout" class="btn" style="width: 100%; border-color: var(--danger); color: var(--danger);">Logout</button>
      </div>
    </aside>
    <main class="main-content">
      <router-view></router-view>
    </main>
  </div>
</template>

<script setup>
/**
 * @file Layout.vue
 * @description Komponen Pembungkus Utama (App Layout Wrapper).
 * Menyediakan struktur antarmuka konsisten yang terdiri dari Sidebar Navigasi Kiri (dengan fitur Dark/Light Mode & Logout)
 * dan area tampilan konten utama (router-view).
 */

import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
const router = useRouter();

// --- STATE ---
/** @type {import('vue').Ref<boolean>} Penanda status aktif mode terang (Light Mode) */
const isLightMode = ref(false);

// --- FUNGSI ---

/**
 * Mengubah mode tampilan antara Dark Mode dan Light Mode.
 * Mengupdate class pada document.body dan menyimpan preferensi ke localStorage.
 */
const toggleTheme = () => {
    isLightMode.value = !isLightMode.value;
    if (isLightMode.value) {
        document.body.classList.add('light-theme');
        localStorage.setItem('theme', 'light');
    } else {
        document.body.classList.remove('light-theme');
        localStorage.setItem('theme', 'dark');
    }
}

/**
 * Mengeluarkan pengguna dari aplikasi dengan menghapus token otentikasi
 * dan mengalihkan halaman ke halaman Login.
 */
const logout = () => {
    localStorage.removeItem('token');
    router.push('/login');
}

// --- LIFECYCLE HOOKS ---

onMounted(() => {
    // Membaca preferensi tema yang tersimpan di localStorage saat halaman dimuat
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'light') {
        isLightMode.value = true;
        document.body.classList.add('light-theme');
    } else {
        document.body.classList.remove('light-theme');
    }
});
</script>

<style scoped>
.nav-link {
    padding: 0.8rem 1rem;
    color: var(--text-muted);
    text-decoration: none;
    border-radius: 8px;
    transition: all 0.2s;
    font-weight: 500;
}
.nav-link:hover, .router-link-active {
    background: var(--bg-card-hover);
    color: var(--text-main);
}
</style>
