import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

# Count paragraphs per section using ALL paragraphs, not just Normal style
in_section = False
current_h = None
para_count = {}
heading_styles = {'Heading 1', 'Heading 2', 'Heading 3', 'Heading 4'}

for p in doc.paragraphs:
    t = p.text.strip()
    s = p.style.name
    
    if s.startswith('Heading'):
        if 'BAB III' in t or 'BAB IV' in t:
            continue
        if 'BAB V' in t:
            break
        current_h = re.sub(r'^[\d.\s]+', '', t).strip()
        para_count[current_h] = 0
    elif t and current_h:
        # Count all non-empty, non-heading paragraphs
        para_count[current_h] = para_count.get(current_h, 0) + 1

print('Sections with < 3 paragraphs:')
thin = []
for h, c in sorted(para_count.items(), key=lambda x: -x[1]):
    if c < 3:
        thin.append((h, c))
        print(f'  [{c} para] {h[:70]}')

print(f'\nTotal sections: {len(para_count)}')
print(f'Adequate (>=3): {sum(1 for c in para_count.values() if c >= 3)}')
print(f'Thin (<3): {len(thin)}')

# Check the thin ones - confirm they're real
if thin:
    print('\nChecking thin sections in document...')
    for h, c in thin:
        for i, p in enumerate(doc.paragraphs):
            t = p.text.strip()
            s = p.style.name
            t_clean = re.sub(r'^[\d.\s]+', '', t).strip()
            if t_clean == h and s.startswith('Heading'):
                actual_paras = 0
                for j in range(i+1, min(i+15, len(doc.paragraphs))):
                    pp = doc.paragraphs[j]
                    tt = pp.text.strip()
                    ss = pp.style.name
                    if ss.startswith('Heading') and tt:
                        break
                    if tt:
                        actual_paras += 1
                        if actual_paras <= 5:
                            print(f'  [{h[:40]}] para#{actual_paras}: "{tt[:80]}"')
                print(f'  => actually {actual_paras} paragraphs after heading')
                break
