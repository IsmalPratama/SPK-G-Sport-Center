import zipfile
from lxml import etree

current_path = r"C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx"

with zipfile.ZipFile(current_path, 'r') as z:
    xml = z.read('word/document.xml')
    root = etree.fromstring(xml)

body = root.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}body')

# Find paras around caption "Gambar 3. 1" and check for drawings
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
      'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}

for i, para in enumerate(body):
    text = ''.join(para.itertext()).strip()
    has_drawing = len(para.findall('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}drawing')) > 0
    
    if 'Gambar 3. 1' in text or 'Flowchart' in text or 'Gambar 3. 2' in text or 'Arsitektur' in text:
        # Check previous sibling for drawing
        prev = para.getprevious()
        prev_has_drawing = False
        prev_rid = None
        if prev is not None:
            prev_has_drawing = len(prev.findall('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}drawing')) > 0
            for blip in prev.findall('.//{http://schemas.openxmlformats.org/drawingml/2006/main}blip'):
                prev_rid = blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
        
        print(f'  para#{i}: text="{text[:50]}" drawing={has_drawing}')
        if prev is not None:
            prev_text = ''.join(prev.itertext()).strip()
            print(f'    prev para#{i-1}: text="{prev_text[:50]}" drawing={prev_has_drawing} rid={prev_rid}')
        else:
            print(f'    No previous sibling')
