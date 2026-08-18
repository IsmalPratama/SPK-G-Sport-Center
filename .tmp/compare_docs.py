import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

orig = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center - Copy.docx')
edited = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

def get_para_counts(doc, label):
    ab, b1, b2, b3 = 0, 0, 0, 0
    section = None
    for p in doc.paragraphs:
        t = p.text.strip()
        s = p.style.name
        if s == 'Heading 1':
            if 'ABSTRAK' in t: section = 'ab'
            elif 'BAB I' in t or 'PENDAHULUAN' in t: section = 'b1'
            elif 'BAB II' in t or 'TINJAUAN' in t: section = 'b2'
            elif 'BAB III' in t or 'METODE' in t: section = 'b3'
            elif 'BAB IV' in t: break
        if section == 'ab' and s != 'Heading 1': ab += 1
        elif section == 'b1' and s != 'Heading 1': b1 += 1
        elif section == 'b2' and s != 'Heading 1': b2 += 1
        elif section == 'b3' and s != 'Heading 1': b3 += 1
    print(f"{label}: Abstrak={ab}, Bab1={b1}, Bab2={b2}, Bab3={b3}")
    return ab, b1, b2, b3

print("=== PARAGRAPH COUNTS ===")
oa, o1, o2, o3 = get_para_counts(orig, "ORIGINAL (Copy)")
ea, e1, e2, e3 = get_para_counts(edited, "EDITED")

print(f"\n=== DIFFERENCES ===")
print(f"Abstrak: {ea-oa:+d}, Bab1: {e1-o1:+d}, Bab2: {e2-o2:+d}, Bab3: {e3-o3:+d}")
