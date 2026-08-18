import zipfile, re
base = r"C:\Users\ismal\OneDrive\Documents\Kuliah\TA\Data TA"
# Current file first
for fname in ["Laporan Sempro G-Sport Center.docx", "Laporan Sempro G-Sport Center_UpdateTabel.docx", "ta sampe bab 5.docx", "ta sampe bab 5 tebal.docx"]:
    path = base + "\\" + fname
    try:
        z = zipfile.ZipFile(path)
        xml = z.read("word/document.xml").decode("utf-8")
        imgs = len(re.findall(r"<w:drawing", xml))
        caps = len(re.findall(r"Gambar\s+\d", xml))
        print(f"{fname}: {imgs} images, {caps} gambar captions")
    except Exception as e:
        print(f"{fname}: Error - {e}")
