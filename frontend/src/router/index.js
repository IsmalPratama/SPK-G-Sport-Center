import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', redirect: '/dashboard' },
    { path: '/login', component: () => import('../views/Login.vue') },
    { 
      path: '/', 
      component: () => import('../components/Layout.vue'),
      children: [
        { path: 'dashboard', component: () => import('../views/Dashboard.vue') },
        { path: 'karyawan', component: () => import('../views/Karyawan.vue') },
        { path: 'penilaian', component: () => import('../views/Penilaian.vue') },
        { path: 'hasil', component: () => import('../views/Hasil.vue') },
      ]
    }
  ]
})

export default router
