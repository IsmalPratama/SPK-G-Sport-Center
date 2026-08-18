import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

multi = 0
single = 0
none = 0
in_ref = False
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 1' and 'Pustaka' in t:
        break
    if s.startswith('Heading'):
        continue
    matches = list(re.finditer(r'\[\d+(?:[,\s]*\d+)*\]', t))
    if len(matches) > 1:
        multi += 1
        print(f"MULTI ({len(matches)}): ...{t[-100:]}")
    elif len(matches) == 1:
        single += 1
    elif t and len(t) > 50:
        none += 1

print(f"\nParagraphs: {single} with 1 citation, {multi} with multiple, {none} uncited")
