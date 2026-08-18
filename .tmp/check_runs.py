import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

# Check Bab 4 headings
for i in range(480, 570):
    p = doc.paragraphs[i]
    t = p.text.strip()
    s = p.style.name
    if s.startswith('Heading') and t:
        runs_text = [repr(r.text) for r in p.runs if r.text]
        print(f'  idx={i} style={s} text="{t[:60]}" runs={runs_text[:3]}')

# Also check Bab 3 heading "Deskripsi Solusi" 
print('\n--- Check specific headings ---')
for i in range(275, 340):
    p = doc.paragraphs[i]
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 2' or s == 'Heading 3':
        runs_text = [repr(r.text) for r in p.runs if r.text]
        print(f'  idx={i} style={s} text="{t[:60]}" runs={runs_text[:2]}')
