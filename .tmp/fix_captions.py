import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

def make_caption(text):
    """Create a paragraph with Caption style"""
    new_p = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    pStyle = OxmlElement('w:pStyle')
    pStyle.set(qn('w:val'), 'Caption')
    pPr.append(pStyle)
    new_p.append(pPr)
    r = OxmlElement('w:r')
    t = OxmlElement('w:t')
    t.text = text
    t.set(qn('xml:space'), 'preserve')
    r.append(t)
    new_p.append(r)
    return new_p

fixes = [
    # 4 tabel AHP di Bab 3
    ('Tabel Matriks Perbandingan Berpasangan Divisi GRO/Cashier', 'Tabel 3. 1 Matriks Perbandingan Berpasangan Divisi GRO/Cashier'),
    ('Tabel Matriks Normalisasi dan Bobot Prioritas Divisi GRO/Cashier', 'Tabel 3. 2 Matriks Normalisasi dan Bobot Prioritas Divisi GRO/Cashier'),
    ('Tabel Perhitungan Uji Konsistensi Divisi GRO/Cashier', 'Tabel 3. 3 Perhitungan Uji Konsistensi Divisi GRO/Cashier'),
    ('Tabel Rekapitulasi Bobot AHP per Divisi', 'Tabel 3. 4 Rekapitulasi Bobot AHP per Divisi'),
    # 2 gambar di Bab 4
    ('Gambar Grafik Distribusi Grade Karyawan', 'Gambar 4. 2 Grafik Distribusi Grade Karyawan'),
    ('Gambar Grafik Perbandingan Sistem vs Penilaian Manual', 'Gambar 4. 3 Grafik Perbandingan Sistem vs Penilaian Manual'),
]

fixed = 0
for old_text, new_text in fixes:
    for p in doc.paragraphs:
        if p.text.strip() == old_text:
            # Change style to Caption
            pPr = p._element.find(qn('w:pPr'))
            if pPr is None:
                pPr = OxmlElement('w:pPr')
                p._element.insert(0, pPr)
            
            # Remove old pStyle if exists
            old_style = pPr.find(qn('w:pStyle'))
            if old_style is not None:
                pPr.remove(old_style)
            
            # Add new Caption style
            pStyle = OxmlElement('w:pStyle')
            pStyle.set(qn('w:val'), 'Caption')
            pPr.append(pStyle)
            
            # Change text
            if p.runs:
                p.runs[0].text = new_text
                for r in p.runs[1:]:
                    r.text = ''
            
            fixed += 1
            print(f'Fixed: "{old_text}" -> "{new_text}" [{p.style.name}]')
            break

print(f'\nFixed {fixed} captions')
doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
