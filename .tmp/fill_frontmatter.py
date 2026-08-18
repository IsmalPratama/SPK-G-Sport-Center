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

def make_para_with_tab(text_parts):
    """Create a paragraph with alternating text and tab characters"""
    # For simple text with spacing, just use normal text
    new_p = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    pStyle = OxmlElement('w:pStyle')
    pStyle.set(qn('w:val'), 'Normal')
    pPr.append(pStyle)
    new_p.append(pPr)
    
    for part in text_parts:
        r = OxmlElement('w:r')
        t = OxmlElement('w:t')
        t.text = part
        t.set(qn('xml:space'), 'preserve')
        r.append(t)
        new_p.append(r)
    
    return new_p

# ============================================================
# HALAMAN PENGESAHAN - fill after heading at index 69
# ============================================================
p1 = make_normal('Proposal Tugas Akhir ini telah diperiksa dan disetujui oleh:')
p2 = make_normal('')
p3 = make_normal('Pembimbing 1')
p4 = make_normal('Dwiny Meidelfi, S.Kom., M.Kom')
p5 = make_normal('NIP. 19900312 201504 2 002')
p6 = make_normal('')
p7 = make_normal('Pembimbing 2')
p8 = make_normal('Fitri Nova, S.ST., M.T')
p9 = make_normal('NIP. 19921113 201504 2 002')
p10 = make_normal('')
p11 = make_normal('Mengetahui:')
p12 = make_normal('')
p13 = make_normal('Ketua Jurusan Teknologi Informasi')
p14 = make_normal('Dr. Ir. Yuhefizar, S.Kom., M.Kom')
p15 = make_normal('NIP. 19760113 200604 1 002')
p16 = make_normal('')
p17 = make_normal('Koordinator Program Studi TRPL')
p18 = make_normal('Indri Rahmayuni, S.T., M.T')
p19 = make_normal('NIP. 19830625 200801 2 004')

# Insert after heading at 69
ref = doc.paragraphs[69]
ref._element.addnext(p19)
ref._element.addnext(p18)
ref._element.addnext(p17)
ref._element.addnext(p16)
ref._element.addnext(p15)
ref._element.addnext(p14)
ref._element.addnext(p13)
ref._element.addnext(p12)
ref._element.addnext(p11)
ref._element.addnext(p10)
ref._element.addnext(p9)
ref._element.addnext(p8)
ref._element.addnext(p7)
ref._element.addnext(p6)
ref._element.addnext(p5)
ref._element.addnext(p4)
ref._element.addnext(p3)
ref._element.addnext(p2)
ref._element.addnext(p1)

print('HALAMAN PENGESAHAN: filled')

# ============================================================
# KATA PENGANTAR - fill after heading at index 72 (but shifted now)
# After insertion above, indices shifted. Find by text.
# ============================================================
# Find KATA PENGANTAR heading
kp_idx = None
for i, p in enumerate(doc.paragraphs):
    if p.text.strip() == 'KATA PENGANTAR' and p.style.name == 'Heading 1':
        kp_idx = i
        break

if kp_idx is not None:
    p1 = make_normal('Segala puji dan syukur ke hadirat Allah SWT yang telah memberikan rahmat dan karunia-Nya sehingga penulisan Laporan Seminar Proyek Akhir ini dapat terselesaikan dengan baik. Laporan ini disusun sebagai salah satu syarat untuk memenuhi mata kuliah Seminar Proyek Akhir pada Program Studi Teknologi Rekayasa Perangkat Lunak, Jurusan Teknologi Informasi, Politeknik Negeri Padang.')
    p2 = make_normal('')
    p3 = make_normal('Dalam penyusunan laporan ini, penulis menyadari tidak terlepas dari dukungan dan bantuan dari berbagai pihak. Oleh karena itu, dengan rasa hormat dan kerendahan hati, penulis mengucapkan terima kasih kepada:')
    p4 = make_normal('')
    p5 = make_normal('1. Kedua orang tua tercinta yang senantiasa memberikan doa, dukungan, dan motivasi yang tiada henti dalam setiap langkah penulis.')
    p6 = make_normal('2. Ibu Indri Rahmayuni, S.T., M.T selaku Ketua Program Studi Teknologi Rekayasa Perangkat Lunak.')
    p7 = make_normal('3. Ibu Dwiny Meidelfi, S.Kom., M.Kom selaku Dosen Pembimbing I yang telah meluangkan waktu, tenaga, dan pikiran dalam memberikan bimbingan serta arahan dalam penyusunan laporan ini.')
    p8 = make_normal('4. Ibu Fitri Nova, S.ST., M.T selaku Dosen Pembimbing II yang telah memberikan bimbingan, masukan, dan motivasi dalam menyelesaikan laporan ini.')
    p9 = make_normal('5. Seluruh dosen dan staf Program Studi Teknologi Rekayasa Perangkat Lunak yang telah memberikan ilmu dan bantuan selama masa perkuliahan.')
    p10 = make_normal('6. Teman-teman seperjuangan yang telah memberikan dukungan, semangat, dan bantuan selama proses penyusunan laporan ini.')
    p11 = make_normal('')
    p12 = make_normal('Penulis menyadari bahwa laporan ini masih memiliki kekurangan. Oleh karena itu, kritik dan saran yang membangun sangat penulis harapkan untuk perbaikan di masa mendatang. Semoga laporan ini dapat memberikan manfaat bagi pengembangan ilmu pengetahuan, khususnya di bidang sistem pendukung keputusan.')
    p13 = make_normal('')
    p14 = make_normal('Padang,  Agustus 2026')
    p15 = make_normal('')
    p16 = make_normal('M. Ismal Pratama')
    p17 = make_normal('NIM. 2211083013')
    
    # Insert in reverse order
    ref = doc.paragraphs[kp_idx]
    for el in [p17, p16, p15, p14, p13, p12, p11, p10, p9, p8, p7, p6, p5, p4, p3, p2, p1]:
        ref._element.addnext(el)
    
    print(f'KATA PENGANTAR: filled (found at index {kp_idx})')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
