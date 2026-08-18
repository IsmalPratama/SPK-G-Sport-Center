import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

in_ref = False
cites = set()
total_occ = 0
for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 1' and 'Pustaka' in t:
        in_ref = True
        continue
    if in_ref:
        continue
    
    # Match [1], [5, 24], [1, 2, 3] etc
    for match in re.finditer(r'\[(\d+(?:[,]\s*\d+)*)\]', t):
        nums_str = match.group(1)
        nums = re.findall(r'\d+', nums_str)
        for n_str in nums:
            n = int(n_str)
            if 1 <= n <= 30:
                if n not in cites:
                    cites.add(n)
                total_occ += 1

print(f"Unique citations in body: {sorted(cites)}")
print(f"Count: {len(cites)}/30")
print(f"Total citation occurrences: {total_occ}")
missing = [i for i in range(1, 31) if i not in cites]
if missing:
    print(f"Not cited in body: {missing}")
else:
    print("ALL 30 references cited in body text!")
