/**
 * @file api.js
 * @description Modul Konfigurasi Axios HTTP Client.
 * Mengelola komunikasi HTTP dengan Backend API Node.js/Express, termasuk penyisipan token otentikasi JWT secara otomatis pada setiap request header.
 */

import axios from 'axios';

/**
 * Instance Axios dengan konfigurasi dasar baseURL API backend.
 */
const api = axios.create({
    baseURL: 'http://localhost:5000/api',
});

/**
 * Request Interceptor: Menyisipkan token JWT dari localStorage ke dalam Header Authorization (Bearer Token)
 * sebelum setiap request dikirimkan ke server backend.
 */
api.interceptors.request.use((config) => {
    const token = localStorage.getItem('token');
    if (token) {
        config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
});

export default api;
