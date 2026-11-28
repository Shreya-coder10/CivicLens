import docx

doc = docx.Document(r'C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795883656982_399c5b8a.docx')

print("Mapping document paragraphs:")
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    xml = p._element.xml
    has_page_break = ('w:br' in xml and 'type="page"' in xml) or ('w:lastRenderedPageBreak' in xml)
    if has_page_break or any(txt.startswith(k) for k in [
        'A SUMMER', 'CERTIFICATE', 'COMPANY', 'CANDIDATE', 'ACKNOWLEDGEMENT', 'ABSTRACT',
        'LIST OF FIGURES', 'LIST OF TABLES', 'LIST OF ABBREVIATIONS', 'C O N T E N T S',
        'CHAPTER 1', 'CHAPTER 2', 'CHAPTER 3', 'CHAPTER 4', 'CHAPTER 5', 'CHAPTER 6'
    ]):
        print(f"P{i:03d}: [break={has_page_break}] {repr(txt[:65])}")

