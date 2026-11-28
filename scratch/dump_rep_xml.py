import zipfile
import xml.etree.ElementTree as ET

rep_path = r'C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795883656982_399c5b8a.docx'

with zipfile.ZipFile(rep_path) as z:
    xml = z.read('word/document.xml').decode('utf-8')

tree = ET.fromstring(xml)
body = tree.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}body')
print('Total elements in rep body:', len(body))

# Inspect first 15 elements
for i in range(15):
    child = body[i]
    tag = child.tag.split('}')[-1]
    text = ''.join(child.itertext()).strip()
    print(f"{i:02d}: tag={tag}, text={repr(text[:60])}")

