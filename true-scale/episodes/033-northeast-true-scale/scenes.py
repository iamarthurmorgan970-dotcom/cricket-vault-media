"""033 The Northeast at True Scale. Each function takes the Scene S; S.c("phrase") is when it is said.
Areas, 2011 populations, density and international borders: Ministry of Home Affairs, North East Division page.
Siliguri Corridor: Wikipedia. Seven Sisters / Sikkim NEC 2002 / forests / hotspots / Kangchenjunga / Cherrapunji /
Keibul Lamjao: Wikipedia, Northeast India. Hornbill: News On AIR (1 Dec 2026), Time Out India. Country areas:
Encyclopaedia Britannica (as used in episode 013). Shapes: Natural Earth (India's official boundary)."""
from engine.core import *
from engine.india import *
from shapely.geometry import Polygon as SPoly
from shapely.ops import unary_union

NE8 = ["Arunachal Pradesh", "Assam", "Nagaland", "Manipur", "Mizoram", "Tripura", "Meghalaya", "Sikkim"]
AREA = {"Arunachal Pradesh": 83743, "Assam": 78438, "Meghalaya": 22429, "Manipur": 22327, "Mizoram": 21081,
        "Nagaland": 16579, "Tripura": 10486, "Sikkim": 7096}
POP = {"Assam": 31.205576, "Tripura": 3.673917, "Meghalaya": 2.966889, "Manipur": 2.855794, "Nagaland": 1.978502,
       "Arunachal Pradesh": 1.383727, "Mizoram": 1.097206, "Sikkim": 0.610577}
NE_AREA, NE_POP = 262179, 45.772188
BORDER = [("Bangladesh", 1880), ("Myanmar", 1643), ("China", 1346), ("Bhutan", 516), ("Nepal", 99)]
CA = {"United Kingdom": 242500, "Romania": 238397, "Ghana": 238533}
COL = {"Arunachal Pradesh": AMBER, "Assam": CYAN, "Nagaland": PINK, "Manipur": GREEN, "Mizoram": VIOLET,
       "Tripura": GOLD, "Meghalaya": "#4cc9f0", "Sikkim": RED}
NE_R = [r for s in NE8 for r in ST[s]]
SRC_MHA = "Source: Ministry of Home Affairs, North East Division (Census 2011 populations)."
IND_FULL = (82.0, 23.4, 64.0)


def centroid(rings):
    g = unary_union([SPoly(r).buffer(0) for r in rings])
    return (g.centroid.x, g.centroid.y)


NEC = centroid(NE_R)


def V(lon, lat, w):
    return (lon, mercy(lat), w)


NE_VIEW = V(92.6, 25.9, 21)
NE_LEFT = V(88.6, 25.9, 24)     # region on the right, room on the left
NE_RIGHT = V(96.8, 25.9, 24)    # region on the left, room on the right


def still(v, T, z=0.97):
    return [(0, *v), (T, v[0], v[1], v[2] * z)]


def title(S, s, t0=0.3, t1=None, color=AMBER):
    S.text(0.04, 0.92, s, t0, t1, size=34, color=color, ha="left", box=True)


def note(S, s, t0=0.5, t1=None):
    S.text(0.015, 0.025, s, t0, t1, size=17, color=MUTED, ha="left", font=REG)


def hl_ne(S, t0=0.3, t1=None, color=AMBER, peak=0.8):
    S.highlight(NE_R, color, t0, t1, peak=peak, lw=1.4, z=6)


def overlay(S, a=0.62):
    S.ax.add_patch(Rectangle((0, 0), 1, 1, transform=S.ax.transAxes, color=OCEAN, alpha=a, zorder=20))


# ------------------------------------------------------------------ scenes
def s01_hook(S):
    india(S, [(0, *INDIA_VIEW), (S.c("whole region") + 0.3, *INDIA_VIEW), (S.c("whole region") + 2.4, *NE_LEFT),
              (S.T, NE_LEFT[0], NE_LEFT[1], NE_LEFT[2] * 0.95)])
    S.highlight(ST["Nagaland"], PINK, 0.6, S.c("whole region") + 0.5, peak=0.9, lw=1.5, z=7)
    pin(S, 94.11, 25.67, "Kohima", 0.8, color=PINK, dy=0.8, t1=S.c("whole region") + 1.0)
    S.text(0.5, 0.86, "HORNBILL FESTIVAL: 1 – 10 DEC 2026", 0.6, S.c("India's Northeast"), size=34, box=True,
           color=PINK)
    hl_ne(S, S.c("whole region"))
    S.headline("8 STATES  >  THE WHOLE UK", S.c("bigger than the entire"), y=0.86, color=AMBER)
    S.text(0.24, 0.62, "5,484 km of\ninternational border", S.c("More than five thousand"), size=34, box=True,
           color=CYAN)
    S.text(0.24, 0.38, "Land link to the rest\nof India: ≈ 20–22 km wide", S.c("only land link"), size=34,
           box=True, color=GREEN, pop=True)
    note(S, "Ministry of Home Affairs; Wikipedia (Siliguri Corridor); News On AIR, Time Out India.")
    S.fade_in_out(0.4, 0.4)


def s02_promise(S):
    india(S, still(NE_LEFT, S.T))
    hl_ne(S, 0.2, peak=0.6)
    S.headline("THE NORTHEAST AT TRUE SCALE", 0.3, y=0.88, size=42, color=AMBER)
    x = 0.25
    S.text(x, 0.68, "1  How big, really?", S.c("How big it really is"), size=30, box=True)
    S.text(x, 0.57, "2  Who lives where", S.c("Who lives where"), size=30, box=True)
    S.text(x, 0.46, "3  Almost an island", S.c("almost like an island"), size=30, box=True)
    S.text(x, 0.35, "4  Why go this week", S.c("why this week"), size=30, box=True, color=PINK)


def s03_eight(S):
    india(S, still(NE_LEFT, S.T))
    title(S, "THE SEVEN SISTERS ... AND SIKKIM", 0.3)
    labels = {"Arunachal Pradesh": (0.80, 0.80), "Assam": (0.63, 0.60), "Nagaland": (0.89, 0.58),
              "Manipur": (0.87, 0.43), "Mizoram": (0.80, 0.18), "Tripura": (0.58, 0.26), "Meghalaya": (0.52, 0.44),
              "Sikkim": (0.33, 0.68)}
    for s in NE8[:7]:
        t = S.c(s if s != "Meghalaya" else "and Meghalaya")
        S.highlight(ST[s], COL[s], t, peak=0.85, lw=1.2, z=6)
        S.text(*labels[s], s.upper(), t, size=22, box=True, color=COL[s])
    S.text(0.24, 0.42, "'Seven Sisters':\ncoined Jan 1972", S.c("Seven Sisters"), size=30, box=True)
    t = S.c("Sikkim, high")
    S.highlight(ST["Sikkim"], COL["Sikkim"], t, peak=0.9, lw=1.4, z=7)
    S.text(*labels["Sikkim"], "SIKKIM", t, size=22, box=True, color=COL["Sikkim"])
    S.text(0.24, 0.22, "Sikkim joins the North\nEastern Council: 2002", S.c("joined the North"), size=30, box=True,
           color=RED, pop=True)
    note(S, "Wikipedia, Northeast India.")


def s04_area(S):
    india(S, still(IND_FULL, S.T))
    hl_ne(S, 0.4)
    title(S, "HOW BIG?", 0.3)
    S.text(0.17, 0.62, "262,179 km²", S.c("two hundred and sixty two"), size=48, box=True, color=AMBER, pop=True)
    S.text(0.17, 0.48, "7.97% of India's area", S.c("just under eight percent"), size=32, box=True)
    S.text(0.17, 0.30, "Small on India's map...\nbecause India is huge", S.c("doesn't sound like"), size=30, box=True,
           color=MUTED)
    note(S, SRC_MHA)


def s05_uk(S):
    v = V(2, 52, 44)
    india(S, [(0, *NE_VIEW), (S.c("moved at true size") - 0.2, *NE_VIEW),
              (S.c("moved at true size") + 2.6, *v), (S.T, v[0], v[1], v[2] * 0.97)])
    hl_ne(S, 0.1, S.c("moved at true size") + 0.6)
    t0 = S.c("moved at true size") + 0.2
    S.highlight(["United Kingdom"], CYAN, t0 + 2.0, peak=0.7)
    S.mover(NE_R, NEC, (-2.6, 54.0), t0, t0 + 2.6, color=AMBER, ghost=False, label="NORTHEAST", appear=0.1, z=8)
    rows = [("Northeast India", NE_AREA, AMBER, S.c("The Northeast is about")),
            ("United Kingdom", CA["United Kingdom"], CYAN, S.c("The United Kingdom covers")),
            ("Ghana", CA["Ghana"], GREEN, S.c("bigger than Ghana")),
            ("Romania", CA["Romania"], PINK, S.c("bigger than Romania"))]
    S.bars(rows, 0.5, rect=(0.62, 0.14, 0.30, 0.42), xmax=330000, unit="km²", dec=0, title="Area, km²")
    S.text(0.77, 0.74, "≈ 20,000 km² bigger (≈ 8%)", S.c("twenty thousand square"), size=30, box=True,
           color=AMBER, pop=True)
    note(S, "Areas: Ministry of Home Affairs (Northeast); Encyclopaedia Britannica (countries). Shapes at true size.")


def s06_inside(S):
    india(S, still(NE_RIGHT, S.T))
    title(S, "UNEVEN SISTERS", 0.3)
    for s in NE8:
        S.highlight(ST[s], COL[s], 0.4 if s not in ("Arunachal Pradesh", "Assam", "Sikkim") else
                    S.c({"Arunachal Pradesh": "Arunachal Pradesh is", "Assam": "Assam is close",
                         "Sikkim": "Sikkim covers"}[s]), peak=0.55 if s not in ("Arunachal Pradesh", "Assam",
                                                                                 "Sikkim") else 0.9, lw=1.0, z=6)
    order = sorted(AREA, key=lambda s: -AREA[s])
    cues = {s: S.c("Inside it") + 0.25 * i for i, s in enumerate(order)}
    cues["Arunachal Pradesh"] = S.c("Arunachal Pradesh is")
    cues["Assam"] = S.c("Assam is close")
    cues["Sikkim"] = S.c("Sikkim covers")
    rows = [(s, AREA[s], COL[s], cues[s]) for s in order]
    S.bars(rows, 0.5, rect=(0.66, 0.12, 0.25, 0.62), xmax=110000, unit="km²", dec=0, label_left=True,
           title="Area, km²")
    S.text(0.36, 0.14, "Arunachal + Assam: 62% of the region", S.c("more than sixty percent"), size=30, box=True,
           color=AMBER, pop=True)
    note(S, SRC_MHA)


def s07_people(S):
    india(S, still(NE_RIGHT, S.T))
    title(S, "WHO LIVES WHERE (CENSUS 2011)", 0.3)
    S.highlight(ST["Assam"], CYAN, S.c("Assam alone"), peak=0.9, lw=1.4, z=7)
    S.text(0.77, 0.78, "45.8 million people", S.c("forty five point eight"), size=40, box=True, color=AMBER)
    S.text(0.77, 0.66, "3.78% of India's people\non 7.97% of its land", S.c("three point seven eight"), size=30,
           box=True)
    rest = NE_POP - POP["Assam"]
    rows = [("Assam (cyan) + the other 7 states", [(POP["Assam"], CYAN), (rest, MUTED)], None, S.c("Assam alone"))]
    S.bars(rows, 0.5, rect=(0.62, 0.36, 0.30, 0.10), xmax=55, unit="M", dec=1)
    S.text(0.77, 0.20, "Assam: 31.2 M  =  68%\nmore than 2 in every 3", S.c("sixty eight percent"), size=34,
           box=True, color=CYAN, pop=True)
    note(S, SRC_MHA)


def s08_density(S):
    india(S, still(NE_RIGHT, S.T))
    title(S, "PEOPLE PER KM²", 0.3)
    S.highlight(ST["Assam"], CYAN, S.c("Assam has about"), peak=0.85, lw=1.2, z=6)
    S.highlight(ST["Arunachal Pradesh"], AMBER, S.c("Arunachal Pradesh, the"), peak=0.85, lw=1.2, z=6)
    rows = [("Assam", 398, CYAN, S.c("Assam has about")),
            ("India", 368, WHITE, S.c("India's average")),
            ("Northeast", 173, GREEN, S.c("one hundred and seventy three")),
            ("Arunachal", 17, AMBER, S.c("has about seventeen"))]
    S.bars(rows, 0.5, rect=(0.70, 0.30, 0.22, 0.40), xmax=520, unit="", dec=0, label_left=True,
           title="People per km², 2011")
    S.text(0.77, 0.16, "Arunachal: more land than Assam,\nunder 1/20 of the people", S.c("slightly more land"),
           size=28, box=True, color=AMBER)
    note(S, "Computed from Ministry of Home Affairs tables (Census 2011 population ÷ area). Northeast: 173 as listed.")


def s09_borders(S):
    v = V(92.0, 26.0, 34)
    india(S, still(v, S.T))
    hl_ne(S, 0.2, peak=0.45)
    title(S, "5,484 km OF INTERNATIONAL BORDER", 0.3)
    cmap = {"Bangladesh": GREEN, "Myanmar": PINK, "China": RED, "Bhutan": GOLD, "Nepal": CYAN}
    ph = {"Bangladesh": "with Bangladesh", "Myanmar": "Then Myanmar", "China": "Then China", "Bhutan": "Bhutan, five",
          "Nepal": "And Nepal"}
    for c, _ in BORDER:
        S.highlight([c], cmap[c], S.c(ph[c]), peak=0.3 if c == "China" else 0.5)
    rows = [(c, km, cmap[c], S.c(ph[c])) for c, km in BORDER]
    S.bars(rows, 0.5, rect=(0.15, 0.10, 0.20, 0.36), xmax=2600, unit="km", dec=0, label_left=True,
           title="Border with ... (km)")
    note(S, SRC_MHA)


def s10_corridor(S):
    va, vb = V(90.5, 26.6, 16), V(88.45, 26.6, 5.2)
    tz = S.c("Here, in northern")
    india(S, [(0, *va), (tz, *va), (tz + 2.4, *vb), (S.T, vb[0], vb[1], vb[2] * 0.95)])
    S.highlight(ST["West Bengal"], AMBER, tz, peak=0.55, lw=1.2, z=5)
    pin(S, 88.43, 26.71, "Siliguri", tz + 1.2, dy=0.15, size=24)
    S.highlight(["Nepal"], CYAN, S.c("Nepal is on"), peak=0.6)
    S.highlight(["Bangladesh"], GREEN, S.c("Bangladesh is on"), peak=0.6)
    S.highlight(["Bhutan"], GOLD, S.c("Bhutan sits"), peak=0.6)
    S.highlight(["China"], RED, S.c("Chumbi Valley"), peak=0.5)
    S.text(0.5, 0.88, "THE SILIGURI CORRIDOR: 'CHICKEN'S NECK'", S.c("This is the Siliguri"), size=34, box=True,
           color=AMBER)
    S.text(0.20, 0.50, "NEPAL", S.c("Nepal is on"), size=30, box=True, color=CYAN)
    S.text(0.80, 0.30, "BANGLADESH", S.c("Bangladesh is on"), size=30, box=True, color=GREEN)
    S.text(0.75, 0.72, "BHUTAN", S.c("Bhutan sits"), size=30, box=True, color=GOLD)
    S.text(0.5, 0.15, "Narrowest: about 20–22 km", S.c("At its narrowest"), size=38, box=True, color=AMBER, pop=True)
    S.text(0.5, 0.07, "All land transport to the Northeast passes through it", S.c("every road and railway"),
           size=28, box=True)
    note(S, "Wikipedia, Siliguri Corridor (its dimensions 'are a matter of interpretation').")


def s11_ratio(S):
    india(S, still(NE_VIEW, S.T))
    hl_ne(S, 0.2, peak=0.5)
    overlay(S, 0.55)
    S.headline("ALMOST AN ISLAND", 0.3, y=0.86, color=AMBER)
    rows = [("Border with other countries", 5484, CYAN, S.c("Five thousand four")),
            ("Land link to the rest of India", 22, GREEN, S.c("About twenty two"))]
    S.bars(rows, 0.5, rect=(0.12, 0.40, 0.76, 0.26), xmax=6400, unit="km", dec=0)
    S.text(0.5, 0.22, "≈ 250 : 1", S.c("two hundred and fifty to one"), size=70, box=True, color=AMBER, pop=True)
    note(S, "Ministry of Home Affairs (border); Wikipedia, Siliguri Corridor (narrowest width, upper figure).")


def s12_wild(S):
    india(S, still(NE_RIGHT, S.T))
    S.highlight(NE_R, GREEN, S.c("Mostly forest"), peak=0.6, lw=1.0, z=6)
    title(S, "WHAT FILLS IT?", 0.3, color=GREEN)
    S.text(0.77, 0.74, "Most NE states: > 60%\nof their area is forest", S.c("more than sixty"), size=32,
           box=True, color=GREEN)
    S.text(0.77, 0.54, "Biodiversity hotspots:\nIndo-Burma + Eastern Himalaya", S.c("Indo Burma"), size=30,
           box=True)
    pin(S, 88.15, 27.70, "Kangchenjunga", S.c("stands Kangchenjunga"), color=WHITE, dy=0.5, size=24)
    S.text(0.77, 0.30, "Kangchenjunga: 8,586 m\n3rd highest on Earth", S.c("stands Kangchenjunga"), size=32,
           box=True, color=AMBER, pop=True)
    note(S, "Wikipedia, Northeast India.")


def s13_water(S):
    india(S, still(V(96.0, 25.4, 16), S.T))
    title(S, "WATER EVERYWHERE", 0.3, color=CYAN)
    S.highlight(ST["Meghalaya"], CYAN, S.c("In Meghalaya"), peak=0.7, lw=1.2, z=6)
    pin(S, 91.70, 25.30, "Cherrapunji", S.c("Cherrapunji"), color=CYAN, dy=0.3, size=24)
    S.text(0.76, 0.74, "≈ 11,777 mm of rain a year", S.c("eleven thousand"), size=32, box=True, color=CYAN)
    S.text(0.76, 0.64, "nearly 12 metres of water", S.c("nearly twelve metres"), size=30, box=True, pop=True)
    S.highlight(ST["Manipur"], GREEN, S.c("And in Manipur"), peak=0.7, lw=1.2, z=6)
    pin(S, 93.80, 24.50, "Loktak Lake", S.c("Loktak Lake"), color=GREEN, dy=0.3, size=24)
    S.text(0.76, 0.40, "Keibul Lamjao National Park\n≈ 40 km²", S.c("Keibul Lamjao"), size=30, box=True,
           color=GREEN)
    S.text(0.76, 0.27, "often described as the world's\nonly floating national park", S.c("often described"),
           size=28, box=True)
    note(S, "Wikipedia, Northeast India.")


def s14_peoples(S):
    india(S, still(NE_LEFT, S.T))
    for i, s in enumerate(NE8):
        S.highlight(ST[s], COL[s], S.c("It's its people") + 0.2 * i, peak=0.75, lw=1.0, z=6)
    S.headline("200+ ETHNIC GROUPS", S.c("more than two hundred"), y=0.86, color=AMBER)
    S.text(0.24, 0.60, "each with its own\nlanguage or dialect\nand culture", S.c("each with its own"), size=32,
           box=True)
    S.text(0.24, 0.36, "'one of the most\nlinguistically diverse\nregions in the world'", S.c("linguistically"),
           size=30, box=True, color=CYAN)
    S.text(0.24, 0.16, "...in an area ≈ the UK", S.c("Imagine fitting"), size=30, box=True, color=GREEN)
    note(S, "Ministry of Home Affairs; Wikipedia, Northeast India.")


def s15_hornbill(S):
    v = V(96.5, 25.9, 9)
    india(S, [(0, *NE_VIEW), (1.4, *v), (S.T, v[0], v[1], v[2] * 0.95)])
    S.highlight(ST["Nagaland"], PINK, 0.4, peak=0.75, lw=1.4, z=6)
    pin(S, 94.11, 25.67, "Kohima", 1.0, color=PINK, dy=0.15, size=24)
    title(S, "THE HORNBILL FESTIVAL", 0.3, color=PINK)
    S.text(0.76, 0.76, "Every December since 2000", S.c("every December"), size=30, box=True)
    S.text(0.76, 0.64, "Named after the hornbill,\nsacred in Naga folklore", S.c("named after"), size=28, box=True,
           color=GOLD)
    S.text(0.76, 0.50, "Naga Heritage Village, Kisama\n≈ 12 km from Kohima", S.c("Naga Heritage Village"),
           size=28, box=True)
    S.text(0.76, 0.34, "27th edition", S.c("twenty seventh"), size=34, box=True, color=AMBER)
    S.text(0.76, 0.22, "1 – 10 December 2026", S.c("opened on the first"), size=40, box=True, color=PINK,
           pop=True)
    note(S, "News On AIR (1 Dec 2026); Time Out India (16 Sep 2026).")


def s16_caveat(S):
    india(S, still(NE_VIEW, S.T))
    hl_ne(S, 0.2, peak=0.5)
    overlay(S, 0.7)
    S.headline("ONE HONEST NOTE", 0.3, y=0.86, color=PINK)
    S.text(0.5, 0.68, "Populations: 2011 census (the latest full count)", S.c("The population numbers"), size=32,
           box=True)
    S.text(0.5, 0.57, "The next census will update them", S.c("next census"), size=32, box=True, color=CYAN)
    S.text(0.5, 0.46, "Border lengths and corridor width vary by source", S.c("Border lengths"), size=32, box=True)
    S.text(0.5, 0.28, "Bigger than Britain · 5 neighbours\n≈ 20 km neck of land", S.c("The big picture"), size=36,
           box=True, color=AMBER, pop=True)


def s17_outro(S):
    india(S, still(NE_LEFT, S.T))
    for s in NE8:
        S.highlight(ST[s], COL[s], 0.3, peak=0.75, lw=1.0, z=6)
    S.text(0.26, 0.70, "BEEN TO WHICH?\nNEXT ON YOUR LIST?", 0.4, size=46, box=True, color=AMBER, pop=True)
    S.text(0.26, 0.42, "Tell me in the comments", S.c("Write it"), size=32, box=True, color=CYAN)
    S.text(0.26, 0.20, "SUBSCRIBE TO TRUE SCALE", S.c("subscribe"), size=36, box=True, color=AMBER, pop=True)
    S.fade_in_out(0.3, 1.0)


def hold(sid):
    return {"s01_hook": 0.8, "s05_uk": 1.4, "s06_inside": 1.2, "s07_people": 1.0, "s08_density": 1.2,
            "s09_borders": 1.4, "s10_corridor": 1.2, "s11_ratio": 1.4, "s17_outro": 1.5}.get(sid, 0.8)
