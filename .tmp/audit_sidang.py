import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

print("=== FULL STRUCTURE AUDIT ===")
heading_stack = []
section_details = []

for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    
    if s == 'Heading 1':
        heading_stack = [(1, t)]
        # Count content + sub-headings
        subs = []
        content = 0
        for j in range(i+1, len(doc.paragraphs)):
            n = doc.paragraphs[j]
            ns = n.style.name
            nt = n.text.strip()
            if ns == 'Heading 1':
                break
            if ns.startswith('Heading'):
                subs.append((j, ns, nt[:50]))
            elif nt:
                content += 1
        section_details.append((i, 1, t, content, len(subs)))
        
    elif s == 'Heading 2':
        content = 0
        for j in range(i+1, len(doc.paragraphs)):
            n = doc.paragraphs[j]
            ns = n.style.name
            nt = n.text.strip()
            if ns in ('Heading 1', 'Heading 2'):
                break
            if ns.startswith('Heading'):
                break
            if nt:
                content += 1
        section_details.append((i, 2, t, content, 0))
        
    elif s == 'Heading 3':
        content = 0
        for j in range(i+1, len(doc.paragraphs)):
            n = doc.paragraphs[j]
            ns = n.style.name
            nt = n.text.strip()
            if ns in ('Heading 1', 'Heading 2', 'Heading 3'):
                break
            if nt:
                content += 1
        section_details.append((i, 3, t, content, 0))

print(f"\n{'Idx':5s} {'Lvl':4s} {'Content':8s} {'Subs':5s} Title")
print('-' * 80)
for idx, lvl, title, content, subs in section_details:
    indent = '  ' * (lvl - 1)
    status = ''
    if content == 0 and lvl > 1:
        status = ' <<< KOSONG'
    elif content < 3 and lvl == 2:
        status = ' <<< MINIM'
    print(f'{idx:5d} {lvl:4d} {content:8d} {subs:5d} {indent}{title[:60]}{status}')

# Count total paragraphs
total_paras = len(doc.paragraphs)
# Count citation occurrences
import re
all_text = ' '.join(p.text for p in doc.paragraphs)
citations = re.findall(r'\[\d+(?:,\s*\d+)*\]', all_text)
unique_refs = set()
for c in citations:
    nums = re.findall(r'\d+', c)
    for n in nums:
        unique_refs.add(int(n))

print(f'\n\n=== STATS ===')
print(f'Total paragraphs: {total_paras}')
print(f'Total citations: {len(citations)}')
print(f'Unique refs cited: {sorted(unique_refs)}')
print(f'Total tables: {len(doc.tables)}')

# Check Daftar Pustaka
in_refs = False
ref_count = 0
for p in doc.paragraphs:
    if 'Daftar Pustaka' in p.text and p.style.name == 'Heading 1':
        in_refs = True
        continue
    if in_refs and p.text.strip():
        ref_count += 1
print(f'Total references: {ref_count}')

# Check for common issues
print(f'\n=== ISSUES ===')
if 1 not in unique_refs:
    print('- [1] not cited!')
if ref_count != len(unique_refs):
    uncited = set(range(1, ref_count+1)) - unique_refs
    if uncited:
        print(f'- Uncited references: {sorted(uncited)}')
