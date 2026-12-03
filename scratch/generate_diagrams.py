import os
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = r'C:\Users\shrey\CivicLens\public\diagrams'
os.makedirs(OUT_DIR, exist_ok=True)

# Load clean system fonts
def get_font(size, bold=False):
    candidates = [
        r'C:\Windows\Fonts\arialbd.ttf' if bold else r'C:\Windows\Fonts\arial.ttf',
        r'C:\Windows\Fonts\calibrib.ttf' if bold else r'C:\Windows\Fonts\calibri.ttf',
        r'C:\Windows\Fonts\timesbd.ttf' if bold else r'C:\Windows\Fonts\times.ttf',
    ]
    for c in candidates:
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()

NAVY = (30, 41, 59)       # #1e293b
SLATE = (71, 85, 105)     # #475569
TEAL = (15, 118, 110)     # #0f766e
LIGHT_BG = (248, 250, 252)
CARD_BG = (255, 255, 255)
BORDER = (100, 116, 139)
WHITE = (255, 255, 255)
ACCENT_BG = (240, 253, 250)

def new_canvas(w=1600, h=520):
    img = Image.new('RGB', (w, h), WHITE)
    draw = ImageDraw.Draw(img)
    # Outer frame matching RepoMedia reference style
    draw.rounded_rectangle([8, 8, w-9, h-9], radius=16, outline=NAVY, width=3)
    return img, draw

def draw_header_bar(draw, w, title):
    draw.rounded_rectangle([24, 22, w-25, 84], radius=10, fill=NAVY)
    f = get_font(26, bold=True)
    bbox = draw.textbbox((0, 0), title, font=f)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text(((w - tw) / 2, 22 + (62 - th) / 2 - 3), title, fill=WHITE, font=f)

def draw_box(draw, x1, y1, x2, y2, title, lines, header_fill=None, fill=LIGHT_BG, outline=NAVY):
    draw.rounded_rectangle([x1, y1, x2, y2], radius=10, fill=fill, outline=outline, width=2)
    f_title = get_font(21, bold=True)
    f_line = get_font(18, bold=False)
    cur_y = y1 + 12
    if header_fill:
        draw.rounded_rectangle([x1, y1, x2, y1 + 44], radius=10, fill=header_fill)
        draw.rectangle([x1, y1 + 32, x2, y1 + 44], fill=header_fill)
        bbox = draw.textbbox((0, 0), title, font=f_title)
        tw = bbox[2] - bbox[0]
        draw.text((x1 + (x2 - x1 - tw) / 2, y1 + 10), title, fill=WHITE, font=f_title)
        cur_y = y1 + 56
    else:
        bbox = draw.textbbox((0, 0), title, font=f_title)
        tw = bbox[2] - bbox[0]
        draw.text((x1 + (x2 - x1 - tw) / 2, cur_y), title, fill=NAVY, font=f_title)
        cur_y += 34
        draw.line([x1 + 16, cur_y, x2 - 16, cur_y], fill=(203, 213, 225), width=2)
        cur_y += 10

    for ln in lines:
        draw.text((x1 + 18, cur_y), ln, fill=(30, 41, 59), font=f_line)
        cur_y += 28

def draw_arrow_h(draw, x1, y, x2, label="", color=NAVY):
    draw.line([x1, y, x2, y], fill=color, width=3)
    if x2 > x1:
        draw.polygon([(x2, y), (x2 - 12, y - 7), (x2 - 12, y + 7)], fill=color)
    else:
        draw.polygon([(x2, y), (x2 + 12, y - 7), (x2 + 12, y + 7)], fill=color)
    if label:
        f = get_font(17, bold=True)
        bbox = draw.textbbox((0, 0), label, font=f)
        tw = bbox[2] - bbox[0]
        draw.text(((x1 + x2 - tw) / 2, y - 26), label, fill=TEAL, font=f)

def draw_arrow_v(draw, x, y1, y2, label="", color=NAVY):
    draw.line([x, y1, x, y2], fill=color, width=3)
    draw.polygon([(x, y2), (x - 7, y2 - 12), (x + 7, y2 - 12)], fill=color)
    if label:
        f = get_font(16, bold=True)
        draw.text((x + 10, (y1 + y2) / 2 - 10), label, fill=TEAL, font=f)

# 1. Figure 1.1: Bottlenecks
img, d = new_canvas(1600, 420)
draw_header_bar(d, 1600, "Legacy Civic Grievance Bottlenecks vs. CivicLens Resolution")
draw_box(d, 36, 110, 480, 385, "1. Unstructured Submissions", [
    "• Informal, vague citizen text",
    "• Missing hazard severity context",
    "• Manual officer re-reading",
    "→ Solved by LLaMA-3.3-70B AI"
])
draw_arrow_h(d, 485, 245, 555, "Impact")
draw_box(d, 560, 110, 1020, 385, "2. Geospatial Ambiguity", [
    "• Free-text addresses / pin codes",
    "• Field crews fail to locate defects",
    "• High dispatch turnaround",
    "→ Solved by OpenFreeMap (6-dec)"
])
draw_arrow_h(d, 1025, 245, 1095, "Impact")
draw_box(d, 1100, 110, 1564, 385, "3. Duplicate Ticket Flooding", [
    "• Multiple citizens report same defect",
    "• Redundant work orders created",
    "• SLA queues overwhelmed",
    "→ Solved by Spatial Deduplication"
])
img.save(os.path.join(OUT_DIR, 'fig_1_1_bottlenecks.png'))

# 2. Figure 2.1: Agile Scrum 4-Sprint
img, d = new_canvas(1600, 400)
draw_header_bar(d, 1600, "CivicLens 4-Sprint Iterative Agile Development Lifecycle")
sprints = [
    ("Sprint 1 (Weeks 1–2)", ["• NeonDB 3NF Schema", "• NextAuth + JWT Auth", "• RBAC Middleware"]),
    ("Sprint 2 (Weeks 2–3)", ["• OpenRouter LLaMA 3.3", "• Zod Form Validation", "• AI Triage Endpoints"]),
    ("Sprint 3 (Weeks 4–5)", ["• OpenFreeMap Vector", "• Draggable Pin Picker", "• NeonDB Image Storage"]),
    ("Sprint 4 (Weeks 5–6)", ["• Admin SLA Machine", "• Recharts Analytics", "• AWS Amplify CI/CD"])
]
xs = [36, 424, 812, 1200]
for idx, (st, sl) in enumerate(sprints):
    draw_box(d, xs[idx], 110, xs[idx] + 360, 360, st, sl, header_fill=TEAL if idx % 2 == 0 else NAVY)
    if idx < 3:
        draw_arrow_h(d, xs[idx] + 362, 235, xs[idx + 1] - 2)
img.save(os.path.join(OUT_DIR, 'fig_2_1_agile_scrum.png'))

# 3. Figure 2.2: Technology Ecosystem
img, d = new_canvas(1600, 450)
draw_header_bar(d, 1600, "CivicLens Technology Ecosystem & AWS Amplify Cloud Architecture")
draw_box(d, 36, 110, 490, 415, "Client Presentation Tier", [
    "• Next.js 14 App Router (SSR)",
    "• React 18 + TypeScript 5.x",
    "• Tailwind CSS + Shadcn UI",
    "• Leaflet + OpenFreeMap Tiles",
    "• Recharts Executive Analytics"
], header_fill=TEAL)
draw_arrow_h(d, 495, 260, 565, "HTTPS")
draw_box(d, 570, 110, 1030, 415, "Serverless API & AI Tier", [
    "• Next.js Edge Route Handlers",
    "• NextAuth + Jose HMAC-SHA256",
    "• Zod Payload Validation",
    "• OpenRouter LLaMA-3.3-70B",
    "• Spatial Proximity Dedup"
], header_fill=NAVY)
draw_arrow_h(d, 1035, 260, 1105, "TLS/SQL")
draw_box(d, 1110, 110, 1564, 415, "Data & Cloud Hosting Tier", [
    "• NeonDB Serverless PostgreSQL",
    "• 5 Normalized 3NF Tables",
    "• complaint_images Persistence",
    "• AWS Amplify CI/CD Pipeline",
    "• Global CloudFront Edge CDN"
], header_fill=TEAL)
img.save(os.path.join(OUT_DIR, 'fig_2_2_ecosystem.png'))

# 4. Figure 3.1: ERD (5 Entities)
img, d = new_canvas(1600, 560)
draw_header_bar(d, 1600, "Entity Relationship Diagram (ERD) — CivicLens 3NF Relational Schema")
draw_box(d, 36, 110, 420, 340, "USERS", [
    "PK  id (UUID)",
    "    email (UNIQUE)",
    "    password_hash",
    "    full_name, role",
    "    created_at"
], header_fill=NAVY)
draw_arrow_h(d, 422, 225, 538, "1 : N (files)")
draw_box(d, 540, 110, 1050, 360, "COMPLAINTS", [
    "PK  id (UUID), reference_id",
    "FK  user_id -> users.id",
    "    title, description, category",
    "    severity, status, sla_due_at",
    "    latitude, longitude (WGS-84)"
], header_fill=TEAL)
draw_arrow_h(d, 1052, 225, 1168, "1 : N")
draw_box(d, 1170, 110, 1564, 340, "COMPLAINT_IMAGES", [
    "PK  id (UUID)",
    "FK  complaint_id",
    "    s3_key, url (Base64)",
    "    mime_type, file_size",
    "    created_at"
], header_fill=NAVY)
# Bottom 2 audit entities
draw_arrow_v(d, 680, 362, 410, "1 : N")
draw_box(d, 380, 412, 820, 535, "COMPLAINT_HISTORY", [
    "PK id  |  FK complaint_id, changed_by",
    "previous_status -> new_status, changed_at"
], header_fill=SLATE)
draw_arrow_v(d, 930, 362, 410, "1 : N")
draw_box(d, 860, 412, 1340, 535, "ADMIN_REMARKS", [
    "PK id  |  FK complaint_id, admin_id",
    "remark_text, is_internal, created_at"
], header_fill=SLATE)
img.save(os.path.join(OUT_DIR, 'fig_3_1_erd.png'))

# 5. Figure 3.2: Level 0 Context DFD
img, d = new_canvas(1600, 360)
draw_header_bar(d, 1600, "Level 0 Context Data Flow Diagram (DFD) — CivicLens Platform")
draw_box(d, 40, 135, 390, 310, "CITIZEN", [
    "• Submits Complaint",
    "• Pins GPS Coordinates",
    "• Tracks SLA Status"
], header_fill=SLATE)
draw_arrow_h(d, 394, 195, 565, "Issue + Location")
draw_arrow_h(d, 565, 265, 394, "Ticket ID & SLA")
draw_box(d, 570, 120, 1030, 325, "0.0 CIVICLENS SYSTEM", [
    "• AI Triage & Categorization",
    "• Spatial Deduplication",
    "• NeonDB Persistence & Audit"
], header_fill=TEAL)
draw_arrow_h(d, 1034, 195, 1206, "Triage Queue")
draw_arrow_h(d, 1206, 265, 1034, "Status Updates")
draw_box(d, 1210, 135, 1560, 310, "MUNICIPAL ADMIN", [
    "• Reviews Priority Queue",
    "• Updates SLA State",
    "• Views Ward Analytics"
], header_fill=NAVY)
img.save(os.path.join(OUT_DIR, 'fig_3_2_dfd0.png'))

# 6. Figure 3.3: Level 1 Detailed DFD
img, d = new_canvas(1600, 430)
draw_header_bar(d, 1600, "Level 1 Detailed Data Flow Diagram (DFD) — Core Sub-Processes")
procs = [
    ("1.0 Auth & RBAC", ["• NextAuth / Jose JWT", "• Verify Credentials", "• Role Guarding"]),
    ("2.0 AI Triage Engine", ["• OpenRouter API", "• LLaMA-3.3-70B", "• Severity & Category"]),
    ("3.0 Geo & Dedup", ["• OpenFreeMap Pin", "• Nominatim Reverse", "• Radius Check SQL"]),
    ("4.0 SLA & Analytics", ["• State Transitions", "• NeonDB Audit Log", "• Executive KPIs"])
]
xs = [36, 424, 812, 1200]
for idx, (pt, pl) in enumerate(procs):
    draw_box(d, xs[idx], 115, xs[idx] + 360, 320, pt, pl, header_fill=NAVY if idx % 2 == 0 else TEAL)
    if idx < 3:
        draw_arrow_h(d, xs[idx] + 362, 215, xs[idx + 1] - 2)
draw_box(d, 360, 345, 1240, 410, "DATA STORE: NeonDB Serverless PostgreSQL (users, complaints, complaint_images, complaint_history)", [], fill=ACCENT_BG)
img.save(os.path.join(OUT_DIR, 'fig_3_3_dfd1.png'))

# 7. Figure 3.4: Level 2 DFD
img, d = new_canvas(1600, 420)
draw_header_bar(d, 1600, "Level 2 DFD — AI Complaint Structuring & Geospatial Coordinate Pipeline")
steps = [
    ("2.1 Zod Validation", ["• Sanitize raw text", "• Validate lat/lng", "• Check image MIME"]),
    ("2.2 LLaMA-3.3-70B", ["• Structured JSON", "• Extract Category", "• Recommend Severity"]),
    ("2.3 OpenFreeMap", ["• 6-decimal WGS-84", "• Reverse Geocode", "• Proximity Dedup"]),
    ("2.4 Atomic Commit", ["• Generate CL-ID", "• Insert NeonDB", "• Return Confirmation"])
]
for idx, (st, sl) in enumerate(steps):
    draw_box(d, xs[idx], 115, xs[idx] + 360, 375, st, sl, header_fill=TEAL if idx % 2 == 0 else NAVY)
    if idx < 3:
        draw_arrow_h(d, xs[idx] + 362, 245, xs[idx + 1] - 2)
img.save(os.path.join(OUT_DIR, 'fig_3_4_dfd2.png'))

# 8. Figure 4.1: Testing Pyramid
img, d = new_canvas(1600, 480)
draw_header_bar(d, 1600, "Multi-Tiered Software Testing Strategy & Verification Pyramid")
tiers = [
    (520, 105, 1080, 185, "Tier 4: User Acceptance Testing (UAT) — Citizen & Admin Workflows", TEAL),
    (380, 200, 1220, 280, "Tier 3: End-to-End System Testing — Full Ticket Lifecycle & SLA Transitions", NAVY),
    (240, 295, 1360, 375, "Tier 2: Integration Testing — NeonDB SQL, OpenRouter AI, OpenFreeMap Tiles", SLATE),
    (100, 390, 1500, 460, "Tier 1: Unit & Module Testing — Zod Schemas, Jose JWT Sign/Verify, Bcrypt Salt", NAVY)
]
f_t = get_font(20, bold=True)
for x1, y1, x2, y2, lbl, col in tiers:
    d.rounded_rectangle([x1, y1, x2, y2], radius=10, fill=col)
    bbox = d.textbbox((0, 0), lbl, font=f_t)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    d.text((x1 + (x2 - x1 - tw) / 2, y1 + (y2 - y1 - th) / 2 - 2), lbl, fill=WHITE, font=f_t)
img.save(os.path.join(OUT_DIR, 'fig_4_1_testing_pyramid.png'))

# 9. Figure 4.2: Dual Auth Pipeline
img, d = new_canvas(1600, 420)
draw_header_bar(d, 1600, "Dual NextAuth & Stateless HMAC-SHA256 JWT Authentication Pipeline")
draw_box(d, 36, 115, 410, 375, "1. Client Credentials", [
    "• Email + Password",
    "• Lowercase & trim",
    "• POST /api/auth/login"
], header_fill=SLATE)
draw_arrow_h(d, 412, 245, 478)
draw_box(d, 480, 115, 890, 375, "2. Unified User Store", [
    "• Query NeonDB users",
    "• Fallback local registry",
    "• Bcrypt hash compare"
], header_fill=NAVY)
draw_arrow_h(d, 892, 245, 958)
draw_box(d, 960, 115, 1310, 375, "3. Token Issuance", [
    "• NextAuth HTTP Cookie",
    "• Jose HS256 JWT (30d)",
    "• Runtime Secret Eval"
], header_fill=TEAL)
draw_arrow_h(d, 1312, 245, 1368)
draw_box(d, 1370, 115, 1564, 375, "4. RBAC", [
    "• CITIZEN",
    "• ADMIN",
    "• Protected"
], header_fill=NAVY)
img.save(os.path.join(OUT_DIR, 'fig_4_2_auth_pipeline.png'))

# 10. Figure A-1: Menu Flow Diagram
img, d = new_canvas(1600, 460)
draw_header_bar(d, 1600, "App Root (<RootLayout> + <Navbar> + Dual Auth Provider)")
draw_box(d, 40, 115, 510, 425, "Public Gateway Routes", [
    "• Home Landing Page (/)",
    "• Public Issues Directory (/issues)",
    "• Community Vector Map (/map)",
    "• Sign In (/login)",
    "• Registration (/register)"
], header_fill=SLATE)
draw_box(d, 560, 115, 1040, 425, "Citizen Portal (/dashboard)", [
    "• Personal Grievance Overview",
    "• Report New Issue (/dashboard/report)",
    "• AI Assistant & Pin Picker",
    "• NeonDB Photo Attachment",
    "• Live Ticket Audit Timeline"
], header_fill=TEAL)
draw_box(d, 1090, 115, 1560, 425, "Admin Portal (/admin)", [
    "• Executive KPI Dashboard",
    "• Priority Triage Queue",
    "• SLA Status Transitions",
    "• Internal Inspection Remarks",
    "• Recharts Category Analytics"
], header_fill=NAVY)
img.save(os.path.join(OUT_DIR, 'fig_a1_menu_flow.png'))

# 11. Figure A-2: Structure Chart
img, d = new_canvas(1600, 460)
draw_header_bar(d, 1600, "1.0 CivicLens Full-Stack Application — Modular Structure Chart")
cols = [
    ("1.1 Security & Auth", ["• src/lib/auth.ts", "• src/lib/jwt.ts", "• src/lib/user-store.ts", "• RBAC Middleware"]),
    ("1.2 Citizen Modules", ["• complaint-form.tsx", "• ai.service.ts", "• location-picker", "• image-uploader.tsx"]),
    ("1.3 Admin Modules", ["• /admin Dashboard", "• Triage Filters", "• SLA State Machine", "• Recharts Analytics"]),
    ("1.4 NeonDB Layer", ["• src/lib/db.ts", "• complaint.service.ts", "• Spatial Dedup SQL", "• 3NF Table Drivers"])
]
for idx, (ct, cl) in enumerate(cols):
    draw_box(d, xs[idx], 115, xs[idx] + 360, 425, ct, cl, header_fill=NAVY if idx % 2 == 0 else TEAL)
img.save(os.path.join(OUT_DIR, 'fig_a2_structure_chart.png'))

# 12. Figure A-3: Decision Tree
img, d = new_canvas(1600, 440)
draw_header_bar(d, 1600, "AI Categorization, Severity Classification & Escalation Decision Tree")
draw_box(d, 40, 115, 440, 405, "1. Citizen Input Check", [
    "• Text >= 10 chars?",
    "  -> NO: HTTP 400 Warning",
    "  -> YES: Proceed to AI",
    "• Lat/Lng valid WGS-84?",
    "  -> Prompt OpenRouter"
], header_fill=SLATE)
draw_arrow_h(d, 444, 260, 526, "Valid")
draw_box(d, 530, 115, 1020, 405, "2. LLaMA-3.3-70B Analysis", [
    "• Hazard = Structural / Live Wire",
    "  / Main Pipe Burst?",
    "  -> YES: CRITICAL (24h SLA)",
    "• Traffic / Sanitation Disruption?",
    "  -> YES: HIGH (48h SLA)"
], header_fill=TEAL)
draw_arrow_h(d, 1024, 260, 1106, "Score")
draw_box(d, 1110, 115, 1560, 405, "3. Dedup & Assignment", [
    "• Spatial Radius Match?",
    "  -> YES: Flag Potential Dup",
    "• Routine Defect / Minor?",
    "  -> MEDIUM (5d) / LOW (10d)",
    "• Route to Ward Queue"
], header_fill=NAVY)
img.save(os.path.join(OUT_DIR, 'fig_a3_decision_tree.png'))

print("Generated all 12 architectural diagrams in", OUT_DIR)
