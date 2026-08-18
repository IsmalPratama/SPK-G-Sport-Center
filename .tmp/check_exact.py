import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Check exact text of target paragraphs
for i in [209, 261, 211, 264]:
    print(f'{i}: repr="{repr(doc.paragraphs[i].text.strip()[:80])}"')
