import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Find the table after "2.1 Penelitian Terkait" - Table 4 (9x5 with Penelitian terkait prev)
# And replace with paragraphs

# First, find the table element to remove
for i, table in enumerate(doc.tables):
    prev = table._element.getprevious()
    if prev is not None:
        texts = prev.findall('.//'+qn('w:t'))
        prev_text = ''.join(t.text for t in texts if t.text)
        if 'Penelitian terkait bertujuan' in prev_text:
            print(f'Found table {i} to remove')
            # Remove table
            table._element.getparent().remove(table._element)
            print('Table removed')
            break

# Now find "2.1 Penelitian Terkait" heading and insert paragraphs
h_idx = None
for i, p in enumerate(doc.paragraphs):
    if '2.1 Penelitian Terkait' in p.text and p.style.name == 'Heading 2':
        h_idx = i
        break

if h_idx is not None:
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

    # The intro paragraph should already exist after the heading
    # Insert the reference paragraphs after the intro paragraph
    
    refs = [
        'Penelitian yang dilakukan oleh Fu\'adi dan Diana [4] mengimplementasikan metode AHP dalam sistem pendukung keputusan untuk pemilihan karyawan tetap. Sistem berhasil memberikan rekomendasi berdasarkan kriteria penilaian yang telah ditentukan, menunjukkan bahwa AHP efektif dalam menyelesaikan permasalahan seleksi karyawan multikriteria.',
        
        'Suprapto dkk. [5] mengembangkan sistem pendukung keputusan penilaian kinerja karyawan menggunakan metode AHP. Hasil penelitian menunjukkan bahwa sistem mampu menilai kinerja karyawan secara lebih objektif dibandingkan dengan penilaian manual, dengan mempertimbangkan bobot kriteria yang telah ditetapkan.',
        
        'Handika dan Satwika [6] menerapkan metode AHP dalam sistem pendukung keputusan pemilihan karyawan terbaik. Penelitian ini membuktikan bahwa AHP dapat digunakan secara efektif untuk memilih karyawan terbaik dalam situasi pengambilan keputusan multikriteria.',
        
        'Novianti dkk. [8] mengembangkan sistem pendukung keputusan pemilihan karyawan terbest dengan menggunakan metode AHP. Sistem yang dikembangkan membantu manajemen dalam melakukan evaluasi karyawan secara lebih terstruktur dan transparan.',
        
        'Novendy [11] menerapkan metode Decision Tree dengan algoritma C5.0 dalam pemberian bonus kinerja karyawan. Hasil penelitian menunjukkan bahwa Decision Tree mampu mengklasifikasikan karyawan yang berhak mendapatkan bonus berdasarkan data kinerja historis dengan tingkat akurasi yang baik.',
        
        'Pasaribu dan Irawan [14] mengimplementasikan algoritma Decision Tree C4.5 pada klasifikasi kinerja karyawan. Penelitian ini mencapai tingkat akurasi yang tinggi dalam mengklasifikasikan kategori kinerja karyawan, menunjukkan keandalan Decision Tree untuk tugas klasifikasi.',
        
        'Sreejith [20] melakukan evaluasi kinerja karyawan secara berkelanjutan menggunakan metode AHP dan Modified Pugh Matrix. Integrasi kedua metode ini memberikan pendekatan evaluasi yang komprehensif dan berkelanjutan bagi perusahaan.',
        
        'Warahmah dkk. [24] mengembangkan sistem pendukung keputusan pemilihan karyawan terbaik menggunakan metode AHP. Penelitian ini menegaskan bahwa AHP merupakan metode yang sesuai untuk proses seleksi karyawan karena kemampuannya dalam menangani kriteria yang beragam dan bertingkat.',
    ]
    
    # Find the intro paragraph after heading
    intro_idx = h_idx + 1
    # Insert after the intro paragraph
    ref_para = doc.paragraphs[intro_idx]
    ref_element = ref_para._element
    
    # Insert in reverse order so they appear in correct sequence
    for ref_text in reversed(refs):
        p_elem = make_normal(ref_text)
        ref_element.addnext(p_elem)
    
    print(f'Inserted {len(refs)} reference paragraphs after heading at {h_idx}')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
