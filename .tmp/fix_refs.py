from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Collect all ref paragraphs in order
in_ref = False
ref_paras = []
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 1' and 'Pustaka' in t:
        in_ref = True
        continue
    if in_ref and s == 'Heading 1':
        break
    if in_ref and t:
        ref_paras.append(p)

print(f"Found {len(ref_paras)} reference paragraphs")

# Fix ref 10 (index 9) - Liu 2020 -> Sonatha et al 2023
old10 = ref_paras[9].text
new10 = 'Y. Sonatha, M. Azmi, R. Liza, Rasyidah, and R. Afyenni, "Synergizing AHP and SMART: An Integrated Decision Support System for Best Employee Selection," in EAI International Conference on Information and Communication Technology, 2023, pp. 1\u201310, doi: 10.4108/eai.21-9-2023.2342893.'
print(f"Ref 10 old: {old10[:80]}")
print(f"Ref 10 new: {new10[:80]}")

# Fix ref 16 (index 15) - Zheng add DOI
old16 = ref_paras[15].text
new16 = 'Z. Zheng, "The Application of Data Mining Techniques in Employee Performance Assessment," WSEAS Transactions on Computer Research, vol. 11, pp. 486\u2013494, 2023, doi: 10.37394/232018.2023.11.44.'
print(f"Ref 16 old: {old16[:80]}")
print(f"Ref 16 new: {new16[:80]}")

# Fix ref 17 (index 16) - Zhang 2021 -> Rizkiansyah et al 2022
old17 = ref_paras[16].text
new17 = 'M. Rizkiansyah, Yunita, and N. R. Oktadini, "Best Employee Assessment Decision Support System Using Analytical Hierarchy Process (AHP) and Additive Ratio Assessment (ARAS) Methods," Sriwijaya Journal of Informatics and Applications, vol. 3, no. 1, pp. 1\u20139, 2022, doi: 10.36706/sjia.v3i1.33.'
print(f"Ref 17 old: {old17[:80]}")
print(f"Ref 17 new: {new17[:80]}")

# Fix ref 28 (index 27) - Irawan -> Mustika et al 2022
old28 = ref_paras[27].text
new28 = 'Mustika, Lisnawita, Y. Yunefri, and L. Costaner, "Sistem Pendukung Keputusan Penilaian Kinerja Pegawai Menggunakan Metode AHP," Jurnal Karya Ilmiah Multidisiplin, vol. 2, no. 1, pp. 28\u201338, 2022, doi: 10.31849/jurkim.v2i1.8970.'
print(f"Ref 28 old: {old28[:80]}")
print(f"Ref 28 new: {new28[:80]}")

# Update function 
def replace_text_in_run(p_elem, old_text, new_text):
    """Replace text in a paragraph element."""
    for r in p_elem.findall(qn('w:r')):
        for t in r.findall(qn('w:t')):
            if t.text and old_text in t.text:
                t.text = t.text.replace(old_text, new_text)
                return True
    return False

# Replace texts
for p in doc.paragraphs:
    t = p.text
    s = p.style.name
    if s == 'Heading 1' and 'Pustaka' in t:
        continue
    
    if old10 in t:
        # Clear all runs and set new text
        for r in p._element.findall(qn('w:r')):
            for t_elem in r.findall(qn('w:t')):
                t_elem.text = ''
        # Set text in first run
        first_r = p._element.findall(qn('w:r'))
        if first_r:
            t_elem = first_r[0].findall(qn('w:t'))
            if t_elem:
                t_elem[0].text = new10
                break
    
    if old16 in t:
        for r in p._element.findall(qn('w:r')):
            for t_elem in r.findall(qn('w:t')):
                t_elem.text = ''
        first_r = p._element.findall(qn('w:r'))
        if first_r:
            t_elem = first_r[0].findall(qn('w:t'))
            if t_elem:
                t_elem[0].text = new16
    
    if old17 in t:
        for r in p._element.findall(qn('w:r')):
            for t_elem in r.findall(qn('w:t')):
                t_elem.text = ''
        first_r = p._element.findall(qn('w:r'))
        if first_r:
            t_elem = first_r[0].findall(qn('w:t'))
            if t_elem:
                t_elem[0].text = new17
    
    if old28 in t:
        for r in p._element.findall(qn('w:r')):
            for t_elem in r.findall(qn('w:t')):
                t_elem.text = ''
        first_r = p._element.findall(qn('w:r'))
        if first_r:
            t_elem = first_r[0].findall(qn('w:t'))
            if t_elem:
                t_elem[0].text = new28

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print("\nReferences fixed!")
