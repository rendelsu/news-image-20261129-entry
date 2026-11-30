from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 230)
INK = (24, 24, 24)
RED = (176, 32, 32)
BLUE = (28, 78, 140)
TEAL = (0, 112, 120)
GOLD = (150, 105, 0)
BOX = (255, 252, 244)
OCEAN = (213, 232, 246)
LAND = (238, 220, 170)
LAND_EDGE = (92, 78, 45)

FONT_SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FONT_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_SANS_COND = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_SANS_COND_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, text, font):
    box = draw.textbbox((0, 0), text, font=font)
    return box[2] - box[0]


def wrap(draw, text, font, max_w):
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, font, max_w, fill=INK, leading=3, max_lines=None):
    lines = wrap(draw, text, font, max_w)
    if max_lines:
        lines = lines[:max_lines]
    line_h = font.size + leading
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += line_h
    return y


def section(draw, x, y, w, h, title, items, color):
    draw.rounded_rectangle((x, y, x + w, y + h), radius=8, fill=BOX, outline=(70, 70, 70), width=1)
    draw.rectangle((x, y, x + w, y + 24), fill=color)
    draw.text((x + 8, y + 5), title, font=F(FONT_SANS_BOLD, 12), fill=(255, 255, 255))
    cy = y + 30
    head_f = F(FONT_SANS_COND_BOLD, 11)
    body_f = F(FONT_SANS_COND, 10)
    for head, body in items:
        draw.text((x + 8, cy), head, font=head_f, fill=RED if color != RED else INK)
        cy += 11
        cy = draw_wrapped(draw, x + 8, cy, body, body_f, w - 16, leading=0, max_lines=2)
        cy += 3
        if cy > y + h - 16:
            break
    return cy


def marker(draw, x, y, label, dx=6, dy=-8):
    draw.ellipse((x - 4, y - 4, x + 4, y + 4), fill=RED, outline=(255, 255, 255), width=1)
    draw.text((x + dx, y + dy), label, font=F(FONT_SANS_BOLD, 9), fill=INK)


def draw_map(draw, x, y, w, h):
    draw.rounded_rectangle((x, y, x + w, y + h), radius=10, fill=OCEAN, outline=(70, 70, 70), width=1)
    draw.text((x + 12, y + 8), "WHERE THE DAY MOVED", font=F(FONT_SANS_BOLD, 13), fill=BLUE)
    # light graticule
    for i in range(1, 8):
        gx = x + int(w * i / 8)
        draw.line((gx, y + 30, gx, y + h - 8), fill=(180, 205, 225), width=1)
    for i in range(1, 4):
        gy = y + 30 + int((h - 38) * i / 4)
        draw.line((x + 8, gy, x + w - 8, gy), fill=(180, 205, 225), width=1)

    def P(points):
        return [(x + int(px * w), y + int(py * h)) for px, py in points]

    continents = [
        # North America
        [(0.035,0.36),(0.07,0.25),(0.13,0.19),(0.21,0.17),(0.28,0.22),(0.305,0.31),(0.27,0.40),(0.285,0.46),(0.24,0.50),(0.20,0.57),(0.175,0.50),(0.14,0.52),(0.11,0.45),(0.06,0.44)],
        # South America
        [(0.20,0.60),(0.245,0.55),(0.30,0.60),(0.315,0.70),(0.285,0.85),(0.25,0.96),(0.225,0.83),(0.195,0.70)],
        # Europe
        [(0.445,0.32),(0.47,0.24),(0.505,0.20),(0.545,0.23),(0.56,0.30),(0.535,0.37),(0.50,0.39),(0.475,0.36),(0.455,0.38)],
        # Africa
        [(0.455,0.47),(0.50,0.43),(0.555,0.44),(0.59,0.52),(0.575,0.66),(0.55,0.80),(0.525,0.88),(0.50,0.75),(0.465,0.63),(0.45,0.54)],
        # Asia with India and SE Asia hints
        [(0.555,0.27),(0.62,0.19),(0.72,0.16),(0.83,0.19),(0.895,0.28),(0.885,0.38),(0.84,0.44),(0.805,0.50),(0.78,0.58),(0.755,0.50),(0.72,0.56),(0.69,0.47),(0.655,0.57),(0.625,0.46),(0.59,0.42),(0.565,0.35)],
        # Indonesia hint
        [(0.755,0.62),(0.795,0.60),(0.83,0.64),(0.80,0.69),(0.76,0.67)],
        # Australia
        [(0.805,0.73),(0.86,0.70),(0.905,0.74),(0.91,0.82),(0.865,0.88),(0.82,0.86),(0.80,0.79)],
    ]
    for pts in continents:
        draw.polygon(P(pts), fill=LAND, outline=LAND_EDGE)

    def M(px, py, label, dx=6, dy=-8):
        marker(draw, x + int(px * w), y + int(py * h), label, dx, dy)

    M(0.075, 0.30, "ALASKA", 6, -10)
    M(0.145, 0.43, "LOS ANGELES", -72, 4)
    M(0.475, 0.355, "SPAIN", -38, -14)
    M(0.535, 0.315, "UKRAINE", 6, -12)
    M(0.625, 0.435, "HORMUZ", 6, -8)
    M(0.535, 0.62, "CONGO", 6, -6)
    M(0.705, 0.50, "MYANMAR", -62, 6)
    M(0.805, 0.43, "TAIWAN", 6, -12)
    M(0.815, 0.52, "PHILIPPINES", 6, -4)
    M(0.265, 0.68, "BRAZIL", 6, -6)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# Masthead
d.line((28, 22, 996, 22), fill=INK, width=3)
d.text((28, 30), "WORLD NEWS IN ONE IMAGE", font=F(FONT_SANS_BOLD, 15), fill=RED)
d.text((700, 30), "No. 20261129", font=F(FONT_SANS_BOLD, 13), fill=INK)
d.text((28, 48), "SUNDAY 29 NOVEMBER 2026", font=F(FONT_SERIF_BOLD, 43), fill=INK)
d.text((30, 98), "Spain turns right  •  Hormuz mines  •  Ukraine drone war  •  Congo Ebola passes 6,000  •  Shenzhou-23 heads home", font=F(FONT_SANS_BOLD, 15), fill=BLUE)
d.line((28, 124, 996, 124), fill=INK, width=2)

# Map band
draw_map(d, 28, 136, 968, 205)

# Lead strip under map
d.rounded_rectangle((28, 350, 996, 404), radius=8, fill=(24, 24, 24), outline=INK)
d.text((42, 358), "LEAD: SPAIN TURNS RIGHT", font=F(FONT_SERIF_BOLD, 23), fill=(255, 255, 255))
d.text((42, 384), "Sanchez concedes as PP 134 + Vox 53 beat PSOE 115 at 92% counted; Israel unity talks fizzle; tankers burn in Hormuz.", font=F(FONT_SANS_BOLD, 13), fill=(255, 230, 150))

europe = [
    ("SPAIN", "Sanchez concedes; PP 134, PSOE 115, Vox 53 with 92% counted."),
    ("ISRAEL", "Eisenkot downplays unity after Netanyahu talks; Dec 6 deadline."),
    ("GAZA", "Israel says an initial stabilization-force pilot can enter."),
    ("JORDAN", "Court upholds death sentences for church attack that killed 9."),
    ("ALBANIA", "Student protest turns violent in Tirana; dozens injured."),
    ("CRETE", "Greece faces hard migrant influx; about 1,700 arrivals in 48h."),
]
war_asia = [
    ("UKRAINE", "Attacks kill at least 4; Moscow claims 1,000+ drones downed."),
    ("KREMLIN", "Peskov says Europe hinders Ukraine peace prospects."),
    ("HORMUZ", "Two tankers hit mines and catch fire."),
    ("RED SEA", "Houthis threaten Saudi ports after Ras Isa hit."),
    ("PAKISTAN", "Islamabad deploys troops to Saudi Arabia."),
    ("MYANMAR", "Dozens reported killed in Rakhine and Kayah strikes."),
    ("TAIWAN", "Beijing repeats reunification call after local vote."),
    ("PHILIPPINES", "Manila challenges Chinese survey off Ilocos Norte."),
    ("DUTERTE", "Families seek justice as ICC trial nears opening."),
    ("SHENZHOU-23", "Capsule undocks; Pakistani astronaut aboard."),
]
americas = [
    ("US CONGRESS", "Lawmakers return facing a Dec 11 funding deadline."),
    ("TRAVEL", "TSA expects 3m+ Sunday screenings; delays pile up."),
    ("LOS ANGELES", "90+ aftershocks after M5.0 Manhattan Beach quake."),
    ("ALASKA", "Aleutian quakes strike; tsunami threat passes."),
    ("BRAZIL", "Former banker Augusto Lima arrested in fraud probe."),
    ("SOMALIA", "Pirates hijack a ship off Somalia."),
    ("RUSSIA-N KOREA", "Moscow and Pyongyang sign cooperation protocol."),
]
science_business = [
    ("EBOLA", "DR Congo deaths pass 6,000 in worst outbreak."),
    ("ISS CARGO", "Falcon 9 sends Cygnus freighter aloft."),
    ("PEATLANDS", "Drained peat: about 2.7% of human-caused warming."),
    ("MARIANA", "Volcanic debris below 6,000m near Challenger Deep."),
    ("VENUS", "592 meteor scars hint lava renews surface."),
    ("MUSK EMPIRE", "SpaceX-Tesla merger talks reported."),
    ("CRYPTO", "World Liberty token -50%; USD1 briefly 94c."),
    ("BLACK FRIDAY", "Online spending climbs to $13.1bn."),
    ("BANK SEIZURE", "Indiana lender seized; biggest failure since 2024."),
    ("DEFENCE", "BAE wins $6bn European vehicle contracts."),
]

section(d, 28, 414, 232, 386, "EUROPE + MIDDLE EAST", europe, RED)
section(d, 272, 414, 232, 386, "WAR, ENERGY, ASIA", war_asia, BLUE)
section(d, 516, 414, 232, 386, "AMERICAS + WORLD", americas, TEAL)
section(d, 760, 414, 236, 386, "HEALTH, SCIENCE, MONEY", science_business, GOLD)

sport = [
    ("RUGBY", "France beat South Africa 40-34 to win Nations Championship."),
    ("F1 QATAR", "Antonelli wins; Russell 2nd, Piastri 3rd."),
    ("DAVIS CUP", "Italy beat Spain 2-1 for fourth straight title."),
    ("LIBERTADORES", "Palmeiras beat Estudiantes 1-0 for fourth crown."),
    ("MOTOGP", "Fernandez wins Valencia; Marquez 2nd in farewell."),
    ("LA LIGA", "Bellingham sent off as Real Madrid lose 2-1 to Alaves."),
    ("PREMIER LEAGUE", "Arsenal-City draw sparks VAR handball row."),
]
briefs = [
    "Cloud One hack: US Air Force flagship platform breached.",
    "Starlink claim: Iran used it in attacks on US forces, Post reports.",
    "Japan data centres: residents fight builds metres from homes.",
    "Albanese reaches Mexico after Costa Rica bars entry.",
    "Meituan earnings beat as China price war cools.",
    "Rheinmetall slashes midterm forecasts after order setbacks.",
    "Swiss bourse launches IPO academy for European listings.",
    "Disney holiday box office flops; record year still eyed.",
    "Hanson names Harkin One Nation Victoria leader.",
    "India launches first Olympic film for 2036 bid.",
    "Maclaren gives Mohun Bagan 1-0 Kolkata derby win.",
    "Thailand heavy-rain risk across southern provinces.",
    "Argentina orange alert: strong storms and hail.",
    "Canada coastal-flooding warning in effect.",
]

# Sport box in two columns so every final fits.
sx, sy, sw, sh = 28, 814, 470, 182
d.rounded_rectangle((sx, sy, sx + sw, sy + sh), radius=8, fill=BOX, outline=(70, 70, 70), width=1)
d.rectangle((sx, sy, sx + sw, sy + 24), fill=INK)
d.text((sx + 8, sy + 5), "SPORT: FINALS AND FAREWELLS", font=F(FONT_SANS_BOLD, 12), fill=(255, 255, 255))
for col, chunk in enumerate((sport[:4], sport[4:])):
    cx = sx + 8 + col * 232
    cy = sy + 31
    for head, body in chunk:
        d.text((cx, cy), head, font=F(FONT_SANS_COND_BOLD, 11), fill=RED)
        cy += 11
        cy = draw_wrapped(d, cx, cy, body, F(FONT_SANS_COND, 10), 216, leading=0, max_lines=2)
        cy += 4
# Briefs box
x, y, w, h = 510, 814, 486, 182
d.rounded_rectangle((x, y, x + w, y + h), radius=8, fill=BOX, outline=(70, 70, 70), width=1)
d.rectangle((x, y, x + w, y + 24), fill=RED)
d.text((x + 8, y + 5), "MORE OF THE DAY: 54 STORIES IN ONE PAGE", font=F(FONT_SANS_BOLD, 12), fill=(255, 255, 255))
col_w = (w - 24) // 2
for idx, item in enumerate(briefs):
    cx = x + 8 + (idx % 2) * (col_w + 8)
    cy = y + 32 + (idx // 2) * 21
    d.text((cx, cy), "•", font=F(FONT_SANS_BOLD, 10), fill=RED)
    draw_wrapped(d, cx + 10, cy, item, F(FONT_SANS_COND, 10), col_w - 12, leading=0, max_lines=2)

img.save("entry.png", optimize=True)
print("stories", len(europe) + len(war_asia) + len(americas) + len(science_business) + len(sport) + len(briefs))
print("saved entry.png")
