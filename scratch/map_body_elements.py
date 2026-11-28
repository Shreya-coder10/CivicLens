import zipfile
import xml.etree.ElementTree as ET

rep_path = r'C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795883656982_399c5b8a.docx'

with zipfile.ZipFile(rep_path) as z:
    xml = z.read('word/document.xml').decode('utf-8')

tree = ET.fromstring(xml)
body = tree.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}body')

print("Mapping all elements in body:")
for i, el in enumerate(body):
    tag = el.tag.split('}')[-1]
    text = ''.join(el.itertext()).strip()
    el_xml = ET.tostring(el, encoding='unicode')
    has_page_break = 'w:br' in el_xml and 'type="page"' in el_xml
    
    # Check for keywords
    if has_page_break or any(text.startswith(k) for k in [
        'A SUMMER', 'Summer Training', 'CERTIFICATE', 'COMPANY', 'CANDIDATE', 'ACKNOWLEDGEMENT', 'ABSTRACT',
        'LIST OF FIGURES', 'LIST OF TABLES', 'LIST OF ABBREVIATIONS', 'C O N T E N T S',
        'CHAPTER 1', 'CHAPTER 2', 'CHAPTER 3', 'CHAPTER 4', 'CHAPTER 5', 'CHAPTER 6'
    ]):
        print(f"{i:03d}: [{tag}] [break={has_page_break}] {repr(text[:50])}")

