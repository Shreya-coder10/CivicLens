import docx
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

doc = docx.Document()
p1 = doc.add_paragraph("Section 1 content")

# Test 1: p with sectPr
p_sect = doc.add_paragraph()
sectPr = parse_xml(r'''
    <w:sectPr %s>
        <w:type w:val="nextPage"/>
    </w:sectPr>
''' % nsdecls('w'))
p_sect._p.get_or_add_pPr().append(sectPr)

p2 = doc.add_paragraph("Section 2 content")
doc.save(r'C:\Users\shrey\CivicLens\scratch\test_clean_sect.docx')

doc2 = docx.Document(r'C:\Users\shrey\CivicLens\scratch\test_clean_sect.docx')
print("Sections count:", len(doc2.sections))
print("Paragraphs count:", len(doc2.paragraphs))
