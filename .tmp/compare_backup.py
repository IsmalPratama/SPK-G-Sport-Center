import zipfile, hashlib

backup_path = r"C:\Users\ismal\OneDrive\Documents\Kuliah\TA\Data TA\Laporan Sempro G-Sport Center_UpdateTabel.docx"
current_path = r"C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx"

# Compare media files between backup and current
with zipfile.ZipFile(backup_path) as bz, zipfile.ZipFile(current_path) as cz:
    b_media = {n: hashlib.md5(bz.read(n)).hexdigest() for n in bz.namelist() if 'media' in n}
    c_media = {n: hashlib.md5(cz.read(n)).hexdigest() for n in cz.namelist() if 'media' in n}
    
    print(f"Backup media: {len(b_media)} files")
    print(f"Current media: {len(c_media)} files")
    
    # Find matching files by content
    b_by_hash = {}
    for name, h in b_media.items():
        b_by_hash.setdefault(h, []).append(name)
    
    matches = 0
    for c_name, c_hash in c_media.items():
        if c_hash in b_by_hash:
            matches += 1
        else:
            print(f"  Current-only: {c_name}")
    
    for b_name, b_hash in b_media.items():
        if b_hash not in {h for h in c_media.values()}:
            print(f"  Backup-only: {b_name}")
    
    print(f"\n{matches}/{len(c_media)} current images match backup")
    
    # Show relationship files
    print("\nBackup Rels:")
    for n in bz.namelist():
        if 'rels' in n:
            print(f"  {n}")
    print("\nCurrent Rels:")
    for n in cz.namelist():
        if 'rels' in n:
            print(f"  {n}")
