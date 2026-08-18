import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Find Bab 4 range
bab4_start = None
bab4_end = None
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if 'BAB IV' in t and s == 'Heading 1':
        bab4_start = i
    if 'BAB V' in t and s == 'Heading 1':
        bab4_end = i
        break

# Show Bab 4 structure with headings
print('=== Bab 4 Structure ===')
for i in range(bab4_start or 0, (bab4_end or len(doc.paragraphs))):
    p = doc.paragraphs[i]
    t = p.text.strip()
    s = p.style.name
    if s.startswith('Heading') or 'Heading' in s:
        print(f'  H{i}: [{s}] {t}')
    elif t and not t.startswith(('[GAMBAR:', 'Cafe |', 'GRO/|', 'Billiard |', 'Sports |', 'Security |', 'Housekeeping |', 'Maintenance |', 'SPV ')):
        print(f'  P{i}: "{t[:100]}..."')
    elif t.startswith('Cafe |') or t.startswith('GRO/') or t.startswith('Billiard') or t.startswith('Sports |') or t.startswith('Security') or t.startswith('Housekeeping') or t.startswith('Maintenance') or t.startswith('SPV '):
        pass  # skip data rows
