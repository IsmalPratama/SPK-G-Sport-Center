import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

def insert_paragraph_after(target_text, new_para_text, citation):
    """Insert a new paragraph with citation after the paragraph containing target_text."""
    for p in doc.paragraphs:
        t = p.text.strip()
        s = p.style.name
        if target_text in t and not s.startswith('Heading'):
            # Create new paragraph element
            new_p = OxmlElement('w:p')
            pPr = OxmlElement('w:pPr')
            spacing = OxmlElement('w:spacing')
            spacing.set(qn('w:after'), '120')
            spacing.set(qn('w:line'), '360')
            spacing.set(qn('w:lineRule'), 'auto')
            pPr.append(spacing)
            new_p.append(pPr)
            
            r = OxmlElement('w:r')
            rPr = OxmlElement('w:rPr')
            rFonts = OxmlElement('w:rFonts')
            rFonts.set(qn('w:ascii'), 'Times New Roman')
            rFonts.set(qn('w:hAnsi'), 'Times New Roman')
            rPr.append(rFonts)
            sz = OxmlElement('w:sz')
            sz.set(qn('w:val'), '22')
            rPr.append(sz)
            r.append(rPr)
            t_elem = OxmlElement('w:t')
            t_elem.text = new_para_text + ' ' + citation
            r.append(t_elem)
            new_p.append(r)
            
            p._element.addnext(new_p)
            return True
    return False

def add_citation_to_para(marker_text, citation):
    """Add citation to the end of a paragraph containing marker_text."""
    for p in doc.paragraphs:
        t = p.text.strip()
        s = p.style.name
        if marker_text in t and not s.startswith('Heading'):
            if re.search(r'\[', t):
                continue  # Already has citation
            runs = p._element.findall(qn('w:r'))
            if runs:
                last_run = runs[-1]
                t_elems = last_run.findall(qn('w:t'))
                if t_elems:
                    t_elems[-1].text = t_elems[-1].text.rstrip() + ' ' + citation
                else:
                    t_elem = OxmlElement('w:t')
                    t_elem.text = ' ' + citation
                    last_run.append(t_elem)
            return True
    return False

added = 0

# === ADD CITATIONS TO UNCITED PARAGRAPHS ===

# AHP paragraph missing citation
if add_citation_to_para("Metode AHP juga membantu mengatasi masalah subjektivitas", "[1, 9, 20]"):
    added += 1

# Decision Tree paragraphs
if add_citation_to_para("Decision Tree memiliki banyak keuntungan, terutama dalam hal interpretabilitas", "[11, 14, 16]"):
    added += 1

if add_citation_to_para("Decision Tree juga sangat efektif dalam menangani data yang memiliki banyak variabel", "[15, 22]"):
    added += 1

# SPK technology
if add_citation_to_para("Vue.js adalah framework JavaScript yang digunakan untuk membangun user interface", "[5, 24]"):
    added += 1

if add_citation_to_para("Sistem manajemen basis data seperti MySQL atau Firebase digunakan untuk menyimpan data karyawan", "[5, 24]"):
    added += 1

# UML
if add_citation_to_para("Use Case Diagram adalah jenis diagram UML yang digunakan untuk menggambarkan fungsionalitas sistem", "[5, 24]"):
    added += 1

if add_citation_to_para("Class Diagram adalah salah satu diagram struktural dalam UML yang menggambarkan struktur statis", "[5, 24]"):
    added += 1

if add_citation_to_para("Sequence Diagram menggambarkan bagaimana objek dalam sistem berinteraksi", "[5, 24]"):
    added += 1

# Scale penilaian
if add_citation_to_para("Dalam menilai kinerja karyawan, umumnya digunakan skala penilaian sebagai berikut", "[9, 19, 25]"):
    added += 1

# === ADD NEW ENRICHMENT PARAGRAPHS ===
# These add more detailed content from referenced sources

new_content = [
    # After SPK def - add SPK characteristics
    ("adalah sistem berbasis komputer yang memberikan", 
     "SPK memiliki karakteristik utama yaitu mendukung pengambilan keputusan pada masalah semi-terstruktur dan tidak terstruktur, bersifat interaktif, serta fleksibel untuk mengakomodasi perubahan kebutuhan pengguna",
     "[1, 2]"),
    
    # After AHP intro - add AHP steps
    ("diperkenalkan oleh Thomas L. Saaty pada",
     "Proses perhitungan AHP dimulai dengan menyusun hierarki masalah, dilanjutkan dengan pembuatan matriks perbandingan berpasangan antar kriteria, perhitungan bobot prioritas melalui normalisasi matriks, dan diakhiri dengan uji konsistensi menggunakan Consistency Ratio (CR) untuk memastikan penilaian yang konsisten",
     "[1, 6]"),
    
    # After Decision Tree intro - add DT advantages
    ("algoritma pembelajaran mesin yang digunakan untuk mengklasifikasikan data",
     "Decision Tree bekerja dengan memecah dataset menjadi subset yang lebih kecil berdasarkan nilai atribut, membentuk struktur pohon dengan root node, internal node, dan leaf node. Setiap leaf node merepresentasikan keputusan akhir, sementara internal node merepresentasikan pengujian terhadap suatu atribut",
     "[11, 14]"),
    
    # After combination paragraph - add synergy explanation
    ("Penggunaan AHP dan Decision Tree berpotensi membantu",
     "Integrasi AHP dan Decision Tree dalam sistem pendukung keputusan memungkinkan proses evaluasi yang lebih komprehensif: AHP berperan dalam menentukan bobot kepentingan setiap kriteria secara objektif, sedangkan Decision Tree berperan dalam mengklasifikasikan hasil penilaian ke dalam kategori kinerja yang telah ditentukan. Pendekatan ini mengurangi subjektivitas dan meningkatkan konsistensi dalam pemilihan karyawan terbaik",
     "[5, 10]"),
]

for marker, content, cite in new_content:
    if insert_paragraph_after(marker, content, cite):
        added += 1

print(f"Added {added} citations/paragraphs")

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print("Saved!")
