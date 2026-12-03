import os
import docx
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement

doc_path = r'C:\Users\shrey\CivicLens\CivicLens_BCA_Project_Report.docx'
diag_dir = r'C:\Users\shrey\CivicLens\public\diagrams'
doc = docx.Document(doc_path)

def insert_diagram_after_element(el, img_path, caption_text, doc_body):
    # Create caption paragraph first (so addnext puts it after image)
    p_cap_xml = OxmlElement('w:p')
    p_img_xml = OxmlElement('w:p')
    el.addnext(p_cap_xml)
    el.addnext(p_img_xml)

    p_img = docx.text.paragraph.Paragraph(p_img_xml, doc_body)
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    r_img = p_img.add_run()
    r_img.add_picture(img_path, width=Inches(5.85))

    p_cap = docx.text.paragraph.Paragraph(p_cap_xml, doc_body)
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(2)
    p_cap.paragraph_format.space_after = Pt(8)
    r_cap = p_cap.add_run(caption_text)
    r_cap.font.name = "Times New Roman"
    r_cap.font.size = Pt(10)
    r_cap.bold = True

# Map unique landmark prefixes (only in chapter bodies, i > 155) to (image_filename, caption)
insert_specs = [
    ("3. Proliferation of Duplicate Reports:", "fig_1_1_bottlenecks.png", "Figure 1.1: Civic Grievance Redressal Bottlenecks & Information Breakdown"),
    ("- Sprint 4: Admin Triage State Machine", "fig_2_1_agile_scrum.png", "Figure 2.1: Agile Scrum 4-Sprint Iterative Development Lifecycle"),
    ("• AWS Amplify Hosting:", "fig_2_2_ecosystem.png", "Figure 2.2: CivicLens Technology Ecosystem & Platform Architecture"),
    ("• `admin_remarks`:", "fig_3_1_erd.png", "Figure 3.1: Entity Relationship Diagram (ERD) of CivicLens"),
    ("• Level 0 Context DFD:", "fig_3_2_dfd0.png", "Figure 3.2: Level 0 Context Data Flow Diagram (DFD)"),
    ("- 4.0 Municipal Dispatch, SLA State Machine", "fig_3_3_dfd1.png", "Figure 3.3: Level 1 Detailed Data Flow Diagram (Complaint Processing)"),
    ("• Level 2 DFD (Complaint Filing Lifecycle):", "fig_3_4_dfd2.png", "Figure 3.4: Level 2 DFD (AI Triage & Geographic Coordinate Engine)"),
    ("A rigorous, multi-tiered testing strategy was executed", "fig_4_1_testing_pyramid.png", "Figure 4.1: Multi-Tiered Software Testing Strategy & Verification Pyramid"),
    ("• Citizen Report Submission → Admin Queue Notification", "fig_4_2_auth_pipeline.png", "Figure 4.2: Dual NextAuth & HMAC-SHA256 JWT Authentication Pipeline"),
    ("• Municipal Administrator Workflow:", "fig_a1_menu_flow.png", "Figure A-1: Menu Flow Diagram for Citizen and Administrator Portals"),
    ("└── 4.0 Database Persistence Subsystem", "fig_a2_structure_chart.png", "Figure A-2: Software Structure Chart & Modular Decomposition"),
]

inserted_count = 0
for prefix, img_fn, cap in insert_specs:
    matched = False
    for i, p in enumerate(doc.paragraphs):
        if i > 155 and p.text.strip().startswith(prefix):
            insert_diagram_after_element(p._p, os.path.join(diag_dir, img_fn), cap, doc._body)
            inserted_count += 1
            matched = True
            print(f"Inserted {img_fn} after P{i}")
            break
    if not matched:
        print(f"WARNING: Could not find landmark for {img_fn}: {prefix}")

# Insert Figure A-3 right after Table A-1 (Decision Table)
for ti, t in enumerate(doc.tables):
    h0 = t.rows[0].cells[0].text.strip()
    if "Condition / Defect Attributes" in h0:
        insert_diagram_after_element(
            t._element,
            os.path.join(diag_dir, "fig_a3_decision_tree.png"),
            "Figure A-3: AI Categorization and Severity Decision Tree",
            doc._body
        )
        inserted_count += 1
        print(f"Inserted fig_a3_decision_tree.png after Table {ti}")
        break

out_temp = r'C:\Users\shrey\CivicLens\scratch\report_with_diagrams.docx'
doc.save(out_temp)
print(f"Total diagrams embedded: {inserted_count}. Saved to {out_temp}")
