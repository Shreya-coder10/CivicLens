import zipfile
import xml.etree.ElementTree as ET

path = r'C:\Users\shrey\CivicLens\CivicLens_BCA_Project_Report.docx'

with zipfile.ZipFile(path) as z:
    doc_xml = z.read('word/document.xml')
    other_files = {name: z.read(name) for name in z.namelist() if name != 'word/document.xml'}

tree = ET.fromstring(doc_xml)
ns_w = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'

# Strict schema order for sectPr children
order = [
    'headerReference', 'footerReference', 'footnotePr', 'endnotePr',
    'type', 'pgSz', 'pgMar', 'paperSrc', 'pgBorders', 'lnNumType',
    'pgNumType', 'cols', 'formProt', 'vAlign', 'noEndnote', 'titlePg',
    'textDirection', 'bidi', 'rtlGutter', 'docGrid', 'printerSettings'
]

def tag_name(elem):
    return elem.tag.split('}')[-1]

for sect in tree.iter(f'{{{ns_w}}}sectPr'):
    children = list(sect)
    # Sort children by order
    def get_sort_key(child):
        t = tag_name(child)
        if t in order:
            return order.index(t)
        return 999
    sorted_children = sorted(children, key=get_sort_key)
    sect.clear()
    for c in sorted_children:
        sect.append(c)

new_doc_xml = ET.tostring(tree, encoding='utf-8', xml_declaration=True)
other_files['word/document.xml'] = new_doc_xml

test_path = r'C:\Users\shrey\CivicLens\scratch\test_fixed_order.docx'
with zipfile.ZipFile(test_path, 'w', compression=zipfile.ZIP_DEFLATED) as z:
    for name, data in other_files.items():
        z.writestr(name, data)

print("Saved test_fixed_order.docx")
