import docx

doc_path = r'C:\Users\shrey\CivicLens\CivicLens_BCA_Project_Report.docx'
doc = docx.Document(doc_path)

def replace_in_paragraph(p, replacements):
    full_text = p.text
    new_text = full_text
    for old, new in replacements:
        new_text = new_text.replace(old, new)
    if new_text != full_text:
        if p.runs:
            p.runs[0].text = new_text
            for r in p.runs[1:]:
                r.text = ''
        else:
            p.text = new_text
        return True
    return False

para_replacements = [
    ("Photographic evidence is validated client-side and persisted directly within NeonDB serverless PostgreSQL (`complaint_images`), while production hosting and CI/CD are powered by AWS Amplify.",
     "Photographic evidence supports hybrid storage via Amazon Web Services (AWS) S3 presigned URLs as well as direct NeonDB serverless PostgreSQL object persistence (`complaint_images`), while production hosting and CI/CD are powered by AWS Amplify."),
    ("NeonDB, AWS Amplify, IBM SkillsBuild",
     "NeonDB, AWS S3, AWS Amplify, IBM SkillsBuild"),
    ("Photographic evidence is validated and persisted directly within NeonDB PostgreSQL (`complaint_images`).",
     "Photographic evidence is uploaded via AWS S3 presigned URLs or persisted directly within NeonDB PostgreSQL (`complaint_images`)."),
    ("and AWS Amplify cloud hosting keep operational costs minimal during pilot phases",
     "AWS S3 object storage, and AWS Amplify cloud hosting keep operational costs minimal during pilot phases"),
    ("NeonDB Image Persistence & AWS Amplify Deployment.",
     "AWS S3 Presigned Uploads, NeonDB Image Persistence & AWS Amplify Deployment."),
    ("• AWS Amplify Hosting: Managed cloud deployment, CI/CD build pipeline, and HTTPS edge delivery for Next.js 14.",
     "• AWS S3 & NeonDB Hybrid Storage + AWS Amplify Hosting: Presigned browser-to-S3 uploads with automatic NeonDB PostgreSQL persistence fallback, hosted on AWS Amplify CI/CD."),
    ("• `complaint_images`: 1-to-Many entity storing Base64/URI image assets, metadata, and upload timestamps in NeonDB.",
     "• `complaint_images`: 1-to-Many entity storing AWS S3 object keys / NeonDB Base64 URI image assets, metadata, and upload timestamps."),
    ("attaches validated image payloads, executes spatial deduplication queries",
     "requests AWS S3 presigned upload URLs or attaches NeonDB image payloads, executes spatial deduplication queries"),
    ("Client-side image processor and validator with strict MIME-type checks (JPEG, PNG, WebP)",
     "Hybrid AWS S3 presigned uploader and NeonDB client attachment engine with strict MIME-type checks (JPEG, PNG, WebP)"),
    ("• Storage Integration: Verified that validated photographic attachments persist atomically in NeonDB `complaint_images`.",
     "• Storage Integration: Verified both AWS S3 presigned PUT URL uploads and NeonDB `complaint_images` fallback persistence."),
    ("The integration of AWS Amplify cloud deployment, serverless NeonDB PostgreSQL, and dual JWT/NextAuth security",
     "The integration of hybrid AWS S3 and NeonDB object storage, AWS Amplify cloud deployment, and dual JWT/NextAuth security"),
    ("for vector map tile streaming, cloud AI inference, and NeonDB database persistence.",
     "for vector map tile streaming, cloud AI inference, AWS S3 uploads, and NeonDB database persistence."),
    ("2.3 Photographic Evidence Uploader (NeonDB Client Attachment)",
     "2.3 Photographic Evidence Uploader (AWS S3 Presigned & NeonDB Hybrid)"),
]

count_p = 0
for p in doc.paragraphs:
    if replace_in_paragraph(p, para_replacements):
        count_p += 1

table_replacements = [
    ("Validated Base64/URI Persistence in NeonDB PostgreSQL",
     "Hybrid AWS S3 Presigned Storage & NeonDB PostgreSQL Persistence"),
    ("NeonDB Image Attachment (Valid JPG, 2.4MB)",
     "Hybrid S3 / NeonDB Image Upload (Valid JPG, 2.4MB)"),
    ("Image validated client-side (MIME/size) and serialized for NeonDB",
     "Presigned S3 PUT URL generated (or NeonDB Data URL fallback)"),
    ("Image persisted in complaint_images table and linked to ticket",
     "Image uploaded to S3 or persisted in NeonDB complaint_images and linked"),
]

count_t = 0
for t in doc.tables:
    for r in t.rows:
        for c in r.cells:
            for p in c.paragraphs:
                if replace_in_paragraph(p, table_replacements):
                    count_t += 1

# Update T1 R28 back to S3 (Simple Storage Service) if it was SSL
t1 = doc.tables[1]
for r in t1.rows:
    if r.cells[0].text.strip() == "SSL":
        r.cells[0].paragraphs[0].runs[0].text = "S3"
        r.cells[1].paragraphs[0].runs[0].text = "Simple Storage Service (AWS S3 Presigned & NeonDB Hybrid)"
        print("Updated T1 abbreviation SSL -> S3")

out_temp = r'C:\Users\shrey\CivicLens\scratch\report_hybrid_s3_neondb.docx'
doc.save(out_temp)
print(f"Updated {count_p} paragraphs and {count_t} table cells. Saved to {out_temp}")
