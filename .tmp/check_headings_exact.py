import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

# Show headings in Bab 4
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if 'BAB IV' in t and s == 'Heading 1':
        continue
    if 'BAB V' in t and s == 'Heading 1':
        break
    if s.startswith('Heading') and t:
        # Show the repr to see hidden chars
        print(f'  idx={i} [{s}] repr="{repr(t[:60])}"')
