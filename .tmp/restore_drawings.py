import zipfile
import shutil
import os
from lxml import etree
import re
from tempfile import NamedTemporaryFile

current_path = r"C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx"
temp_path = current_path.replace('.docx', '_backup_' + str(int(__import__('time').time())) + '.docx')

# Backup
shutil.copy2(current_path, temp_path)
print(f"Backup saved: {os.path.basename(temp_path)}")

# Orphaned rIds for the 6 missing images
# I need to figure out which orphaned rIds correspond to which gambar
# Based on the logical order in the document:
# Gambar 3.1 (flowchart) - first image in Bab 3 after restructuring
# Gambar 3.2 (arsitektur) - in Arsitektur Sistem  
# Gambar 3.3 (ERD) - in Perancangan ERD
# Gambar 3.4 (Use Case) - in Use Case Diagram
# Gambar 3.5 (Sequence) - in Sequence Diagram
# Gambar 3.8 (Activity) - in Activity Diagram

# The orphaned rIds in order (by rId number):
# rId26 (image15), rId27 (image16), rId28 (image17), rId29 (image18),
# rId30 (image19), rId31 (image20), rId32 (image21), rId33 (image22),
# rId34 (image23), rId35 (image24)

# I'll use the first 6 for the 6 missing images
gambar_to_rid = {
    'Gambar 3. 1': 'rId26',
    'Gambar 3. 2': 'rId27',
    'Gambar 3. 3': 'rId28',
    'Gambar 3. 4': 'rId29',
    'Gambar 3. 5': 'rId30',
    'Gambar 3. 8': 'rId31',
}

# Read the current zip
with zipfile.ZipFile(current_path, 'r') as z:
    xml = z.read('word/document.xml')
    root = etree.fromstring(xml)

# Namespace map
NS = {
    'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
    'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
    'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
    'pic': 'http://schemas.openxmlformats.org/drawingml/2006/picture',
    'wp14': 'http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing',
}

# Find template drawing para (use one with a known rId that's still used)
template_para = None
for para in root.findall('.//w:p', NS):
    for blip in para.findall('.//a:blip', NS):
        rid = blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
        if rid and rid.startswith('rId') and para.find('.//w:drawing', NS) is not None:
            template_para = etree.tostring(para)
            template_rid = rid
            break
    if template_para:
        break

if not template_para:
    print("ERROR: Could not find template")
    exit(1)

print(f"Template rid={template_rid}, para length={len(template_para)}")

# For each missing gambar, create a drawing paragraph and insert before caption
body = root.find('.//w:body', NS)

# Find all caption paragraphs and insert a drawing before each missing one
body_elements = list(body)
insertions = []

for i, elem in enumerate(body_elements):
    tag = elem.tag.split('}')[1] if '}' in elem.tag else elem.tag
    if tag != 'p':
        continue
    
    # Check if this is a caption paragraph for a missing gambar
    text = ''.join(elem.itertext()).strip()
    for gambar_num, orphan_rid in gambar_to_rid.items():
        if text.startswith(gambar_num):
            # Create a new drawing para with the orphaned rId
            new_para_xml = template_para.replace(template_rid.encode(), orphan_rid.encode())
            new_para = etree.fromstring(new_para_xml)
            insertions.append((i, new_para, gambar_num, orphan_rid))
            break

print(f"Found {len(insertions)} caption positions to insert drawings")

# Insert drawings in reverse order (to preserve indices)
for idx, new_para, gambar_num, orphan_rid in reversed(insertions):
    # Insert new_para before the caption element
    caption_elem = body_elements[idx]
    caption_elem.addprevious(new_para)
    print(f"  Inserted drawing for {gambar_num} with {orphan_rid}")

# Save the modified XML back to the zip
# First write to a temp file, then replace the original
from io import BytesIO

# Write modified XML
modified_xml = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)

# Now modify the zip
import tempfile
tmpfd, tmppath = tempfile.mkstemp(suffix='.docx')
os.close(tmpfd)

# Copy all files from original zip, replacing the document.xml
with zipfile.ZipFile(current_path, 'r') as zin:
    with zipfile.ZipFile(tmppath, 'w', zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == 'word/document.xml':
                zout.writestr(item, modified_xml)
            else:
                zout.writestr(item, data)

# Replace original with modified
os.replace(tmppath, current_path)

print(f"\nDone! {len(insertions)} image drawings restored.")
print("Open document to verify. Missing images should now appear.")
