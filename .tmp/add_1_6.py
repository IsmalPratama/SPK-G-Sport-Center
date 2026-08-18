import sys, io, copy
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from copy import deepcopy

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Find the last paragraph under 1.5 Batasan Masalah (index 136)
# Then insert Heading 2 + Normal paragraph after it

insert_after = 136  # last content paragraph before Bab II

# Find BAB II heading index
bab2_idx = None
for i, p in enumerate(doc.paragraphs):
    if p.style.name == 'Heading 1' and 'BAB II' in p.text:
        bab2_idx = i
        break

print(f'BAB II at index: {bab2_idx}')

# Get the element after which we'll insert
# We want to insert at position 137 (before the empty paragraph and BAB II)
ref_para = doc.paragraphs[insert_after]
ref_element = ref_para._element

def make_paragraph(style_name, text):
    """Create a new paragraph element with given style and text."""
    new_p = OxmlElement('w:p')
    # Copy paragraph properties from a reference
    pPr = OxmlElement('w:pPr')
    pStyle = OxmlElement('w:pStyle')
    pStyle.set(qn('w:val'), style_name)
    pPr.append(pStyle)
    new_p.append(pPr)
    # Add run
    r = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    rStyle = OxmlElement('w:rStyle')
    rStyle.set(qn('w:val'), style_name)
    rPr.append(rStyle)
    r.append(rPr)
    t = OxmlElement('w:t')
    t.text = text
    t.set(qn('xml:space'), 'preserve')
    r.append(t)
    new_p.append(r)
    return new_p

# Create heading 1.6
h2_element = make_paragraph('Heading 2', '1.6 Sistematika Penulisan')

# Create content paragraph
body = """Laporan Proyek Akhir ini disusun secara sistematis yang terbagi ke dalam lima bab utama untuk memberikan gambaran yang jelas dan terstruktur mengenai pelaksanaan penelitian. Bab I Pendahuluan berisi latar belakang masalah, rumusan masalah, tujuan penelitian, manfaat penelitian, dan batasan masalah yang menjadi dasar dilakukannya penelitian ini. Bab II Tinjauan Pustaka menyajikan penelitian terkait serta teori-teori penunjang yang relevan dengan sistem pendukung keputusan, metode Analytic Hierarchy Process (AHP), metode Decision Tree, penilaian kinerja karyawan, serta teknologi yang digunakan dalam pengembangan sistem. Bab III Metodologi Penelitian menguraikan langkah-langkah sistematis yang dilakukan dalam pelaksanaan tugas akhir, mulai dari studi literatur, pengumpulan data, analisis kebutuhan, perancangan sistem, hingga rancangan pengujian dan perhitungan manual metode yang digunakan. Bab IV Hasil dan Pembahasan memaparkan hasil implementasi sistem, pengujian sistem, serta pembahasan terhadap hasil yang diperoleh termasuk verifikasi perhitungan manual dengan sistem dan perbandingan hasil sistem dengan penilaian manual. Bab V Penutup berisi kesimpulan dari seluruh rangkaian penelitian serta saran-saran yang ditujukan untuk pengembangan penelitian selanjutnya."""

p_element = make_paragraph('Normal', body)

# Insert after ref_element
ref_element.addnext(p_element)
# Insert heading before the paragraph
ref_element.addnext(h2_element)

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Inserted 1.6 Sistematika Penulisan!')
