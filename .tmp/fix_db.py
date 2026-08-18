import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

# idx=497: fix "users" → "user" and "hasil_klasifikasi" → "hasil klasifikasi"
p497 = doc.paragraphs[497]
for r in p497.runs:
    if r.text == 'users':
        r.text = 'user'
    elif r.text == 'hasil_klasifikasi':
        r.text = 'hasil klasifikasi'

# idx=501: fix English table names and 3 roles → 1 role (admin)
p501 = doc.paragraphs[501]
for r in p501.runs:
    if 'users' in r.text and 'Tabel' in r.text:
        r.text = r.text.replace('Tabel users', 'Tabel user')
    if 'tiga role: admin, supervisor, dan pimpinan' in r.text:
        r.text = r.text.replace('tiga role: admin, supervisor, dan pimpinan', 'role admin')
    if 'Tabel divisions' in r.text:
        r.text = r.text.replace('Tabel divisions', 'Tabel divisi')
    if 'Tabel employees' in r.text:
        r.text = r.text.replace('Tabel employees', 'Tabel karyawan')

# idx=502: fix English table names
p502 = doc.paragraphs[502]
for r in p502.runs:
    if 'assessments' in r.text:
        r.text = r.text.replace('Tabel assessments', 'Tabel penilaian')
    if 'classification_results' in r.text:
        r.text = r.text.replace('Tabel classification_results', 'Tabel hasil klasifikasi')

# Save
doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')

# Verify
doc2 = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan TA G-Sport Center.docx')
print('=== Verified content ===')
for i in [497, 501, 502]:
    print(f'idx={i}: {doc2.paragraphs[i].text}')
print('\nDone!')
