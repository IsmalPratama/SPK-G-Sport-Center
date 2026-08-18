import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

def replace_in_runs(para, old, new):
    for run in para.runs:
        if old in run.text:
            run.text = run.text.replace(old, new, 1)
            return True
    return False

# Test on P225
p225 = doc.paragraphs[225]
t = p225.text
matches = list(re.finditer(r'\[(\d+(?:\s*,\s*\d+)+\s*)\]', t))
print(f'P225 text: "{t}"')
print(f'Matches: {[(m.group(0), m.group(1)) for m in matches]}')
if matches:
    m = matches[0]
    old = m.group(0)
    nums = [n.strip() for n in m.group(1).split(',')]
    new = f'[{nums[0]}]'
    print(f'old="{old}", new="{new}"')
    print(f"old in p225.runs[0].text: {old in p225.runs[0].text}")
    result = replace_in_runs(p225, old, new)
    print(f'replace_in_runs returned: {result}')
    print(f'After: p225.runs[0].text = "{p225.runs[0].text}"')

print()

# Test on P283 (adjacent)
p283 = doc.paragraphs[283]
t2 = p283.text[:100]
print(f'P283 text: "{t2}"')
adj = list(re.finditer(r'(\[\d+\])\s*(\[\d+\])', t2[:100]))
print(f'Adjacent matches: {[(m.group(1), m.group(2)) for m in adj]}')
if adj:
    m = adj[0]
    first = m.group(1)
    second = m.group(2)
    print(f'first="{first}", second="{second}"')
    # Check second is in same sentence
    pos = t2.index(first)
    sentence_end = t2.find('.', pos)
    print(f'pos={pos}, sentence_end={sentence_end}')
    if sentence_end == -1 or sentence_end > t2.index(second, pos + len(first)):
        print(f'Second in same sentence')
        result2 = replace_in_runs(p283, second, '')
        print(f'Removed {second}: {result2}')
        print(f'After: "{p283.text[:100]}"')
