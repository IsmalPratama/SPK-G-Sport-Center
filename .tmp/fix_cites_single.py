import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Find Bab 4 range
bab4_start = None
bab4_end = None
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if 'BAB IV' in t and s == 'Heading 1':
        bab4_start = i
    if 'BAB V' in t and s == 'Heading 1':
        bab4_end = i
        break

# Strategy: Replace each multi-number citation with a single one.
# For citations in the middle of text (not at end), replace with single.
# For multiple citations at end of paragraph, distribute across sentences.

def split_into_sentences(text):
    """Split text into sentences"""
    # Simple sentence splitting
    sentences = re.split(r'(?<=[.!?])\s+', text)
    return sentences

def add_cite_after_sentence(paragraph, sentence_end_pos, cite_text):
    """Insert citation after a sentence ending at the given position"""
    # Find the run that contains this position
    char_count = 0
    for run_idx, run in enumerate(paragraph.runs):
        run_text = run.text or ''
        run_len = len(run_text)
        if char_count + run_len >= sentence_end_pos:
            local_pos = sentence_end_pos - char_count
            # Split the run at this position
            before = run_text[:local_pos]
            after = run_text[local_pos:]
            
            # Create citation run
            r = OxmlElement('w:r')
            rPr = OxmlElement('w:rPr')
            r.append(rPr)
            t = OxmlElement('w:t')
            t.set(qn('xml:space'), 'preserve')
            t.text = cite_text
            r.append(t)
            
            # Get the run element
            run_elem = run._element
            # Find the text element in the run
            for child in list(run_elem):
                if child.tag == qn('w:t'):
                    child.text = before
                    break
            
            # Insert citation after this run
            run_elem.addnext(r)
            
            # If there's text after, add it as a new run
            if after:
                new_r = OxmlElement('w:r')
                new_t = OxmlElement('w:t')
                new_t.set(qn('xml:space'), 'preserve')
                new_t.text = after
                new_r.append(new_t)
                # Insert after the citation
                r.addnext(new_r)
            
            return True
        char_count += run_len
    return False

# For each paragraph in Bab 4, check and fix citations
fixes = 0
for i in range(bab4_start or 0, bab4_end or len(doc.paragraphs)):
    p = doc.paragraphs[i]
    t = p.text.strip()
    if not t:
        continue
    
    # Find all citation groups
    cites = list(re.finditer(r'\[(\d+(?:,\s*\d+)*)\]', t))
    
    if not cites:
        continue
    
    # Check if any has multiple numbers
    has_multi = any(',' in c.group(1) for c in cites)
    if not has_multi:
        continue
    
    # Get the full text for sentence analysis
    full_text = t
    
    # Track replacements: position -> (old, new)
    replacements = []
    
    for match in cites:
        nums = [n.strip() for n in match.group(1).split(',')]
        if len(nums) > 1:
            # This is a multi-citation
            # Replace with just the first number
            old = match.group(0)
            new_cite = f'[{nums[0]}]'
            replacements.append((match.start(), match.end(), old, new_cite))
    
    # Apply replacements (in reverse order to preserve positions)
    for start, end, old, new in reversed(replacements):
        # Find the last run and modify its text
        for run in reversed(p.runs):
            if old in run.text:
                run.text = run.text.replace(old, new, 1)
                fixes += 1
                print(f'  P{i}: {old} → {new} in "...{full_text[max(0,end-30):end+10]}"')
                break

print(f'\nFixed {fixes} multi-citations')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
