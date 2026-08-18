import sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from playwright.sync_api import sync_playwright

input_dir = r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\Data TA\gsport-spk\.tmp\wireframes'
html_files = ['login.html', 'dashboard.html', 'karyawan.html', 'penilaian.html', 'hasil.html']
names = ['login', 'dashboard', 'karyawan', 'penilaian', 'hasil']

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={'width': 700, 'height': 600})
    
    for html_file, name in zip(html_files, names):
        html_path = os.path.join(input_dir, html_file)
        png_path = os.path.join(input_dir, f'wireframe_{name}.png')
        
        file_url = 'file:///' + html_path.replace('\\', '/')
        page.goto(file_url, wait_until='networkidle')
        
        # Get actual page height
        page_height = page.evaluate('document.body.scrollHeight')
        page.set_viewport_size({'width': 700, 'height': page_height + 50})
        page.wait_for_timeout(300)
        
        page.screenshot(path=png_path, full_page=True)
        size = os.path.getsize(png_path)
        print(f'wireframe_{name}.png created ({size} bytes)')
    
    browser.close()

print('All wireframes rendered!')
