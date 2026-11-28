import re
import docx
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement

doc_path = r'C:\Users\shrey\CivicLens\CivicLens_BCA_Project_Report.docx'
doc = docx.Document(doc_path)

def insert_paragraph_before_element(el, doc_obj):
    new_p_xml = OxmlElement('w:p')
    el.addprevious(new_p_xml)
    return docx.text.paragraph.Paragraph(new_p_xml, el.getparent())

def remove_table(tbl):
    tbl._element.getparent().remove(tbl._element)

def style_run(run, size_pt=11, bold=False, font_name="Times New Roman"):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold

# Update headings for LOF and LOT to spaced uppercase matching reference PDF (C O N T E N T S is already spaced)
for p in doc.paragraphs:
    t = p.text.strip()
    if t == "LIST OF FIGURES":
        p.text = ""
        r = p.add_run("L I S T   O F   F I G U R E S")
        style_run(r, size_pt=14, bold=True)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(14)
    elif t == "LIST OF TABLES":
        p.text = ""
        r = p.add_run("L I S T   O F   T A B L E S")
        style_run(r, size_pt=14, bold=True)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(14)
    elif t == "C O N T E N T S":
        p.paragraph_format.space_after = Pt(12)

# 1. Convert Table 1 (LIST OF FIGURES)
t_lof = doc.tables[1]
lof_rows = [(r.cells[0].text.strip(), r.cells[1].text.strip(), r.cells[2].text.strip()) for r in t_lof.rows[1:]]
for fig_no, desc, pg in lof_rows:
    p = insert_paragraph_before_element(t_lof._element, doc)
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.15
    pf.tab_stops.add_tab_stop(Inches(1.0), WD_TAB_ALIGNMENT.LEFT)
    pf.tab_stops.add_tab_stop(Inches(6.0), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)

    r1 = p.add_run(f"Figure {fig_no}\t")
    style_run(r1, size_pt=11, bold=True)
    r2 = p.add_run(f"{desc} \t{pg}")
    style_run(r2, size_pt=11, bold=False)

# 2. Convert Table 2 (LIST OF TABLES)
t_lot = doc.tables[2]
lot_rows = [(r.cells[0].text.strip(), r.cells[1].text.strip(), r.cells[2].text.strip()) for r in t_lot.rows[1:]]
for tbl_no, desc, pg in lot_rows:
    p = insert_paragraph_before_element(t_lot._element, doc)
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.15
    pf.tab_stops.add_tab_stop(Inches(1.0), WD_TAB_ALIGNMENT.LEFT)
    pf.tab_stops.add_tab_stop(Inches(6.0), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)

    r1 = p.add_run(f"Table {tbl_no}\t")
    style_run(r1, size_pt=11, bold=True)
    r2 = p.add_run(f"{desc} \t{pg}")
    style_run(r2, size_pt=11, bold=False)

# 3. Convert Table 4 (CONTENTS)
t_toc = doc.tables[4]
toc_rows = [(r.cells[0].text.strip(), r.cells[1].text.strip()) for r in t_toc.rows[1:]]
for idx_row, (topic, pg) in enumerate(toc_rows):
    p = insert_paragraph_before_element(t_toc._element, doc)
    pf = p.paragraph_format
    pf.line_spacing = 1.1
    pf.tab_stops.add_tab_stop(Inches(6.0), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)

    if topic.startswith("CHAPTER "):
        pf.left_indent = Inches(0)
        pf.space_before = Pt(8 if idx_row > 0 else 0)
        pf.space_after = Pt(3)
        r = p.add_run(f"{topic} \t{pg}")
        style_run(r, size_pt=11, bold=True)
    elif re.match(r"^\d+\.\d+\.\d+\s", topic):
        # Level 2 subsection (e.g., 2.1.1 Technical Feasibility)
        pf.left_indent = Inches(0.55)
        pf.space_before = Pt(0)
        pf.space_after = Pt(2)
        r = p.add_run(f"{topic} \t{pg}")
        style_run(r, size_pt=10.5, bold=False)
    else:
        # Level 1 section (e.g., 1.1 ..., A-1 ...)
        pf.left_indent = Inches(0.25)
        pf.space_before = Pt(0)
        pf.space_after = Pt(2)
        r = p.add_run(f"{topic} \t{pg}")
        style_run(r, size_pt=11, bold=False)

# Remove the 3 old boxed tables (in reverse order or by reference)
remove_table(t_toc)
remove_table(t_lot)
remove_table(t_lof)

out_temp = r'C:\Users\shrey\CivicLens\scratch\converted_toc_lof_lot.docx'
doc.save(out_temp)
print(f"Converted LOF ({len(lof_rows)}), LOT ({len(lot_rows)}), CONTENTS ({len(toc_rows)}) -> {out_temp}")
