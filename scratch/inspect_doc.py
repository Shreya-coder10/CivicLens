import docx
import zipfile
import xml.etree.ElementTree as ET

doc_path = r'C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795883656982_399c5b8a.docx'
cov_path = r'C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795884196971_967b2690.docx'

print("=== EXAMINING COVER DOC ===")
cov_doc = docx.Document(cov_path)
for i, p in enumerate(cov_doc.paragraphs):
    print(f"P{i:02d} [align={p.alignment}]: {p.text}")
    for r in p.runs:
        if r._element.xpath('.//a:blip'):
            print(f"   -> RUN WITH IMAGE in P{i}")

print("\n=== EXAMINING REPORT DOC ===")
rep_doc = docx.Document(doc_path)
print(f"Total paragraphs: {len(rep_doc.paragraphs)}")
print(f"Total tables: {len(rep_doc.tables)}")
print(f"Total sections: {len(rep_doc.sections)}")

# Check footer of rep_doc
for s_idx, sec in enumerate(rep_doc.sections):
    print(f"Section {s_idx} start_type={sec.start_type}:")
    for p in sec.footer.paragraphs:
        print(f"  footer para: {repr(p.text)} xml={p._element.xml[:120]}")

# Check paragraphs with page breaks
page_break_indices = []
for i, p in enumerate(rep_doc.paragraphs):
    xml = p._element.xml
    if 'w:br' in xml and 'type="page"' in xml:
        page_break_indices.append((i, p.text[:50]))
print(f"\nTotal page breaks in paragraphs: {len(page_break_indices)}")
for idx, txt in page_break_indices:
    print(f"  P{idx:03d}: {repr(txt)}")

