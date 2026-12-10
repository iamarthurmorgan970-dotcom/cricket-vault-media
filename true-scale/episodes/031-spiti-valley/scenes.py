"""Scenes for 031 Spiti: the cold desert in the Himalayas. S.c("phrase") is when the narrator says it.
Map pins are approximate. The rain-shadow cross-section, fossil cut-away and postcard are illustrations, not to scale.
Sources: Wikipedia (Spiti, Tabo Monastery, Key Gompa, Kibber, Hikkim, Mawsynram), UN India and Mongabay (Cold Desert
Biosphere Reserve, Sept 2025), Britannica (Sikkim area), Outlook Traveller (Langza), Guinness World Records (Hikkim),
travelcoffee.in winter guide (roads, winter planning ranges, acclimatisation, facilities)."""
from engine.core import *
from engine.india import *
from engine.extras import peaks_chart, GOLD, RED
import matplotlib
from matplotlib.patches import FancyBboxPatch, Polygon as MPoly, Ellipse, Rectangle, Circle as Circ

KAZA = (78.07, 32.23)
KEY = (78.01, 32.30)
KIBBER = (78.01, 32.33)
LANGZA = (78.08, 32.27)
HIKKIM = (78.10, 32.25)
TABO = (78.38, 31.93)
NAKO = (78.63, 31.88)
DHANKAR = (78.21, 32.09)
KUNZUM = (77.63, 32.40)
CHANDRATAL = (77.61, 32.48)
PIN_VALLEY = (77.95, 31.95)
MANALI = (77.19, 32.24)
SHIMLA = (77.17, 31.10)
RAMPUR = (77.63, 31.45)
PEO = (78.28, 31.54)
MAWSYNRAM = (91.58, 25.30)
SPITI_C = (78.05, 32.15)
HP_VIEW = (77.6, mercy(31.9), 5.4)
SPITI_VIEW = (78.0, mercy(32.05), 4.2)
DUSTY = "#c9a46b"


def P(lonlat):
    return merc(np.array([lonlat]))[0]


def tc(S, t):
    return S.c(t) if isinstance(t, str) else t


def note(S, s, t0=0.4, t1=None):
    S.text(0.985, 0.065, s, t0, t1, size=18, color=MUTED, ha="right", font=REG)


def hp_map(S, keys, hl=True):
    india(S, keys)
    if hl:
        S.highlight(ST["Himachal Pradesh"], "#3a5a85", 0.0, peak=0.6, lw=1.5)


def label(S, lonlat, s, t0, color=MUTED, size=24, t1=None):
    p = P(lonlat)
    tx = S.ax.text(p[0], p[1], s, fontproperties=BOLD, size=size, color=color, ha="center", va="center", zorder=28,
                   alpha=0)
    t1 = S.T + 1 if t1 is None else t1
    S.updaters.append(lambda t: tx.set_alpha(min(ease((t - t0) / 0.4), ease((t1 - t) / 0.4))))


def route(S, pts, t0, color=GREEN, lw=4, dur=2.0, t1=None, ls=(0, (5, 4))):
    xy = np.array([P(p) for p in pts])
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(xy, axis=0).T))]
    ln, = S.ax.plot([], [], color=color, lw=lw, ls=ls, zorder=25, alpha=0, solid_capstyle="round")
    t1 = S.T + 1 if t1 is None else t1

    def up(t):
        g = ease2((t - t0) / dur)
        L = seg[-1] * g
        k = np.searchsorted(seg, L)
        pts_ = list(xy[:k])
        if 0 < k < len(xy):
            u = (L - seg[k - 1]) / max(seg[k] - seg[k - 1], 1e-9)
            pts_.append(xy[k - 1] + (xy[k] - xy[k - 1]) * u)
        if pts_:
            a = np.array(pts_)
            ln.set_data(a[:, 0], a[:, 1])
        ln.set_alpha(min(1.0 if g > 0 else 0, ease((t1 - t) / 0.4)))
    S.updaters.append(up)


def stack(S, rows, x=0.5, y0=0.72, dy=0.1, size=34, box=True, t1=None):
    """rows: (text, phrase-or-time, color)."""
    for i, (s, ph, col) in enumerate(rows):
        S.text(x, y0 - i * dy, s, tc(S, ph), t1, size=size, color=col, box=box)


def stage(S, top="#0f2236", bottom="#1b2f45"):
    S.ax.set_xlim(0, 16)
    S.ax.set_ylim(0, 9)
    for k in range(30):
        u = k / 30
        c = np.array(matplotlib.colors.to_rgb(bottom)) * (1 - u) + np.array(matplotlib.colors.to_rgb(top)) * u
        S.ax.add_patch(Rectangle((0, 9 * u), 16, 9 / 30 + 0.01, fc=c, ec="none", zorder=0))
    S.brand()


def fade(S, arts, t0, t1=None, peak=1.0, dur=0.5):
    t1 = S.T + 1 if t1 is None else t1
    for a in arts:
        a.set_alpha(0)

    def up(t):
        a = float(np.clip(min(ease((t - t0) / dur), ease((t1 - t) / dur)), 0, 1)) * peak
        for x in arts:
            x.set_alpha(a)
    S.updaters.append(up)


def shell(ax, x, y, r, col="#e9dcc0", z=6):
    th = np.linspace(0, 5.5 * np.pi, 200)
    rr = r * np.exp(-0.17 * th)
    out = ax.plot(x + rr * np.cos(th), y + rr * np.sin(th), color=col, lw=2.5, zorder=z)
    c = Circ((x, y), r * 1.05, fill=False, ec=col, lw=3, zorder=z)
    ax.add_patch(c)
    return out + [c]


# ------------------------------------------------------------------ scenes
def s01_hook(S):
    t_s = S.c("There is a valley")
    india(S, [(0, *INDIA_VIEW), (t_s, *INDIA_VIEW), (S.c("Its villages"), 83.5, mercy(28.0), 28),
              (S.T, 83.5, mercy(28.0), 27)])
    pin(S, *MAWSYNRAM, "MAWSYNRAM", 0.6, color=CYAN, dy=1.6)
    pin(S, *KAZA, "SPITI", t_s, color=AMBER, dy=1.6)
    S.bars([("Mawsynram, Meghalaya", 11872, CYAN, 1.0), ("Spiti, Himachal Pradesh", 50, AMBER, t_s + 0.3)],
           0.8, rect=(0.06, 0.1, 0.42, 0.2), unit="mm", dec=0, title="AVERAGE RAIN IN A YEAR", t1=S.c("Its villages"))
    S.headline("VILLAGES ABOVE 4,000 m", S.c("Its villages"), S.c("Its rocks"), y=0.88, color=AMBER)
    S.headline("SEA FOSSILS IN THE ROCKS", S.c("Its rocks"), S.c("And on winter"), y=0.88, color=CYAN)
    S.headline("WINTER NIGHTS: ABOUT −20 °C", S.c("And on winter"), S.c("This is Spiti"), y=0.88, color=WHITE)
    S.text(0.5, 0.55, "SPITI", S.c("This is Spiti"), S.c("In the next"), size=130, pop=True, box=True)
    S.text(0.5, 0.36, "A COLD DESERT IN THE MOUNTAINS", S.c("a cold desert"), S.c("In the next"), size=40,
           color=AMBER, box=True)
    rows = [("Why it's a desert", "why it's a desert"), ("How big it really is", "how big"),
            ("Five reasons to go", "five reasons"), ("Getting there in winter", "how people")]
    for i, (s, ph) in enumerate(rows):
        S.text(0.5, 0.7 - i * 0.12, s, S.c(ph), size=44, color=[CYAN, AMBER, GREEN, WHITE][i], box=True)
    note(S, "Rainfall: Wikipedia (Mawsynram, Spiti)", 0.8, S.c("Its villages"))
    S.fade_in_out(0.6, 0)


def s02_title(S):
    S.world(fc="#1a2a3e", ec="#22364f")
    S.ax.add_collection(PolyCollection([merc(r) for r in INDIA_POV], facecolors="#22385a", edgecolors="#2f4a70",
                                       linewidths=0.8))
    S.ax.add_collection(PolyCollection([merc(r) for rs in ST.values() for r in rs], facecolors="#22385a",
                                       edgecolors="#2f4a70", linewidths=0.6))
    S.camera([(0, 78, mercy(32), 14), (S.T, 78, mercy(32), 11)])
    S.text(0.5, 0.6, "SPITI", 0.2, size=150, color=AMBER, pop=True)
    S.text(0.5, 0.41, "The cold desert in the Himalayas", 0.7, size=46, color=WHITE)
    S.text(0.5, 0.88, "TRUE SCALE  ·  WHY YOU SHOULD VISIT", 0.0, size=28, color=CYAN)


def s03_where(S):
    t_z = S.c("Lahaul and Spiti")
    hp_map(S, [(0, *INDIA_VIEW), (t_z, *HP_VIEW), (S.c("The name"), *SPITI_VIEW), (S.T, SPITI_VIEW[0],
                                                                                    SPITI_VIEW[1], 2.4)], hl=False)
    S.highlight(ST["Himachal Pradesh"], AMBER, S.c("Himachal Pradesh"), peak=0.3, lw=1.5)
    state_tag(S, "HIMACHAL PRADESH", S.c("Himachal Pradesh"))
    t_n = S.c("Look at its")
    t1 = S.c("The name")
    label(S, (79.0, 32.3), "TIBET", S.c("Tibet"), WHITE, 28, t1)
    label(S, (77.9, 33.6), "LADAKH", S.c("Ladakh"), WHITE, 28, t1)
    label(S, (76.9, 32.75), "LAHAUL", S.c("Lahaul to"), WHITE, 28, t1)
    label(S, (77.2, 31.75), "KULLU", S.c("Kullu"), WHITE, 28, t1)
    label(S, (78.6, 31.35), "KINNAUR", S.c("Kinnaur"), WHITE, 28, t1)
    label(S, SPITI_C, "SPITI", t_n, AMBER, 36, t1)
    S.text(0.5, 0.15, "SPITI ≈ “THE MIDDLE LAND”", S.c("The name"), S.c("The main town"), size=40, box=True,
           color=AMBER)
    S.text(0.5, 0.26, "between Tibet and India", S.c("between Tibet"), S.c("The main town"), size=30, box=True)
    pin(S, *KAZA, "KAZA", S.c("The main town"), color=AMBER, dy=0.9)
    S.text(0.5, 0.15, "Kaza: main town, ≈ 3,650 m", S.c("The main town"), size=36, box=True)
    note(S, "Wikipedia: Spiti. Pins approximate", 0.5)


def s04_size(S):
    sik = ST["Sikkim"]
    sc = np.concatenate(sik).mean(axis=0)
    t_m = S.c("Sikkim, an entire")
    india(S, [(0, *INDIA_VIEW), (t_m, 84, mercy(29.0), 18), (t_m + 3.5, 79.0, mercy(31.4), 10),
              (S.T, 79.0, mercy(31.4), 9)])
    S.highlight(ST["Sikkim"], RED, t_m - 0.2, t1=t_m + 0.8, peak=0.8)
    S.mover(sik, tuple(sc), SPITI_C, t_m + 0.6, t_m + 3.0, color=RED, label="SIKKIM", appear=t_m)
    label(S, (78.0, 31.0), "Sikkim moved over Spiti, at true size", t_m + 3.0, WHITE, 22)
    S.bars([("Spiti valley", 7829, AMBER, S.c("seven thousand eight")), ("Sikkim (whole state)", 7096, RED, t_m)],
           S.c("seven thousand eight") - 0.2, rect=(0.55, 0.12, 0.38, 0.2), unit="km²", dec=0,
           title="AREA", t1=S.c("But at"))
    S.headline("SPITI ALONE IS BIGGER THAN SIKKIM", S.c("So Spiti alone"), y=0.9, color=AMBER)
    S.text(0.74, 0.36, "≈ 17,100 PEOPLE", S.c("only about seventeen"), size=48, box=True, pop=True)
    S.text(0.74, 0.26, "(2011 census, whole valley)", S.c("only about seventeen") + 0.3, size=26, box=True,
           color=MUTED)
    S.text(0.74, 0.17, "≈ 2 people per km²", S.c("roughly two"), size=36, box=True, color=CYAN)
    note(S, "Wikipedia: Spiti · Britannica: Sikkim", 0.5)


def s05_desert(S):
    stage(S)
    ax = S.ax
    # mountains: great Himalaya in the middle, Spiti plateau to the right
    ax.add_patch(MPoly([[0, 1], [3, 1.2], [5.5, 2.2], [7.2, 6.4], [7.9, 7.0], [8.6, 6.2], [10, 3.6], [12, 3.9],
                        [14, 3.6], [16, 3.8], [16, 0], [0, 0]], fc="#2c4262", ec="#4f6d94", lw=2, zorder=2))
    ax.add_patch(MPoly([[6.9, 5.7], [7.9, 7.0], [8.8, 5.8], [8.2, 6.0], [7.6, 5.6]], fc=WHITE, ec="none", zorder=3))
    ax.add_patch(MPoly([[10, 3.6], [12, 3.9], [14, 3.6], [16, 3.8], [16, 3.3], [10, 3.3]], fc=DUSTY, ec="none",
                       zorder=3, alpha=0.8))
    ax.text(3.0, 0.5, "SOUTH: monsoon side", fontproperties=BOLD, size=24, color=GREEN, ha="center", zorder=5)
    ax.text(7.9, 7.3, "MAIN HIMALAYAN RANGE", fontproperties=BOLD, size=22, color=WHITE, ha="center", zorder=5)
    ax.text(13.0, 2.6, "SPITI", fontproperties=BOLD, size=40, color=AMBER, ha="center", zorder=5)
    ax.text(13.0, 1.9, "rain shadow", fontproperties=BOLD, size=26, color=DUSTY, ha="center", zorder=5)
    t_c = S.c("Monsoon clouds")
    t_r = S.c("drop their water")
    t_d = S.c("By the time")
    clouds = [Ellipse((0, 0), 2.2, 0.9, fc="#cfd8e3", ec="none", zorder=4, alpha=0) for _ in range(3)]
    for c in clouds:
        ax.add_patch(c)
    rain = [ax.plot([], [], color=CYAN, lw=2, zorder=3.5, alpha=0)[0] for _ in range(14)]
    arrow, = ax.plot([], [], color=WHITE, lw=3, zorder=5, alpha=0)

    def up(t):
        for i, c in enumerate(clouds):
            g = ease2((t - t_c - 0.3 * i) / 3.0)
            x = 0.5 + 4.8 * g + i * 0.6
            c.center = (x, 5.2 + 0.5 * i)
            shrink = 1 - 0.7 * ease2((t - t_d) / 2.0)
            c.width, c.height = 2.2 * shrink, 0.9 * shrink
            c.set_alpha(0.9 * ease((t - t_c - 0.3 * i) / 0.4))
            if t > t_d:
                c.center = (x + 6.5 * ease2((t - t_d) / 3.0), 5.2 + 0.5 * i + 1.2 * ease2((t - t_d) / 3.0))
        for k, ln in enumerate(rain):
            x = 3.8 + (k % 7) * 0.4
            y0 = 4.8 - (k // 7) * 0.6
            ph = ((t * 2.5 + k * 0.37) % 1.0)
            ln.set_data([x, x - 0.15], [y0 - ph * 1.6, y0 - ph * 1.6 - 0.5])
            ln.set_alpha(0.8 * ease((t - t_r) / 0.5))
        g = ease2((t - t_d) / 2.0)
        arrow.set_data([10.0, 10.0 + 3.5 * g], [8.0, 8.0])
        arrow.set_alpha(ease((t - t_d) / 0.3) * ease((S.c("Average rainfall") - t) / 0.4))
    S.updaters.append(up)
    t_b = S.c("Put that next")
    S.bars([("Spiti", 50, AMBER, S.c("Average rainfall")), ("Mawsynram", 11872, CYAN, t_b + 0.5)],
           S.c("Average rainfall"), rect=(0.05, 0.62, 0.3, 0.17), unit="mm", dec=0, title="AVERAGE RAINFALL A YEAR")
    S.text(0.75, 0.47, "Snowfall: usually under 2 m", S.c("and snowfall"), S.c("Same country"), size=30, box=True)
    S.text(0.75, 0.47, "MORE THAN 200× THE RAIN", S.c("Same country"), S.c("Temperatures"), size=40, box=True,
           color=CYAN, pop=True)
    S.text(0.75, 0.47, "Extremes: ≈ −25 °C to ≈ 15 °C", S.c("Temperatures"), size=32, box=True, color=AMBER)
    note(S, "Wikipedia: Spiti, Mawsynram. Diagram not to scale", 0.4)


def s06_height(S):
    peaks_chart(S, [("TABO", "monastery", 3.05, GREEN, "Tabo sits"),
                    ("KAZA", "main town", 3.65, CYAN, "Kaza, about"),
                    ("KEY", "monastery", 4.166, AMBER, "Key Monastery"),
                    ("KIBBER", "village", 4.27, PINK, "Kibber, about"),
                    ("HIKKIM", "village", 4.4, VIOLET, "And Hikkim")],
                "HOW HIGH SPITI LIVES", subtitle="Altitude, metres above sea level", ymax_km=6.2)
    S.text(0.5, 0.75, "Valley floor: ≈ 2,950 to 4,100 m", S.c("The valley floor"), S.c("Tabo sits"), size=32,
           box=True)
    S.text(0.5, 0.75, "Altitude advice starts to matter above ≈ 3,000 m", S.c("Altitude advice"), size=32,
           box=True, color=AMBER)
    note(S, "Wikipedia: Spiti, Tabo Monastery, Key Gompa, Kibber, Hikkim", 0.4)


def s07_biosphere(S):
    hp_map(S, [(0, *HP_VIEW), (S.c("It includes"), 77.9, mercy(32.3), 4.0), (S.T, 77.9, mercy(32.3), 3.8)])
    S.headline("UNESCO · SEPTEMBER 2025", 0.4, y=0.9, color=GREEN)
    S.text(0.5, 0.79, "COLD DESERT BIOSPHERE RESERVE", S.c("Cold Desert"), size=40, box=True)
    t1 = S.c("It includes")
    S.text(0.26, 0.2, "≈ 7,770 km²", S.c("seven thousand seven"), t1, size=56, box=True, color=AMBER, pop=True)
    S.text(0.72, 0.2, "3,300 to 6,600 m", S.c("from three thousand"), t1, size=56, box=True, color=CYAN, pop=True)
    pin(S, *PIN_VALLEY, "Pin Valley NP", S.c("Pin Valley"), color=GREEN, dy=0.5)
    pin(S, *KIBBER, "Kibber WLS", S.c("Kibber Wildlife"), color=GREEN, dy=0.5)
    pin(S, *CHANDRATAL, "Chandratal", S.c("and Chandratal"), color=GREEN, dy=0.5, dx=-0.3)
    S.text(0.5, 0.17, "INDIA'S 13th UNESCO BIOSPHERE RESERVE", S.c("It became"), S.c("Now, five"), size=40,
           box=True, color=AMBER)
    S.text(0.5, 0.09, "first high-altitude cold desert", S.c("and the first"), S.c("Now, five"), size=30, box=True)
    S.text(0.5, 0.15, "NOW: 5 REASONS TO GO", S.c("Now, five"), size=56, box=True, pop=True, color=WHITE)
    note(S, "UN India, Mongabay (Sept 2025). Pins approximate", 0.4)


def s08_leopard(S):
    hp_map(S, [(0, 78.0, mercy(32.2), 2.6), (S.T, 78.0, mercy(32.28), 1.2)])
    S.headline("REASON 1: THE SNOW LEOPARD", 0.3, y=0.9, color=AMBER)
    pin(S, *KIBBER, "KIBBER", S.c("Around Kibber"), color=AMBER, dy=0.25)
    S.text(0.28, 0.25, "800+", S.c("more than eight"), size=90, box=True, pop=True, color=CYAN)
    S.text(0.28, 0.13, "blue sheep (prey) in the reserve", S.c("more than eight") + 0.3, size=26, box=True)
    S.text(0.72, 0.25, "≈ 25–30", S.c("about twenty-five"), size=90, box=True, pop=True, color=AMBER)
    S.text(0.72, 0.13, "snow leopards reported, Kibber, 2018", S.c("about twenty-five") + 0.3, size=26, box=True)
    S.text(0.5, 0.75, "Winter sighting tours · homestays", S.c("Snow leopard sighting"), size=34, box=True)
    S.text(0.5, 0.65, "NO SIGHTING IS GUARANTEED", S.c("Nobody can"), size=36, box=True, color=PINK)
    note(S, "Mongabay (2025); Wikipedia: Kibber", 0.4)


def s09_tabo(S):
    hp_map(S, [(0, *SPITI_VIEW), (S.T, TABO[0], mercy(TABO[1]), 1.4)])
    S.headline("REASON 2: TABO", 0.3, y=0.9, color=GREEN)
    pin(S, *TABO, "TABO", 0.6, color=GREEN, dy=0.25)
    S.text(0.5, 0.62, "996 CE", S.c("nine ninety-six"), S.c("It is described"), size=130, pop=True, box=True,
           color=AMBER)
    S.text(0.5, 0.45, "founded by Rinchen Zangpo, for the king of Guge", S.c("by the translator"),
           S.c("It is described"), size=32, box=True)
    S.text(0.5, 0.33, "more than 1,000 years ago", S.c("That's more"), S.c("It is described"), size=36, box=True,
           color=CYAN)
    S.text(0.5, 0.62, "Described as the oldest continuously operating", S.c("It is described"), S.c("Its murals"),
           size=34, box=True)
    S.text(0.5, 0.52, "Buddhist enclave in India and the Himalayas", S.c("It is described") + 0.4,
           S.c("Its murals"), size=34, box=True)
    S.text(0.5, 0.7, "“THE AJANTA OF THE HIMALAYAS”", S.c("the Ajanta"), size=52, box=True, pop=True, color=AMBER)
    S.text(0.5, 0.18, "9 temples · 4 stupas · ≈ 45 monks", S.c("It has nine"), size=36, box=True)
    note(S, "Wikipedia: Tabo Monastery", 0.4)


def s10_key(S):
    hp_map(S, [(0, KEY[0] - 0.4, mercy(KEY[1]), 1.6), (S.T, KEY[0] - 0.3, mercy(KEY[1]), 1.1)])
    S.headline("REASON 3: KEY MONASTERY", 0.3, y=0.9, color=AMBER)
    pin(S, *KEY, "KEY", 0.6, color=AMBER, dy=0.2)
    S.text(0.5, 0.78, "Largest in Spiti · ≈ 4,166 m", S.c("the largest"), S.c("And it has"), size=36, box=True)
    S.text(0.5, 0.68, "Tradition: founded 11th century", S.c("Tradition says"), S.c("And it has"), size=32,
           box=True, color=MUTED)
    rows = [("17th c.", "plundered by Mongols", "plundered"), ("≈ 1821", "sacked again", "sacked again"),
            ("1841", "Dogra army damage; Sikh attack", "damaged by"), ("1840s", "ravaged by fire", "ravaged"),
            ("1975", "earthquake", "an earthquake")]
    for i, (yr, what, ph) in enumerate(rows):
        y = 0.72 - i * 0.1
        S.text(0.08, y, yr, S.c(ph), size=34, color=PINK, ha="left", box=True)
        S.text(0.24, y, what, S.c(ph) + 0.2, size=32, color=WHITE, ha="left", box=True)
    S.text(0.5, 0.12, "STILL A TRAINING CENTRE FOR LAMAS", S.c("It's still"), size=40, box=True, pop=True,
           color=GREEN)
    note(S, "Wikipedia: Key Gompa", 0.4)


def s11_fossils(S):
    stage(S)
    ax = S.ax
    t_sea = S.c("More than two hundred")
    t_up = S.c("As India")
    sea = Rectangle((0, 0), 16, 9, fc="#123a5c", ec="none", zorder=1, alpha=0)
    ax.add_patch(sea)
    S.updaters.append(lambda t: sea.set_alpha(0.9 * ease((t - t_sea) / 0.6) * (1 - ease2((t - t_up - 1) / 3.0))))
    rock = MPoly([[0, 0], [16, 0], [16, 1.5], [0, 1.5]], fc="#6b5a48", ec="#8a7660", lw=2, zorder=3)
    ax.add_patch(rock)
    shells = []
    rng = np.random.default_rng(4)
    pos = [(rng.uniform(1, 15), rng.uniform(0.3, 1.1), rng.uniform(0.18, 0.32)) for _ in range(9)]
    for x, y, r in pos:
        shells.append(shell(ax, x, y, r))
    base = np.array([[0, 0], [16, 0], [16, 1.5], [12, 1.5], [8, 1.5], [4, 1.5], [0, 1.5]], float)
    lift = np.array([0, 0, 2.5, 4.8, 3.6, 5.2, 2.2])

    def up(t):
        g = ease2((t - t_up) / 3.5)
        xy = base.copy()
        xy[:, 1] += lift * g
        rock.set_xy(xy)
        for (x, y, r), arts in zip(pos, shells):
            h = np.interp(x, [0, 4, 8, 12, 16], [2.2, 5.2, 3.6, 4.8, 2.5]) * g
            dy = h * 0.75
            for a in arts:
                if isinstance(a, Circ):
                    a.center = (x, y + dy)
                else:
                    th = np.linspace(0, 5.5 * np.pi, 200)
                    rr = r * np.exp(-0.17 * th)
                    a.set_data(x + rr * np.cos(th), y + dy + rr * np.sin(th))
    S.updaters.append(up)
    S.headline("REASON 4: A SEABED AT 14,500 ft", 0.3, y=0.9, color=CYAN)
    S.text(0.5, 0.78, "Langza: fossils of marine animals", S.c("Around Langza"), t_sea, size=36, box=True)
    S.text(0.5, 0.78, "200+ MILLION YEARS AGO: TETHYS OCEAN", t_sea, t_up, size=40, box=True, color=CYAN)
    S.text(0.5, 0.78, "≈ 50 MILLION YEARS AGO: OCEAN GONE, HIMALAYA RISING", t_up + 0.5, S.c("Look, photograph"),
           size=36, box=True, color=AMBER)
    S.text(0.5, 0.78, "LOOK · PHOTOGRAPH · LEAVE THEM THERE", S.c("Look, photograph"), size=42, box=True,
           color=GREEN, pop=True)
    note(S, "Outlook Traveller (Langza). Illustration, not to scale", 0.4)


def s12_hikkim(S):
    stage(S)
    ax = S.ax
    card = FancyBboxPatch((3.0, 1.6), 10, 5.6, boxstyle="round,pad=0.1,rounding_size=0.2", fc="#efe4cf",
                          ec="#c9b98f", lw=3, zorder=3)
    ax.add_patch(card)
    ax.plot([8.6, 8.6], [2.0, 6.8], color="#b3a27a", lw=2, zorder=4)
    stamp = Rectangle((11.0, 5.2), 1.6, 1.7, fc=AMBER, ec="#8a6a1a", lw=3, zorder=4)
    ax.add_patch(stamp)
    ax.add_patch(MPoly([[11.2, 5.5], [11.8, 6.6], [12.4, 5.5]], fc="#0b1a2b", ec="none", zorder=5))
    ax.add_patch(MPoly([[11.6, 6.25], [11.8, 6.6], [12.0, 6.25]], fc=WHITE, ec="none", zorder=6))
    for k in range(3):
        ax.plot([9.0, 12.6], [4.2 - 0.8 * k, 4.2 - 0.8 * k], color="#b3a27a", lw=2, zorder=4)
    ax.text(10.8, 4.35, "HIKKIM, SPITI", fontproperties=BOLD, size=26, color="#3a2f22", ha="center", va="bottom",
            zorder=5)
    ax.text(10.8, 2.6, "PIN 172114", fontproperties=BOLD, size=26, color="#3a2f22", ha="center", va="bottom",
            zorder=5)
    ax.text(5.8, 5.9, "Greetings from", fontproperties=REG, size=26, color="#3a2f22", ha="center", zorder=5)
    ax.text(5.8, 4.9, "the top", fontproperties=BOLD, size=40, color="#b8412f", ha="center", zorder=5)
    ax.text(5.8, 3.9, "of the world", fontproperties=BOLD, size=40, color="#b8412f", ha="center", zorder=5)
    S.camera([(0, 8, 4.5, 16), (S.T, 8, 4.5, 15)])
    fade(S, [card], 0.2)
    S.headline("REASON 5: SEND A POSTCARD", 0.3, y=0.92, color=AMBER)
    t1 = S.c("Either way")
    S.text(0.3, 0.13, "Opened: November 1983", S.c("opened in November"), S.c("Guinness"), size=34, box=True)
    S.text(0.3, 0.13, "Guinness: 4,724 m", S.c("Guinness"), t1, size=40, box=True, color=AMBER)
    S.text(0.72, 0.13, "Wikipedia: 4,400 m", S.c("Wikipedia gives"), t1, size=40, box=True, color=CYAN)
    S.text(0.5, 0.21, "SOURCES DIFFER ON THE EXACT HEIGHT", S.c("so sources differ"), t1, size=28, box=True)
    S.text(0.5, 0.13, "PIN 172114", S.c("the PIN code"), S.c("And one tip"), size=44, box=True, color=WHITE)
    S.text(0.5, 0.13, "TIP: THE POST OFFICE IS SHUT IN WINTER", S.c("And one tip"), size=40, box=True, color=PINK)
    note(S, "Guinness World Records; Wikipedia: Hikkim. Illustration", 0.4)


def s13_access(S):
    hp_map(S, [(0, *HP_VIEW), (2.0, 77.85, mercy(31.95), 4.6), (S.T, 77.85, mercy(31.95), 4.4)])
    S.headline("GETTING THERE: TWO ROADS", 0.3, y=0.92)
    pin(S, *MANALI, "Manali", S.c("From Manali"), color=WHITE, ring=False, dy=-0.55, size=22)
    pin(S, *KAZA, "KAZA", 0.6, color=AMBER, dy=0.3)
    t_m = S.c("through the Atal")
    route(S, [MANALI, (77.15, 32.40), (77.40, 32.47), KUNZUM, (77.85, 32.35), KAZA], t_m, color=PINK, dur=2.5)
    pin(S, *KUNZUM, "Kunzum Pass 4,590 m", S.c("over Kunzum"), color=PINK, dy=0.3, size=20)
    S.text(0.68, 0.12, "Manali to Kaza ≈ 201 km", S.c("From Manali"), S.c("But that route"), size=36, box=True,
           color=PINK)
    S.text(0.68, 0.12, "CLOSED IN WINTER: ≈ Oct/Nov to Jun/Jul", S.c("But that route"), S.c("The other road"),
           size=38, box=True, color=PINK)
    t_s = S.c("The other road")
    pin(S, *SHIMLA, "Shimla", t_s, color=WHITE, ring=False, dy=-0.55, size=22)
    route(S, [SHIMLA, (77.45, 31.30), RAMPUR, PEO, (78.45, 31.75), NAKO, TABO, (78.25, 32.10), KAZA],
          S.c("through Kinnaur"), color=GREEN, dur=4.0, ls="-")
    pin(S, *NAKO, "Nako", S.c("past Nako"), color=GREEN, ring=False, dy=0.25, size=20)
    pin(S, *TABO, "Tabo", S.c("and Tabo"), color=GREEN, ring=False, dy=-0.5, size=20)
    S.text(0.68, 0.12, "Shimla to Kaza ≈ 412 km · ≈ 20 hours", S.c("about four hundred"), S.c("In winter"),
           size=36, box=True, color=GREEN)
    S.text(0.68, 0.12, "IN WINTER: THE ONLY WAY IN", S.c("In winter"), S.c("And Chandratal"), size=42, box=True,
           color=GREEN)
    pin(S, *CHANDRATAL, "Chandratal: snowbound", S.c("And Chandratal"), color=PINK, dy=0.3, size=20, dx=-0.2)
    note(S, "Wikipedia: Spiti; travelcoffee.in (district road info). Routes approximate", 0.4)


def s14_winter(S):
    hp_map(S, [(0, *SPITI_VIEW), (S.T, SPITI_VIEW[0], SPITI_VIEW[1], 2.3)])
    dim = Rectangle((0, 0), 1, 1, transform=S.fig.transFigure, fc="#07111d", ec="none", zorder=35, alpha=0)
    S.fig.add_artist(dim)
    S.updaters.append(lambda t: dim.set_alpha(0.6 * ease((t - 0.2) / 0.5)))
    S.headline("WINTER IN SPITI", 0.3, y=0.9, color=CYAN)
    rows = [("December days (Kaza)", "≈ −2 to 6 °C", "about minus two", CYAN),
            ("December nights", "≈ −10 to −20 °C", "and about minus ten", CYAN),
            ("January", "colder", "January is colder", CYAN),
            ("Trip from Delhi", "≈ 9 days + 2–3 spare", "about nine days", AMBER),
            ("Above 3,000 m", "+500 m sleeping height a night, max", "a common guideline", GREEN),
            ("Permits", "Indians: none · foreigners: may need one", "Indian citizens", WHITE)]
    for i, (a, b, ph, col) in enumerate(rows):
        y = 0.74 - i * 0.105
        S.text(0.05, y, a, S.c(ph), size=28, color=MUTED, ha="left")
        S.text(0.4, y, b, S.c(ph) + 0.2, size=32, color=col, ha="left")
    note(S, "travelcoffee.in planning ranges (not forecasts), CDC guidance as cited there", 0.4)


def s15_caveat(S):
    hp_map(S, [(0, *SPITI_VIEW), (S.T, SPITI_VIEW[0], SPITI_VIEW[1], 2.2)])
    dim = Rectangle((0, 0), 1, 1, transform=S.fig.transFigure, fc="#07111d", ec="none", zorder=35, alpha=0)
    S.fig.add_artist(dim)
    S.updaters.append(lambda t: dim.set_alpha(0.6 * ease((t - 0.2) / 0.5)))
    S.headline("THE HONEST CAVEATS", 0.3, y=0.9, color=PINK)
    rows = [("Kaza: health centre, no major hospital", "Kaza has", WHITE),
            ("Hot water by the bucket · power cuts after snow", "Hot water", WHITE),
            ("Snow is never guaranteed", "Snow is never", WHITE),
            ("≈ 12,000 people live in the reserve", "about twelve thousand", AMBER),
            ("Carry every wrapper back out", "Every bottle", GREEN)]
    stack(S, rows, y0=0.74, dy=0.125, size=36)
    note(S, "travelcoffee.in; UN India", 0.4)


def s16_outro(S):
    hp_map(S, [(0, *SPITI_VIEW), (S.T, 77.9, mercy(32.2), 2.4)])
    pin(S, *KAZA, "SPITI", 0.3, color=AMBER, dy=0.3)
    S.text(0.27, 0.62, "WINTER", S.c("Spiti in winter"), size=64, box=True, pop=True, color=CYAN)
    S.text(0.27, 0.5, "snow leopards · frozen silence", S.c("for snow leopards"), size=28, box=True)
    S.text(0.73, 0.62, "SUMMER", S.c("Or Spiti in summer"), size=64, box=True, pop=True, color=AMBER)
    S.text(0.73, 0.5, "Chandratal · the Kunzum loop", S.c("for Chandratal"), size=28, box=True)
    S.text(0.5, 0.88, "WHICH WOULD YOU PICK?", S.c("Which would"), size=52, box=True, pop=True)
    S.text(0.5, 0.12, "SUBSCRIBE TO TRUE SCALE", S.c("subscribe"), size=52, box=True, pop=True)
    S.fade_in_out(0, 1.5)


def hold(sid):
    return {"s02_title": 1.0, "s04_size": 1.5, "s06_height": 1.5, "s07_biosphere": 1.0, "s11_fossils": 1.0,
            "s13_access": 1.5, "s14_winter": 1.5, "s16_outro": 1.5}.get(sid, 0.0)
