import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

# Count paragraphs per section (Bab 3 and Bab 4)
in_section = False
current_h = None
para_count = {}

for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    
    if s.startswith('Heading'):
        if 'BAB III' in t or 'BAB IV' in t:
            continue
        if 'BAB V' in t:
            break
        current_h = re.sub(r'^[\d.\s]+', '', t).strip()
        para_count[current_h] = 0
    elif s == 'Normal' and t and current_h:
        if not t.startswith(('Rumus', 'Keterangan:', 'Gambar', 'Tabel', '[GAMBAR', 'Cafe |', 'GRO/', 'Billiard', 'Sports', 'Security', 'Housekeeping', 'Maintenance', 'SPV')):
            para_count[current_h] = para_count.get(current_h, 0) + 1

print('Sections with < 3 paragraphs:')
for h, c in sorted(para_count.items(), key=lambda x: -x[1]):
    if c < 3:
        print(f'  [{c} para] {h[:65]}')

print(f'\nTotal sections tracked: {len(para_count)}')
print(f'Adequate (≥3 paras): {sum(1 for c in para_count.values() if c >= 3)}')
print(f'Thin (<3 paras): {sum(1 for c in para_count.values() if c < 3)}')
