import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from lxml import etree

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Find and remove duplicate/wrong paragraphs
# The target text is the 3.1 intro that was accidentally inserted after BAB III
target_text1 = "Metodologi yang digunakan dalam penelitian ini dirancang secara sistematis"
target_text2 = "Rancangan desain antarmuka bertujuan untuk memberikan gambaran visual"

removed = 0
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    
    # Check for wrong paragraph after BAB III heading
    if t == target_text1:
        # Check what's before this paragraph
        if i > 0:
            prev = doc.paragraphs[i-1]
            if 'BAB III' in prev.text and prev.style.name == 'Heading 1':
                # This paragraph is between BAB III and 3.1 - remove it
                p._element.getparent().remove(p._element)
                removed += 1
                print(f'Removed duplicate at index {i}: "{t[:60]}..."')
                continue
    
    # Check for wrong paragraph between 3.6 and 3.7
    if t.startswith(target_text2):
        if i > 0:
            prev = doc.paragraphs[i-1]
            if prev.style.name.startswith('Heading'):
                # This is right after a heading, which might be wrong
                # Check if there's another copy of this text later under 3.7
                pass
        
        # Check what's after this paragraph
        if i+1 < len(doc.paragraphs):
            after = doc.paragraphs[i+1]
            if 'Activity Diagram' in after.text or 'Gambar' in after.text:
                # This paragraph is between 3.6 sections, not under 3.7
                p._element.getparent().remove(p._element)
                removed += 1
                print(f'Removed misplaced at index {i}: "{t[:60]}..."')
                continue

print(f'\nRemoved {removed} duplicate/misplaced paragraphs')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
