import os
import docx
from docx.shared import Inches

doc_path = r'C:\Users\shrey\CivicLens\CivicLens_BCA_Project_Report.docx'
diag_dir = r'C:\Users\shrey\CivicLens\public\diagrams'
doc = docx.Document(doc_path)

targets = {
    "Figure 3.1: Entity Relationship Diagram (ERD) of CivicLens": ("fig_3_1_erd.png", 5.85),
    "Figure 3.2: Level 0 Context Data Flow Diagram (DFD)": ("fig_3_2_dfd0.png", 5.85),
    "Figure 3.3: Level 1 Detailed Data Flow Diagram (Complaint Processing)": ("fig_3_3_dfd1.png", 5.85),
    "Figure 3.4: Level 2 DFD (AI Triage & Geographic Coordinate Engine)": ("fig_3_4_dfd2.png", 5.85),
    "Figure A-1: Menu Flow Diagram for Citizen and Administrator Portals": ("fig_a1_menu_flow.png", 4.65),
}

replaced = 0
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if t in targets and i > 0:
        img_fn, width_in = targets[t]
        img_para = doc.paragraphs[i - 1]
        # Clear existing runs in img_para
        for r in list(img_para.runs):
            img_para._p.remove(r._r)
        new_run = img_para.add_run()
        new_run.add_picture(os.path.join(diag_dir, img_fn), width=Inches(width_in))
        replaced += 1
        print(f"Replaced diagram above P{i} ({t[:45]}) with {img_fn}")

out_temp = r'C:\Users\shrey\CivicLens\scratch\report_5ref_diagrams.docx'
doc.save(out_temp)
print(f"Total replaced: {replaced}. Saved to {out_temp}")
