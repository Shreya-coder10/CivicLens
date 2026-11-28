import zipfile

cov_path = r'C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795884196971_967b2690.docx'
with zipfile.ZipFile(cov_path) as z:
    xml = z.read('word/document.xml').decode('utf-8')

# save to scratch for clean inspection
with open(r'C:\Users\shrey\CivicLens\scratch\cover_doc.xml', 'w', encoding='utf-8') as f:
    f.write(xml)

print("Saved cover_doc.xml. Length:", len(xml))
