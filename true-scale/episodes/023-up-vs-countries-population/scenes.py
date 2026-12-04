"""023 Uttar Pradesh vs the World (population). Each function takes the Scene S; S.c("phrase") is when it is said.
State populations: Report of the Technical Group on Population Projections 2011-2036 (via StatisticsTimes) and
Census 2011. Country populations: Encyclopaedia Britannica, 2025 estimates. Density/area share: NITI Aayog UP brief
(March 2025). Shapes: Natural Earth (India's official boundary). UP is moved on the sphere without stretching."""
from engine.core import *
from engine.india import *
from shapely.geometry import Polygon as SPoly
from shapely.ops import unary_union

# millions; states = Technical Group projection for 2025 (UP also 2026), countries = Britannica 2025 est.
UP25, UP26, UP36, UP11, UP01 = 241.265, 243.466, 259.459, 199.812341, 166.197921
P = {"United States": 343.969, "Indonesia": 284.698, "Pakistan": 255.749, "Nigeria": 233.560, "Brazil": 206.296,
     "Bangladesh": 175.702, "Russia": 145.335, "Mexico": 134.092, "Japan": 123.105, "Germany": 83.433,
     "United Kingdom": 69.414, "France": 66.607, "Italy": 59.198, "Canada": 42.512, "Australia": 27.978}
SP = {"Bihar": 131.041, "Maharashtra": 128.659, "West Bengal": 100.202, "Madhya Pradesh": 88.985,
      "Rajasthan": 83.060, "Tamil Nadu": 77.394, "Gujarat": 73.513}
UP = ST["Uttar Pradesh"]
IND_FULL = (82.0, 23.4, 64.0)
SRC_C = "Countries: Britannica, 2025 estimates. UP: Technical Group population projection (Govt of India), 2025."


def centroid(rings):
    g = unary_union([SPoly(r).buffer(0) for r in rings])
    return (g.centroid.x, g.centroid.y)


UPC = centroid(UP)


def view_rings(rings, k=2.6, wmin=6.0, dx=0.0, dy=0.0):
    a = np.vstack(rings)
    lon0, lon1 = a[:, 0].min(), a[:, 0].max()
    y0, y1 = mercy(a[:, 1].min()), mercy(a[:, 1].max())
    w = max(lon1 - lon0, (y1 - y0) * W / H, wmin / k) * k
    return ((lon0 + lon1) / 2 + dx * w, (y0 + y1) / 2 + dy * w * H / W, w)


def V(lon, lat, w):
    return (lon, mercy(lat), w)


def still(v, T, z=0.97):
    return [(0, *v), (T, v[0], v[1], v[2] * z)]


def pan(keys_a, va, vb, t_move, T):
    return [(0, *va), (max(t_move - 1.0, 0.01), *va), (t_move + 0.6, *vb), (T, *vb)]


def title(S, s, t0=0.3, t1=None, color=AMBER):
    S.text(0.04, 0.92, s, t0, t1, size=34, color=color, ha="left", box=True)


def note(S, s, t0=0.5, t1=None):
    S.text(0.015, 0.025, s, t0, t1, size=17, color=MUTED, ha="left", font=REG)


def hl_up(S, t0=0.3, t1=None, peak=0.85):
    S.highlight(UP, AMBER, t0, t1, peak=peak, lw=1.5, z=6)


def up_to(S, to, t0, t_hide=None, dur=2.4, label="UTTAR PRADESH", color=AMBER):
    """UP sliding at true size from its home to `to` (lon, lat)."""
    S.mover(UP, UPC, to, t0, t0 + dur, color=color, ghost=True, label=label, t_hide=t_hide, appear=t0 - 0.4,
            z=8)


def overlay(S, a=0.62):
    S.ax.add_patch(Rectangle((0, 0), 1, 1, transform=S.ax.transAxes, color=OCEAN, alpha=a, zorder=20))


def fmt(m):
    return f"{m:,.1f} M"


# ------------------------------------------------------------------ scenes
def s01_hook(S):
    v = view_rings(UP, k=2.4)
    india(S, [(0, *INDIA_VIEW), (1.4, *v), (S.T, v[0], v[1], v[2] * 0.95)])
    hl_up(S, 0.6)
    title(S, "UTTAR PRADESH", 0.8)
    S.text(0.5, 0.17, "Census door-to-door count: under way now", S.c("census workers"), S.c("latest projection"),
           size=30, box=True, color=CYAN)
    S.headline("≈ 241 MILLION PEOPLE", S.c("about two hundred"), y=0.82, color=AMBER)
    S.text(0.5, 0.17, "If UP were a country:  #6 IN THE WORLD", S.c("If Uttar Pradesh"), size=40, box=True,
           color=GREEN, pop=True)
    S.text(0.5, 0.08, "ahead of Nigeria · Brazil · Bangladesh · Russia", S.c("ahead of Nigeria"), size=28,
           box=True)
    note(S, "UP: Technical Group projection for 2025. Countries: Britannica 2025 estimates.")
    S.fade_in_out(0.4, 0.4)


def s02_promise(S):
    v = view_rings(UP, k=2.6, dx=0.12)
    india(S, still(v, S.T))
    hl_up(S, 0.2)
    uk = COUNTRIES["United Kingdom"]
    S.mover(uk, centroid(uk), UPC, S.c("same area as Britain") - 0.4, S.c("same area as Britain") + 1.8,
            color=CYAN, ghost=False, label="UK", t_hide=S.c("count the people"), appear=S.c("same area") - 0.8)
    S.text(0.5, 0.85, "AREA:  UP ≈ UK", S.c("same area as Britain"), S.c("count the people"), size=40, box=True,
           color=CYAN)
    S.headline("TODAY:  PEOPLE", S.c("count the people"), y=0.85, color=AMBER)
    x = 0.80
    S.text(x, 0.62, "1  UP vs real countries", S.c("one by one"), size=28, box=True)
    S.text(x, 0.52, "2  How crowded is UP?", S.c("how crowded"), size=28, box=True)
    S.text(x, 0.42, "3  Other states' twins", S.c("country twins"), size=28, box=True)
    S.text(x, 0.32, "4  One honest catch", S.c("one honest catch"), size=28, box=True, color=PINK)


def s03_census(S):
    india(S, still(IND_FULL, S.T))
    t_e = S.c("Uttar Pradesh, Punjab")
    S.highlight([r for s in ST for r in ST[s] if s not in ("Uttar Pradesh", "Punjab", "Goa", "Uttarakhand")], CYAN,
                S.c("across most of India"), t_e + 0.3, peak=0.45, lw=0.8)
    for s, c in (("Uttar Pradesh", AMBER), ("Punjab", PINK), ("Goa", PINK), ("Uttarakhand", PINK)):
        S.highlight(ST[s], c, t_e, peak=0.9, lw=1.2, z=6)
    title(S, "CENSUS 2027", 0.3)
    S.text(0.14, 0.72, "Last full count:\n2011", S.c("last full census"), size=30, box=True)
    S.text(0.14, 0.50, "Most of India:\n25 Jan – 28 Feb 2027", S.c("across most of India"), size=28, box=True,
           color=CYAN)
    S.text(0.14, 0.30, "UP, Punjab, Goa,\nmost of Uttarakhand:\nmoved earlier", t_e, size=28, box=True, color=PINK)
    S.text(0.86, 0.72, "Why? Assembly polls\ndue early 2027;\nteachers run both", S.c("assembly elections"),
           size=26, box=True)
    S.text(0.86, 0.48, "UP door-to-door:\n1 Dec 2026 – 4 Jan 2027", S.c("began on the first"), size=28, box=True,
           color=AMBER)
    S.text(0.86, 0.28, "Reference moment:\n00:00, 5 Jan 2027", S.c("The reference moment"), size=30, box=True,
           color=GREEN, pop=True)
    note(S, "Sources: Deccan Herald (1 Dec 2026); PTI via Orissa Post (5 Sep 2026); The Pioneer (30 Oct 2026).")


def s04_projection(S):
    v = view_rings(UP, k=2.6, dx=0.2)
    india(S, still(v, S.T))
    hl_up(S, 0.2, peak=0.7)
    title(S, "HOW MANY PEOPLE IN UP?", 0.3)
    rows = [("2001 census", UP01, MUTED, 0.6),
            ("2011 census", UP11, WHITE, S.c("one hundred and ninety")),
            ("2025 projection", UP25, AMBER, S.c("About two hundred and forty one")),
            ("2026 projection", UP26, AMBER, S.c("Two hundred and forty three")),
            ("2036 projection", UP36, PINK, S.c("nearly two hundred and sixty"))]
    S.bars(rows, 0.5, rect=(0.56, 0.16, 0.34, 0.6), xmax=320, unit="M", label_left=False, dec=1,
           title="Uttar Pradesh population, millions")
    S.text(0.73, 0.08, "We use 2025: same year as the country figures", S.c("We'll use"), size=24, box=True,
           color=GREEN)
    note(S, "Census of India 2001, 2011; Report of the Technical Group on Population Projections 2011-2036.")


def s05_rank(S):
    india(S, still(V(40, 25, 330), S.T, 0.98))
    overlay(S)
    S.headline("THE WORLD'S MOST POPULOUS, 2025", 0.3, y=0.92, size=40)
    S.text(0.5, 0.84, "after China and India (both about 1.4 billion)", S.c("After China"), size=26, box=True,
           color=MUTED)
    order = ["United States", "Indonesia", "Pakistan", "UP", "Nigeria", "Brazil", "Bangladesh", "Russia", "Mexico"]
    cues = {"United States": S.c("the United States"), "Indonesia": S.c("Indonesia at"),
            "Pakistan": S.c("and Pakistan"), "Nigeria": S.c("Then comes Nigeria"),
            "UP": S.c("Uttar Pradesh slots"), "Brazil": S.c("Brazil, Bangladesh"),
            "Bangladesh": S.c("Brazil, Bangladesh") + 0.4, "Russia": S.c("Brazil, Bangladesh") + 0.8,
            "Mexico": S.c("Brazil, Bangladesh") + 1.2}
    rank = {"United States": 3, "Indonesia": 4, "Pakistan": 5, "UP": 6, "Nigeria": 7, "Brazil": 8,
            "Bangladesh": 9, "Russia": 10, "Mexico": 11}
    rows = []
    for n in order:
        lab = f"#{rank[n]}  " + ("UTTAR PRADESH" if n == "UP" else n)
        rows.append((lab, UP25 if n == "UP" else P[n], AMBER if n == "UP" else CYAN, cues[n]))
    S.bars(rows, 0.5, rect=(0.30, 0.08, 0.50, 0.66), xmax=420, unit="M", label_left=True, dec=1)
    S.text(0.86, 0.495, "SIXTH PLACE", S.c("Sixth place"), size=32, box=True, color=AMBER, pop=True)
    note(S, "Population, millions. " + SRC_C)


def s06_nigeria_brazil(S):
    va, vb, vc = V(45, 15, 120), V(10, 10, 62), V(-48, -10, 80)
    tb = S.c("Now onto Brazil")
    india(S, [(0, *va), (S.c("sliding onto") + 0.2, *va), (S.c("sliding onto") + 2.4, *vb),
              (tb - 0.2, *vb), (tb + 2.4, *vc), (S.T, vc[0], vc[1], vc[2] * 0.97)])
    S.highlight(["Nigeria"], GREEN, S.c("sliding onto") - 0.4, tb + 0.5, peak=0.8)
    S.highlight(["Brazil"], CYAN, tb, peak=0.75)
    hl_up(S, 0.2, S.c("sliding onto") + 1.0)
    up_to(S, centroid(COUNTRIES["Nigeria"]), S.c("sliding onto"), t_hide=tb + 0.3, dur=2.4)
    up_to(S, (-50, -9), tb + 0.2, dur=2.4)
    S.text(0.5, 0.15, f"Nigeria {fmt(P['Nigeria'])}   ·   UP {fmt(UP25)}", S.c("Nigeria has about"), tb, size=32,
           box=True)
    S.text(0.5, 0.08, "UP: about 8 million more people", S.c("eight million fewer"), tb, size=28, box=True,
           color=GREEN)
    S.text(0.5, 0.15, f"Brazil {fmt(P['Brazil'])}   ·   UP {fmt(UP25)}", S.c("Brazil has about"), size=32, box=True)
    S.text(0.5, 0.08, "UP: about 35 million more people", S.c("thirty five million"), size=28, box=True,
           color=GREEN)
    S.headline("MORE PEOPLE THAN ANY COUNTRY IN\nAFRICA, EUROPE OR SOUTH AMERICA", S.c("In fact"), y=0.82, size=36,
               color=AMBER)
    note(S, SRC_C)


def s07_russia(S):
    v = V(85, 50, 150)
    india(S, [(0, *INDIA_VIEW), (1.2, *v), (S.T, v[0], v[1], v[2] * 0.97)])
    S.highlight(["Russia"], CYAN, S.c("Take Russia"), peak=0.6)
    hl_up(S, 0.2, 1.8)
    up_to(S, (95, 62), S.c("tiny fraction") - 2.6, dur=2.2)
    S.text(0.5, 0.15, f"Russia {fmt(P['Russia'])}   ·   UP {fmt(UP25)}", S.c("one hundred and forty five"),
           size=32, box=True)
    S.text(0.5, 0.08, "Russia ≈ 3/5 of UP     ·     UP ≈ 1.66 × Russia", S.c("three fifths"), size=30, box=True,
           color=GREEN)
    note(S, SRC_C)


def s07b_neighbours(S):
    v = V(80, 26, 46)
    india(S, still(v, S.T))
    tp, tb = S.c("Pakistan, at about"), S.c("Bangladesh, next door")
    S.highlight(["Pakistan"], PINK, tp, tb + 0.3, peak=0.75)
    S.text(0.17, 0.80, f"Pakistan {fmt(P['Pakistan'])}", tp, tb, size=32, box=True, color=PINK)
    S.text(0.17, 0.72, "UP + about 14.5 M", S.c("fourteen and a half"), tb, size=28, box=True)
    hl_up(S, 0.2)
    S.highlight(["Bangladesh"], GREEN, tb, peak=0.8)
    bd = COUNTRIES["Bangladesh"]
    S.mover(bd, centroid(bd), UPC, S.c("Slide it onto"), S.c("Slide it onto") + 2.2, color=GREEN, ghost=True,
            label="BANGLADESH", appear=S.c("Slide it onto") - 0.3, z=9)
    S.text(0.5, 0.15, f"Bangladesh {fmt(P['Bangladesh'])}   ·   UP {fmt(UP25)}", S.c("one hundred and seventy"),
           size=32, box=True)
    S.text(0.5, 0.08, "Fewer people, much less land: even more crowded", S.c("packed even more"), size=28,
           box=True, color=GREEN)
    note(S, SRC_C + " Shapes at true size (Natural Earth).")


def s08_europe(S):
    v = V(8, 50, 34)
    india(S, still(v, S.T))
    tg, tu, tf, ti = S.c("Take Germany"), S.c("Add the United Kingdom"), S.c("Add France"), S.c("add Italy")
    S.highlight(["Germany"], AMBER, tg, peak=0.8)
    S.highlight(["United Kingdom"], CYAN, tu, peak=0.8)
    S.highlight(["France"], PINK, tf, peak=0.8)
    S.highlight(["Italy"], GREEN, ti, peak=0.8)
    rows = [("Germany + UK + France", [(P["Germany"], AMBER), (P["United Kingdom"], CYAN), (P["France"], PINK)],
             None, tg),
            ("Uttar Pradesh", UP25, VIOLET, S.c("Three of Europe")),
            ("… + Italy", [(P["Germany"], AMBER), (P["United Kingdom"], CYAN), (P["France"], PINK),
                           (P["Italy"], GREEN)], None, ti)]
    S.bars(rows, 0.5, rect=(0.55, 0.14, 0.36, 0.4), xmax=330, unit="M", dec=1, title="Population, millions")
    S.headline("STILL ≈ 22 MILLION SHORT", S.c("still about twenty"), y=0.86, color=AMBER)
    note(S, SRC_C)


def s09_uk_japan(S):
    v = view_rings(UP, k=3.0, dx=0.1)
    india(S, still(v, S.T))
    hl_up(S, 0.2)
    uk = COUNTRIES["United Kingdom"]
    tj = S.c("Or take Japan")
    S.mover(uk, centroid(uk), UPC, 0.4, 2.4, color=CYAN, ghost=False, label="UK", t_hide=tj, appear=0.2, z=8)
    S.text(0.5, 0.85, "SAME AREA (within about 1%)", S.c("twin by area"), tj, size=36, box=True, color=CYAN)
    S.text(0.5, 0.15, f"UK {fmt(P['United Kingdom'])}   ·   UP {fmt(UP25)}", S.c("Britain has sixty"), tj,
           size=32, box=True)
    S.text(0.5, 0.08, "UP ≈ 3.5 × the UK's people", S.c("three and a half"), tj, size=30, box=True, color=GREEN)
    jp = COUNTRIES["Japan"]
    S.mover(jp, centroid(jp), UPC, tj, tj + 2.0, color=PINK, ghost=False, label="JAPAN", appear=tj - 0.3, z=8)
    S.text(0.5, 0.15, f"Japan {fmt(P['Japan'])}   ·   UP {fmt(UP25)}", S.c("one hundred and twenty three"),
           size=32, box=True)
    S.text(0.5, 0.08, "UP ≈ 2 × Japan's people", S.c("almost twice"), size=30, box=True, color=GREEN)
    note(S, "Countries: Britannica 2025 est. UP: Technical Group projection 2025. Areas: see our states video.")


def s10_density(S):
    india(S, still(IND_FULL, S.T))
    hl_up(S, 0.3)
    title(S, "HOW CROWDED IS UP?", 0.3)
    S.text(0.14, 0.70, "7.3%\nof India's land", S.c("seven percent"), size=34, box=True, color=MUTED)
    S.text(0.14, 0.46, "≈ 17%\nof its people", S.c("seventeen percent"), size=34, box=True, color=AMBER, pop=True)
    rows = [("UP (2021 proj.)", 958, AMBER, S.c("nine hundred and fifty")),
            ("India", 415, CYAN, S.c("four hundred and fifteen"))]
    S.bars(rows, 0.5, rect=(0.80, 0.56, 0.15, 0.15), xmax=1800, unit="/km²", dec=0, label_left=True,
           title="People per km²")
    S.text(0.83, 0.36, "2025 projection:\n≈ 1,000 people per km²", S.c("about one thousand"), size=28, box=True,
           color=GREEN)
    S.text(0.83, 0.18, "Urban: only about 24%", S.c("Only about a quarter"), size=28, box=True)
    note(S, "NITI Aayog, Macro and Fiscal Brief: Uttar Pradesh (Mar 2025). 2025 density = 241.3 M / 240,928 km².")


def s11_america(S):
    va, vb = V(-100, 42, 95), V(10, 5, 330)
    tc = S.c("Canada and Australia")
    india(S, [(0, *va), (tc - 0.6, *va), (tc + 1.6, *vb), (S.T, *vb)])
    S.highlight(["United States of America"], CYAN, 0.6, peak=0.7)
    S.highlight(["Canada"], PINK, tc, peak=0.7)
    S.highlight(["Australia"], GREEN, tc + 0.3, peak=0.7)
    hl_up(S, tc + 0.6)
    rows = [("United States", P["United States"], CYAN, S.c("three hundred and forty four")),
            ("Uttar Pradesh", UP25, AMBER, S.c("Uttar Pradesh alone")),
            ("Canada + Australia", [(P["Canada"], PINK), (P["Australia"], GREEN)], None, S.c("seventy million"))]
    S.bars(rows, 0.5, rect=(0.06, 0.12, 0.34, 0.34), xmax=450, unit="M", dec=1, title="Population, millions")
    S.headline("UP ≈ 70% OF THE USA", S.c("seventy percent"), tc, y=0.86, color=AMBER)
    S.headline("UP > 3 × CANADA + AUSTRALIA", S.c("more than three times"), y=0.86, color=GREEN)
    note(S, SRC_C)


def s12_bihar_maha(S):
    india(S, still(IND_FULL, S.T))
    title(S, "INDIA'S OTHER GIANTS", 0.3)
    S.highlight(ST["Bihar"], PINK, S.c("Bihar comes second"), peak=0.85, lw=1.2, z=6)
    S.highlight(ST["Maharashtra"], CYAN, S.c("Maharashtra is right"), peak=0.85, lw=1.2, z=6)
    S.highlight(ST["West Bengal"], GREEN, S.c("West Bengal, at"), peak=0.85, lw=1.2, z=6)
    rows = [("Mexico", P["Mexico"], MUTED, S.c("short of Mexico")),
            ("Bihar", SP["Bihar"], PINK, S.c("Bihar comes second")),
            ("Maharashtra", SP["Maharashtra"], CYAN, S.c("Maharashtra is right")),
            ("Japan", P["Japan"], MUTED, S.c("more than Japan")),
            ("West Bengal", SP["West Bengal"], GREEN, S.c("West Bengal, at"))]
    S.bars(rows, 0.5, rect=(0.70, 0.30, 0.25, 0.46), xmax=180, unit="M", dec=1, title="Population, millions (2025)")
    S.text(0.83, 0.17, "West Bengal: top 20\nin the world on its own", S.c("top twenty"), size=26, box=True,
           color=GREEN)
    note(S, "States: Technical Group projection, 2025. Countries: Britannica, 2025 estimates.")


def s13_more_twins(S):
    india(S, still(IND_FULL, S.T))
    title(S, "CLOSER TWINS", 0.3)
    for s, c, ph in (("Madhya Pradesh", PINK, "Madhya Pradesh"), ("Rajasthan", AMBER, "Rajasthan, at"),
                     ("Tamil Nadu", CYAN, "Tamil Nadu and"), ("Gujarat", GREEN, "and Gujarat")):
        S.highlight(ST[s], c, S.c(ph), peak=0.85, lw=1.2, z=6)
    rows = [("Madhya Pradesh", SP["Madhya Pradesh"], PINK, S.c("Madhya Pradesh")),
            ("Germany", P["Germany"], MUTED, S.c("just passes Germany")),
            ("Rajasthan", SP["Rajasthan"], AMBER, S.c("Rajasthan, at")),
            ("Tamil Nadu", SP["Tamil Nadu"], CYAN, S.c("Tamil Nadu and")),
            ("Gujarat", SP["Gujarat"], GREEN, S.c("and Gujarat")),
            ("United Kingdom", P["United Kingdom"], MUTED, S.c("United Kingdom or")),
            ("France", P["France"], MUTED, S.c("or France"))]
    S.bars(rows, 0.5, rect=(0.70, 0.22, 0.25, 0.56), xmax=120, unit="M", dec=1, title="Population, millions (2025)")
    S.text(0.17, 0.25, "Rajasthan 83.06 M\nGermany 83.43 M\n< 0.5% apart", S.c("Germany's near twin"), size=28,
           box=True, color=AMBER, pop=True)
    note(S, "States: Technical Group projection, 2025. Countries: Britannica, 2025 estimates.")


def s14_growth(S):
    india(S, still(IND_FULL, S.T))
    title(S, "STILL MOVING", 0.3)
    S.highlight(ST["Bihar"], PINK, S.c("Bihar growing"), peak=0.85, lw=1.2, z=6)
    hl_up(S, S.c("Uttar Pradesh grows"))
    rows = [("Bihar", 1.38, PINK, S.c("Bihar growing")), ("UP", 0.91, AMBER, S.c("Uttar Pradesh grows"))]
    S.bars(rows, 0.5, rect=(0.12, 0.56, 0.13, 0.13), xmax=2.2, unit="%", dec=2, label_left=True,
           title="Growth / year, 2026")
    S.text(0.84, 0.66, "UP's share of India", S.c("UP's share"), size=28, box=True, color=MUTED)
    S.text(0.84, 0.54, "1901:  19.6%  (≈ 1 in 5)", S.c("nineteen oh one"), size=30, box=True, color=AMBER)
    S.text(0.84, 0.44, "2011:  16.5%  (≈ 1 in 6)", S.c("By twenty eleven"), size=30, box=True, color=CYAN)
    note(S, "Technical Group projections (via StatisticsTimes); Census of India 1901-2011, present-day UP area.")


def s15_caveat(S):
    india(S, still(IND_FULL, S.T))
    hl_up(S, 0.2, peak=0.5)
    overlay(S, 0.7)
    S.headline("THE HONEST CATCH", 0.3, y=0.86, color=PINK)
    S.text(0.5, 0.68, "State numbers = projections built on the 2011 census", S.c("Every state number"), size=32,
           box=True)
    S.text(0.5, 0.57, "Country numbers = estimates blended from several sources", S.c("country numbers are"),
           size=32, box=True)
    S.text(0.5, 0.44, "Projections can be off by millions", S.c("off by millions"), size=34, box=True,
           color=AMBER, pop=True)
    S.text(0.5, 0.28, "Census 2027 results could move UP up or down,\nand shift some of these rankings",
           S.c("When Census"), size=32, box=True, color=CYAN)


def s16_outro(S):
    v = view_rings(UP, k=2.8)
    india(S, still(v, S.T))
    hl_up(S, 0.2)
    S.text(0.5, 0.78, "MORE OR FEWER THAN\n241 MILLION?", 0.4, size=52, box=True, color=AMBER, pop=True)
    S.text(0.5, 0.30, "Your guess + your state's country twin\nin the comments", S.c("Write your guess"), size=32,
           box=True, color=CYAN)
    S.text(0.5, 0.12, "SUBSCRIBE TO TRUE SCALE", S.c("subscribe"), size=36, box=True, color=AMBER, pop=True)
    S.fade_in_out(0.3, 1.0)


def hold(sid):
    return {"s01_hook": 0.8, "s05_rank": 1.6, "s06_nigeria_brazil": 1.2, "s07b_neighbours": 1.0,
            "s08_europe": 1.4, "s11_america": 1.0, "s12_bihar_maha": 1.2, "s13_more_twins": 1.4,
            "s16_outro": 1.5}.get(sid, 0.8)
