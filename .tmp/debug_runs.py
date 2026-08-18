import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

# Check P225 (has [1, 2])
p = doc.paragraphs[225]
print(f'P225 text: "{p.text}"')
print('Runs:')
for i, r in enumerate(p.runs):
    print(f'  Run[{i}]: "{r.text}"')

# Check P283 (has [2][3])
p = doc.paragraphs[283]
print(f'\nP283 text: "{p.text[:100]}"')
print('Runs:')
for i, r in enumerate(p.runs):
    print(f'  Run[{i}]: "{r.text[:80]}"')
