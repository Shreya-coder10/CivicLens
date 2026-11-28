import docx

rep_path = r'C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795883656982_399c5b8a.docx'
doc = docx.Document(rep_path)

print("Number of sections in original:", len(doc.sections))
s0 = doc.sections[0]
print("s0 footer:", s0.footer)
print("s0 footer paragraphs:", len(s0.footer.paragraphs))

