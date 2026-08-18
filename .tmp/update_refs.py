import re
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')

REFERENCES = [
    'R. Salehzadeh and M. Ziaeian, "Decision making in human resource management: A systematic review of the applications of Analytic Hierarchy Process," Frontiers in Psychology, vol. 15, p. 1400772, 2024, doi: 10.3389/fpsyg.2024.1400772.',
    'S. Saboor, V. Ahmed, C. Anane, and Z. Bahroun, "A Hybrid AHP\u2013Fuzzy MOORA Decision Support Tool for Advancing Social Sustainability in the Construction Sector," Sustainability, vol. 17, no. 11, p. 4879, 2025, doi: 10.3390/su17114879.',
    'J. Patalas-Maliszewska, H. \u0141osyk, and M. Rehm, "Decision-Tree Based Methodology Aid in Assessing the Sustainable Development of a Manufacturing Company," Sustainability, vol. 14, no. 10, p. 6362, 2022, doi: 10.3390/su14106362.',
    'M. I. Fu\'adi and A. Diana, "Sistem Pendukung Keputusan Menggunakan Metode Analytical Hierarchy Process (AHP) Untuk Pemilihan Karyawan Terbaik Pada Toko Sepatu Saman Shoes," RADIAL: Jurnal Peradaban Sains, Rekayasa dan Teknologi, vol. 9, no. 2, pp. 265\u2013280, 2022, doi: 10.37971/radial.v9i2.243.',
    'Y. P. Suprapto, Haerudin, and A. Danuwidodo, "Decision Support System for Employee Performance Assessment Using Analytical Hierarchy Process and Simple Additive Weighting Methods," Journal of Information Systems and Informatics, vol. 6, no. 2, pp. 766\u2013780, 2024, doi: 10.51519/journalisi.v6i2.721.',
    'P. S. Handika and I. K. S. Satwika, "Sistem Pendukung Keputusan Pemilihan Karyawan Terbaik Menggunakan Metode Analytical Hierarchy Process (AHP)," Jurnal Teknologi Informasi dan Komputer, vol. 9, no. 3, 2023, doi: 10.36002/jutik.v9i3.2503.',
    'M. A. Prawira and R. Amin, "Sistem Pendukung Keputusan Pemilihan Karyawan Terbaik Pada PT. Citra Prima Batara Dengan Metode AHP," Jurnal Teknik Komputer, vol. 8, no. 1, pp. 75\u201381, 2022, doi: 10.31294/jtk.v8i1.11641.',
    'D. Novianti, A. Oktaviani, D. Sarkawi, A. Aldyanto, and A. F. Syahidan, "The Best Employee Decision Support System Using the Analytical Hierarchy Process Method at PT ASDP Indonesia Ferry (Persero)," Jurnal Riset Informatika, vol. 5, no. 3, pp. 295\u2013302, 2023, doi: 10.34288/jri.v5i3.221.',
    'R. Islam and N. Periaiah, "Overcoming the pitfalls in employee performance evaluation: An application of ratings mode of the Analytic Hierarchy Process," Journal of Entrepreneurship, Management and Innovation, vol. 19, no. 2, pp. 127\u2013157, 2023, doi: 10.7341/20231924.',
    'Y. Liu, "Analysis of Human Resource Management Mode and Its Selection Factors Based on Decision Tree Algorithm," in 2020 International Conference on Advance in Ambient Computing and Intelligence (ICAACI), 2020, pp. 139\u2013142, doi: 10.1109/ICAACI50733.2020.00035.',
    'T. Novendy, "Penerapan metode Decision Tree dalam pemberian bonus kinerja karyawan menggunakan algoritma C5.0," Jurnal Sistem Informasi dan Ilmu Komputer Prima, vol. 5, no. 2, pp. 67\u201372, 2022, doi: 10.34012/jurnalsisteminformasidanilmukomputer.v5i2.2361.',
    'B. Nuqoba, Kartono, F. H. S. Adli, F. Effendy, and Taufik, "Enhancing Contractor Evaluation Using Fuzzy TOPSIS-Based Decision Support System," bit-Tech, vol. 8, no. 1, pp. 233\u2013242, 2025, doi: 10.32877/bt.v8i1.2510.',
    'M. Sadikin and R. O. Batubara, "Comparative Analysis of Algorithm of Naive Bayes and C4.5 on Employee Performance Classification," JELIKU (Jurnal Elektronik Ilmu Komputer Udayana), vol. 13, no. 2, pp. 391\u2013400, 2024, doi: 10.24843/jlk.2024.v13.i02.p08.',
    'A. B. Pasaribu and M. D. Irawan, "Decision Support System Implementation of Decision Tree Algorithm C4.5 In Employee Performance Assessment," Jurnal E-Komtek, vol. 8, no. 2, pp. 373\u2013386, 2024, doi: 10.37339/e-komtek.v8i2.2145.',
    'R. Gustriansyah, S. Puspasari, A. Sanmorino, N. Suhandi, and D. Sartika, "Tree-based models and hyperparameter optimization for assessing employee performance," Indonesian Journal of Electrical Engineering and Computer Science, vol. 38, no. 1, pp. 569\u2013577, 2025, doi: 10.11591/ijeecs.v38.i1.pp569-577.',
    'Z. Zheng, "The Application of Data Mining Techniques in Employee Performance Assessment," WSEAS Transactions on Computers, vol. 11, pp. 486\u2013494, 2023.',
    'A. Zhang, "Influence of data mining technology in information analysis of human resource management on macroscopic economic management," PLOS ONE, vol. 16, no. 5, p. e0251483, 2021, doi: 10.1371/journal.pone.0251483.',
    'E. D. Anggara, A. Widjaja, and B. R. Suteja, "Prediksi Kinerja Pegawai sebagai Rekomendasi Kenaikan Golongan dengan Metode Decision Tree dan Regresi Logistik," Jurnal Teknik Informatika dan Sistem Informasi, vol. 8, no. 1, pp. 218\u2013228, 2022, doi: 10.28932/jutisi.v8i1.4479.',
    'J. Mascarenhas, S. Savant, and S. Aswale, "Employee Appraisal Prediction Using Classification Models," in 2023 6th International Conference on Contemporary Computing and Informatics (IC3I), 2023, pp. 1792\u20131797, doi: 10.1109/ic3i59117.2023.10398114.',
    'S. S. Sreejith, "Continuous Performance Evaluation of Employees Using AHP and Modified Pugh Matrix Method: Contrasting with TOPSIS, PROMETHEE and VIKOR," International Journal of the Analytic Hierarchy Process, vol. 16, no. 1, 2024, doi: 10.13033/ijahp.v16i1.1129.',
    'Z. Fadly, L. P. Abadi, and M. Cleopatra, "Sistem Pendukung Keputusan Pemilihan Karyawan Terbaik Di Suku Dinas Sumber Daya Air Jakarta Timur Menggunakan Metode AHP Berbasis Java," JuTI Jurnal Teknologi Informasi, vol. 3, no. 1, pp. 34\u201339, 2024, doi: 10.26798/juti.v3i1.1050.',
    'J. Han, "System Optimization of Talent Life Cycle Management Platform Based on Decision Tree Model," Journal of Mathematics, vol. 2022, Article ID 2231112, 2022, doi: 10.1155/2022/2231112.',
    'M. Tafazzoli, A. Hazrati, K. Shrestha, and K. Kisi, "Enhancing Contractor Selection through Fuzzy TOPSIS and Fuzzy SAW Techniques," Buildings, vol. 14, no. 6, p. 1861, 2024, doi: 10.3390/buildings14061861.',
    'M. Warahmah, N. M. Faizah, and W. Nurcahyo, "Pengembangan Sistem Pendukung Keputusan untuk Pemilihan Karyawan Terbaik Menggunakan Metode Analytical Hierarchy Process (AHP) Berbasis Web," Jurnal JTIK, vol. 9, no. 1, pp. 159\u2013168, 2025, doi: 10.35870/jtik.v9i1.3068.',
    'R. Mustaqim, Siswanto, and I. Kanedi, "Sistem Pendukung Keputusan Penilaian Kinerja Karyawan Rumah Sakit Menggunakan Metode Analytical Hierarchy Process (AHP)," JURNAL MEDIA INFOTAMA, vol. 20, no. 1, pp. 89\u201395, 2024, doi: 10.37676/jmi.v20i1.5341.',
    'S. Abroriy, F. P. Aditiawan, and B. M. Mulyo, "Employee Performance Assessment Based on Monthly Performance Using AHP-SAW at UPPKH Pamekasan Regency," Jurnal Riset Informatika, vol. 8, no. 3, pp. 328\u2013340, 2026, doi: 10.34288/jri.v8i3.516.',
    'A. I. Ramadhanis, F. Santoso, and L. F. Lidimilah, "Sistem Pendukung Keputusan Pemilihan Karyawan Terbaik Menggunakan Metode Analytic Hierarchy Process (AHP) Pada BMT Al Mubarok Bondowoso," G-Tech: Jurnal Teknologi Terapan, vol. 8, no. 3, pp. 1668\u20131674, 2024, doi: 10.33379/gtech.v8i3.4529.',
    'M. D. Irawan, A. C. Amandha, and I. Listiani, "Sistem Pendukung Keputusan Pembuatan Properti Kayu Menggunakan Metode AHP-MAUT," Jurnal SISFOTEK Global, vol. 13, no. 2, pp. 108\u2013114, 2023, doi: 10.38101/sisfotek.v13i2.9712.',
    'N. Nurmaesah, D. Sofia, and S. Octavia, "Application of the AHP-TOPSIS Method As Best Employee Decision Support System," Jurnal Sisfotek Global, vol. 13, no. 2, pp. 108\u2013114, 2023, doi: 10.38101/sisfotek.v13i2.9712.',
    'D. G. E. Putra, M. R. Julianti, and S. Maesaroh, "Decision Support System for the INAIMA AIS Officer of the Year Award using AHP-TOPSIS Method," Jurnal Sisfotek Global, vol. 13, no. 1, pp. 52\u201358, 2023, doi: 10.38101/sisfotek.v13i1.3505.',
]

# Find the Daftar Pustaka heading
ref_heading = None
ref_start = None
ref_end = None

for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    s = p.style.name
    if s == 'Heading 1' and 'Pustaka' in t:
        ref_heading = p
        ref_start = i
        break

if ref_start is None:
    print("Error: Daftar Pustaka heading not found!")
else:
    # Find where references end (next Heading 1 or end of document)
    ref_paragraphs = []
    found_ref = False
    for p in doc.paragraphs:
        t = p.text.strip()
        s = p.style.name
        if s == 'Heading 1' and 'Pustaka' in t:
            found_ref = True
            continue
        if found_ref and s == 'Heading 1':
            break
        if found_ref and t:
            ref_paragraphs.append(p)

    # Remove old reference paragraphs
    for p in ref_paragraphs:
        try:
            p._element.getparent().remove(p._element)
        except:
            pass

    # Add new references after Daftar Pustaka heading
    ref_elem = ref_heading._element
    for ref in reversed(REFERENCES):
        new_p = OxmlElement('w:p')
        pPr = OxmlElement('w:pPr')
        spacing = OxmlElement('w:spacing')
        spacing.set(qn('w:after'), '120')
        spacing.set(qn('w:line'), '360')
        spacing.set(qn('w:lineRule'), 'auto')
        pPr.append(spacing)
        
        ind = OxmlElement('w:ind')
        ind.set(qn('w:left'), '720')
        ind.set(qn('w:hanging'), '720')
        pPr.append(ind)
        new_p.append(pPr)
        
        r = OxmlElement('w:r')
        rPr = OxmlElement('w:rPr')
        rFonts = OxmlElement('w:rFonts')
        rFonts.set(qn('w:ascii'), 'Times New Roman')
        rFonts.set(qn('w:hAnsi'), 'Times New Roman')
        rPr.append(rFonts)
        sz = OxmlElement('w:sz')
        sz.set(qn('w:val'), '22')
        rPr.append(sz)
        r.append(rPr)
        t = OxmlElement('w:t')
        t.text = ref
        r.append(t)
        new_p.append(r)
        
        ref_elem.addnext(new_p)

    doc.save(r'C:\Users\ismal\OneDrive\Documents\Kuliah\TA\TA 1-5\Laporan Sempro G-Sport Center.docx')
    print(f"Updated Daftar Pustaka with {len(REFERENCES)} references!")
