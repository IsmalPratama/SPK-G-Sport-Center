import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Fix the intro paragraph - remove reference to "Tabel 2.1"
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if t.startswith('Penelitian terkait bertujuan'):
        print(f'BEFORE: {t}')
        # Fix the text by replacing runs
        new_text = t.replace('Tabel 2.1 menyajikan ringkasan penelitian terkait yang menjadi acuan dalam penelitian ini.',
                            'Berikut adalah uraian dari masing-masing penelitian terkait yang menjadi acuan dalam penelitian ini.')
        # Only modify if the text actually changed
        if t != new_text:
            if p.runs:
                p.runs[0].text = new_text
                for r in p.runs[1:]:
                    r.text = ''
            print(f'AFTER:  {new_text}')
        else:
            print('Text unchanged (no Tabel 2.1 reference found)')
        break

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
