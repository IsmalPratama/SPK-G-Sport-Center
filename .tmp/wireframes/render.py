import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
import imgkit
import glob as gl
import os

input_dir = r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\Data TA\gsport-spk\.tmp\wireframes'
output_dir = r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\Data TA\gsport-spk\.tmp\wireframes'

html_files = [
    ('login.html', 'wireframe_login.png'),
    ('dashboard.html', 'wireframe_dashboard.png'),
    ('karyawan.html', 'wireframe_karyawan.png'),
    ('penilaian.html', 'wireframe_penilaian.png'),
    ('hasil.html', 'wireframe_hasil.png'),
]

options = {
    'format': 'png',
    'width': '650',
    'quiet': '',
    'encoding': 'UTF-8',
    'border': '0',
}

for html_file, png_file in html_files:
    html_path = os.path.join(input_dir, html_file)
    png_path = os.path.join(output_dir, png_file)
    
    if os.path.exists(html_path):
        try:
            imgkit.from_file(html_path, png_path, options=options)
            size = os.path.getsize(png_path)
            print(f'{png_file} created ({size} bytes)')
        except Exception as e:
            print(f'Error {html_file}: {e}')
    else:
        print(f'Not found: {html_path}')

print('Done!')
