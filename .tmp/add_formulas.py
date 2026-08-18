from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

def add_formula_paragraph(after_text_contains, formula_lines):
    """Insert formatted formula paragraphs after the paragraph containing the given text."""
    for p in doc.paragraphs:
        if after_text_contains in p.text:
            p_elem = p._element
            for line in reversed(formula_lines):
                is_label = line.startswith("Rumus") or line.startswith("Keterangan")
                new_p = OxmlElement('w:p')
                pPr = OxmlElement('w:pPr')
                
                if not is_label:
                    jc = OxmlElement('w:jc')
                    jc.set(qn('w:val'), 'center')
                    pPr.append(jc)
                
                spacing = OxmlElement('w:spacing')
                spacing.set(qn('w:before'), '60')
                spacing.set(qn('w:after'), '60')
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
                if is_label:
                    b = OxmlElement('w:b')
                    rPr.append(b)
                else:
                    i_elem = OxmlElement('w:i')
                    rPr.append(i_elem)
                r.append(rPr)
                t = OxmlElement('w:t')
                t.text = line
                r.append(t)
                new_p.append(r)
                p_elem.addnext(new_p)
            return True
    return False

# === ADD FORMULAS ===

# 3.9.1 Matriks Perbandingan Berpasangan
add_formula_paragraph(
    "skala Saaty (1-9)",
    [
        "Rumus 1 Normalisasi Matriks:",
        "a'ij = aij / \u03a3k akj",
        "Keterangan: a'ij = nilai ternormalisasi, aij = nilai perbandingan baris i kolom j, \u03a3k akj = jumlah kolom j"
    ]
)

# 3.9.2 Matriks Normalisasi - add Eigenvector formula
add_formula_paragraph(
    "merata-ratakan nilai setiap baris",
    [
        "Rumus 2 Bobot Prioritas (Eigenvector):",
        "wi = (1/n) \u00d7 \u03a3j (aij / \u03a3k akj)",
        "Keterangan: wi = bobot prioritas kriteria i, n = jumlah kriteria"
    ]
)

# 3.9.3 Uji Konsistensi - add CI, CR formulas
add_formula_paragraph(
    "jauh di bawah batas maksimal 0,1",
    [
        "Rumus 5 Consistency Ratio:",
        "CR = CI / RI",
        "Rumus 4 Consistency Index:",
        "CI = (\u03bbmaks \u2013 n) / (n \u2013 1)",
        "Rumus 3 Lambda Maksimum:",
        "\u03bbmaks = (1/n) \u00d7 \u03a3i (AW)i / wi",
        "Keterangan: \u03bbmaks = lambda maksimum, (AW)i = weighted sum, CI = consistency index, RI = random index, CR = consistency ratio"
    ]
)

# 3.9.4 Perhitungan Skor Karyawan
add_formula_paragraph(
    "Total skor merupakan penjumlahan",
    [
        "Rumus 7 Total Skor:",
        "Total = \u03a3 Skori",
        "Rumus 6 Skor per Kriteria:",
        "Skori = min(Realisasii / Targeti, 1) \u00d7 Boboti",
        "Keterangan: Skori = skor kriteria i, Boboti = bobot AHP kriteria i"
    ]
)

# 3.10 Decision Tree threshold formula
add_formula_paragraph(
    "rule-based classification dengan threshold",
    [
        "Rumus 8 Klasifikasi Decision Tree:",
        "Grade = { A, jika Total \u2265 100%; B, jika 90% \u2264 Total < 100%; C, jika 80% \u2264 Total < 90%; D, jika Total < 80% }"
    ]
)

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print("Formulas added!")
