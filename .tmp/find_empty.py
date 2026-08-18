import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

current_h1 = ''
current_h2 = ''

for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    
    if s == 'Heading 1':
        current_h1 = t
        current_h2 = ''
    elif s == 'Heading 2':
        current_h2 = t
    elif s == 'Heading 3':
        current_h2 = t
    
    if s.startswith('Heading'):
        if not t:
            print(f'! EMPTY HEADING at idx {i}')
        continue
    
    if not t and s == 'Normal':
        # Check if this empty para follows a heading (right after)
        if i > 0:
            prev_s = doc.paragraphs[i-1].style.name
            prev_t = doc.paragraphs[i-1].text.strip()
            if prev_s.startswith('Heading'):
                # Check if there's any content after this empty before next heading
                has_content = False
                for j in range(i+1, min(i+15, len(doc.paragraphs))):
                    next_p = doc.paragraphs[j]
                    if next_p.style.name.startswith('Heading'):
                        break
                    if next_p.text.strip():
                        has_content = True
                        break
                if not has_content:
                    print(f'! EMPTY SECTION after "{prev_t}" [{current_h1}]')
