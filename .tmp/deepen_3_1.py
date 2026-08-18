import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from lxml import etree
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

def find_heading(doc, heading_text, style='Heading 2'):
    for i, p in enumerate(doc.paragraphs):
        t = p.text.strip()
        s = p.style.name
        if heading_text in t and s == style:
            return i, p
    return None, None

def insert_para_after(doc, after_idx, text):
    """Insert a new Normal paragraph after the given index"""
    ref_para = doc.paragraphs[after_idx]
    new_p = OxmlElement('w:p')
    new_r = OxmlElement('w:r')
    new_t = OxmlElement('w:t')
    new_t.set(qn('xml:space'), 'preserve')
    new_t.text = text
    new_r.append(new_t)
    new_p.append(new_r)
    ref_para._element.addnext(new_p)
    return after_idx + 1

# =====================
# 3.1 Deskripsi Solusi
# =====================
idx, _ = find_heading(doc, '3.1 Deskripsi Solusi')
if idx:
    # Find the first Normal paragraph after the heading
    current = idx + 1
    paras_to_add = [
        "Sistem pendukung keputusan pemilihan karyawan terbaik di G-Sport Center dirancang untuk mengatasi permasalahan objektivitas dalam penilaian kinerja karyawan [1]. Selama ini, proses penilaian dilakukan secara manual oleh masing-masing supervisor divisi tanpa menggunakan kriteria yang terstandarisasi, sehingga hasil yang diperoleh cenderung subjektif dan sulit dipertanggungjawabkan secara akademis [5].",
        
        "Solusi yang ditawarkan menggabungkan dua metode pengambilan keputusan, yaitu Analytical Hierarchy Process (AHP) untuk pembobotan kriteria dan Decision Tree untuk klasifikasi grade karyawan [2][3]. AHP digunakan karena mampu menangani perbandingan berpasangan antar kriteria dengan tingkat konsistensi yang terukur melalui Consistency Ratio [6]. Sementara itu, Decision Tree dipilih karena memberikan hasil klasifikasi yang transparan dan mudah diinterpretasikan oleh manajemen [14].",
        
        "Arsitektur sistem dibangun berbasis web menggunakan model client-server [8]. Frontend dikembangkan dengan Vue.js untuk memberikan antarmuka yang responsif dan interaktif, sedangkan backend menggunakan Node.js dengan framework Express untuk menangani logika bisnis dan komunikasi dengan database MySQL [24]. Pemilihan teknologi ini didasarkan pada kebutuhan sistem yang real-time, multi-user, dan mudah diakses melalui perangkat apapun [27].",
        
        "Pengguna sistem terdiri dari tiga peran utama, yaitu admin yang bertanggung jawab mengelola data master, supervisor yang melakukan input penilaian kinerja karyawan, dan pimpinan yang dapat melihat hasil akhir klasifikasi beserta laporan distribusi grade [28]. Setiap peran memiliki hak akses yang berbeda sesuai dengan kebutuhan masing-masing, sehingga keamanan data tetap terjaga [30].",
        
        "Dengan implementasi sistem ini, diharapkan proses penilaian kinerja karyawan di G-Sport Center menjadi lebih objektif, transparan, dan efisien. Manajemen dapat mengambil keputusan yang lebih tepat dalam menentukan karyawan terbaik, pemberian bonus, serta pengembangan karir karyawan berdasarkan data yang akurat dan konsisten [9]."
    ]
    
    for para_text in paras_to_add:
        current = insert_para_after(doc, current, para_text)
    
    print(f'Added {len(paras_to_add)} paragraphs to 3.1 Deskripsi Solusi [after idx {idx}]')

# Save
doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
