import docx
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

doc = docx.Document()

# Page 1: Cover
p1 = doc.add_paragraph("Cover Page")

# Section break for Page 2
s2 = doc.add_section(docx.enum.section.WD_SECTION.NEW_PAGE)
s2.footer.is_linked_to_previous = False
f2 = s2.footer.paragraphs[0]
f2.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER
r2 = f2.add_run()
r2._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w')))
r2._r.append(parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w')))
r2._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w')))
r2._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w')))

p2 = doc.add_paragraph("Page 2: Front matter")
p2_2 = doc.add_paragraph("Page 2 content")

# Blank page before chapter
s3 = doc.add_section(docx.enum.section.WD_SECTION.NEW_PAGE)
s3.footer.is_linked_to_previous = False
s3.footer.paragraphs[0].text = "" # NO number

p_blank = doc.add_paragraph() # blank page content

# Chapter 1
s4 = doc.add_section(docx.enum.section.WD_SECTION.NEW_PAGE)
s4.footer.is_linked_to_previous = False
f4 = s4.footer.paragraphs[0]
f4.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER
r4 = f4.add_run()
r4._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w')))
r4._r.append(parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w')))
r4._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w')))
r4._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w')))

p4 = doc.add_paragraph("Chapter 1 Body")

test_path = r'C:\Users\shrey\CivicLens\scratch\test_word_chain.docx'
doc.save(test_path)
print("Saved test_word_chain.docx")
