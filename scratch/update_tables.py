import docx

doc_path = r'C:\Users\shrey\CivicLens\scratch\test_footers_set.docx'
doc = docx.Document(doc_path)

# Real Page mappings from Word layout engine
fig_pages = {
    '1.1': '19',
    '1.2': '24',
    '2.1': '28',
    '2.2': '29',
    '3.1': '32',
    '3.2': '34',
    '3.3': '34',
    '3.4': '34',
    '3.5': '36',
    '3.6': '37',
    '3.7': '37',
    '4.1': '41',
    '4.2': '42',
    'A-1': '54',
    'A-2': '54',
    'A-3': '55'
}

topic_pages = {
    'CHAPTER 1: PROBLEM FORMULATION': '19',
    '1.1 Introduction about the Company': '19',
    '1.2 Introduction about the Problem': '19',
    '1.3 Present State of the Art': '20',
    '1.4 Need of Computerization': '22',
    '1.5 Proposed Software / Project': '23',
    '1.6 Importance of the work': '24',
    
    'CHAPTER 2: SYSTEM ANALYSIS': '26',
    '2.1 Feasibility Study': '26',
    '2.1.1 Technical Feasibility': '26',
    '2.1.2 Economic Feasibility': '26',
    '2.1.3 Operational Feasibility': '28',
    '2.1.4 Other Feasibility Dimensions': '28',
    '2.2 Analysis Methodology': '28',
    '2.3 Choice of the Platforms': '29',
    '2.3.1 S/W used': '29',
    '2.3.2 H/W used': '29',
    
    'CHAPTER 3: SYSTEM DESIGN': '32',
    '3.1 Design Methodology': '32',
    '3.2 Database Design': '32',
    '3.2.1 ERD': '32',
    '3.2.2 DFD': '34',
    '3.3 Input Design': '34',
    '3.4 Output Design': '36',
    '3.5 Code Design and Development': '37',
    
    'CHAPTER 4: TESTING AND IMPLEMENTATION': '41',
    '4.1 Testing Methodology': '41',
    '4.1.1 Unit Testing': '41',
    '4.1.2 Module Testing': '41',
    '4.1.3 Integration Testing': '41',
    '4.1.4 System Testing': '42',
    '4.1.5 White Box / Black Box Testing': '42',
    '4.1.6 Acceptance Testing': '42',
    '4.2 Test Data & Test Cases': '42',
    '4.3 Test Reports and Debugging': '46',
    '4.4 Implementation Manual': '47',
    '4.5 Implementation': '48',
    '4.6 Users\' Training': '48',
    '4.7 Post Implementation Maintenance': '48',
    
    'CHAPTER 5: CONCLUSION AND REFERENCES': '50',
    '5.1 Conclusion': '50',
    '5.2 System Specifications': '50',
    '5.2.1 H/W Requirement': '50',
    '5.2.2 S/W Requirement': '51',
    '5.3 Limitations of the System': '51',
    '5.4 Future Scope for Modification': '51',
    '5.5 References/Bibliography (as per format)': '52',
    
    'CHAPTER 6: ANNEXURES': '54',
    'A-1 Menu Flow Diagram': '54',
    'A-2 Structure Chart': '54',
    'A-3 Decision Table/Tree': '55',
    'A-4 Data Dictionary': '56',
    'A-5 Test Reports': '59',
    'A-6 Sample Inputs': '59',
    'A-7 Sample Outputs': '59',
    'A-8 Coding (Optional)': '63'
}

# 1. Update List of Figures (Table 1)
t1 = doc.tables[1]
print("Updating Table 1 (List of Figures)...")
for row in t1.rows[1:]:
    fig_no = row.cells[0].text.strip()
    if fig_no in fig_pages:
        new_pg = fig_pages[fig_no]
        row.cells[2].text = new_pg
        # Format cell text
        p = row.cells[2].paragraphs[0]
        p.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.RIGHT
        if p.runs:
            p.runs[0].font.name = "Times New Roman"
            p.runs[0].font.size = docx.shared.Pt(11)
        print(f"  Fig {fig_no} -> {new_pg}")

# 2. Update Table of Contents (Table 4)
t4 = doc.tables[4]
print("Updating Table 4 (Table of Contents)...")
for row in t4.rows[1:]:
    desc = row.cells[0].text.strip()
    # Match with topic_pages
    matched = False
    for topic_k, pg in topic_pages.items():
        if desc == topic_k or desc.startswith(topic_k) or topic_k.startswith(desc):
            row.cells[1].text = pg
            p = row.cells[1].paragraphs[0]
            p.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.RIGHT
            if p.runs:
                p.runs[0].font.name = "Times New Roman"
                p.runs[0].font.size = docx.shared.Pt(11)
            print(f"  Topic '{desc}' -> {pg}")
            matched = True
            break
    if not matched:
        print(f"  WARNING: Unmatched topic '{desc}'")

out_path = r'C:\Users\shrey\CivicLens\scratch\test_updated_tables.docx'
doc.save(out_path)
print(f"Saved {out_path} successfully!")

