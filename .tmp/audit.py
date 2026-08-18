import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
body = doc.element.body
elements = list(body)

# Walk body, print images and tables with surrounding context
print("=" * 100)
print("AUDIT GAMBAR & TABEL: context sebelum/sesudah")
print("=" * 100)

# Track image captions: find paragraphs containing 'Gambar'
gambar_captions = []
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if p.style.name == 'Caption' and 'Gambar' in t:
        gambar_captions.append((i, t))
    elif p.style.name == 'Caption' and 'Tabel' in t:
        gambar_captions.append((i, t))

# Print all captions with 2 paragraphs before
for idx, cap in gambar_captions:
    print(f'\n--- Caption idx={idx}: "{cap}"')
    # find body element index
    print(f'    [context]')

# More detailed: walk body elements to map order of images/tables/captions/text
print("\n" + "=" * 100)
print("DETAILED BODY WALK")
print("=" * 100)

for k, el in enumerate(elements):
    tag = el.tag.split('}')[1] if '}' in el.tag else el.tag
    if tag == 'p':
        texts = el.findall('.//w:t', ns)
        txt = ''.join(t.text or '' for t in texts).strip()
        if txt:
            print(f'  [{k}] P: {txt[:110]}')
    elif tag == 'tbl':
        texts = el.findall('.//w:t', ns)
        txt = ''.join(t.text or '' for t in texts[:4])[:80]
        print(f'  [{k}] === TABLE ===: {txt}')
