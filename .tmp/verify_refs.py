import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
in_ref = False
count = 0
has_doi = 0
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 1' and 'Pustaka' in t:
        in_ref = True
        continue
    if in_ref and s == 'Heading 1':
        break
    if in_ref and t:
        count += 1
        doi_tag = "doi: " in t or "doi.org" in t
        if doi_tag:
            has_doi += 1
        short = t[:100].replace('\n',' ')
        print(f"{count}. DOI={'Y' if doi_tag else ' '} | {short}")
print(f"\nTotal: {count} references, {has_doi} with DOI")
