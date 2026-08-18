import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

def replace_in_runs(para, old, new):
    """Replace text in paragraph runs"""
    for run in para.runs:
        if old in run.text:
            run.text = run.text.replace(old, new, 1)
            return True
    return False

def split_adjacent_cites(para):
    """Replace [X][Y] in same sentence with [X]. Rest of sentence [Y]."""
    t = para.text
    # Find pattern: ...sentence...[X][Y]...rest... OR ...sentence...[X]...rest...[Y]...
    # This is too complex. Let me just do simple replacements.
    
    # Pattern 1: [X][Y] -> [X][Y] but separated
    adj_patterns = re.findall(r'(\[\d+\])\s*(\[\d+\])', t)
    for first, second in adj_patterns:
        # Check if both are in the same sentence
        pos = t.index(first)
        # Find sentence boundaries
        sentence_end = t.find('.', pos)
        if sentence_end == -1:
            sentence_end = len(t)
        
        if second in t[pos:sentence_end]:
            # Same sentence - keep only first citation
            replace_in_runs(para, second, '')
            print(f'  Removed {second} (same sentence as {first})')
    return True

def fix_multi_cites_simple(doc):
    """Just replace [1,2] -> [1], [1, 2] -> [1], etc."""
    fixed = 0
    for p in doc.paragraphs:
        t = p.text
        # Find multi-number citations like [1, 2] or [1,2,3] or [1, 2, 3]
        for match in re.finditer(r'\[(\d+(?:\s*,\s*\d+)+\s*)\]', t):
            old = match.group(0)
            nums = [n.strip() for n in match.group(1).split(',')]
            new = f'[{nums[0]}]'
            if replace_in_runs(p, old, new):
                fixed += 1
                t = t.replace(old, new, 1)
                print(f'  Fixed: {old} -> {new} in P{id(p)%1000}')
    return fixed

def fix_adjacent_cites(doc):
    """Handle [X][Y] adjacent in same sentence"""
    fixed = 0
    for p in doc.paragraphs:
        t = p.text
        # Find patterns like "text [X] [Y]" or "text [X][Y]" 
        for match in re.finditer(r'(\[\d+\])\s*(\[\d+\])', t):
            first = match.group(1)
            second = match.group(2)
            # Check if they're in the same sentence
            pos = t.index(first)
            sentence_end = t.find('.', pos)
            if sentence_end == -1 or (sentence_end > t.index(second, pos + len(first))):
                # Same sentence - remove second citation
                full_adj = match.group(0)
                replace_in_runs(p, second, '')
                fixed += 1
                print(f'  Removed adj {second} (same sentence as {first}) in P{id(p)%1000}')
    return fixed

print('=== Fixing multi-number brackets [1, 2] -> [1] ===')
f1 = fix_multi_cites_simple(doc)
print(f'Fixed {f1} multi-number brackets')

print('\n=== Fixing adjacent citations [X][Y] in same sentence ===')
f2 = fix_adjacent_cites(doc)
print(f'Fixed {f2} adjacent citations')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')
print('\nSaved!')
