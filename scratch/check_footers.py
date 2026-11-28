import zipfile
import xml.etree.ElementTree as ET

# Check if rep docx already has footer1.xml or similar
rep_path = r'C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795883656982_399c5b8a.docx'

with zipfile.ZipFile(rep_path) as z:
    footers = [f for f in z.namelist() if 'footer' in f or 'header' in f]
    print('Existing headers/footers in rep:', footers)
    for f in footers:
        print(f, 'content:', z.read(f).decode('utf-8')[:200])

