import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

orig = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center - Copy.docx')
edited = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Extract text from original document by sections
def extract_sections(doc):
    sections = {}
    current = None
    for p in doc.paragraphs:
        t = p.text.strip()
        s = p.style.name
        if s == 'Heading 1':
            current = t[:30]
            sections[current] = []
        if current and t and not s.startswith('Heading'):
            sections.setdefault(current, []).append(t)
    return sections

orig_sections = extract_sections(orig)
edit_sections = extract_sections(edited)

# Compare original PENDAHULUAN content with edited BAB I
print("=== ORIGINAL ABSTRAK ===")
for t in orig_sections.get('ABSTRAK', []):
    print(f'  {t[:120]}')

print("\n=== EDITED ABSTRAK ===")
for t in edit_sections.get('ABSTRAK', []):
    print(f'  {t[:120]}')

print(f"\n=== ORIGINAL PENDAHULUAN: {len(orig_sections.get('PENDAHULUAN', []))} paragraphs ===")
for t in orig_sections.get('PENDAHULUAN', []):
    print(f'  {t[:120]}')

print(f"\n=== EDITED BAB I: {len(edit_sections.get('BAB I PENDAHULUAN', []))} paragraphs ===")
for t in edit_sections.get('BAB I PENDAHULUAN', []):
    print(f'  {t[:120]}')
