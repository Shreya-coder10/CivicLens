import zipfile
import os
import shutil
import xml.etree.ElementTree as ET

# File paths
REP_PATH = r'C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795883656982_399c5b8a.docx'
COV_PATH = r'C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795884196971_967b2690.docx'
OUT_DOCX = r'C:\Users\shrey\CivicLens\CivicLens_BCA_Project_Report.docx'

print("Starting DOCX transformation...")

# Step 1: Read files from COV_PATH
with zipfile.ZipFile(COV_PATH) as z_cov:
    cov_img1_data = z_cov.read('word/media/image1.png')  # GGSIPU logo
    cov_img2_data = z_cov.read('word/media/image2.png')  # VIPS logo
    cov_doc_xml = z_cov.read('word/document.xml').decode('utf-8')

# Parse Cover XML to extract cover paragraphs
cov_tree = ET.fromstring(cov_doc_xml)
cov_body = cov_tree.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}body')
# Elements in cov_body: 24 paragraphs and 1 sectPr
cov_paragraphs = [el for el in cov_body if el.tag.endswith('}p')]
print(f"Extracted {len(cov_paragraphs)} paragraphs from Cover_STP.docx")

# Step 2: Read files from REP_PATH
rep_files = {}
with zipfile.ZipFile(REP_PATH) as z_rep:
    for name in z_rep.namelist():
        rep_files[name] = z_rep.read(name)

print(f"Loaded {len(rep_files)} files from report docx")

# Add cover logo images to media/
rep_files['word/media/cover_ipu_logo.png'] = cov_img1_data
rep_files['word/media/cover_vips_logo.png'] = cov_img2_data

# Step 3: Define Footers XML
FOOTER_NUMBERED_XML = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <w:p>
    <w:pPr>
      <w:jc w:val="center"/>
    </w:pPr>
    <w:r>
      <w:rPr>
        <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>
        <w:sz w:val="22"/>
        <w:szCs w:val="22"/>
      </w:rPr>
      <w:fldChar w:fldCharType="begin"/>
      <w:instrText xml:space="preserve"> PAGE </w:instrText>
      <w:fldChar w:fldCharType="separate"/>
      <w:fldChar w:fldCharType="end"/>
    </w:r>
  </w:p>
</w:ftr>'''.encode('utf-8')

FOOTER_EMPTY_XML = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <w:p>
    <w:pPr>
      <w:jc w:val="center"/>
    </w:pPr>
  </w:p>
</w:ftr>'''.encode('utf-8')

rep_files['word/footerNumbered.xml'] = FOOTER_NUMBERED_XML
rep_files['word/footerEmpty.xml'] = FOOTER_EMPTY_XML

# Step 4: Update [Content_Types].xml
ct_xml = rep_files['[Content_Types].xml'].decode('utf-8')
ct_tree = ET.fromstring(ct_xml)
# Check if override already exists
existing_parts = [el.get('PartName') for el in ct_tree.findall('{http://schemas.openxmlformats.org/package/2006/content-types}Override')]
ns_ct = 'http://schemas.openxmlformats.org/package/2006/content-types'

if '/word/footerNumbered.xml' not in existing_parts:
    el1 = ET.Element(f'{{{ns_ct}}}Override')
    el1.set('PartName', '/word/footerNumbered.xml')
    el1.set('ContentType', 'application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml')
    ct_tree.append(el1)

if '/word/footerEmpty.xml' not in existing_parts:
    el2 = ET.Element(f'{{{ns_ct}}}Override')
    el2.set('PartName', '/word/footerEmpty.xml')
    el2.set('ContentType', 'application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml')
    ct_tree.append(el2)

rep_files['[Content_Types].xml'] = ET.tostring(ct_tree, encoding='utf-8', xml_declaration=True)

# Step 5: Update word/_rels/document.xml.rels
rels_xml = rep_files['word/_rels/document.xml.rels'].decode('utf-8')
rels_tree = ET.fromstring(rels_xml)
ns_rel = 'http://schemas.openxmlformats.org/package/2006/relationships'
existing_rids = [el.get('Id') for el in rels_tree.findall(f'{{{ns_rel}}}Relationship')]

new_rels = [
    ('rIdCoverIpu', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/image', 'media/cover_ipu_logo.png'),
    ('rIdCoverVips', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/image', 'media/cover_vips_logo.png'),
    ('rIdFtrNumbered', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer', 'footerNumbered.xml'),
    ('rIdFtrEmpty', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer', 'footerEmpty.xml')
]

for rid, rtype, target in new_rels:
    if rid not in existing_rids:
        r_el = ET.Element(f'{{{ns_rel}}}Relationship')
        r_el.set('Id', rid)
        r_el.set('Type', rtype)
        r_el.set('Target', target)
        rels_tree.append(r_el)

rep_files['word/_rels/document.xml.rels'] = ET.tostring(rels_tree, encoding='utf-8', xml_declaration=True)

# Step 6: Process document.xml
doc_xml = rep_files['word/document.xml'].decode('utf-8')
doc_tree = ET.fromstring(doc_xml)
body = doc_tree.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}body')

# Update blip references in cov_paragraphs
# In cover: rId4 was image1.png -> now rIdCoverIpu
#           rId5 was image2.png -> now rIdCoverVips
ns_a = 'http://schemas.openxmlformats.org/drawingml/2006/main'
ns_r = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
ns_w = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'

for cp in cov_paragraphs:
    for blip in cp.findall(f'.//{{{ns_a}}}blip'):
        embed = blip.get(f'{{{ns_r}}}embed')
        if embed == 'rId4':
            blip.set(f'{{{ns_r}}}embed', 'rIdCoverIpu')
        elif embed == 'rId5':
            blip.set(f'{{{ns_r}}}embed', 'rIdCoverVips')

# Helper function to create a sectPr element
def create_sect_pr(footer_rid, start_page=None, is_cover=False):
    sect = ET.Element(f'{{{ns_w}}}sectPr')
    
    # footerReference
    ftr_ref = ET.SubElement(sect, f'{{{ns_w}}}footerReference')
    ftr_ref.set(f'{{{ns_w}}}type', 'default')
    ftr_ref.set(f'{{{ns_r}}}id', footer_rid)
    
    # pgNumType
    if start_page is not None:
        pg_num = ET.SubElement(sect, f'{{{ns_w}}}pgNumType')
        pg_num.set(f'{{{ns_w}}}start', str(start_page))
        
    # pgSz
    pg_sz = ET.SubElement(sect, f'{{{ns_w}}}pgSz')
    if is_cover:
        pg_sz.set(f'{{{ns_w}}}w', '11906')
        pg_sz.set(f'{{{ns_w}}}h', '16838')
    else:
        pg_sz.set(f'{{{ns_w}}}w', '12240')
        pg_sz.set(f'{{{ns_w}}}h', '15840')
        
    # pgMar
    pg_mar = ET.SubElement(sect, f'{{{ns_w}}}pgMar')
    if is_cover:
        pg_mar.set(f'{{{ns_w}}}top', '1440')
        pg_mar.set(f'{{{ns_w}}}right', '1440')
        pg_mar.set(f'{{{ns_w}}}bottom', '1440')
        pg_mar.set(f'{{{ns_w}}}left', '1440')
        pg_mar.set(f'{{{ns_w}}}header', '708')
        pg_mar.set(f'{{{ns_w}}}footer', '708')
        pg_mar.set(f'{{{ns_w}}}gutter', '0')
    else:
        pg_mar.set(f'{{{ns_w}}}top', '1440')
        pg_mar.set(f'{{{ns_w}}}right', '1440')
        pg_mar.set(f'{{{ns_w}}}bottom', '1440')
        pg_mar.set(f'{{{ns_w}}}left', '2160')
        pg_mar.set(f'{{{ns_w}}}header', '720')
        pg_mar.set(f'{{{ns_w}}}footer', '720')
        pg_mar.set(f'{{{ns_w}}}gutter', '0')
        
    cols = ET.SubElement(sect, f'{{{ns_w}}}cols')
    cols.set(f'{{{ns_w}}}space', '720' if not is_cover else '708')
    
    doc_grid = ET.SubElement(sect, f'{{{ns_w}}}docGrid')
    doc_grid.set(f'{{{ns_w}}}linePitch', '360')
    
    return sect

def attach_sect_to_para(p_elem, sect_elem):
    pPr = p_elem.find(f'{{{ns_w}}}pPr')
    if pPr is None:
        pPr = ET.Element(f'{{{ns_w}}}pPr')
        p_elem.insert(0, pPr)
    pPr.append(sect_elem)
    # Remove any manual page breaks in this paragraph so we do not get duplicate blank pages
    for r in p_elem.findall(f'{{{ns_w}}}r'):
        for br in r.findall(f'{{{ns_w}}}br'):
            if br.get(f'{{{ns_w}}}type') == 'page':
                r.remove(br)

# Find sections demarcation in body
# Currently, body elements are:
# 000-009: old cover
# 010: CERTIFICATE OF THE INSTITUTE ... 050: end of Front Matter (TOC page break)
# 051: CHAPTER 1 PROBLEM FORMULATION ... 060: end of Ch1 Separator
# 061: CHAPTER 1: PROBLEM FORMULATION ... 098: end of Ch1 Body
# 099: CHAPTER 2 SYSTEM ANALYSIS ... 111: end of Ch2 Separator
# 112: CHAPTER 2: SYSTEM ANALYSIS ... 159: end of Ch2 Body
# 160: CHAPTER 3 SYSTEM DESIGN ... 170: end of Ch3 Separator
# 171: CHAPTER 3: SYSTEM DESIGN ... 232: end of Ch3 Body
# 233: CHAPTER 4 TESTING AND IMPLEMENTATION ... 249: end of Ch4 Separator
# 250: CHAPTER 4: TESTING AND IMPLEMENTATION ... 308: end of Ch4 Body
# 309: CHAPTER 5 CONCLUSION AND REFERENCES ... 319: end of Ch5 Separator
# 320: CHAPTER 5: CONCLUSION AND REFERENCES ... 355: end of Ch5 Body
# 356: CHAPTER 6 ANNEXURES ... 367: end of Ch6 Separator
# 368: CHAPTER 6: ANNEXURES ... 430: end of Ch6 Body
# 431: final sectPr

# Let's locate the exact element objects by their unique landmark texts:
body_children = list(body)
print(f"Total initial body children: {len(body_children)}")

# Landmark indices:
idx_cert = None
idx_ch1_sep = None
idx_ch1_body = None
idx_ch2_sep = None
idx_ch2_body = None
idx_ch3_sep = None
idx_ch3_body = None
idx_ch4_sep = None
idx_ch4_body = None
idx_ch5_sep = None
idx_ch5_body = None
idx_ch6_sep = None
idx_ch6_body = None

for i, el in enumerate(body_children):
    txt = ''.join(el.itertext()).strip()
    if txt.startswith('CERTIFICATE OF THE INSTITUTE') and idx_cert is None:
        idx_cert = i
    elif txt.startswith('CHAPTER 1PROBLEM FORMULATION') and idx_ch1_sep is None:
        idx_ch1_sep = i
    elif txt.startswith('CHAPTER 1: PROBLEM FORMULATION') and idx_ch1_body is None:
        idx_ch1_body = i
    elif txt.startswith('CHAPTER 2SYSTEM ANALYSIS') and idx_ch2_sep is None:
        idx_ch2_sep = i
    elif txt.startswith('CHAPTER 2: SYSTEM ANALYSIS') and idx_ch2_body is None:
        idx_ch2_body = i
    elif txt.startswith('CHAPTER 3SYSTEM DESIGN') and idx_ch3_sep is None:
        idx_ch3_sep = i
    elif txt.startswith('CHAPTER 3: SYSTEM DESIGN') and idx_ch3_body is None:
        idx_ch3_body = i
    elif txt.startswith('CHAPTER 4TESTING AND IMPLEMENTATION') and idx_ch4_sep is None:
        idx_ch4_sep = i
    elif txt.startswith('CHAPTER 4: TESTING AND IMPLEMENTATION') and idx_ch4_body is None:
        idx_ch4_body = i
    elif txt.startswith('CHAPTER 5CONCLUSION AND REFERENCES') and idx_ch5_sep is None:
        idx_ch5_sep = i
    elif txt.startswith('CHAPTER 5: CONCLUSION AND REFERENCES') and idx_ch5_body is None:
        idx_ch5_body = i
    elif txt.startswith('CHAPTER 6ANNEXURES') and idx_ch6_sep is None:
        idx_ch6_sep = i
    elif txt.startswith('CHAPTER 6: ANNEXURES') and idx_ch6_body is None:
        idx_ch6_body = i

print("Found landmark indices:")
print(f"  idx_cert: {idx_cert}")
print(f"  idx_ch1_sep: {idx_ch1_sep}")
print(f"  idx_ch1_body: {idx_ch1_body}")
print(f"  idx_ch2_sep: {idx_ch2_sep}")
print(f"  idx_ch2_body: {idx_ch2_body}")
print(f"  idx_ch3_sep: {idx_ch3_sep}")
print(f"  idx_ch3_body: {idx_ch3_body}")
print(f"  idx_ch4_sep: {idx_ch4_sep}")
print(f"  idx_ch4_body: {idx_ch4_body}")
print(f"  idx_ch5_sep: {idx_ch5_sep}")
print(f"  idx_ch5_body: {idx_ch5_body}")
print(f"  idx_ch6_sep: {idx_ch6_sep}")
print(f"  idx_ch6_body: {idx_ch6_body}")

# The elements to remove for old cover: 0 to idx_cert
# Elements between idx_cert and idx_ch1_sep: Front Matter.
# The paragraph ending Front Matter is body_children[idx_ch1_sep - 1].
# The paragraph ending Ch1 Separator is body_children[idx_ch1_body - 1].
# The paragraph ending Ch1 Body is body_children[idx_ch2_sep - 1].
# The paragraph ending Ch2 Separator is body_children[idx_ch2_body - 1].
# The paragraph ending Ch2 Body is body_children[idx_ch3_sep - 1].
# The paragraph ending Ch3 Separator is body_children[idx_ch3_body - 1].
# The paragraph ending Ch3 Body is body_children[idx_ch4_sep - 1].
# The paragraph ending Ch4 Separator is body_children[idx_ch4_body - 1].
# The paragraph ending Ch4 Body is body_children[idx_ch5_sep - 1].
# The paragraph ending Ch5 Separator is body_children[idx_ch5_body - 1].
# The paragraph ending Ch5 Body is body_children[idx_ch6_sep - 1].
# The paragraph ending Ch6 Separator is body_children[idx_ch6_body - 1].
# The paragraph ending Ch6 Body is the last element before final sectPr (i.e. body_children[-2]).

# Attach section properties to each ending paragraph:
# Section 1: Cover page. The last paragraph of cov_paragraphs ends Section 1!
sect_cover = create_sect_pr('rIdFtrEmpty', is_cover=True)
attach_sect_to_para(cov_paragraphs[-1], sect_cover)

# Section 2: Front Matter
sect_front = create_sect_pr('rIdFtrEmpty')
attach_sect_to_para(body_children[idx_ch1_sep - 1], sect_front)

# Section 3: Ch1 Separator
sect_ch1_sep = create_sect_pr('rIdFtrEmpty')
attach_sect_to_para(body_children[idx_ch1_body - 1], sect_ch1_sep)

# Section 4: Ch1 Body (Starts at 1)
sect_ch1_body = create_sect_pr('rIdFtrNumbered', start_page=1)
attach_sect_to_para(body_children[idx_ch2_sep - 1], sect_ch1_body)

# Section 5: Ch2 Separator
sect_ch2_sep = create_sect_pr('rIdFtrEmpty')
attach_sect_to_para(body_children[idx_ch2_body - 1], sect_ch2_sep)

# Section 6: Ch2 Body (Starts at 17)
sect_ch2_body = create_sect_pr('rIdFtrNumbered', start_page=17)
attach_sect_to_para(body_children[idx_ch3_sep - 1], sect_ch2_body)

# Section 7: Ch3 Separator
sect_ch3_sep = create_sect_pr('rIdFtrEmpty')
attach_sect_to_para(body_children[idx_ch3_body - 1], sect_ch3_sep)

# Section 8: Ch3 Body (Starts at 29)
sect_ch3_body = create_sect_pr('rIdFtrNumbered', start_page=29)
attach_sect_to_para(body_children[idx_ch4_sep - 1], sect_ch3_body)

# Section 9: Ch4 Separator
sect_ch4_sep = create_sect_pr('rIdFtrEmpty')
attach_sect_to_para(body_children[idx_ch4_body - 1], sect_ch4_sep)

# Section 10: Ch4 Body (Starts at 49)
sect_ch4_body = create_sect_pr('rIdFtrNumbered', start_page=49)
attach_sect_to_para(body_children[idx_ch5_sep - 1], sect_ch4_body)

# Section 11: Ch5 Separator
sect_ch5_sep = create_sect_pr('rIdFtrEmpty')
attach_sect_to_para(body_children[idx_ch5_body - 1], sect_ch5_sep)

# Section 12: Ch5 Body (Starts at 78)
sect_ch5_body = create_sect_pr('rIdFtrNumbered', start_page=78)
attach_sect_to_para(body_children[idx_ch6_sep - 1], sect_ch5_body)

# Section 13: Ch6 Separator
sect_ch6_sep = create_sect_pr('rIdFtrEmpty')
attach_sect_to_para(body_children[idx_ch6_body - 1], sect_ch6_sep)

# Section 14: Ch6 Body (Starts at 87)
# Note: Ch6 Body ends at the last element before final sectPr.
# We will attach sect_ch6_body to body_children[-2] (the last paragraph of Ch6)!
sect_ch6_body = create_sect_pr('rIdFtrNumbered', start_page=87)
attach_sect_to_para(body_children[-2], sect_ch6_body)

# Now rebuild the body elements list:
# 1. New cover paragraphs (cov_paragraphs)
# 2. Body elements from idx_cert onwards up to body_children[-2]
# 3. Two White blank sheets:
#    Sheet 1: empty paragraph with page break
#    Sheet 2: empty paragraph
# 4. Final body sectPr with rIdFtrEmpty!

# Create Two White Blank Sheets
blank_p1 = ET.Element(f'{{{ns_w}}}p')
r1 = ET.SubElement(blank_p1, f'{{{ns_w}}}r')
br1 = ET.SubElement(r1, f'{{{ns_w}}}br')
br1.set(f'{{{ns_w}}}type', 'page')

blank_p2 = ET.Element(f'{{{ns_w}}}p')

# Final sectPr for Two White Blank Sheets
final_sect = create_sect_pr('rIdFtrEmpty')

# Construct new body children
new_body_elements = []
# Add cover paragraphs
new_body_elements.extend(cov_paragraphs)
# Add rest of document (from idx_cert to body_children[-2] inclusive)
new_body_elements.extend(body_children[idx_cert:-1])
# Add Two White blank sheets
new_body_elements.append(blank_p1)
new_body_elements.append(blank_p2)
# Add final sectPr
new_body_elements.append(final_sect)

# Clear old body and append new elements
body.clear()
for el in new_body_elements:
    body.append(el)

print(f"New body elements count: {len(body)}")

# Save updated document.xml
rep_files['word/document.xml'] = ET.tostring(doc_tree, encoding='utf-8', xml_declaration=True)

# Step 7: Write output zip file
with zipfile.ZipFile(OUT_DOCX, 'w', compression=zipfile.ZIP_DEFLATED) as z_out:
    for fname, data in rep_files.items():
        z_out.writestr(fname, data)

print(f"Generated {OUT_DOCX} successfully! File size: {os.path.getsize(OUT_DOCX)} bytes")

