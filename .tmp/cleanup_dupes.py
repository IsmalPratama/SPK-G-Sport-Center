import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Find paragraphs to remove
targets_text = [
    'Metodologi yang digunakan dalam penelitian ini dirancang secara sistematis untuk',
    'Rancangan desain antarmuka bertujuan untuk memberikan gambaran visual mengenai t',
]

removed = 0
for i in range(len(doc.paragraphs) - 1, -1, -1):  # iterate backwards for safe removal
    p = doc.paragraphs[i]
    t = p.text.strip()
    
    for target in targets_text:
        if t.startswith(target):
            # Check if this is the misplaced one (first occurrence = wrong, second = correct)
            # Strategy: check the previous paragraph
            if i > 0:
                prev = doc.paragraphs[i-1]
                # Check if prev is NOT the correct parent heading for this content
                # For "Metodologi yang digunakan...", correct parent is "3.1 Metodologi"
                # For "Rancangan desain antarmuka...", correct parent is "3.7 Rancangan Desain Antarmuka"
                is_misplaced = False
                if prev.style.name.startswith('Heading'):
                    # If prev is a heading but not the right one → misplaced
                    if '3.1 Metodologi' in prev.text and 'Metodologi yang digunakan' in t:
                        is_misplaced = False  # correct parent
                    elif '3.7' in prev.text and 'Rancangan desain antarmuka' in t:
                        is_misplaced = False  # correct parent
                    else:
                        is_misplaced = True  # wrong parent heading
                else:
                    is_misplaced = True  # no parent heading
                
                if is_misplaced:
                    # Check if there's another copy later (the correct one)
                    has_another = False
                    for j in range(i+1, len(doc.paragraphs)):
                        if doc.paragraphs[j].text.strip().startswith(target):
                            has_another = True
                            break
                    if has_another:
                        p._element.getparent().remove(p._element)
                        removed += 1
                        print(f'Removed index {i}: "{target[:50]}..."')

print(f'\nTotal removed: {removed}')
doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
