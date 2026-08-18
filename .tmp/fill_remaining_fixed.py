import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

def make_normal(text):
    new_p = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    pStyle = OxmlElement('w:pStyle')
    pStyle.set(qn('w:val'), 'Normal')
    pPr.append(pStyle)
    new_p.append(pPr)
    r = OxmlElement('w:r')
    t = OxmlElement('w:t')
    t.text = text
    t.set(qn('xml:space'), 'preserve')
    r.append(t)
    new_p.append(r)
    return new_p

def find_heading(text_contains):
    """Find paragraph index by heading text"""
    for i, p in enumerate(doc.paragraphs):
        if text_contains in p.text and p.style.name.startswith('Heading'):
            return i
    return None

# Map: heading text -> intro paragraph content
content_map = [
    ('3.1 Metodologi Pelaksanaan Tugas Akhir',
     'Metodologi yang digunakan dalam penelitian ini dirancang secara sistematis untuk memastikan bahwa tujuan penelitian dapat '
     'tercapai dengan baik. Metode pengembangan sistem yang digunakan adalah model waterfall yang terdiri dari beberapa tahapan '
     'yang dilakukan secara berurutan. Proses metodologi terdiri dari beberapa tahapan yang meliputi studi literatur, pengumpulan '
     'data, analisis kebutuhan, perancangan sistem, implementasi, pengujian, dan evaluasi hasil. Adapun tahapan-tahapan tersebut '
     'adalah sebagai berikut:'),
    
    ('3.7 Rancangan Desain Antarmuka',
     'Rancangan desain antarmuka bertujuan untuk memberikan gambaran visual mengenai tampilan sistem yang akan dibangun. '
     'Desain antarmuka dirancang dengan pendekatan yang sederhana dan intuitif agar mudah digunakan oleh pengguna. '
     'Berikut adalah rancangan antarmuka untuk setiap halaman utama sistem dalam bentuk wireframe:'),
    
    ('3.8 Rancangan Pengujian',
     'Rancangan pengujian dilakukan untuk memastikan bahwa sistem yang dikembangkan berfungsi sesuai dengan kebutuhan yang '
     'telah ditentukan. Pengujian dilakukan melalui dua pendekatan, yaitu pengujian black-box untuk memvalidasi fungsionalitas '
     'sistem dan pengukuran akurasi untuk mengevaluasi kinerja algoritma Decision Tree dalam mengklasifikasikan karyawan.'),
    
    ('3.11 Rancangan Logika Sistem',
     'Rancangan logika sistem menjelaskan alur proses dan algoritma yang akan diimplementasikan dalam sistem. '
     'Logika sistem mencakup dua bagian utama, yaitu logika perhitungan bobot kriteria menggunakan metode AHP dan '
     'logika klasifikasi karyawan menggunakan algoritma Decision Tree. Berikut adalah penjelasan dari masing-masing logika tersebut:'),
    
    ('4.1 Implementasi',
     'Bab ini membahas hasil implementasi sistem pendukung keputusan pemilihan karyawan terbaik di G-Sport Center. '
     'Implementasi dilakukan berdasarkan perancangan yang telah dijelaskan pada Bab III, mencakup implementasi pembobotan '
     'kriteria menggunakan metode AHP, implementasi database, implementasi backend, dan implementasi frontend. '
     'Setiap bagian implementasi dijelaskan beserta hasil yang telah dicapai.'),
    
    ('4.2 Pengujian',
     'Pengujian sistem dilakukan untuk memastikan bahwa seluruh fungsi sistem berjalan dengan benar dan akurat sesuai '
     'dengan kebutuhan yang telah ditetapkan. Pengujian terdiri dari pengujian black-box untuk menguji fungsionalitas sistem '
     'serta pengukuran akurasi untuk mengevaluasi kinerja algoritma Decision Tree.'),
    
    ('4.2.1 Hasil Pengujian Sistem',
     'Sub-bab ini menyajikan hasil pengujian sistem yang telah dilakukan, meliputi hasil pengujian black-box dan hasil '
     'pengukuran akurasi klasifikasi Decision Tree. Pengujian dilakukan menggunakan data karyawan G-Sport Center untuk '
     'memvalidasi bahwa sistem memberikan hasil yang sesuai dengan yang diharapkan.'),
]

for heading_text, para_text in content_map:
    idx = find_heading(heading_text)
    if idx is None:
        print(f'  NOT FOUND: "{heading_text}"')
        continue
    
    # Check if this heading already has content
    has_content = False
    for j in range(idx+1, len(doc.paragraphs)):
        n = doc.paragraphs[j]
        if n.style.name.startswith('Heading'):
            break
        if n.text.strip():
            has_content = True
            break
    
    if not has_content:
        p = doc.paragraphs[idx]
        p._element.addnext(make_normal(para_text))
        print(f'  Inserted after: "{heading_text}"')
    else:
        print(f'  Already has content: "{heading_text}"')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('\nDone!')
