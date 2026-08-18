import zipfile
from lxml import etree

current_path = r"C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx"

with zipfile.ZipFile(current_path) as cz:
    # Check relationships
    rels_xml = cz.read("word/_rels/document.xml.rels")
    rels_root = etree.fromstring(rels_xml)
    
    used_rids = set()
    for rel in rels_root:
        rid = rel.get('Id')
        target = rel.get('Target', '')
        if 'media' in target:
            # Check if this rId is used in the body XML
            print(f"  {rid} -> {target}")
    
    # Now extract all drawing elements from body to see which rIds are used
    xml = cz.read("word/document.xml")
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
          'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
          'a': 'http://schemas.openxmlformats.org/drawingml/2006/main'}
    
    root = etree.fromstring(xml)
    
    # Count all blip elements and their rId usage
    used = set()
    for blip in root.findall('.//{http://schemas.openxmlformats.org/drawingml/2006/main}blip'):
        rid = blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
        if rid:
            used.add(rid)
    
    print(f"\nUsed rIds in body: {used}")
    
    # Find unused rIds (orphaned references from deleted paragraphs)
    all_media_rids = set()
    for rel in rels_root:
        rid = rel.get('Id')
        target = rel.get('Target', '')
        if 'media' in target:
            all_media_rids.add(rid)
    
    orphaned = all_media_rids - used
    print(f"\nOrphaned rIds (from deleted images):")
    for rid in orphaned:
        for rel in rels_root:
            if rel.get('Id') == rid:
                print(f"  {rid} -> {rel.get('Target')}")
