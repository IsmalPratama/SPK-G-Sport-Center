import sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.shared import Cm
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

in_section = False
img_count = 0

for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if 'Rancangan Desain Antarmuka' in t:
        in_section = True
    if in_section and s == 'Heading 1':
        break
    if not in_section:
        continue
    
    # Check if this paragraph contains images in runs
    has_drawing = False
    for run in p.runs:
        for drawing in run._element.findall(qn('w:drawing')):
            has_drawing = True
            break
        if has_drawing:
            break
    
    if has_drawing:
        # Get caption from next paragraph
        next_para = doc.paragraphs[i+1] if i+1 < len(doc.paragraphs) else None
        caption = next_para.text.strip() if next_para else ''
        
        img_file = None
        if 'Login' in caption:
            img_file = 'wireframe_login.png'
        elif 'Dashboard' in caption:
            img_file = 'wireframe_dashboard.png'
        elif 'Data Karyawan' in caption:
            img_file = 'wireframe_karyawan.png'
        elif 'Input Penilaian' in caption:
            img_file = 'wireframe_penilaian.png'
        elif 'Hasil Klasifikasi' in caption or 'Hasil' in caption:
            img_file = 'wireframe_hasil.png'
        
        if img_file:
            img_count += 1
            print(f'[{i}] Replacing with {img_file} (caption: {caption[:50]})')
            
            # Remove old images from runs
            for run in p.runs:
                drawings = run._element.findall(qn('w:drawing'))
                for d in drawings:
                    run._element.remove(d)
            
            # Add new wireframe
            img_path = os.path.join(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\Data TA\gsport-spk\.tmp\wireframes', img_file)
            if os.path.exists(img_path):
                run = p.add_run()
                run.add_picture(img_path, width=Cm(12))
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER

print(f'\nReplaced {img_count} images')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
