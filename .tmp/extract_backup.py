import zipfile
from lxml import etree

backup_path = r"C:\Users\ismal\OneDrive\Documents\Kuliah\TA\Data TA\Laporan Sempro G-Sport Center_UpdateTabel.docx"
current_path = r"C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx"

# Extract backup document structure
with zipfile.ZipFile(backup_path) as bz:
    xml = bz.read("word/document.xml")
    rels_xml = bz.read("word/_rels/document.xml.rels")
    
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
          'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
          'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
          'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
          'pic': 'http://schemas.openxmlformats.org/drawingml/2006/picture'}
    
    root = etree.fromstring(xml)
    body = root.find('.//w:body', ns)
    
    # Get relationships
    rels_root = etree.fromstring(rels_xml)
    rels_map = {}
    for rel in rels_root:
        rid = rel.get('Id')
        target = rel.get('Target')
        if target and 'media' in target:
            rels_map[rid] = target
            print(f"  {rid} -> {target}")
    
    print(f"\nBackup rels: {rels_map}")
    
    # Find all paragraphs with drawings
    for i, para in enumerate(body.findall('.//w:p', ns)):
        text = ''.join(para.itertext()).strip()
        has_drawing = para.findall('.//w:drawing', ns)
        if has_drawing:
            # Find the rId in the drawing
            for anchor in para.findall('.//wp:inline', ns):
                blip = anchor.findall('.//a:blip', ns)
                for b in blip:
                    rid = b.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
                    if rid:
                        print(f"  para#{i}: rid={rid} -> {rels_map.get(rid, 'UNKNOWN')}, text='{text[:80]}'")
            for anchor in para.findall('.//wp:anchor', ns):
                blip = anchor.findall('.//a:blip', ns)
                for b in blip:
                    rid = b.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
                    if rid:
                        print(f"  para#{i}: rid={rid} -> {rels_map.get(rid, 'UNKNOWN')}, text='{text[:80]}'")
