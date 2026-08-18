import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Show Bab 3 structure
in_b3 = False
counts = {}
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if 'BAB III' in t and s == 'Heading 1':
        in_b3 = True
        continue
    if 'BAB IV' in t and s == 'Heading 1':
        break
    if not in_b3:
        continue
    
    if s.startswith('Heading') and t:
        counts[t] = {'paras': 0, 'heading': s}
    elif s == 'Normal' and t and not t.startswith(('Rumus ', 'Keterangan:', 'Gambar ', 'Tabel ')):
        if counts:
            last = list(counts.keys())[-1]
            counts[last]['paras'] += 1
    elif t.startswith('Tabel ') or t.startswith('Gambar '):
        pass  # count as 0

for heading, info in counts.items():
    c = info['paras']
    status = '⚠️' if c <= 2 else '✅'
    if c <= 4:
        print(f'  {status} [{c} paras] {heading[:70]}')
