import docx
import zipfile

cov_path = r'C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795884196971_967b2690.docx'
doc = docx.Document(cov_path)

print("Paragraphs in Cover_STP.docx:")
for i, p in enumerate(doc.paragraphs):
    print(f"P{i:02d}: align={p.alignment}, space_before={p.paragraph_format.space_before}, space_after={p.paragraph_format.space_after}, line_spacing={p.paragraph_format.line_spacing}")
    for j, r in enumerate(p.runs):
        blips = r._element.xpath('.//a:blip/@r:embed')
        print(f"    R{j}: text={repr(r.text)}, font={r.font.name}, size={r.font.size.pt if r.font.size else None}, bold={r.bold}, italic={r.italic}, color={r.font.color.rgb if r.font.color else None}, blips={blips}")

