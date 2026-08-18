import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Final verification - all empty sections check
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    
    if s.startswith('Heading') and t:
        content_count = 0
        for j in range(i+1, min(i+20, len(doc.paragraphs))):
            n = doc.paragraphs[j]
            if n.style.name.startswith('Heading'):
                break
            if n.text.strip():
                content_count += 1
        status = ' <<< STILL EMPTY' if content_count == 0 else ''
        if content_count > 0 or 'BAB' in t or status:
            print(f'{i:4d} [{s[-1]}] {t[:65]:65s} | {content_count}{status}')
