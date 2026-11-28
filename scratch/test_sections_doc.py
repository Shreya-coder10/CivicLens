import docx
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

doc = docx.Document()

# Section 1: Front Matter (un-numbered)
s1 = doc.sections[0]
s1.footer.is_linked_to_previous = False
s1.footer.paragraphs[0].text = ""

doc.add_paragraph("Front matter: Cover page")
doc.add_page_break()
doc.add_paragraph("Front matter: Contents")

# Section 2: Chapter 1 Separator (un-numbered)
s2 = doc.add_section(docx.enum.section.WD_SECTION.NEW_PAGE)
s2.footer.is_linked_to_previous = False
s2.footer.paragraphs[0].text = ""
doc.add_paragraph("Chapter 1 Separator Sheet")

# Section 3: Chapter 1 Body (Starts at 1)
s3 = doc.add_section(docx.enum.section.WD_SECTION.NEW_PAGE)
s3.footer.is_linked_to_previous = False
f_p = s3.footer.paragraphs[0]
f_p.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER
run = f_p.add_run()
fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
run._r.append(fldChar1)
run._r.append(instrText)
run._r.append(fldChar2)
run._r.append(fldChar3)

pgNumType = OxmlElement('w:pgNumType')
pgNumType.set(qn('w:start'), '1')
s3._sectPr.append(pgNumType)

doc.add_paragraph("Chapter 1: Page 1 Content")

doc.save(r'C:\Users\shrey\CivicLens\scratch\test_sections.docx')

test_doc = docx.Document(r'C:\Users\shrey\CivicLens\scratch\test_sections.docx')
print(f"Total sections created: {len(test_doc.sections)}")
for i, s in enumerate(test_doc.sections):
    print(f"Section {i}: footer text={repr(s.footer.paragraphs[0].text)}, has_xml={len(s.footer.paragraphs[0]._element.xml)}")
