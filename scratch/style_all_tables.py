import docx
from docx.shared import Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

doc_path = r'C:\Users\shrey\CivicLens\CivicLens_BCA_Project_Report.docx'
doc = docx.Document(doc_path)

DATA_TABLE_INDICES = [1, 2, 3, 4, 7, 9, 10, 11]

def set_table_borders(tbl):
    tblPr = tbl._tbl.tblPr
    # Remove existing tblBorders
    old_borders = tblPr.find(qn('w:tblBorders'))
    if old_borders is not None:
        tblPr.remove(old_borders)
    borders_xml = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
        '<w:left w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
        '<w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
        '<w:right w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
        '<w:insideH w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '<w:insideV w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '</w:tblBorders>'
    )
    tblPr.append(borders_xml)

    # Set table width to 8640 dxa (6.00 inches)
    old_w = tblPr.find(qn('w:tblW'))
    if old_w is not None:
        tblPr.remove(old_w)
    tblPr.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="8640" w:type="dxa"/>'))

    # Set cell margins (padding)
    old_mar = tblPr.find(qn('w:tblCellMar'))
    if old_mar is not None:
        tblPr.remove(old_mar)
    tblPr.append(parse_xml(
        f'<w:tblCellMar {nsdecls("w")}>'
        '<w:top w:w="70" w:type="dxa"/>'
        '<w:left w:w="110" w:type="dxa"/>'
        '<w:bottom w:w="70" w:type="dxa"/>'
        '<w:right w:w="110" w:type="dxa"/>'
        '</w:tblCellMar>'
    ))

def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    old_shd = tcPr.find(qn('w:shd'))
    if old_shd is not None:
        tcPr.remove(old_shd)
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{fill_hex}"/>'))

def set_row_flags(row, is_header=False):
    trPr = row._tr.get_or_add_trPr()
    if trPr.find(qn('w:cantSplit')) is None:
        trPr.append(OxmlElement('w:cantSplit'))
    if is_header and trPr.find(qn('w:tblHeader')) is None:
        trPr.append(OxmlElement('w:tblHeader'))

for idx in DATA_TABLE_INDICES:
    tbl = doc.tables[idx]
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl)

    for r_idx, row in enumerate(tbl.rows):
        is_hdr = (r_idx == 0)
        set_row_flags(row, is_header=is_hdr)

        for c_idx, cell in enumerate(row.cells):
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_shading(cell, "F2F2F2" if is_hdr else "FFFFFF")

            for p in cell.paragraphs:
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.15
                for run in p.runs:
                    run.font.name = "Times New Roman"
                    run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
                    if is_hdr:
                        run.font.size = Pt(10)
                        run.bold = True
                    else:
                        run.font.size = Pt(9.5)
                        # In RepoMedia, col 0 of data tables (except Abbreviations T01) is bold
                        if idx != 1 and c_idx == 0:
                            run.bold = True
                        else:
                            run.bold = False

    print(f"Styled Table {idx:02d} ({len(tbl.rows)}x{len(tbl.columns)})")

out_temp = r'C:\Users\shrey\CivicLens\scratch\report_styled_tables.docx'
doc.save(out_temp)
print(f"Saved styled tables document to {out_temp}")
