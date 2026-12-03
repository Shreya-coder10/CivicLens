import os
import math
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = r'C:\Users\shrey\CivicLens\public\diagrams'
os.makedirs(OUT_DIR, exist_ok=True)

def get_font(size, bold=False):
    candidates = [
        r'C:\Windows\Fonts\arialbd.ttf' if bold else r'C:\Windows\Fonts\arial.ttf',
        r'C:\Windows\Fonts\calibrib.ttf' if bold else r'C:\Windows\Fonts\calibri.ttf',
    ]
    for c in candidates:
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()

BLACK = (15, 23, 42)
WHITE = (255, 255, 255)
SHADOW = (148, 163, 184)

def draw_centered_text(draw, cx, cy, text, font, fill=BLACK, underline=False):
    lines = text.split('\n')
    line_heights = []
    line_widths = []
    for ln in lines:
        bb = draw.textbbox((0, 0), ln, font=font)
        line_widths.append(bb[2] - bb[0])
        line_heights.append(bb[3] - bb[1] + 4)
    total_h = sum(line_heights)
    y = cy - total_h / 2
    for idx, ln in enumerate(lines):
        w = line_widths[idx]
        x = cx - w / 2
        draw.text((x, y), ln, font=font, fill=fill)
        if underline:
            draw.line([x, y + line_heights[idx], x + w, y + line_heights[idx]], fill=fill, width=2)
        y += line_heights[idx]

def draw_arrow(draw, x1, y1, x2, y2, color=BLACK, width=2, head=11):
    draw.line([x1, y1, x2, y2], fill=color, width=width)
    ang = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(ang - math.pi / 6), y2 - head * math.sin(ang - math.pi / 6))
    p2 = (x2 - head * math.cos(ang + math.pi / 6), y2 - head * math.sin(ang + math.pi / 6))
    draw.polygon([(x2, y2), p1, p2], fill=color)

# ==============================================================================
# 1. DFD LEVEL 0 (Reference: light-blue rectangles + central circle + shadows)
# ==============================================================================
W, H = 1600, 760
img = Image.new('RGB', (W, H), WHITE)
d = ImageDraw.Draw(img)
BLUE_FILL = (153, 204, 255)
f_node = get_font(26, bold=True)
f_lbl = get_font(22, bold=False)

def shadow_rect(x1, y1, x2, y2, text):
    d.rectangle([x1 + 10, y1 + 10, x2 + 10, y2 + 10], fill=SHADOW)
    d.rectangle([x1, y1, x2, y2], fill=BLUE_FILL, outline=BLACK, width=2)
    draw_centered_text(d, (x1 + x2) / 2, (y1 + y2) / 2, text, f_node)

# Left entities
shadow_rect(60, 70, 340, 210, "Citizen")
shadow_rect(60, 310, 340, 450, "Municipal\nAdmin")
shadow_rect(60, 550, 340, 690, "AI & Map\nAPIs")

# Right outputs/entities
shadow_rect(1260, 70, 1540, 210, "Ticket & SLA\nTracker")
shadow_rect(1260, 310, 1540, 450, "Admin Triage\n& Analytics")
shadow_rect(1260, 550, 1540, 690, "NeonDB\n3NF Store")

# Center circle
cx, cy, r = 800, 380, 145
d.ellipse([cx - r + 12, cy - r + 12, cx + r + 12, cy + r + 12], fill=SHADOW)
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BLUE_FILL, outline=BLACK, width=2)
draw_centered_text(d, cx, cy, "0.0\nCivicLens\nPlatform", f_node)

# Arrows
draw_arrow(d, 340, 140, cx - r * 0.78, cy - r * 0.62, width=3)
d.text((425, 130), "Complaint & Pin", font=f_lbl, fill=BLACK)

draw_arrow(d, 340, 380, cx - r, cy, width=3)
d.text((385, 342), "Triage Actions", font=f_lbl, fill=BLACK)

draw_arrow(d, 340, 620, cx - r * 0.78, cy + r * 0.62, width=3)
d.text((420, 600), "AI Score & Tiles", font=f_lbl, fill=BLACK)

draw_arrow(d, cx + r * 0.78, cy - r * 0.62, 1260, 140, width=3)
d.text((995, 130), "Status & History", font=f_lbl, fill=BLACK)

draw_arrow(d, cx + r, cy, 1260, 380, width=3)
d.text((1015, 342), "KPIs & Queue", font=f_lbl, fill=BLACK)

draw_arrow(d, cx + r * 0.78, cy + r * 0.62, 1260, 620, width=3)
d.text((995, 600), "Verified Records", font=f_lbl, fill=BLACK)

img.save(os.path.join(OUT_DIR, 'fig_3_2_dfd0.png'))

# ==============================================================================
# 2. DFD LEVEL 1 (Reference: B&W oval entity, numbered-corner boxes, open data stores)
# ==============================================================================
W, H = 1600, 920
img = Image.new('RGB', (W, H), WHITE)
d = ImageDraw.Draw(img)
f_t = get_font(24, bold=True)
f_s = get_font(20, bold=False)

def draw_proc_box(x1, y1, x2, y2, num, label):
    d.rectangle([x1, y1, x2, y2], fill=WHITE, outline=BLACK, width=2)
    d.rectangle([x1, y1, x1 + 48, y1 + 42], fill=WHITE, outline=BLACK, width=2)
    draw_centered_text(d, x1 + 24, y1 + 21, str(num), f_t)
    draw_centered_text(d, (x1 + x2) / 2 + 12, (y1 + y2) / 2 + 8, label, f_t)

def draw_datastore(x1, y1, x2, y2, did, label):
    # Open right rectangle with ID box on left
    d.line([x1, y1, x2, y1], fill=BLACK, width=2)
    d.line([x1, y2, x2, y2], fill=BLACK, width=2)
    d.line([x1, y1, x1, y2], fill=BLACK, width=2)
    d.line([x1 + 72, y1, x1 + 72, y2], fill=BLACK, width=2)
    draw_centered_text(d, x1 + 36, (y1 + y2) / 2, did, f_t)
    draw_centered_text(d, (x1 + 72 + x2) / 2, (y1 + y2) / 2, label, f_s)

# Left external entity oval
d.ellipse([60, 320, 340, 460], fill=WHITE, outline=BLACK, width=2)
draw_centered_text(d, 200, 390, "Citizen /\nAdmin", f_t)

# Processes
draw_proc_box(580, 90, 880, 220, "1", "Validate &\nAuth JWT")
draw_proc_box(580, 330, 880, 460, "2", "AI Triage &\nGeo Pinning")
draw_proc_box(580, 570, 880, 700, "3", "Commit &\nSLA Dispatch")

# Data stores on right
draw_datastore(1150, 120, 1520, 195, "D1", "users (NeonDB)")
draw_datastore(1150, 330, 1520, 405, "D2", "complaints")
draw_datastore(1150, 510, 1520, 585, "D3", "complaint_images")
draw_datastore(1150, 690, 1520, 765, "D4", "complaint_history")

# Orthogonal arrows matching Reference Image 2
# Citizen -> Process 1
d.line([200, 320, 200, 155], fill=BLACK, width=2)
draw_arrow(d, 200, 155, 580, 155, width=2)
d.text((255, 120), "Login / Complaint Request", font=f_s, fill=BLACK)

# Invalid feedback from Process 1 -> Citizen
d.line([730, 220, 730, 275], fill=BLACK, width=2)
d.line([730, 275, 290, 275], fill=BLACK, width=2)
draw_arrow(d, 290, 275, 290, 342, width=2)
d.text((405, 243), "Invalid / Unauthorized", font=f_s, fill=BLACK)

# Process 1 <-> D1
draw_arrow(d, 880, 155, 1150, 155, width=2)
d.text((925, 122), "Verify Credentials", font=f_s, fill=BLACK)

# Process 1 -> Process 2
draw_arrow(d, 730, 220, 730, 330, width=2)
d.text((745, 285), "Valid Session", font=f_s, fill=BLACK)

# Process 2 -> D2 & D2 -> Process 2
draw_arrow(d, 880, 368, 1150, 368, width=2)
d.text((915, 336), "Dedup Query", font=f_s, fill=BLACK)

# Process 2 -> Process 3
draw_arrow(d, 730, 460, 730, 570, width=2)
d.text((745, 502), "Structured Ticket", font=f_s, fill=BLACK)

# Process 3 -> D2, D3, D4
draw_arrow(d, 880, 600, 1150, 385, width=2)
d.text((925, 435), "Save Ticket", font=f_s, fill=BLACK)

draw_arrow(d, 880, 625, 1150, 548, width=2)
d.text((925, 535), "Photo Payload", font=f_s, fill=BLACK)

draw_arrow(d, 880, 660, 1150, 728, width=2)
d.text((935, 695), "Audit Entry", font=f_s, fill=BLACK)

# Process 3 -> Citizen (Confirmation / SLA Status)
d.line([580, 640, 200, 640], fill=BLACK, width=2)
draw_arrow(d, 200, 640, 200, 460, width=2)
d.text((280, 608), "Ticket Reference & SLA Status", font=f_s, fill=BLACK)

img.save(os.path.join(OUT_DIR, 'fig_3_3_dfd1.png'))

# ==============================================================================
# 3. DFD LEVEL 2 (Reference: light-blue circles + dark-blue center + open stores)
# ==============================================================================
W, H = 1600, 880
img = Image.new('RGB', (W, H), WHITE)
d = ImageDraw.Draw(img)
LT_BLUE = (204, 229, 255)
DK_BLUE = (96, 165, 250)
OUTLINE_B = (37, 99, 235)

def draw_circle(cx, cy, rad, text, dark=False):
    d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad],
              fill=DK_BLUE if dark else LT_BLUE, outline=OUTLINE_B, width=2)
    draw_centered_text(d, cx, cy, text, get_font(20, bold=dark))

def draw_blue_store(x1, y1, x2, y2, text):
    # Open left/right horizontal bars style
    d.rectangle([x1, y1, x2, y2], fill=LT_BLUE, outline=None)
    d.line([x1, y1, x2, y1], fill=OUTLINE_B, width=2)
    d.line([x1, y2, x2, y2], fill=OUTLINE_B, width=2)
    d.line([x1, y1, x1, y2], fill=OUTLINE_B, width=2)
    draw_centered_text(d, (x1 + x2) / 2, (y1 + y2) / 2, text, get_font(19, bold=False))

def draw_entity_box(x1, y1, x2, y2, text):
    d.rectangle([x1, y1, x2, y2], fill=LT_BLUE, outline=OUTLINE_B, width=2)
    draw_centered_text(d, (x1 + x2) / 2, (y1 + y2) / 2, text, get_font(21, bold=True))

# Left Entity
draw_entity_box(40, 380, 220, 470, "Citizen")

# Top Data Stores
draw_blue_store(250, 70, 460, 140, "users")
draw_blue_store(500, 70, 710, 140, "ai_prompts")
draw_blue_store(1060, 70, 1280, 140, "complaints")

# Bottom Data Stores
draw_blue_store(50, 710, 260, 780, "map_tiles")
draw_blue_store(380, 750, 610, 820, "complaint_images")
draw_blue_store(740, 750, 990, 820, "complaint_history")

# Center Dark Blue Circle
draw_circle(800, 425, 115, "2.0\nComplaint\nTriage Engine", dark=True)

# Surrounding Light Blue Circles
draw_circle(440, 425, 92, "2.1\nZod Input\nSanitizer")
draw_circle(1140, 425, 92, "2.2\nLLaMA 3.3\nAI Triage")
draw_circle(1470, 140, 88, "2.3\nSpatial\nDedup")
draw_circle(1470, 710, 88, "2.4\nSLA &\nConfirm")
draw_circle(800, 650, 85, "2.5\nPhoto &\nAudit")
draw_circle(440, 635, 85, "2.6\nOpenFreeMap\nPinning")

# Arrows connecting them cleanly
draw_arrow(d, 220, 425, 348, 425, color=BLACK, width=2)
draw_arrow(d, 348, 405, 220, 405, color=BLACK, width=2)
draw_arrow(d, 355, 140, 420, 335, color=BLACK, width=2)
draw_arrow(d, 580, 140, 475, 340, color=BLACK, width=2)

draw_arrow(d, 532, 425, 685, 425, color=BLACK, width=2)
draw_arrow(d, 915, 425, 1048, 425, color=BLACK, width=2)

draw_arrow(d, 1140, 333, 1140, 140, color=BLACK, width=2)
draw_arrow(d, 1280, 105, 1384, 105, color=BLACK, width=2)
draw_arrow(d, 1210, 360, 1400, 200, color=BLACK, width=2)
draw_arrow(d, 1470, 228, 1470, 622, color=BLACK, width=2)

draw_arrow(d, 800, 540, 800, 565, color=BLACK, width=2)
draw_arrow(d, 885, 650, 1382, 710, color=BLACK, width=2)
draw_arrow(d, 845, 725, 845, 750, color=BLACK, width=2)
draw_arrow(d, 610, 785, 735, 705, color=BLACK, width=2)

draw_arrow(d, 260, 745, 365, 675, color=BLACK, width=2)
draw_arrow(d, 440, 550, 440, 517, color=BLACK, width=2)

img.save(os.path.join(OUT_DIR, 'fig_3_4_dfd2.png'))

# ==============================================================================
# 4. MENU FLOW DIAGRAM (Reference: B&W Flowchart with Start, Auth Loop, Menu Box, Choices)
# ==============================================================================
W, H = 1400, 1750
img = Image.new('RGB', (W, H), WHITE)
d = ImageDraw.Draw(img)
f_fc = get_font(23, bold=False)
f_fcb = get_font(23, bold=True)

def draw_diamond(cx, cy, rx, ry, text):
    pts = [(cx, cy - ry), (cx + rx, cy), (cx, cy + ry), (cx - rx, cy)]
    d.polygon(pts, fill=WHITE, outline=BLACK, width=2)
    draw_centered_text(d, cx, cy, text, f_fc)

# Start oval
d.ellipse([430, 30, 630, 100], fill=WHITE, outline=BLACK, width=2)
draw_centered_text(d, 530, 65, "Start", f_fcb)
draw_arrow(d, 530, 100, 530, 140, width=2)

# Read Credentials
d.rectangle([280, 140, 780, 240], fill=WHITE, outline=BLACK, width=2)
draw_centered_text(d, 530, 190, "Read email, password &\nuser role (Citizen / Admin)", f_fc)
draw_arrow(d, 530, 240, 530, 290, width=2)

# User valid? diamond
draw_diamond(530, 365, 160, 75, "User\nvalid?")
# NO loop back
d.line([690, 365, 950, 365], fill=BLACK, width=2)
d.text((740, 330), "NO", font=f_fcb, fill=BLACK)
d.line([950, 365, 950, 190], fill=BLACK, width=2)
draw_arrow(d, 950, 190, 780, 190, width=2)

draw_arrow(d, 530, 440, 530, 485, width=2)
d.text((545, 445), "YES", font=f_fcb, fill=BLACK)

# Select Portal / Session
d.rectangle([340, 485, 720, 555], fill=WHITE, outline=BLACK, width=2)
draw_centered_text(d, 530, 520, "Issue JWT & Session", f_fc)
draw_arrow(d, 530, 555, 530, 620, width=2)

# Connector H
d.ellipse([50, 560, 145, 620], fill=WHITE, outline=BLACK, width=2)
draw_centered_text(d, 97, 590, "H", f_fcb)
draw_arrow(d, 145, 590, 530, 590, width=2)

# Menu Box
d.rectangle([270, 620, 790, 990], fill=WHITE, outline=BLACK, width=2)
draw_centered_text(d, 530, 650, "CivicLens Menu", f_fcb, underline=True)
menu_items = [
    "1. Public Landing & Info",
    "2. Public Issues Directory",
    "3. Community Vector Map",
    "4. Citizen Portal Dashboard",
    "5. Report New Issue (AI + Pin)",
    "6. Admin Triage Queue",
    "7. Executive Analytics KPIs",
    "8. Sign Out / Exit",
    "Select choice"
]
my = 685
for item in menu_items:
    d.text((310, my), item, font=f_fc, fill=BLACK)
    my += 33

draw_arrow(d, 530, 990, 530, 1030, width=2)

# Left cascade Choices 1..5
choices_left = [("Choice = 1", "A", 1085), ("Choice = 2", "B", 1210), ("Choice = 3", "C", 1335), ("Choice = 4", "D", 1460), ("Choice = 5", "E", 1585)]
for idx, (clbl, circ, cy_c) in enumerate(choices_left):
    draw_diamond(530, cy_c, 150, 48, clbl)
    draw_arrow(d, 680, cy_c, 770, cy_c, width=2)
    d.ellipse([770, cy_c - 30, 830, cy_c + 30], fill=WHITE, outline=BLACK, width=2)
    draw_centered_text(d, 800, cy_c, circ, f_fcb)
    if idx < len(choices_left) - 1:
        draw_arrow(d, 530, cy_c + 48, 530, choices_left[idx + 1][2] - 48, width=2)

# Route bottom of Choice 5 up to right column Choice 6, 7, Stop
d.line([530, 1633, 530, 1695], fill=BLACK, width=2)
d.line([530, 1695, 920, 1695], fill=BLACK, width=2)
d.line([920, 1695, 920, 1005], fill=BLACK, width=2)
d.line([920, 1005, 1090, 1005], fill=BLACK, width=2)
draw_arrow(d, 1090, 1005, 1090, 1037, width=2)

choices_right = [("Choice = 6", "F", 1085), ("Choice = 7", "G", 1210)]
for idx, (clbl, circ, cy_c) in enumerate(choices_right):
    draw_diamond(1090, cy_c, 150, 48, clbl)
    draw_arrow(d, 1240, cy_c, 1300, cy_c, width=2)
    d.ellipse([1300, cy_c - 30, 1360, cy_c + 30], fill=WHITE, outline=BLACK, width=2)
    draw_centered_text(d, 1330, cy_c, circ, f_fcb)
    draw_arrow(d, 1090, cy_c + 48, 1090, cy_c + 77, width=2)

# Stop oval
d.ellipse([990, 1287, 1190, 1355], fill=WHITE, outline=BLACK, width=2)
draw_centered_text(d, 1090, 1321, "Stop", f_fcb)

img.save(os.path.join(OUT_DIR, 'fig_a1_menu_flow.png'))

# ==============================================================================
# 5. CHEN ERD (Reference: Green Entities, Blue Diamonds, Pink Attribute Ovals)
# ==============================================================================
W, H = 1880, 1180
img = Image.new('RGB', (W, H), WHITE)
d = ImageDraw.Draw(img)

ENT_BG = (167, 243, 208)
ENT_BD = (22, 163, 74)
REL_BG = (191, 219, 254)
REL_BD = (59, 130, 246)
ATT_BG = (252, 231, 243)
ATT_BD = (219, 39, 119)
PK_BD  = (220, 38, 38)

f_ent = get_font(23, bold=True)
f_rel = get_font(20, bold=True)
f_att = get_font(18, bold=False)
f_pk  = get_font(18, bold=True)
f_crd = get_font(22, bold=True)

def draw_chen_entity(cx, cy, w, h, text):
    d.rectangle([cx - w/2, cy - h/2, cx + w/2, cy + h/2], fill=ENT_BG, outline=ENT_BD, width=3)
    draw_centered_text(d, cx, cy, text, f_ent)

def draw_chen_rel(cx, cy, rx, ry, text):
    pts = [(cx, cy - ry), (cx + rx, cy), (cx, cy + ry), (cx - rx, cy)]
    d.polygon(pts, fill=REL_BG, outline=REL_BD, width=3)
    draw_centered_text(d, cx, cy, text, f_rel)

def draw_chen_attr(cx, cy, text, is_pk=False, target_xy=None):
    if target_xy:
        d.line([cx, cy, target_xy[0], target_xy[1]], fill=(100, 116, 139), width=2)
    rw, rh = 104, 31
    d.ellipse([cx - rw, cy - rh, cx + rw, cy + rh],
              fill=ATT_BG, outline=PK_BD if is_pk else ATT_BD, width=3 if is_pk else 2)
    draw_centered_text(d, cx, cy, text, f_pk if is_pk else f_att, underline=is_pk)

# Entities coordinates
U_X, U_Y = 380, 290
C_X, C_Y = 920, 290
I_X, I_Y = 1440, 290
H_X, H_Y = 580, 830
R_X, R_Y = 1260, 830

# Connect attributes first (so lines go behind ovals/entities)
u_attrs = [("id (PK)", True, 130, 90), ("email", False, 130, 170), ("password_hash", False, 130, 250),
           ("full_name", False, 130, 330), ("role", False, 130, 410), ("created_at", False, 130, 490)]
for txt, pk, ax, ay in u_attrs:
    draw_chen_attr(ax, ay, txt, pk, (U_X, U_Y))

c_attrs = [("id (PK)", True, 680, 75), ("reference_id", False, 920, 75), ("title", False, 1160, 75),
           ("category", False, 670, 160), ("severity", False, 1170, 160),
           ("latitude", False, 650, 455), ("longitude", False, 1190, 455), ("status / sla", False, 920, 515)]
for txt, pk, ax, ay in c_attrs:
    draw_chen_attr(ax, ay, txt, pk, (C_X, C_Y))

i_attrs = [("id (PK)", True, 1730, 110), ("s3_key", False, 1730, 200), ("url (Base64)", False, 1730, 290),
           ("mime_type", False, 1730, 380), ("file_size", False, 1730, 470)]
for txt, pk, ax, ay in i_attrs:
    draw_chen_attr(ax, ay, txt, pk, (I_X, I_Y))

h_attrs = [("id (PK)", True, 280, 740), ("previous_status", False, 280, 830), ("new_status", False, 280, 920),
           ("changed_by", False, 480, 1020), ("changed_at", False, 700, 1020)]
for txt, pk, ax, ay in h_attrs:
    draw_chen_attr(ax, ay, txt, pk, (H_X, H_Y))

r_attrs = [("id (PK)", True, 1570, 740), ("remark_text", False, 1570, 830), ("is_internal", False, 1570, 920),
           ("admin_id", False, 1150, 1020), ("created_at", False, 1380, 1020)]
for txt, pk, ax, ay in r_attrs:
    draw_chen_attr(ax, ay, txt, pk, (R_X, R_Y))

# Relationship lines
d.line([U_X, U_Y, C_X, C_Y], fill=BLACK, width=3)
d.line([C_X, C_Y, I_X, I_Y], fill=BLACK, width=3)
d.line([C_X, C_Y, H_X, H_Y], fill=BLACK, width=3)
d.line([C_X, C_Y, R_X, R_Y], fill=BLACK, width=3)

# Draw Entities on top
draw_chen_entity(U_X, U_Y, 190, 74, "Users")
draw_chen_entity(C_X, C_Y, 220, 74, "Complaints")
draw_chen_entity(I_X, I_Y, 220, 74, "Complaint_\nImages")
draw_chen_entity(H_X, H_Y, 240, 74, "Complaint_\nHistory")
draw_chen_entity(R_X, R_Y, 230, 74, "Admin_\nRemarks")

# Draw Relationship Diamonds + Cardinalities
draw_chen_rel(645, 290, 78, 52, "Files")
d.text((505, 255), "1", font=f_crd, fill=BLACK)
d.text((775, 255), "n", font=f_crd, fill=BLACK)

draw_chen_rel(1180, 290, 82, 52, "Has")
d.text((1055, 255), "1", font=f_crd, fill=BLACK)
d.text((1295, 255), "n", font=f_crd, fill=BLACK)

draw_chen_rel(740, 580, 82, 52, "Logs")
d.text((835, 395), "1", font=f_crd, fill=BLACK)
d.text((620, 745), "n", font=f_crd, fill=BLACK)

draw_chen_rel(1100, 580, 82, 52, "Notes")
d.text((995, 395), "1", font=f_crd, fill=BLACK)
d.text((1195, 745), "n", font=f_crd, fill=BLACK)

img.save(os.path.join(OUT_DIR, 'fig_3_1_erd.png'))
print("Successfully generated all 5 reference-style diagrams!")
