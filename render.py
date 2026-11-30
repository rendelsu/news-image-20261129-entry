from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 247, 238)
INK = (22, 22, 22)
RED = (178, 34, 34)
BLUE = (24, 74, 140)
TEAL = (0, 110, 118)
GOLD = (150, 102, 0)
DARK = (18, 28, 54)
BOX = (255, 253, 247)
OCEAN = (214, 233, 247)
LAND = (240, 222, 172)
EDGE = (90, 76, 44)
WHITE = (255, 255, 255)
YEL = (250, 205, 60)
GREEN = (70, 145, 60)
GREY = (90, 90, 90)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def F(p, s): return ImageFont.truetype(p, s)
def tw(d, t, f):
    b = d.textbbox((0, 0), t, font=f); return b[2] - b[0]
def wrap(d, t, f, mw):
    lines, cur = [], ""
    for w in t.split():
        tr = w if not cur else cur + " " + w
        if tw(d, tr, f) <= mw: cur = tr
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines
def wrapped(d, x, y, t, f, mw, fill=INK, leading=2, max_lines=None):
    ls = wrap(d, t, f, mw)
    if max_lines: ls = ls[:max_lines]
    for ln in ls:
        d.text((x, y), ln, font=f, fill=fill); y += f.size + leading
    return y

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# Masthead
d.rectangle((0, 0, W, 86), fill=DARK)
d.text((22, 10), "THE WORLD IN ONE DAY", font=F(SANS_B, 15), fill=YEL)
d.text((640, 10), "46 STORIES · 13 REGIONS · ALL DATED SUN 29 NOV 2026", font=F(SANS_B, 12), fill=WHITE)
d.text((22, 30), "Sunday 29 November 2026", font=F(SERIF_B, 40), fill=WHITE)
d.text((22, 92), "Spain swings right · Iran claims Hormuz mines · Zelensky offers a front-line ceasefire", font=F(SANS_B, 16), fill=RED)

# Numbers strip
nums = [("186", "of 350 seats: Spain's right"), ("140", "drones; 101 downed"), ("11", "coal miners killed, Pakistan"), ("2,027", "migrant arrivals on Crete"), ("5,280", "US flights late in storms")]
x = 22
for n, lab in nums:
    d.rounded_rectangle((x, 118, x + 188, 168), radius=6, fill=BOX, outline=(120, 120, 120), width=1)
    d.text((x + 8, 122), n, font=F(SANS_B, 26), fill=BLUE)
    wrapped(d, x + 8, 150, lab, F(SANS, 11), 172, max_lines=1)
    x += 196

# UTC timeline
d.text((22, 176), "SUNDAY IN UTC", font=F(SANS_B, 12), fill=GREY)
d.line((22, 196, 1002, 196), fill=INK, width=2)
tl = [(0.06, "08:00 Kyiv offer"), (0.30, "11:00 Swiss polls shut"), (0.55, "15:47 Cygnus launch"), (0.76, "19:00 Spain polls shut"), (0.90, "21:21 Shenzhou lands")]
for fx, lab in tl:
    x = int(22 + fx * 980)
    d.ellipse((x - 4, 192, x + 4, 200), fill=RED)
    d.text((x - 40, 202), lab, font=F(SANS_B, 10), fill=INK)

# Lead + map row
d.rounded_rectangle((22, 224, 640, 392), radius=8, fill=BOX, outline=(70, 70, 70), width=1)
d.text((36, 232), "1 · MADRID · EUROPE · ELECTION", font=F(SANS_B, 12), fill=RED)
d.text((548, 232), "OFFICIAL", font=F(SANS_B, 11), fill=GREEN)
wrapped(d, 36, 250, "Spain's right wins 186 of 350 seats; Sánchez concedes", F(SANS_B, 24), 590, leading=2, max_lines=2)
d.text((36, 302), "99.7% counted · turnout over 79%, highest since 1982", font=F(SANS, 13), fill=GREY)
seats = [("PP+UPN 134", 134, BLUE), ("Vox 52", 52, GREEN), ("PSOE 116", 116, RED), ("Others 48", 48, GREY)]
bx = 36
for name, n, c in seats:
    bw = int(n * 1.55)
    d.rectangle((bx, 324, bx + bw, 346), fill=c)
    d.text((bx + 3, 328), name, font=F(SANS_B, 11), fill=WHITE)
    bx += bw + 6
d.text((36, 352), "Majority is 176. Ends Sánchez's 8 years in power; Congress meets 23 Dec.", font=F(SANS, 12), fill=INK)
d.text((36, 370), "Interior Ministry · RTE · CNN · France 24", font=F(SANS, 11), fill=GREY)

mx, my, mw, mh = 652, 224, 350, 168
d.rounded_rectangle((mx, my, mx + mw, my + mh), radius=8, fill=OCEAN, outline=(70, 70, 70), width=1)
d.text((mx + 10, my + 8), "WHERE IT HAPPENED", font=F(SANS_B, 11), fill=BLUE)
def P(pts): return [(mx + int(px * mw), my + int(py * mh)) for px, py in pts]
continents = [
    [(0.03,0.36),(0.10,0.24),(0.20,0.20),(0.27,0.26),(0.25,0.40),(0.18,0.48),(0.10,0.46)],
    [(0.18,0.56),(0.26,0.54),(0.30,0.68),(0.24,0.90),(0.19,0.74)],
    [(0.44,0.32),(0.50,0.22),(0.56,0.26),(0.54,0.38),(0.48,0.40)],
    [(0.45,0.46),(0.54,0.43),(0.60,0.52),(0.56,0.74),(0.50,0.86),(0.46,0.62)],
    [(0.56,0.26),(0.70,0.16),(0.86,0.20),(0.92,0.32),(0.84,0.44),(0.78,0.56),(0.72,0.46),(0.66,0.56),(0.60,0.42)],
    [(0.80,0.70),(0.88,0.68),(0.92,0.78),(0.86,0.86),(0.81,0.80)],
]
for pts in continents: d.polygon(P(pts), fill=LAND, outline=EDGE)
pins = [(0.475,0.34,"1"),(0.635,0.44,"2"),(0.545,0.28,"3"),(0.72,0.36,"4"),(0.50,0.24,"5"),(0.565,0.40,"6"),(0.68,0.48,"7"),(0.545,0.60,"8"),(0.53,0.36,"9"),(0.70,0.52,"10"),(0.52,0.30,"11"),(0.22,0.60,"12"),(0.16,0.40,"13")]
for px, py, n in pins:
    x, y = mx + int(px * mw), my + int(py * mh)
    d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=RED, outline=WHITE, width=1)
    d.text((x - 3, y - 6), n, font=F(SANS_B, 9), fill=WHITE)
d.text((mx + 10, my + mh - 20), "1 Madrid 2 Hormuz 3 Kyiv 4 Inner Mongolia 5 Bern 6 Jerusalem", font=F(SANS, 9), fill=INK)

# Scene cards 2..13
cards = [
    ("2","CLAIM",RED,"MIDDLE EAST · Hormuz","Iran says 3 tankers hit mines","Not verified; US says main lanes clear. Tasnim · Al Jazeera · CENTCOM"),
    ("3","CONFIRMED",TEAL,"EASTERN EUROPE · Kyiv","Zelensky offers ceasefire on current line","\"A very big compromise.\" Al Jazeera · Kyiv Post"),
    ("4","OFFICIAL",GREEN,"SPACE · Inner Mongolia","Shenzhou-23 lands 21:21 UTC","Pakistan's first astronaut returns after 189 days. Xinhua · CMSA"),
    ("5","OFFICIAL",GREEN,"EUROPE · Bern","Swiss ease arms-export limits","54.3% yes in referendum. swissinfo · AFP"),
    ("6","OFFICIAL",GREEN,"MIDDLE EAST · Jerusalem","Gaza force pilot approved","Israel backs pilot force to disarm Hamas. France 24 · Arab News"),
    ("7","CONFIRMED",TEAL,"SOUTH ASIA · Kohlu","Gunmen kill 11 coal miners","Two trucks ambushed in Balochistan. Reuters · Dawn"),
    ("8","REPORTED",GOLD,"NORTH AFRICA · W. Kordofan","Drone strikes kill 14 civilians","8 in a car, 6 in a restaurant. AFP · Sudan Tribune"),
    ("9","OFFICIAL",GREEN,"EUROPE · Crete","2,027 migrant arrivals in a day","Most this year, minister says. Kathimerini · AA"),
    ("10","CONFIRMED",TEAL,"SOUTH ASIA · Shariatpur","Lockdown clashes kill 2","Awami League lockdown begins. TBS · ANI"),
    ("11","OFFICIAL",GREEN,"EUROPE · Bologna","Italy beat Spain 2–1, Davis Cup","4th straight title. ITF · Tennis Majors"),
    ("12","CONFIRMED",TEAL,"LATIN AMERICA · Quito","Ecuador votes for mayors","Muñoz leads Quito with 39.9%. Primicias · Extra"),
    ("13","OFFICIAL",GREEN,"NORTH AMERICA · Cape Canaveral","SpaceX launches Cygnus XL","15:47 UTC; ~11,000 lb cargo for ISS. NASA · SpaceX"),
]
def icon(d, i, cx, cy, c):
    if i == 0:
        d.polygon([(cx-18,cy+5),(cx+18,cy+5),(cx+12,cy+13),(cx-12,cy+13)], fill=c); d.rectangle((cx-5,cy-8,cx+7,cy+5), fill=c); d.line((cx-20,cy+17,cx+20,cy+17), fill=BLUE, width=3)
    elif i == 1:
        d.line((cx-18,cy+12,cx+18,cy+12), fill=c, width=3); d.line((cx-14,cy+12,cx-8,cy-8), fill=c, width=3); d.line((cx+2,cy+12,cx+8,cy-12), fill=c, width=3); d.ellipse((cx-3,cy-16,cx+3,cy-10), fill=RED)
    elif i == 2:
        d.ellipse((cx-8,cy-14,cx+8,cy+2), fill=c); d.polygon([(cx-8,cy-2),(cx+8,cy-2),(cx,cy+14)], fill=c)
    elif i == 3:
        d.rectangle((cx-14,cy-14,cx+14,cy+14), fill=c); d.rectangle((cx-3,cy-10,cx+3,cy+10), fill=WHITE); d.rectangle((cx-10,cy-3,cx+10,cy+3), fill=WHITE)
    elif i == 4:
        d.polygon([(cx,cy-15),(cx+13,cy-9),(cx+13,cy+3),(cx,cy+16),(cx-13,cy+3),(cx-13,cy-9)], fill=c); d.line((cx-5,cy,cx-1,cy+5), fill=WHITE, width=3); d.line((cx-1,cy+5,cx+6,cy-5), fill=WHITE, width=3)
    elif i == 5:
        d.polygon([(cx-18,cy+8),(cx-6,cy-12),(cx+8,cy-12),(cx+18,cy+8)], fill=c); d.rectangle((cx-3,cy-2,cx+3,cy+8), fill=WHITE)
    elif i == 6:
        for dx,dy in ((-12,-8),(12,-8),(-12,8),(12,8)): d.ellipse((cx+dx-5,cy+dy-5,cx+dx+5,cy+dy+5), outline=c, width=3)
        d.line((cx-12,cy-8,cx+12,cy+8), fill=c, width=3); d.line((cx+12,cy-8,cx-12,cy+8), fill=c, width=3)
    elif i == 7:
        d.polygon([(cx-18,cy+6),(cx+18,cy+6),(cx+12,cy+13),(cx-12,cy+13)], fill=c); d.line((cx-6,cy-10,cx-6,cy+6), fill=c, width=3); d.polygon([(cx-6,cy-10),(cx+8,cy-6),(cx-6,cy-2)], fill=c)
    elif i == 8:
        d.line((cx,cy-15,cx,cy+12), fill=c, width=3); d.line((cx-15,cy-10,cx+15,cy-10), fill=c, width=3); d.polygon([(cx-15,cy-10),(cx-21,cy+1),(cx-9,cy+1)], outline=c, width=3); d.polygon([(cx+15,cy-10),(cx+9,cy+1),(cx+21,cy+1)], outline=c, width=3)
    elif i == 9:
        d.ellipse((cx-14,cy-14,cx+14,cy+14), outline=c, width=3); d.line((cx-14,cy,cx+14,cy), fill=c, width=2); d.line((cx,cy-14,cx,cy+14), fill=c, width=2)
    elif i == 10:
        d.rectangle((cx-14,cy-12,cx+14,cy+14), outline=c, width=3); d.line((cx-8,cy-4,cx+8,cy-4), fill=c, width=3); d.line((cx-8,cy+3,cx+8,cy+3), fill=c, width=3)
    else:
        d.polygon([(cx,cy-17),(cx+7,cy+8),(cx-7,cy+8)], fill=c); d.polygon([(cx-7,cy+8),(cx-14,cy+15),(cx-2,cy+12)], fill=c); d.polygon([(cx+7,cy+8),(cx+14,cy+15),(cx+2,cy+12)], fill=c)

cw, ch = 240, 118
gx, gy = 22, 402
for i, (n, lab, lc, tag, head, body) in enumerate(cards):
    x = gx + (i % 4) * (cw + 6); y = gy + (i // 4) * (ch + 6)
    d.rounded_rectangle((x, y, x + cw, y + ch), radius=7, fill=BOX, outline=(70, 70, 70), width=1)
    d.ellipse((x + 6, y + 6, x + 24, y + 24), fill=BLUE)
    d.text((x + 10, y + 8), n, font=F(SANS_B, 10), fill=WHITE)
    d.text((x + 30, y + 8), lab, font=F(SANS_B, 10), fill=lc)
    icon(d, i, x + cw - 26, y + 24, lc)
    d.text((x + 8, y + 28), tag, font=F(SANS_B, 10), fill=lc)
    wrapped(d, x + 8, y + 42, head, F(SANS_B, 14), cw - 16, leading=1, max_lines=2)
    wrapped(d, x + 8, y + 76, body, F(SANS, 11), cw - 16, fill=GREY, leading=1, max_lines=3)

# Also today: stories 14..46 (33)
also = [
 "14 Kyiv: 101 of 140 Russian drones downed (Air Force)", "25 Israel: Netanyahu–Eisenkot talks fail (Reuters)", "36 DR Congo: Ebola deaths pass 6,000 (AFP)",
 "15 Ukraine: Russian strikes kill at least 3 (AP)", "26 Riyadh: says it downed 3 missiles CLAIM (Coalition)", "37 Karachi: building collapse toll rises to 16 (Dawn)",
 "16 Moscow: says 1,017 drones flown CLAIM (MoD)", "27 Pakistan: to send troops to Saudi CLAIM (AP)", "38 India: highway crash kills 13 pilgrims (Police)",
 "17 Russia: drones hit a rubber factory (Kyiv Independent)", "28 Gulf: US says it hit Iran mine boat CLAIM (CENTCOM)", "39 Seoul: Kim–Xi summit not confirmed (Korea Times)",
 "18 Albania: second day of street clashes (Euronews)", "29 Iran: says US drone hit a fishing boat CLAIM (Xinhua)", "40 China: rocket puts 4 satellites in orbit (Xinhua)",
 "19 Moldova: Gagauzia elects a governor (Moldova 1)", "30 Jordan: church attack toll rises to 10 (Petra)", "41 New Zealand: Luxon holds coalition talks (Reuters)",
 "20 Vatican: Pope Leo XIV opens Advent (Vatican News)", "31 OPEC+: puts off 2027 quotas until June (OPEC)", "42 Cricket: NZ lead India by 243 runs (Cricinfo)",
 "21 Football: Arsenal 2–2 Man City (Premier League)", "32 Formula 1: Antonelli wins Qatar Grand Prix (F1)", "43 United States: storms delay over 5,000 flights (AP)",
 "22 Rugby: France beat South Africa 40–34 (AP)", "33 Kazakhstan: council elections, 58.6% turnout (CEC)", "44 Haiti: El Salvador ultimatum to gangs (Europa Press)",
 "23 MotoGP: Fernandez wins in Valencia (MotoGP)", "34 Libya: recalls its ambassador to Ukraine (AA)", "45 Brazil: storm floods Juiz de Fora (Agência Brasil)",
 "24 Chess: Sindarov leads Gukesh 3–2 in Geneva (FIDE)", "35 Algeria: FLN leads local election results (ANIE)", "46 Skiing: Shiffrin's 100th slalom podium (AP)",
]
ay = 782
d.line((22, ay - 6, 1002, ay - 6), fill=INK, width=2)
d.text((22, ay), "ALSO ON SUNDAY 29 NOVEMBER — 33 more dated stories, each with its source", font=F(SANS_B, 13), fill=RED)
for i, t in enumerate(also):
    x = 22 + (i % 3) * 330; y = ay + 20 + (i // 3) * 15
    d.text((x, y), t, font=F(SANS, 10), fill=INK)

d.rectangle((22, 986, 1002, 1014), fill=(255, 240, 230), outline=RED, width=1)
d.text((28, 990), "DATE CHECK — Not Sunday's news: Sat 28: Taiwan, Victoria votes, Kunar blast, Myanmar air strikes, LA quake. Mon 30: Duterte trial.", font=F(SANS_B, 10), fill=RED)
d.text((28, 1002), "OFFICIAL authority · CONFIRMED 2+ outlets · REPORTED witnesses/one outlet · CLAIM one side, unverified · Times UTC", font=F(SANS, 9), fill=INK)

img.save("entry.png")
print("saved entry.png")
