import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

orig = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center - Copy.docx')
edited = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

def get_section_text(doc, heading_name):
    texts = []
    in_sec = False
    for p in doc.paragraphs:
        t = p.text.strip()
        s = p.style.name
        if s == 'Heading 1' and heading_name in t:
            in_sec = True
            continue
        if in_sec:
            if s == 'Heading 1':
                break
            if t:
                texts.append(t)
    return texts

# Compare PENDAHULUAN
orig_p = get_section_text(orig, 'PENDAHULUAN')
edit_p = get_section_text(edited, 'PENDAHULUAN')

print(f"=== PENDAHULUAN: Original={len(orig_p)}, Edited={len(edit_p)} ===")

# Find missing paragraphs
missing = []
for i, ot in enumerate(orig_p):
    found = False
    for et in edit_p:
        # Compare first 50 chars
        if ot[:50] == et[:50]:
            found = True
            break
    if not found:
        missing.append((i, ot[:80]))

if missing:
    print(f"\n{len(missing)} paragraphs MISSING from edited version:")
    for idx, txt in missing:
        print(f"  Para {idx}: {txt}...")
else:
    print("All original PENDAHULUAN paragraphs found in edited version!")

# Compare TINJAUAN PUSTAKA
orig_t = get_section_text(orig, 'TINJAUAN PUSTAKA')
edit_t = get_section_text(edited, 'TINJAUAN PUSTAKA')

print(f"\n=== TINJAUAN PUSTAKA: Original={len(orig_t)}, Edited={len(edit_t)} ===")

missing_t = []
for i, ot in enumerate(orig_t):
    found = False
    for et in edit_t:
        if ot[:50] == et[:50]:
            found = True
            break
    if not found:
        missing_t.append((i, ot[:80]))

if missing_t:
    print(f"{len(missing_t)} paragraphs MISSING from edited version:")
    for idx, txt in missing_t:
        print(f"  Para {idx}: {txt}...")
else:
    print("All original TINJAUAN PUSTAKA paragraphs found in edited version!")

# Compare METODOLOGI (original) vs METODOLOGI PENELITIAN (edited)
orig_m = get_section_text(orig, 'METODOLOGI')
edit_m = get_section_text(edited, 'METODOLOGI PENELITIAN')

print(f"\n=== METODOLOGI: Original={len(orig_m)}, Edited={len(edit_m)} ===")

missing_m = []
for i, ot in enumerate(orig_m):
    found = False
    for et in edit_m:
        if len(ot) > 30 and len(et) > 30 and ot[:50] == et[:50]:
            found = True
            break
    if not found and len(ot) > 20:
        missing_m.append((i, ot[:80]))

if missing_m:
    print(f"{len(missing_m)} paragraphs MISSING from edited:")
    for idx, txt in missing_m:
        print(f"  Para {idx}: {txt}...")
else:
    print("All original METODOLOGI paragraphs found in edited version!")
