import os

dirs = [
    "frontend/src/router",
    "frontend/src/stores",
    "frontend/src/views",
    "frontend/src/components"
]

for d in dirs:
    os.makedirs(d, exist_ok=True)

# 1. src/style.css (Design System: Modern Dark Mode + Glassmorphism)
with open("frontend/src/style.css", "w") as f:
    f.write("""
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

:root {
  --bg-dark: #0f111a;
  --bg-card: rgba(255, 255, 255, 0.03);
  --bg-card-hover: rgba(255, 255, 255, 0.05);
  --border-glass: rgba(255, 255, 255, 0.08);
  
  --primary: #6366f1; /* Indigo */
  --primary-glow: rgba(99, 102, 241, 0.5);
  --secondary: #ec4899; /* Pink */
  
  --text-main: #f8fafc;
  --text-muted: #94a3b8;
  
  --success: #10b981;
  --warning: #f59e0b;
  --danger: #ef4444;

  font-family: 'Inter', system-ui, sans-serif;
  color-scheme: dark;
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  background-color: var(--bg-dark);
  background-image: 
    radial-gradient(circle at 15% 50%, rgba(99, 102, 241, 0.15), transparent 25%),
    radial-gradient(circle at 85% 30%, rgba(236, 72, 153, 0.15), transparent 25%);
  background-attachment: fixed;
  color: var(--text-main);
  min-height: 100vh;
  -webkit-font-smoothing: antialiased;
}

/* Glassmorphism Classes */
.glass-panel {
  background: var(--bg-card);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid var(--border-glass);
  border-radius: 16px;
  box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
}

/* Buttons */
.btn {
  background: var(--bg-card);
  border: 1px solid var(--border-glass);
  color: var(--text-main);
  padding: 0.6rem 1.2rem;
  border-radius: 8px;
  cursor: pointer;
  font-weight: 500;
  font-family: inherit;
  transition: all 0.2s ease;
  backdrop-filter: blur(10px);
}
.btn:hover {
  background: var(--bg-card-hover);
  transform: translateY(-2px);
}
.btn-primary {
  background: var(--primary);
  border: 1px solid var(--primary);
  box-shadow: 0 0 15px var(--primary-glow);
}
.btn-primary:hover {
  background: #4f46e5;
}

/* Forms */
.form-group {
    margin-bottom: 1.5rem;
}
.form-group label {
    display: block;
    margin-bottom: 0.5rem;
    color: var(--text-muted);
    font-size: 0.9rem;
}
.form-control {
    width: 100%;
    padding: 0.8rem;
    background: rgba(0, 0, 0, 0.2);
    border: 1px solid var(--border-glass);
    border-radius: 8px;
    color: var(--text-main);
    transition: all 0.3s ease;
}
.form-control:focus {
    outline: none;
    border-color: var(--primary);
    box-shadow: 0 0 10px var(--primary-glow);
}

/* Tables */
.table-container {
    overflow-x: auto;
    border-radius: 12px;
}
table {
    width: 100%;
    border-collapse: collapse;
    text-align: left;
}
thead {
    background: rgba(255, 255, 255, 0.05);
}
th, td {
    padding: 1rem;
    border-bottom: 1px solid var(--border-glass);
}
td { color: var(--text-muted); }

/* Layout Grid */
.app-layout {
    display: flex;
    min-height: 100vh;
}
.sidebar {
    width: 260px;
    padding: 2rem 1rem;
    border-right: 1px solid var(--border-glass);
    background: rgba(15, 17, 26, 0.8);
    backdrop-filter: blur(20px);
}
.main-content {
    flex: 1;
    padding: 2rem;
    overflow-y: auto;
}

/* Utils */
.text-gradient {
    background: linear-gradient(135deg, #a5b4fc, #fbcfe8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.heading {
    margin-bottom: 1.5rem;
    font-size: 1.8rem;
    font-weight: 700;
}
""")

# 2. main.js Config
with open("frontend/src/main.js", "w") as f:
    f.write("""import { createApp } from 'vue'
import { createPinia } from 'pinia'
import router from './router'
import './style.css'
import App from './App.vue'

const app = createApp(App)
app.use(createPinia())
app.use(router)
app.mount('#app')
""")

# 3. Router Config
with open("frontend/src/router/index.js", "w") as f:
    f.write("""import { createRouter, createWebHistory } from 'vue-router'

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
""")

# 4. App.vue
with open("frontend/src/App.vue", "w") as f:
    f.write("""<template>
  <router-view></router-view>
</template>

<script setup>
// Root component
</script>
""")

# 5. Layout Component
with open("frontend/src/components/Layout.vue", "w") as f:
    f.write("""<template>
  <div class="app-layout">
    <aside class="sidebar glass-panel" style="border-radius: 0;">
      <h2 class="text-gradient" style="margin-bottom: 2rem; text-align: center;">G-SPORT SPK</h2>
      <nav style="display: flex; flex-direction: column; gap: 0.5rem;">
        <router-link to="/dashboard" class="nav-link">Dashboard</router-link>
        <router-link to="/karyawan" class="nav-link">Data Karyawan</router-link>
        <router-link to="/penilaian" class="nav-link">Input Penilaian</router-link>
        <router-link to="/hasil" class="nav-link">Hasil Klasifikasi</router-link>
      </nav>
      <div style="margin-top: auto; padding-top: 2rem;">
        <button @click="logout" class="btn" style="width: 100%; border-color: var(--danger); color: var(--danger);">Logout</button>
      </div>
    </aside>
    <main class="main-content">
      <router-view></router-view>
    </main>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router';
const router = useRouter();

const logout = () => {
    localStorage.removeItem('token');
    router.push('/login');
}
</script>

<style scoped>
.nav-link {
    padding: 0.8rem 1rem;
    color: var(--text-muted);
    text-decoration: none;
    border-radius: 8px;
    transition: all 0.2s;
}
.nav-link:hover, .router-link-active {
    background: rgba(255, 255, 255, 0.1);
    color: var(--text-main);
}
</style>
""")

# 6. Basic Views setup
views = {
    'Login.vue': """<template>
    <div style="display:flex; justify-content:center; align-items:center; height:100vh;">
        <div class="glass-panel" style="padding: 3rem; width: 400px; text-align:center;">
            <h1 class="text-gradient" style="margin-bottom:2rem;">G-Sport Admin</h1>
            <input type="email" class="form-control" placeholder="Email" style="margin-bottom:1rem;" value="admin@gsport.com">
            <input type="password" class="form-control" placeholder="Password" style="margin-bottom:2rem;" value="admin123">
            <button @click="$router.push('/dashboard')" class="btn btn-primary" style="width:100%;">START SESSION</button>
        </div>
    </div>
</template>
""",
    'Dashboard.vue': """<template>
    <div>
        <h1 class="heading text-gradient">Dashboard</h1>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1.5rem;">
            <div class="glass-panel" style="padding: 1.5rem;">
                <h3 style="color:var(--text-muted)">Total Karyawan</h3>
                <h1 style="font-size:3rem; margin-top:0.5rem">30</h1>
            </div>
            <div class="glass-panel" style="padding: 1.5rem;">
                <h3 style="color:var(--text-muted)">Divisi</h3>
                <h1 style="font-size:3rem; margin-top:0.5rem">10</h1>
            </div>
            <div class="glass-panel" style="padding: 1.5rem;">
                <h3 style="color:var(--text-muted)">Algoritma Aktif</h3>
                <h3 class="text-gradient" style="margin-top:1rem">AHP + Decision Tree</h3>
            </div>
        </div>
    </div>
</template>
""",
    'Karyawan.vue': """<template>
    <div>
        <h1 class="heading text-gradient">Kelola Karyawan</h1>
        <div class="glass-panel table-container">
            <table>
                <thead>
                    <tr><th>ID</th><th>Nama</th><th>Divisi</th><th>Jabatan</th><th>Aksi</th></tr>
                </thead>
                <tbody>
                    <tr><td>1</td><td>Aldi</td><td>Sports</td><td>Staff</td><td><button class="btn" style="padding:0.3rem 0.6rem">Edit</button></td></tr>
                    <tr><td>2</td><td>Intan</td><td>Cafe</td><td>Staff</td><td><button class="btn" style="padding:0.3rem 0.6rem">Edit</button></td></tr>
                </tbody>
            </table>
        </div>
    </div>
</template>
""",
    'Penilaian.vue': """<template>
    <div>
        <h1 class="heading text-gradient">Input Penilaian Bulanan</h1>
        <div class="glass-panel" style="padding: 2rem;">
            <p style="color:var(--text-muted); margin-bottom:2rem;">Data penilaian yang dimasukkan akan dianalisis secara atomik oleh sistem AHP.</p>
            <button class="btn btn-primary">Load Data Pegawai untuk Bulan Ini</button>
        </div>
    </div>
</template>
""",
    'Hasil.vue': """<template>
    <div>
        <h1 class="heading text-gradient">Hasil Klasifikasi SPK</h1>
        <div class="glass-panel table-container">
            <table>
                <thead>
                    <tr><th>Nama</th><th>Total Skor (%)</th><th>Kategori</th><th>Keputusan Sistem</th></tr>
                </thead>
                <tbody>
                    <tr><td style="color:var(--text-main)">Aldi</td><td>68.00</td><td><span style="color:var(--warning)">C</span></td><td>Perlu Peningkatan</td></tr>
                </tbody>
            </table>
        </div>
    </div>
</template>
"""
}

for name, content in views.items():
    with open(f"frontend/src/views/{name}", "w") as f:
        f.write(content)

print("Vue frontend core layouts instantiated successfully.")
