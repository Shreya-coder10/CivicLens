import zipfile
import xml.etree.ElementTree as ET

path = r'C:\Users\shrey\CivicLens\CivicLens_BCA_Project_Report.docx'

with zipfile.ZipFile(path) as z:
    for name in z.namelist():
        if name.endswith('.xml') or name.endswith('.rels'):
            try:
                data = z.read(name)
                ET.fromstring(data)
            except Exception as e:
                print(f"XML parse error in {name}: {e}")

print("Checking relationships...")
with zipfile.ZipFile(path) as z:
    rels_xml = z.read('word/_rels/document.xml.rels')
    doc_xml = z.read('word/document.xml')

rels_tree = ET.fromstring(rels_xml)
rids_in_rels = {el.get('Id'): el.get('Target') for el in rels_tree}
print("rIds in rels:", rids_in_rels)

doc_tree = ET.fromstring(doc_xml)
# check all r:id and r:embed
ns_r = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
rids_used = set()
for el in doc_tree.iter():
    for attr, val in el.attrib.items():
        if ns_r in attr:
            rids_used.add(val)

print("rIds used in document.xml:", rids_used)
missing_rids = rids_used - set(rids_in_rels.keys())
print("Missing rIds:", missing_rids)

