import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from lxml import etree
import zipfile, shutil, tempfile, os

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

def find_heading(doc, text, style):
    for p in doc.paragraphs:
        if text in p.text.strip() and p.style.name == style:
            return p._element
    return None

def insert_para(doc, ref_elem, text, style_name=None):
    """Insert paragraph after ref_elem"""
    new_p = OxmlElement('w:p')
    if style_name:
        pPr = OxmlElement('w:pPr')
        pStyle = OxmlElement('w:pStyle')
        pStyle.set(qn('w:val'), style_name)
        pPr.append(pStyle)
        new_p.append(pPr)
    new_r = OxmlElement('w:r')
    new_t = OxmlElement('w:t')
    new_t.set(qn('xml:space'), 'preserve')
    new_t.text = text
    new_r.append(new_t)
    new_p.append(new_r)
    ref_elem.addnext(new_p)

# ============================
# Step 1: Insert missing image drawing paragraphs from zip
# ============================
current_path = r"C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx"
temp_path = current_path.replace('.docx', '_temp.docx')

# Map orphaned rIds to their target sections
# Based on the structure, these are the likely mappings:
orphaned_rIds = ['rId26', 'rId27', 'rId28', 'rId29', 'rId30', 'rId31', 'rId32', 'rId33', 'rId34', 'rId35']
orphaned_targets = ['media/image15.png', 'media/image16.png', 'media/image17.png', 
                    'media/image18.png', 'media/image19.png', 'media/image20.png',
                    'media/image21.png', 'media/image22.png', 'media/image23.png', 'media/image24.png']

# Get a sample drawing paragraph XML
with zipfile.ZipFile(current_path, 'r') as z:
    xml = z.read('word/document.xml')
    root = etree.fromstring(xml)
    
    # Find a drawing paragraph with a USED rId (e.g., rId8 which is confirmed used)
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
          'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
          'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
    
    template_para_xml = None
    template_rid = None
    for para in root.findall('.//w:p', ns):
        for blip in para.findall('.//a:blip', ns):
            rid = blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
            if rid == 'rId8':  # This is still used
                template_para_xml = etree.tostring(para)
                template_rid = rid
                break
        if template_para_xml:
            break
    
    if template_para_xml:
        print(f'Found template para with rId={template_rid}')
    else:
        print('ERROR: Could not find template drawing para')

# For now, skip the complex drawing restoration
# Just insert caption paragraphs

# Step 2: Insert caption paragraphs at correct positions
# Gambar 3.1 -> after heading 3.2 Metodologi Pelaksanaan Tugas Akhir
# Gambar 3.2 -> after heading 3.3.1 Arsitektur Sistem
# Gambar 3.3 -> after heading 3.3.2 Perancangan ERD
# Gambar 3.4 -> after heading 3.3.3 Perancangan Use Case
# Gambar 3.5 -> after heading 3.3.4 Perancangan Sequence
# Gambar 3.8 -> after heading 3.3.5 Perancangan Activity

captions_to_add = [
    ("3.2 Metodologi Pelaksanaan Tugas Akhir", "Heading 2", "Gambar 3. 1 Flowchart Tahapan Penelitian"),
    ("3.3.1 Arsitektur Sistem", "Heading 3", "Gambar 3. 2 Arsitektur Sistem 3 Layer"),
    ("3.3.2 Perancangan Entity Relationship Diagram (ERD)", "Heading 3", "Gambar 3. 3 Entity Relationship Diagram (ERD)"),
    ("3.3.3 Perancangan Use Case Diagram", "Heading 3", "Gambar 3. 4 Use Case Diagram"),
    ("3.3.4 Perancangan Sequence Diagram", "Heading 3", "Gambar 3. 5 Sequence Diagram Proses Login"),
    ("3.3.5 Perancangan Activity Diagram", "Heading 3", "Gambar 3. 8 Activity Diagram Login"),
]

for heading_text, h_style, caption_text in captions_to_add:
    h_elem = find_heading(doc, heading_text, h_style)
    if h_elem:
        # Find last child element after heading before next heading
        insert_para(doc, h_elem, caption_text, 'Caption')
        print(f'  Restored caption: {caption_text}')
    else:
        print(f'  NOT FOUND: {heading_text}')

doc.save(current_path)
print('\nDone! Captions restored. Images need manual re-insertion.')
print(f'\nMissing images (re-insert from source):')
for _, _, cap in captions_to_add:
    print(f'  {cap}')
print(f'\nOrphaned images in zip ready for reuse:')
for rid, target in zip(orphaned_rIds, orphaned_targets):
    print(f'  {rid} -> {target}')
