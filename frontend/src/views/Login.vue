<template>
    <div style="display:flex; justify-content:center; align-items:center; height:100vh;">
        <div class="glass-panel" style="padding: 3rem; width: 400px; text-align:center;">
            <h1 class="text-gradient" style="margin-bottom:2rem;">G-Sport Admin</h1>
            <input type="email" class="form-control" v-model="email" placeholder="Email" style="margin-bottom:1rem;">
            <input type="password" class="form-control" v-model="password" placeholder="Password" style="margin-bottom:2rem;">
            <p v-if="errorMsg" style="color:var(--danger); margin-bottom:1rem;">{{ errorMsg }}</p>
            <button @click="login" class="btn btn-primary" style="width:100%;" :disabled="loading">
                <span v-if="!loading">Login</span>
                <span v-else>Loading...</span>
            </button>
        </div>
    </div>
</template>

<script setup>
/**
 * @file Login.vue
 * @description Halaman Autentikasi Login Admin.
 * Mengelola otentikasi admin SPK menggunakan kredensial email & password,
 * serta menyimpan token JWT yang dikembalikan backend ke localStorage untuk sesi akses terproteksi.
 */

import { ref } from 'vue';
import { useRouter } from 'vue-router';
import api from '../api';

const router = useRouter();

// --- STATE REAKTIF ---
/** @type {import('vue').Ref<string>} Input email admin (default preset) */
const email = ref('admin@gsport.com');

/** @type {import('vue').Ref<string>} Input password admin (default preset) */
const password = ref('admin123');

/** @type {import('vue').Ref<string>} Pesan eror gagal login */
const errorMsg = ref('');

/** @type {import('vue').Ref<boolean>} Status loading proses otentikasi */
const loading = ref(false);

// --- FUNGSI ---

/**
 * Mengirimkan permintaan login ke backend API.
 * Jika otentikasi sukses, token JWT disimpan di localStorage dan pengguna diarahkan ke Dashboard.
 */
const login = async () => {
    loading.value = true;
    errorMsg.value = '';
    try {
        const { data } = await api.post('/auth/login', { email: email.value, password: password.value });
        localStorage.setItem('token', data.token);
        router.push('/dashboard');
    } catch (err) {
        console.error('Gagal login:', err);
        errorMsg.value = err.response?.data?.msg || 'Login Failed. Pastikan Backend & MySQL menyala.';
    } finally {
        loading.value = false;
    }
};
</script>
