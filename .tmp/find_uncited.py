import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Show paragraphs without citations that contain key terms
in_ref = False
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 1' and 'Pustaka' in t:
        break
    
    if s.startswith('Heading') or s == 'Normal' or s == 'List Paragraph':
        has_cite = bool(re.search(r'\[\d+(?:[,\s]*\d+)*\]', t))
        has_keyword = any(k in t.lower() for k in ['ahp', 'decision tree', 'spk', 'sistem pendukung', 'kriteria', 'bobot', 'skor', 'perhitungan', 'pengujian', 'akurasi', 'presisi', 'recall', 'confusion matrix', 'black-box', 'klasifikasi', 'karyawan terbaik', 'kinerja'])
        
        if t and has_keyword and not has_cite and len(t) > 50:
            print(f'[{i}] NoCite | {s} | {t[:120]}...')
