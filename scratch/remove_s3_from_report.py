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
    ("High-resolution photographic evidence is stored via Amazon Web Services (AWS) Simple Storage Service (S3) utilizing pre-signed secure authorizations.",
     "Photographic evidence is validated client-side and persisted directly within NeonDB serverless PostgreSQL (`complaint_images`), while production hosting and CI/CD are powered by AWS Amplify."),
    ("NeonDB, AWS S3, IBM SkillsBuild", "NeonDB, AWS Amplify, IBM SkillsBuild"),
    ("High-resolution photographic evidence is uploaded directly to secure AWS S3 buckets.",
     "Photographic evidence is validated and persisted directly within NeonDB PostgreSQL (`complaint_images`)."),
    ("and object storage (AWS S3 pennies per gigabyte) keep operational costs below $15/month during pilot phases",
     "and AWS Amplify cloud hosting keep operational costs minimal during pilot phases"),
    ("AWS S3 Presigned Uploads.", "NeonDB Image Persistence & AWS Amplify Deployment."),
    ("• AWS S3 & Presigned SDK v3: Secure cloud object storage enabling direct browser-to-S3 photographic evidence uploads.",
     "• AWS Amplify Hosting: Managed cloud deployment, CI/CD build pipeline, and HTTPS edge delivery for Next.js 14."),
    ("• `complaint_images`: 1-to-Many entity storing AWS S3 image asset URLs and upload timestamps associated with complaints.",
     "• `complaint_images`: 1-to-Many entity storing Base64/URI image assets, metadata, and upload timestamps in NeonDB."),
    ("requests AWS S3 presigned upload tokens, executes spatial deduplication queries",
     "attaches validated image payloads, executes spatial deduplication queries"),
    ("Direct browser-to-S3 multipart image uploader with strict MIME-type validation (JPEG, PNG, WebP)",
     "Client-side image processor and validator with strict MIME-type checks (JPEG, PNG, WebP)"),
    ("• Storage Integration: Verified that AWS S3 presigned URLs grant temporary write access for client-side image uploads.",
     "• Storage Integration: Verified that validated photographic attachments persist atomically in NeonDB `complaint_images`."),
    ("The integration of Amazon S3 presigned asset storage, serverless NeonDB PostgreSQL, and dual JWT/NextAuth security",
     "The integration of AWS Amplify cloud deployment, serverless NeonDB PostgreSQL, and dual JWT/NextAuth security"),
    ("for vector map tile streaming, cloud AI inference, and S3 image uploads.",
     "for vector map tile streaming, cloud AI inference, and NeonDB database persistence."),
    ("2.3 Photographic Evidence Uploader (AWS S3 Presigned Client)",
     "2.3 Photographic Evidence Uploader (NeonDB Client Attachment)"),
]

count_p = 0
for p in doc.paragraphs:
    if replace_in_paragraph(p, para_replacements):
        count_p += 1

table_replacements = [
    ("Simple Storage Service", "Removed (Replaced by NeonDB Storage)"),
    ("Secure Amazon S3 Storage with Pre-Signed Authorizations", "Validated Base64/URI Persistence in NeonDB PostgreSQL"),
    ("AWS S3 Image Upload (Valid JPG, 2.4MB)", "NeonDB Image Attachment (Valid JPG, 2.4MB)"),
    ("Presigned PUT URL generated; file uploaded directly to S3 bucket", "Image validated client-side (MIME/size) and serialized for NeonDB"),
    ("Image uploaded; public S3 URL returned and linked to ticket", "Image persisted in complaint_images table and linked to ticket"),
    ("AWS S3 object key", "Storage asset key in NeonDB"),
    ("Public S3 URL", "Data URI / image URL stored in NeonDB"),
]

count_t = 0
for t in doc.tables:
    for r in t.rows:
        for c in r.cells:
            for p in c.paragraphs:
                if replace_in_paragraph(p, table_replacements):
                    count_t += 1

# Also update Abbreviation S3 -> SLA / SSR or remove S3 row in Table 3 (List of Abbreviations)
t3 = doc.tables[3]
for ri, r in enumerate(t3.rows):
    if r.cells[0].text.strip() == "S3":
        r.cells[0].paragraphs[0].runs[0].text = "SSR"
        r.cells[1].paragraphs[0].runs[0].text = "Server-Side Rendering"
        # wait check if SSR is already in T3; if so, use SSL
        if any(row.cells[0].text.strip() == "SSR" for row in t3.rows if row != r):
            r.cells[0].paragraphs[0].runs[0].text = "SSL"
            r.cells[1].paragraphs[0].runs[0].text = "Secure Sockets Layer (AWS Amplify HTTPS)"
        print(f"Updated T3 R{ri} abbreviation from S3")

out_temp = r'C:\Users\shrey\CivicLens\scratch\report_no_s3.docx'
doc.save(out_temp)
print(f"Updated {count_p} paragraphs and {count_t} table cells. Saved to {out_temp}")
