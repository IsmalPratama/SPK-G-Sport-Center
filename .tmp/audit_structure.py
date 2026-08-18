import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Show full structure with content length for each heading + its paragraphs
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    
    if s.startswith('Heading'):
        # Count content paragraphs until next heading
        content_count = 0
        total_chars = 0
        for j in range(i+1, len(doc.paragraphs)):
            n = doc.paragraphs[j]
            if n.style.name.startswith('Heading'):
                break
            if n.text.strip():
                content_count += 1
                total_chars += len(n.text.strip())
        
        status = ''
        if content_count == 0:
            status = ' <<< EMPTY SECTION'
        elif content_count == 1 and total_chars < 50:
            status = ' <<< VERY SHORT'
        
        print(f'{i:4d} [{s[-1]}] {t[:70]:70s} | {content_count:2d} para, {total_chars:4d} chars{status}')
