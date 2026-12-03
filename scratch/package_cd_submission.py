import os
import shutil
import zipfile

ROOT = r'C:\Users\shrey\CivicLens'
CD_DIR = r'C:\Users\shrey\Downloads\CivicLens_CD_Submission'
SRC_OUT = os.path.join(CD_DIR, 'Source_Code')
REP_OUT = os.path.join(CD_DIR, 'Project_Report')
ZIP_DOWNLOADS = r'C:\Users\shrey\Downloads\CivicLens_CD_Submission.zip'
ZIP_PUBLIC = os.path.join(ROOT, 'public', 'CivicLens_CD_Submission.zip')

if os.path.exists(CD_DIR):
    shutil.rmtree(CD_DIR)
os.makedirs(SRC_OUT, exist_ok=True)
os.makedirs(REP_OUT, exist_ok=True)

# 1. Copy legitimate source files & config
root_files = [
    '.env.example',
    '.gitignore',
    'README.md',
    'amplify.yml',
    'next-env.d.ts',
    'next.config.mjs',
    'package.json',
    'package-lock.json',
    'postcss.config.js',
    'tailwind.config.ts',
    'tsconfig.json',
]

for fn in root_files:
    src_f = os.path.join(ROOT, fn)
    if os.path.exists(src_f):
        shutil.copy2(src_f, os.path.join(SRC_OUT, fn))

# 2. Copy source directories
source_dirs = ['src', 'pages', 'data', 'scripts']
for d in source_dirs:
    src_d = os.path.join(ROOT, d)
    if os.path.exists(src_d):
        shutil.copytree(src_d, os.path.join(SRC_OUT, d))

# Copy public/ excluding report docx and zip archives
pub_src = os.path.join(ROOT, 'public')
pub_dst = os.path.join(SRC_OUT, 'public')
if os.path.exists(pub_src):
    shutil.copytree(
        pub_src,
        pub_dst,
        ignore=shutil.ignore_patterns('*.docx', '*.zip')
    )

# 3. Copy finalized Project Report (.docx)
rep_src = os.path.join(ROOT, 'CivicLens_BCA_Project_Report.docx')
shutil.copy2(rep_src, os.path.join(REP_OUT, 'CivicLens_BCA_Project_Report.docx'))

# 4. Create ZIP archive
with zipfile.ZipFile(ZIP_DOWNLOADS, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
    for dirpath, _, filenames in os.walk(CD_DIR):
        for fn in filenames:
            full_path = os.path.join(dirpath, fn)
            arc_name = os.path.relpath(full_path, os.path.dirname(CD_DIR))
            zf.write(full_path, arc_name)

shutil.copy2(ZIP_DOWNLOADS, ZIP_PUBLIC)

# Print summary
file_count = sum(len(files) for _, _, files in os.walk(CD_DIR))
total_bytes = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, files in os.walk(CD_DIR) for f in files)
print(f"Created CD Folder: {CD_DIR}")
print(f"Total files: {file_count}, Uncompressed size: {total_bytes / (1024*1024):.2f} MB")
print(f"Created ZIP (Downloads): {ZIP_DOWNLOADS} ({os.path.getsize(ZIP_DOWNLOADS) / (1024*1024):.2f} MB)")
print(f"Created ZIP (Public HTTP): {ZIP_PUBLIC} ({os.path.getsize(ZIP_PUBLIC) / (1024*1024):.2f} MB)")
