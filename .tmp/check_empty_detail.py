import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Check the empty heading 1 at index 87
p = doc.paragraphs[87]
print(f'Index 87: style="{p.style.name}", text="{p.text}"')

# Check what's around 395 (4.2 Pengujian)
for i in range(393, 404):
    p = doc.paragraphs[i]
    t = p.text.strip()
    s = p.style.name
    print(f'{i:4d} [{s:15s}] {t[:80] or "(empty)"}')
