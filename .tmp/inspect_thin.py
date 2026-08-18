import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

# List paragraphs around thin sections to understand their context
targets = [
    "Penilaian Kinerja Karyawan",
    "Penggunaan AHP dan Decision Tree dalam Pemilihan Karyawan",
    "Use Case Diagram",
    "Class Diagram",
    "Sequence Diagram",
    "Hasil Implementasi Database",
    "Teori Penunjang",
    "Fungsi dan Komponen UML (Unified Modeling Language)",
    "Hasil Pengujian Black-box",
    "Hasil Pengukuran Akurasi",
    "Arsitektur Sistem",
]

for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    for target in targets:
        t_clean = re.sub(r'^[\d.\s]+', '', t).strip()
        if t_clean.startswith(target) and s.startswith('Heading'):
            print(f'\n=== {target} (idx={i}, style={s}) ===')
            # Print next 5 paragraphs 
            for j in range(i+1, min(i+10, len(doc.paragraphs))):
                pp = doc.paragraphs[j]
                tt = pp.text.strip()
                ss = pp.style.name
                if not tt:
                    continue
                if ss.startswith('Heading'):
                    break
                print(f'  {tt[:100]}')
            break
