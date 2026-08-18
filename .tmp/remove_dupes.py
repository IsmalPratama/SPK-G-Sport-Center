import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Find and remove both duplicates

# 1. "Metodologi yang digunakan..." - wrong copy after BAB III
target1 = 'Metodologi yang digunakan dalam penelitian ini dirancang secara sistematis'
# 2. "Rancangan desain antarmuka..." - wrong copy between 3.6 and 3.7
target2 = 'Rancangan desain antarmuka bertujuan untuk memberikan gambaran visual'

removed = 0
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    
    if t == target1 and i > 0:
        # Check if it's after BAB III heading (not after 3.1 heading)
        prev = doc.paragraphs[i-1]
        if 'BAB III' in prev.text and prev.style.name == 'Heading 1':
            p._element.getparent().remove(p._element)
            removed += 1
            print(f'Removed duplicate #1 at index {i}')
    
    if t == target2:
        # Check if prev is empty normal (not heading) → misplaced
        prev = doc.paragraphs[i-1]
        if not prev.text.strip() and prev.style.name == 'Normal':
            p._element.getparent().remove(p._element)
            removed += 1
            print(f'Removed duplicate #2 at index {i}')

print(f'\nRemoved {removed} duplicates')
doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
