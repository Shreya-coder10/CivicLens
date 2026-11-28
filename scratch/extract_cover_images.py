import zipfile, os

cov_path = r'C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795884196971_967b2690.docx'
out_dir = r'C:\Users\shrey\CivicLens\public\logos'
os.makedirs(out_dir, exist_ok=True)

with zipfile.ZipFile(cov_path) as z:
    for f in z.namelist():
        if f.startswith('word/media/'):
            data = z.read(f)
            fname = os.path.basename(f)
            out_path = os.path.join(out_dir, fname)
            with open(out_path, 'wb') as out_f:
                out_f.write(data)
            print(f'Extracted {f} ({len(data)} bytes) to {out_path}')

