import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
import re

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

sections = {
    '3.1 Deskripsi Solusi': [],
    '3.2 Metodologi Pelaksanaan Tugas Akhir': [],
    '3.3.6 Rancangan Desain Antarmuka': [],
    '3.3.7 Rancangan Pengujian': [],
    '3.3.8 Perhitungan Manual AHP (Berdasarkan Excel)': [],
    '3.3.10 Rancangan Logika Sistem': [],
}

def get_section_text(doc, section_name):
    """Extract paragraphs under a given heading"""
    results = []
    in_section = False
    section_depth = None
    
    for p in doc.paragraphs:
        t = p.text.strip()
        s = p.style.name
        
        if s.startswith('Heading'):
            if section_name in t:
                in_section = True
                section_depth = s
                continue
            elif in_section:
                # Check if we've reached a heading of same or higher level
                if s <= section_depth:
                    break
        
        if in_section and t and s == 'Normal':
            results.append(t)
    
    return results

for sec_name in sections:
    paras = get_section_text(doc, sec_name)
    sections[sec_name] = paras
    print(f'\n{"="*60}')
    print(f'=== {sec_name} ({len(paras)} paragraphs) ===')
    print(f'{"="*60}')
    for i, pt in enumerate(paras):
        cites = re.findall(r'\[\d+\]', pt)
        cite_str = f" [{', '.join(cites)}]" if cites else ""
        print(f'  P{i}:{cite_str} {pt[:120]}')
