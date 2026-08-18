import zipfile
from lxml import etree

backup_path = r"C:\Users\ismal\OneDrive\Documents\Kuliah\TA\Data TA\Laporan Sempro G-Sport Center_UpdateTabel.docx"

with zipfile.ZipFile(backup_path) as bz:
    xml = bz.read("word/document.xml")
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    root = etree.fromstring(xml)
    
    # Find all captions around images in Bab 3
    paras = root.findall('.//w:p', ns)
    in_bab3 = False
    for i, p in enumerate(paras):
        text = ''.join(p.itertext()).strip()
        styles = p.findall('.//w:pStyle', ns)
        style_val = styles[0].get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}val') if styles else ''
        
        if 'BAB III' in text:
            in_bab3 = True
            continue
        if 'BAB IV' in text:
            break
        if not in_bab3:
            continue
        
        has_drawing = len(p.findall('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}drawing')) > 0
        
        if has_drawing or (text and ('Gambar' in text or 'gambar' in text)):
            print(f'  para#{i} style={style_val}: "{text[:80]}"  [DRAWING={has_drawing}]')
