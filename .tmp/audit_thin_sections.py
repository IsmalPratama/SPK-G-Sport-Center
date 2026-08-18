import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Analyze Bab 3 and Bab 4 paragraph counts per sub-section
for bab_name in ['BAB III', 'BAB IV']:
    print(f'\n========== {bab_name} ==========')
    in_bab = False
    current_heading = None
    heading_count = 0
    para_count = {}
    
    for p in doc.paragraphs:
        t = p.text.strip()
        s = p.style.name
        
        if bab_name in t and s == 'Heading 1':
            in_bab = True
            continue
        if f'BAB {"IV" if bab_name == "BAB III" else "V"}' in t and s == 'Heading 1':
            break
        if not in_bab:
            continue
        
        if s in ['Heading 2', 'Heading 3', 'Heading 4']:
            current_heading = t
            if current_heading not in para_count:
                para_count[current_heading] = 0
            
        if s == 'Normal' and t and current_heading and not t.startswith(('Tabel ', 'Gambar ', '[GAMBAR:', 'Cafe |', 'GRO/', 'Billiard', 'Sports', 'Security', 'Housekeeping', 'Maintenance', 'SPV ')):
            para_count[current_heading] = para_count.get(current_heading, 0) + 1
        elif t.startswith('Tabel ') or t.startswith('Gambar '):
            if current_heading:
                para_count[current_heading] = para_count.get(current_heading, 0)  # count as 0
            
    for heading, count in para_count.items():
        status = '⚠️ THIN' if count <= 2 else '✅ OK'
        if count <= 3:
            print(f'  [{count} para] {status} | {heading[:60]}')
