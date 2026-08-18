import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

# Find ALL multi-citations and adjacent citations in the entire document
multi_cites = []
in_bab = False
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    
    # Find multiple numbers in one bracket: [1,2,3] or [1, 2, 3]
    multi = re.findall(r'\[(\d+(?:\s*,\s*\d+)+\s*)\]', t)
    if multi:
        multi_cites.append((i, 'multi-in-bracket', multi, t[:100]))
    
    # Find adjacent brackets: [1][2] or [1] [2]
    adj = re.findall(r'\[(\d+)\]\s*\[(\d+)\]', t)
    if adj:
        multi_cites.append((i, 'adjacent', adj, t[:100]))
    
    # Find space-separated brackets: [1, 2, 3]
    spaced = re.findall(r'\[\d+(?:,\s*\d+)+\]', t)
    if spaced:
        if (i, 'spaced', spaced, t[:100]) not in multi_cites:
            multi_cites.append((i, 'spaced', spaced, t[:100]))

print(f'Found {len(multi_cites)} paragraphs with multi-citations:')
for idx, typ, data, preview in multi_cites:
    print(f'  P{idx} [{typ}]: {data}')
    print(f'    "{preview}"')
