/**
 * @file useDivisi.js
 * @description Composable Vue 3 Reusable untuk Memuat Master Data Divisi dari Backend API.
 */

import { ref } from 'vue';
import api from '../api';

export function useDivisi() {
    /** @type {import('vue').Ref<Array<Object>>} Daftar opsi divisi */
    const divisiList = ref([]);

    /** @type {import('vue').Ref<boolean>} Status loading pemuatan divisi */
    const loadingDivisi = ref(false);

    /**
     * Memuat daftar divisi dari endpoint GET /karyawan/divisi.
     */
    const loadDivisi = async () => {
        loadingDivisi.value = true;
        try {
            const { data } = await api.get('/karyawan/divisi');
            divisiList.value = data;
        } catch (e) {
            console.error('Gagal memuat daftar divisi:', e);
        } finally {
            loadingDivisi.value = false;
        }
    };

    return {
        divisiList,
        loadingDivisi,
        loadDivisi
    };
}
