/**
 * @file usePeriod.js
 * @description Composable Vue 3 Reusable untuk Pengelolaan Periode Bulan & Tahun.
 * Memuat logika pembatasan tanggal agar pengguna tidak dapat memilih bulan di masa depan pada tahun berjalan.
 */

import { ref, computed } from 'vue';

export function usePeriod(onPeriodChangeCallback) {
    const currentYear = new Date().getFullYear();
    const currentMonth = new Date().getMonth() + 1;

    /** @type {import('vue').Ref<number>} Periode bulan terpilih */
    const bulan = ref(currentMonth);

    /** @type {import('vue').Ref<number>} Periode tahun terpilih */
    const tahun = ref(currentYear);

    /**
     * Opsi tahun yang tersedia (dari 2024 hingga tahun berjalan).
     */
    const availableYears = computed(() => {
        let years = [];
        for (let i = 2024; i <= currentYear; i++) {
            years.push(i);
        }
        return years;
    });

    /**
     * Opsi bulan yang tersedia.
     * Jika tahun terpilih adalah tahun berjalan, opsi dibatasi hingga bulan saat ini.
     */
    const availableMonths = computed(() => {
        if (tahun.value === currentYear) {
            let months = [];
            for (let i = 1; i <= currentMonth; i++) {
                months.push(i);
            }
            return months;
        } else {
            return [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12];
        }
    });

    /**
     * Menangani perubahan pilihan tahun dan memastikan nilai bulan valid.
     */
    const handleYearChange = () => {
        if (tahun.value === currentYear && bulan.value > currentMonth) {
            bulan.value = currentMonth;
        }
        if (typeof onPeriodChangeCallback === 'function') {
            onPeriodChangeCallback();
        }
    };

    return {
        bulan,
        tahun,
        currentYear,
        currentMonth,
        availableYears,
        availableMonths,
        handleYearChange
    };
}
