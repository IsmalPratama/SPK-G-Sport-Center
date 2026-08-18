import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

def replace_in_runs(para, old, new):
    for run in para.runs:
        if old in run.text:
            run.text = run.text.replace(old, new, 1)
            return True
    return False

total = 0
# Fix multi-number brackets
for p in doc.paragraphs:
    t = p.text
    for match in list(re.finditer(r'\[(\d+(?:\s*,\s*\d+)+)\s*\]', t)):
        old = match.group(0)
        nums = [n.strip() for n in match.group(1).split(',')]
        new = f'[{nums[0]}]'
        if replace_in_runs(p, old, new):
            total += 1
            if total <= 20:
                print(f'  {old} -> {new}: "...{t[max(0,match.start()-15):match.end()+5]}..."')

print(f'Fixed {total} multi-number brackets')

# Fix adjacent citations in same sentence
adj_fixed = 0
for p in doc.paragraphs:
    t = p.text
    for match in list(re.finditer(r'(\[\d+\])\s*(\[\d+\])', t)):
        first = match.group(1)
        second = match.group(2)
        pos = t.index(first)
        sentence_end = t.find('.', pos)
        if sentence_end == -1 or sentence_end > t.index(second, pos + len(first)):
            # Same sentence - remove second
            if replace_in_runs(p, second, ''):
                adj_fixed += 1
                if adj_fixed <= 20:
                    print(f'  Removed {second} from same sentence as {first}')

print(f'Removed {adj_fixed} adjacent cites (same sentence)')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')
print('Saved!')
