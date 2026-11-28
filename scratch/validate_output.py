import docx
from docx.oxml.ns import qn

doc_path = r'C:\Users\shrey\CivicLens\CivicLens_BCA_Project_Report.docx'

try:
    doc = docx.Document(doc_path)
    print("SUCCESS: Document opened successfully with python-docx!")
    print(f"Total sections: {len(doc.sections)}")
    print(f"Total paragraphs: {len(doc.paragraphs)}")
    print(f"Total tables: {len(doc.tables)}")

    for i, s in enumerate(doc.sections):
        pg_num = s._sectPr.find(qn('w:pgNumType'))
        start_val = pg_num.get(qn('w:start')) if pg_num is not None else 'None (un-set/cont)'
        ftr_ref = s._sectPr.find(qn('w:footerReference'))
        ftr_id = ftr_ref.get(qn('r:id')) if ftr_ref is not None else 'None'
        print(f"Section {i:02d}: footer_rid={ftr_id}, pg_start={start_val}, top={s.top_margin.inches:.2f}, bottom={s.bottom_margin.inches:.2f}, left={s.left_margin.inches:.2f}, right={s.right_margin.inches:.2f}")

    print("\n--- FIRST 25 PARAGRAPHS (Cover Page) ---")
    for i in range(25):
        p = doc.paragraphs[i]
        blips = p._element.xpath('.//a:blip/@r:embed')
        print(f"P{i:02d} [align={p.alignment}, blips={blips}]: {repr(p.text[:60])}")

    print("\n--- LAST 5 PARAGRAPHS ---")
    for i in range(len(doc.paragraphs)-5, len(doc.paragraphs)):
        p = doc.paragraphs[i]
        print(f"P{i:02d}: {repr(p.text[:60])}")

except Exception as e:
    import traceback
    traceback.print_exc()

