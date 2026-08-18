import sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.shared import Inches, Cm
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

# Map: paragraph index -> wireframe image file
wireframes = {
    # Para 235: Halaman Login -> its image is at the paragraph itself or the one before
    # Let me find the image right before each "Halaman X" heading
}

# Strategy: find paragraphs with images that are immediately before "Halaman X" text
image_paras = []
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    drawings = p._element.findall('.//'+qn('w:drawing'))
    if drawings and 'Rancangan' in t:
        # This is a Gambar caption paragraph with image
        image_paras.append((i, t))

# Better approach: find images in the Rancangan Antarmuka section
in_section = False
img_count = 0
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if 'Rancangan Desain Antarmuka' in t:
        in_section = True
    if in_section:
        drawings = p._element.findall('.//'+qn('w:drawing'))
        if drawings:
            # Found an image in this section
            para_text = p.text.strip()
            # Get next paragraph for caption
            next_para = doc.paragraphs[i+1] if i+1 < len(doc.paragraphs) else None
            caption = next_para.text.strip() if next_para else ''
            
            # Determine which wireframe to use based on caption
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
                print(f'[{i}] Replacing image with {img_file} (caption: {caption[:50]})')
                
                # Remove old image (drawing elements)
                for drawing in drawings:
                    p._element.remove(drawing)
                
                # Add new wireframe image
                img_path = os.path.join(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\Data TA\gsport-spk\.tmp\wireframes', img_file)
                if os.path.exists(img_path):
                    run = p.add_run()
                    run.add_picture(img_path, width=Cm(12))
                    # Center the image
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

print(f'\nReplaced {img_count} mockup images with wireframes')

doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
print('Saved!')
