import docx
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement

doc_path = r'C:\Users\shrey\CivicLens\CivicLens_BCA_Project_Report.docx'
doc = docx.Document(doc_path)

updated = 0
for i, p in enumerate(doc.paragraphs):
    t = p.text
    if "https://github.com/shrey/CivicLens.git" in t:
        new_t = t.replace("https://github.com/shrey/CivicLens.git", "https://github.com/Shreya-coder10/CivicLens.git")
        if p.runs:
            p.runs[0].text = new_t
            for r in p.runs[1:]:
                r.text = ""
        else:
            p.text = new_t
        updated += 1
        print(f"Updated P{i} (4.4 git clone)")

    elif i == 389 and "CivicLens is implemented as a cloud-ready web application" in t:
        new_t = (
            "CivicLens is deployed as a production cloud web application on AWS Amplify "
            "(https://main.dvu94i6zf8ll2.amplifyapp.com/) with automated GitHub CI/CD "
            "(https://github.com/Shreya-coder10/CivicLens) and global CloudFront CDN edge distribution."
        )
        if p.runs:
            p.runs[0].text = new_t
            for r in p.runs[1:]:
                r.text = ""
        else:
            p.text = new_t
        updated += 1
        print(f"Updated P{i} (4.5 Implementation)")

    elif "Annexure Snapshot A-7.7:" in t:
        # Insert a concise Live Production URL line right after Snapshot A-7.7 (before A-8 Coding)
        new_p_xml = OxmlElement('w:p')
        p._p.addnext(new_p_xml)
        live_p = docx.text.paragraph.Paragraph(new_p_xml, p._p.getparent())
        live_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        live_p.paragraph_format.space_before = Pt(4)
        live_p.paragraph_format.space_after = Pt(8)
        r = live_p.add_run(
            "Live Production URL: https://main.dvu94i6zf8ll2.amplifyapp.com/ • "
            "GitHub: https://github.com/Shreya-coder10/CivicLens • "
            "Deployed via AWS Amplify (SSL Encrypted, Global CDN)"
        )
        r.font.name = "Times New Roman"
        r.font.size = Pt(10.5)
        r.italic = True
        updated += 1
        print(f"Inserted Live Production URL after P{i} (A-7.7)")

out_temp = r'C:\Users\shrey\CivicLens\scratch\report_with_links.docx'
doc.save(out_temp)
print(f"Total updates: {updated}. Saved to {out_temp}")
