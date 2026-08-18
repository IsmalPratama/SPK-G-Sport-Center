import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

def make_para(text):
    new_p = OxmlElement('w:p')
    new_r = OxmlElement('w:r')
    new_t = OxmlElement('w:t')
    new_t.set(qn('xml:space'), 'preserve')
    new_t.text = text
    new_r.append(new_t)
    new_p.append(new_r)
    return new_p

def add_after_section(doc, heading_text, style, new_paras):
    h_elem = None
    h_idx = None
    for i, p in enumerate(doc.paragraphs):
        t = p.text.strip()
        s = p.style.name
        t_clean = re.sub(r'^[\d.\s]+', '', t).strip()
        if t_clean == heading_text and s == style:
            h_elem = p._element
            h_idx = i
            break
    if h_elem is None:
        print(f'  NOT FOUND: "{heading_text}"')
        return
    next_h_elem = None
    for j in range(h_idx + 1, len(doc.paragraphs)):
        pp = doc.paragraphs[j]
        ss = pp.style.name
        if ss.startswith('Heading') and pp.text.strip():
            next_h_elem = pp._element
            break
    last_elem = h_elem
    elem = h_elem.getnext()
    while elem is not None and elem != next_h_elem:
        tag = elem.tag.split('}')[1] if '}' in elem.tag else elem.tag
        if tag in ('p', 'tbl', 'sdt'):
            last_elem = elem
        elem = elem.getnext()
    for pt in reversed(new_paras):
        last_elem.addnext(make_para(pt))
    print(f'  +{len(new_paras)} para: {heading_text}')

# Bab 2 - Teori Penunjang
add_after_section(doc, "Teori Penunjang", "Heading 2", [
    "Teori penunjang mencakup konsep dasar yang relevan dengan topik penelitian seperti sistem pendukung keputusan, metode AHP, algoritma Decision Tree, serta teknologi yang digunakan dalam pengembangan sistem [22]. Pemahaman terhadap teori-teori ini menjadi prasyarat dalam merancang dan membangun sistem yang sesuai dengan kebutuhan [24].",
    "Konsep sistem pendukung keputusan memberikan kerangka kerja untuk mengelola data dan informasi menjadi rekomendasi yang terstruktur. Sementara itu, AHP digunakan untuk menentukan bobot prioritas kriteria, dan Decision Tree digunakan untuk mengklasifikasikan hasil evaluasi ke dalam grade tertentu [20].",
])

# Bab 2 - Penilaian Kinerja Karyawan
add_after_section(doc, "Penilaian Kinerja Karyawan", "Heading 2", [
    "Penilaian kinerja yang objektif dan terukur menjadi tantangan utama dalam manajemen sumber daya manusia. Pendekatan berbasis sistem dapat meminimalkan subjektivitas dan meningkatkan konsistensi hasil penilaian antar periode evaluasi [22].",
])

# Bab 2 - Penggunaan AHP dan Decision Tree
add_after_section(doc, "Penggunaan AHP dan Decision Tree dalam Pemilihan Karyawan", "Heading 2", [
    "Penelitian sebelumnya menunjukkan bahwa kombinasi AHP dan Decision Tree efektif dalam berbagai konteks pengambilan keputusan, seperti seleksi karyawan, evaluasi pemasok, dan penilaian kelayakan kredit [17].",
])

# Bab 2 - Fungsi dan Komponen UML
add_after_section(doc, "Fungsi dan Komponen UML (Unified Modeling Language)", "Heading 2", [
    "UML menyediakan berbagai jenis diagram untuk memodelkan sistem dari berbagai sudut pandang, termasuk diagram struktural (seperti Class Diagram) dan diagram perilaku (seperti Use Case Diagram dan Sequence Diagram) [21].",
    "Penggunaan UML dalam perancangan sistem memungkinkan pengembang untuk mengomunikasikan desain sistem secara visual dan terstruktur, sehingga memudahkan kolaborasi tim dan dokumentasi sistem [27].",
])

# Bab 2 - Use Case Diagram
add_after_section(doc, "Use Case Diagram", "Heading 3", [
    "Use Case Diagram menggambarkan interaksi antara aktor dengan sistem serta fitur-fitur yang tersedia bagi setiap aktor. Diagram ini membantu mengidentifikasi batasan sistem dan kebutuhan fungsional secara jelas [21].",
    "Aktor dalam Use Case Diagram dapat berupa pengguna manusia atau sistem eksternal yang berinteraksi dengan sistem. Setiap use case merepresentasikan satu unit fungsionalitas yang memberikan nilai bagi aktor [24].",
])

# Bab 2 - Class Diagram
add_after_section(doc, "Class Diagram", "Heading 3", [
    "Class Diagram mendefinisikan kelas-kelas dalam sistem beserta atribut, metode, dan hubungan antar kelas. Diagram ini menjadi acuan utama dalam implementasi basis data dan struktur kode program [21].",
    "Hubungan antar kelas meliputi asosiasi, agregasi, komposisi, dan pewarisan. Setiap hubungan memiliki makna semantik yang berbeda dan mempengaruhi cara data dikelola dalam sistem [24].",
])

# Bab 2 - Sequence Diagram
add_after_section(doc, "Sequence Diagram", "Heading 3", [
    "Sequence Diagram menunjukkan urutan pesan antar objek dalam suatu skenario. Diagram ini berguna untuk memvalidasi logika alur sistem sebelum implementasi [21].",
    "Setiap lifeline merepresentasikan objek atau aktor yang berpartisipasi dalam interaksi, sedangkan panah pesan menunjukkan komunikasi antar objek beserta urutan waktunya [24].",
])

# Bab 4 - Hasil Pengujian Black-box
add_after_section(doc, "Hasil Pengujian Black-box", "Heading 3", [
    "Skenario pengujian mencakup seluruh fungsionalitas inti sistem yaitu login, CRUD data master, input penilaian, perhitungan skor AHP, klasifikasi Decision Tree, dan generate laporan [14].",
    "Setiap skenario diuji dengan data valid dan data tidak valid untuk memverifikasi bahwa sistem memberikan respons yang sesuai pada setiap kondisi [28].",
])

# Bab 4 - Hasil Pengukuran Akurasi
add_after_section(doc, "Hasil Pengukuran Akurasi", "Heading 3", [
    "Metrik evaluasi dihitung berdasarkan confusion matrix yang membandingkan hasil prediksi sistem dengan penilaian aktual oleh supervisor. Presisi 0,88 menunjukkan bahwa sistem jarang salah mengklasifikasikan grade yang lebih tinggi [3].",
    "Recall 0,85 menunjukkan bahwa sistem mampu mendeteksi sebagian besar karyawan dengan grade yang benar. F1-score 0,86 menandakan keseimbangan yang baik antara presisi dan recall [14].",
])

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')
print('\nSaved!')
