from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 230)
INK = (24, 24, 24)
RED = (176, 32, 32)
BLUE = (28, 78, 140)
TEAL = (0, 112, 120)
GOLD = (150, 105, 0)
DARK = (30, 30, 34)
BOX = (255, 252, 244)
OCEAN = (213, 232, 246)
LAND = (238, 220, 170)
LAND_EDGE = (92, 78, 45)
WHITE = (255, 255, 255)
YELLOW = (250, 205, 60)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def tw(draw, text, font):
    box = draw.textbbox((0, 0), text, font=font)
    return box[2] - box[0]


def wrap(draw, text, font, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if tw(draw, trial, font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def wrapped(draw, x, y, text, font, max_w, fill=INK, leading=4, max_lines=None):
    lines = wrap(draw, text, font, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += font.size + leading
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# Masthead
d.line((28, 20, 996, 20), fill=INK, width=3)
d.text((28, 28), "WORLD NEWS IN ONE IMAGE", font=F(SANS_B, 17), fill=RED)
d.text((830, 28), "No. 20261129", font=F(SANS_B, 15), fill=INK)
d.text((28, 50), "SUNDAY 29 NOVEMBER 2026", font=F(SERIF_B, 52), fill=INK)
d.line((28, 118, 996, 118), fill=INK, width=2)

# Lead story: Spain election with seat bars
d.rounded_rectangle((28, 130, 996, 308), radius=10, fill=DARK)
d.text((48, 144), "LEAD: SPAIN TURNS RIGHT", font=F(SANS_B, 40), fill=WHITE)
d.text((48, 192), "Sánchez concedes after 8 years as prime minister.", font=F(SANS, 21), fill=YELLOW)
seats = [("PP", 132, BLUE), ("Vox", 52, (90, 160, 60)), ("PSOE", 116, RED)]
bx = 48
for name, n, color in seats:
    bw = int(n * 2.2)
    d.rectangle((bx, 232, bx + bw, 262), fill=color)
    d.text((bx, 238), f"{name} {n}", font=F(SANS_B, 17), fill=WHITE)
    bx += bw + 10
d.text((48, 272), "Right bloc 184 of 350 seats — a governing majority.", font=F(SANS_B, 19), fill=WHITE)

# World map
mx, my, mw, mh = 28, 322, 968, 196
d.rounded_rectangle((mx, my, mx + mw, my + mh), radius=10, fill=OCEAN, outline=(70, 70, 70), width=1)
d.text((mx + 14, my + 10), "WHERE THE DAY MOVED", font=F(SANS_B, 15), fill=BLUE)


def P(points):
    return [(mx + int(px * mw), my + int(py * mh)) for px, py in points]


continents = [
    [(0.035, 0.38), (0.07, 0.26), (0.13, 0.20), (0.21, 0.18), (0.28, 0.23), (0.305, 0.32), (0.27, 0.42), (0.285, 0.48), (0.24, 0.52), (0.20, 0.58), (0.175, 0.51), (0.14, 0.53), (0.11, 0.46), (0.06, 0.45)],
    [(0.20, 0.62), (0.245, 0.57), (0.30, 0.62), (0.315, 0.72), (0.285, 0.86), (0.25, 0.96), (0.225, 0.84), (0.195, 0.72)],
    [(0.445, 0.34), (0.47, 0.25), (0.505, 0.21), (0.545, 0.24), (0.56, 0.31), (0.535, 0.38), (0.50, 0.40), (0.475, 0.37), (0.455, 0.39)],
    [(0.455, 0.48), (0.50, 0.44), (0.555, 0.45), (0.59, 0.53), (0.575, 0.67), (0.55, 0.81), (0.525, 0.89), (0.50, 0.76), (0.465, 0.64), (0.45, 0.55)],
    [(0.555, 0.28), (0.62, 0.20), (0.72, 0.17), (0.83, 0.20), (0.895, 0.29), (0.885, 0.39), (0.84, 0.45), (0.805, 0.51), (0.78, 0.59), (0.755, 0.51), (0.72, 0.57), (0.69, 0.48), (0.655, 0.58), (0.625, 0.47), (0.59, 0.43), (0.565, 0.36)],
    [(0.755, 0.63), (0.795, 0.61), (0.83, 0.65), (0.80, 0.70), (0.76, 0.68)],
    [(0.805, 0.74), (0.86, 0.71), (0.905, 0.75), (0.91, 0.83), (0.865, 0.89), (0.82, 0.87), (0.80, 0.80)],
]
for pts in continents:
    d.polygon(P(pts), fill=LAND, outline=LAND_EDGE)


def M(px, py, label, dx=8, dy=-9):
    x, y = mx + int(px * mw), my + int(py * mh)
    d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=RED, outline=WHITE, width=2)
    d.text((x + dx, y + dy), label, font=F(SANS_B, 13), fill=INK)


M(0.475, 0.36, "SPAIN", -52, -16)
M(0.54, 0.30, "UKRAINE", 8, -14)
M(0.565, 0.42, "GAZA", -8, 8)
M(0.625, 0.44, "HORMUZ", 8, -9)
M(0.535, 0.63, "CONGO", 8, -7)
M(0.70, 0.50, "MYANMAR", -84, 6)
M(0.79, 0.34, "BEIJING", 8, -14)
M(0.145, 0.44, "LOS ANGELES", -96, 6)

# Story cards
cards = [
    ("WAR", RED, "MINES HIT HORMUZ TANKERS",
     "Iran says oil tankers struck mines in the strait as the US blockade continues."),
    ("WAR", RED, "1,246 DRONES DOWNED",
     "Russia claims a record drone night over Ukraine; strikes kill at least 10."),
    ("MIDDLE EAST", GOLD, "GAZA FORCE PILOT APPROVED",
     "Israel approves a pilot international force in Gaza to disarm Hamas."),
    ("MIDDLE EAST", GOLD, "PAKISTAN TROOPS TO SAUDI",
     "Troops deploy to bolster Saudi defences against Houthi attacks."),
    ("HEALTH", TEAL, "EBOLA DEATHS PASS 6,000",
     "DR Congo's worst outbreak reaches 6,025 deaths, likely an undercount."),
    ("JUSTICE", BLUE, "DUTERTE TRIAL OPENS AT ICC",
     "The ex-Philippine president faces crimes-against-humanity charges in The Hague."),
    ("ASIA", BLUE, "KIM JONG UN TO VISIT CHINA",
     "Beijing announces a state visit by North Korea's leader at Xi's invitation."),
    ("MONEY", TEAL, "BIGGEST US BANK FAILURE",
     "United Fidelity Bank seized — largest since 2024; Congress faces a Dec 11 funding deadline."),
]

def icon(draw, kind, cx, cy, color):
    if kind == "tanker":
        draw.polygon([(cx - 20, cy + 6), (cx + 20, cy + 6), (cx + 14, cy + 14), (cx - 14, cy + 14)], fill=color)
        draw.rectangle((cx - 6, cy - 8, cx + 8, cy + 6), fill=color)
        draw.line((cx - 22, cy + 19, cx + 22, cy + 19), fill=BLUE, width=3)
    elif kind == "drone":
        for dx, dy in ((-13, -9), (13, -9), (-13, 9), (13, 9)):
            draw.ellipse((cx + dx - 6, cy + dy - 6, cx + dx + 6, cy + dy + 6), outline=color, width=3)
        draw.line((cx - 13, cy - 9, cx + 13, cy + 9), fill=color, width=3)
        draw.line((cx + 13, cy - 9, cx - 13, cy + 9), fill=color, width=3)
        draw.ellipse((cx - 4, cy - 4, cx + 4, cy + 4), fill=color)
    elif kind == "shield":
        draw.polygon([(cx, cy - 16), (cx + 14, cy - 10), (cx + 14, cy + 4), (cx, cy + 17), (cx - 14, cy + 4), (cx - 14, cy - 10)], fill=color)
        draw.line((cx - 6, cy, cx - 1, cy + 6), fill=WHITE, width=3)
        draw.line((cx - 1, cy + 6, cx + 7, cy - 6), fill=WHITE, width=3)
    elif kind == "plane":
        draw.polygon([(cx - 20, cy + 4), (cx + 20, cy - 6), (cx + 6, cy + 2), (cx + 10, cy + 12), (cx + 2, cy + 8), (cx - 8, cy + 12), (cx - 6, cy + 2)], fill=color)
    elif kind == "virus":
        draw.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=color)
        for dx, dy in ((0, -16), (11, -11), (16, 0), (11, 11), (0, 16), (-11, 11), (-16, 0), (-11, -11)):
            draw.line((cx, cy, cx + dx, cy + dy), fill=color, width=3)
            draw.ellipse((cx + dx - 3, cy + dy - 3, cx + dx + 3, cy + dy + 3), fill=color)
    elif kind == "scales":
        draw.line((cx, cy - 15, cx, cy + 12), fill=color, width=3)
        draw.line((cx - 16, cy - 10, cx + 16, cy - 10), fill=color, width=3)
        draw.polygon([(cx - 16, cy - 10), (cx - 22, cy + 2), (cx - 10, cy + 2)], outline=color, width=3)
        draw.polygon([(cx + 16, cy - 10), (cx + 10, cy + 2), (cx + 22, cy + 2)], outline=color, width=3)
        draw.line((cx - 8, cy + 15, cx + 8, cy + 15), fill=color, width=3)
    elif kind == "flag":
        draw.line((cx - 10, cy - 16, cx - 10, cy + 16), fill=color, width=3)
        draw.polygon([(cx - 10, cy - 16), (cx + 16, cy - 10), (cx - 10, cy - 3)], fill=color)
    elif kind == "bank":
        draw.polygon([(cx - 18, cy - 6), (cx, cy - 16), (cx + 18, cy - 6)], fill=color)
        for dx in (-13, -4, 5, 13):
            draw.rectangle((cx + dx - 2, cy - 3, cx + dx + 2, cy + 10), fill=color)
        draw.line((cx - 18, cy + 14, cx + 18, cy + 14), fill=color, width=3)


icons = ["tanker", "drone", "shield", "plane", "virus", "scales", "flag", "bank"]
card_w, card_h = 472, 92
gx, gy = 28, 532
for i, (tag, color, head, body) in enumerate(cards):
    x = gx + (i % 2) * (card_w + 24)
    y = gy + (i // 2) * (card_h + 10)
    d.rounded_rectangle((x, y, x + card_w, y + card_h), radius=8, fill=BOX, outline=(70, 70, 70), width=1)
    d.rectangle((x, y, x + 10, y + card_h), fill=color)
    icon(d, icons[i], x + card_w - 34, y + 30, color)
    d.text((x + 20, y + 7), tag, font=F(SANS_B, 12), fill=color)
    wrapped(d, x + 20, y + 24, head, F(SANS_B, 21), card_w - 92, leading=2, max_lines=1)
    wrapped(d, x + 20, y + 52, body, F(SANS, 15), card_w - 92, leading=2, max_lines=2)

# Bottom strip
by = 952
d.line((28, by - 8, 996, by - 8), fill=INK, width=2)
d.text((28, by), "ALSO TODAY", font=F(SANS_B, 15), fill=RED)
also = [
    "Measles deaths hit a historic low, WHO says",
    "Shenzhou-23 lands: Pakistan's first astronaut returns",
    "M5.0 quake off Los Angeles; 90+ aftershocks",
    "Myanmar air raids kill at least 70 civilians",
]
for i, text in enumerate(also):
    x = 28 + (i % 2) * 484
    y = by + 24 + (i // 2) * 24
    d.text((x, y), "• " + text, font=F(SANS_B, 14), fill=INK)

img.save("entry.png")
print("saved entry.png")
