import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

# Count all remaining multi-citations
multi = 0
adj = 0
for p in doc.paragraphs:
    t = p.text
    for m in re.finditer(r'\[(\d+(?:\s*,\s*\d+)+)\]', t):
        multi += 1
        if multi <= 5:
            print(f'  MULTI: {m.group(0)} P{hash(p)%10000}: "...{t[max(0,m.start()-20):m.end()+20]}..."')
    for m in re.finditer(r'\[\d+\]\s*\[\d+\]', t):
        adj += 1
        if adj <= 5:
            print(f'  ADJ: {m.group(0)} P{hash(p)%10000}: "...{t[max(0,m.start()-20):m.end()+20]}..."')

print(f'\nRemaining multi-brackets: {multi}')
print(f'Remaining adjacent brackets: {adj}')
