import docx
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

doc = docx.Document()
p1 = doc.add_paragraph("Paragraph in section 1")
p2 = doc.add_paragraph("Paragraph ending section 1")

# Add sectPr to p2
sectPr = parse_xml(r'''
    <w:sectPr %s>
        <w:type w:val="nextPage"/>
    </w:sectPr>
''' % nsdecls('w'))
p2._p.get_or_add_pPr().append(sectPr)

p3 = doc.add_paragraph("Paragraph in section 2")

doc.save(r'C:\Users\shrey\CivicLens\scratch\test_sectpr_insert.docx')

doc_reloaded = docx.Document(r'C:\Users\shrey\CivicLens\scratch\test_sectpr_insert.docx')
print(f"Reloaded sections count: {len(doc_reloaded.sections)}")
for i, s in enumerate(doc_reloaded.sections):
    print(f"Section {i}: start_type={s.start_type}")

