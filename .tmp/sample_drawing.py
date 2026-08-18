import zipfile
from lxml import etree
import re

current_path = r"C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx"

with zipfile.ZipFile(current_path) as cz:
    xml = cz.read("word/document.xml")
    root = etree.fromstring(xml)
    
    # Find a paragraph with a drawing that is still used (rId13 = image2.png is still used)
    # Extract drawing element and surrounding para structure
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
          'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
          'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
          'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
          'pic': 'http://schemas.openxmlformats.org/drawingml/2006/picture',
          'wp14': 'http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing'}
    
    # Find first drawing in body
    for para in root.findall('.//w:p', ns):
        has_drawing = para.findall('.//w:drawing', ns)
        if has_drawing:
            # Print the full XML
            xml_str = etree.tostring(para, pretty_print=True).decode('utf-8')
            # Get the rId from blip
            for blip in para.findall('.//a:blip', ns):
                rid = blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
            print(f"Sample para (rId={rid}):")
            print(xml_str[:3000])
            print("...")
            print(f"Total length: {len(xml_str)} chars")
            break
