"""045 Why the World's Time Zones Make No Sense. Each function takes the Scene S; S.c("phrase") is when it is said.
Maps: Natural Earth on Mercator (India always drawn with its official boundary, engine.india.INDIA_POV).
Time-zone stripes are the IDEAL 15-degree zones (labelled as such), not the real legal boundaries; real offsets
are only shown as labels for the places named in the narration. Pins are approximate. Every number comes from
the sources listed in out/upload-details.txt."""
import numpy as np
from engine.core import *
from engine.core import Scene
from engine.extras import dot, RED, GOLD
from engine.india import INDIA_POV, ST, pin, india, INDIA_VIEW, card
from matplotlib.patches import Rectangle, FancyBboxPatch, Circle
from matplotlib.collections import PolyCollection, LineCollection

NOT_INDIA = [n for n in COUNTRIES if n != "India"]
BAND = "#16314f"
WORLD_V = (10, mercy(18), 380)


# ------------------------------------------------------------------ helpers
def pac(a):
    """Pacific-centred Mercator: whole rings west of -30 deg are shifted by +360 (rings are split at 180)."""
    b = merc(a)
    if a[:, 0].mean() < -30:
        b[:, 0] += 360
    return b


def world(S, proj=merc, fc=LAND, z=1):
    S.world(proj=proj, names=NOT_INDIA, fc=fc, z=z)
    S.ax.add_collection(PolyCollection([proj(r) for r in INDIA_POV], facecolors=fc, edgecolors=EDGE,
                                       linewidths=0.5, zorder=z))


def rings_of(names, proj=merc):
    out = []
    for n in names:
        rr = INDIA_POV if n == "India" else COUNTRIES[n]
        out += list(rr)
    return out


def hl(S, names, color, t0, t1=None, peak=0.85, proj=merc, z=4):
    return S.highlight(rings_of(names), color, t0, t1, proj=proj, peak=peak, z=z)


def fade(t, t0, t1=None, d=0.4, T=1e9):
    t1 = T if t1 is None else t1
    return min(ease((t - t0) / d), ease((t1 - t) / d))


def stripes(S, t0, x0=-187.5, x1=187.5, labels=True, t1=None, ylab=None, step_t=0.04, alpha=0.55,
            colors=(BAND, OCEAN), lab_size=18):
    """Ideal 15-degree zones centred on multiples of 15 deg, appearing one after another from the west."""
    ylo, yhi = mercy(-84), mercy(84)
    ylab = mercy(-57) if ylab is None else ylab
    arts = []
    k0 = int(np.ceil((x0 + 7.5) / 15))
    k1 = int(np.floor((x1 - 7.5) / 15))
    for i, k in enumerate(range(k0, k1 + 1)):
        c = k * 15
        r = Rectangle((c - 7.5, ylo), 15, yhi - ylo, fc=colors[k % 2], ec="none", zorder=0.6, alpha=0)
        S.ax.add_patch(r)
        off = k
        lab = None
        if labels:
            s = "0" if off == 0 else ("±12" if abs(off) == 12 else f"{off:+d}")
            lab = S.ax.text(c, ylab, s, fontproperties=BOLD, size=lab_size, color=MUTED, ha="center",
                            va="center", zorder=8, alpha=0)
        arts.append((r, lab, t0 + i * step_t))

    def up(t):
        for r, lab, ta in arts:
            a = fade(t, ta, t1, 0.35)
            r.set_alpha(alpha * a)
            if lab is not None:
                lab.set_alpha(a)
    S.updaters.append(up)


def meridian(S, lon, t0, color, label=None, t1=None, lw=3, lat0=-80, lat1=80, size=22, ly=None, proj=merc,
             ha="left", dx=1.0):
    p = proj(np.array([[lon, lat0], [lon, lat1]]))
    ln, = S.ax.plot(p[:, 0], [p[0, 1], p[0, 1]], color=color, lw=lw, zorder=20, alpha=0)
    lab = None
    if label:
        y = p[1, 1] if ly is None else ly
        lab = S.ax.text(p[0, 0] + dx, y, label, fontproperties=BOLD, size=size, color=color, ha=ha, va="top",
                        zorder=21, alpha=0, bbox=dict(boxstyle="round,pad=0.3", fc="#07111d", ec="none", alpha=0))

    def up(t):
        a = fade(t, t0, t1)
        g = ease2((t - t0) / 0.9)
        ln.set_ydata([p[0, 1], p[0, 1] + (p[1, 1] - p[0, 1]) * g])
        ln.set_alpha(a)
        if lab is not None:
            lab.set_alpha(a)
            lab.get_bbox_patch().set_alpha(0.75 * a)
    S.updaters.append(up)


def title(S, s, t0=0.3, t1=None, color=AMBER):
    S.text(0.04, 0.92, s, t0, t1, size=34, color=color, ha="left", box=True)


def note(S, s, t0=0.5, t1=None):
    S.text(0.015, 0.025, s, t0, t1, size=17, color=MUTED, ha="left", font=REG)


def clock(S, x, y, label, value, t0, color=AMBER, t1=None, size=64):
    S.text(x, y + 0.1, label, t0, t1, size=24, color=WHITE, font=BOLD, box=True, zorder=55)
    S.text(x, y, value, t0 + 0.15, t1, size=size, color=color, box=True, pop=True)


def still(v, T, z=0.97):
    return [(0, *v), (T, v[0], v[1], v[2] * z)]


def V(lon, lat, w):
    return (lon, mercy(lat), w)


# ------------------------------------------------------------------ scenes
def s01_hook(S):
    S.fade_in_out(0.4, 0)
    S.graticule(proj=pac, step=15)
    world(S, proj=pac)
    va, vb = V(200, 8, 120), V(202, 10, 70)
    S.camera([(0, *va), (S.c("Same slice"), *va), (S.c("That island") + 0.5, *vb), (S.T, vb[0], vb[1], 64)])
    dot(S, -157.9 + 360, 21.3, "Hawaii", S.c("before Hawaii"), color=CYAN, dy=1.5)
    dot(S, -157.4 + 360, 1.9, "Kiritimati", S.c("directly south"), color=AMBER, dy=1.5)
    S.text(0.73, 0.70, "31 DEC", S.c("before Hawaii"), size=60, color=CYAN, box=True, pop=True)
    S.text(0.73, 0.36, "1 JAN", S.c("directly south"), size=60, color=AMBER, box=True, pop=True)
    S.headline("Same longitude. A different day.", S.c("Same slice"), S.c("That island"))
    S.headline("Kiritimati (Kiribati): first land to greet the new year", S.c("That island"), S.c("Today"),
               size=38)
    S.caption("The world's clocks at true scale", S.c("Today"), color=AMBER)
    note(S, "Pins approximate. Source: National Geographic.", 1.0)
    S.brand()


def s02_sun(S):
    S.graticule()
    world(S)
    S.camera(still(WORLD_V, S.T, 0.98))
    t_noon = S.c("noon sweeps")
    t_ideal = S.c("In an ideal world")
    # a noon line that sweeps west one zone per beat
    ylo, yhi = mercy(-80), mercy(80)
    ln, = S.ax.plot([0, 0], [ylo, yhi], color=GOLD, lw=4, zorder=22, alpha=0)
    sun = S.ax.scatter([0], [mercy(70)], s=0, color=GOLD, zorder=23)
    lab = S.ax.text(0, mercy(62), "", fontproperties=BOLD, size=26, color=GOLD, ha="center", zorder=24, alpha=0,
                    bbox=dict(boxstyle="round,pad=0.3", fc="#07111d", ec="none", alpha=0))

    def up(t):
        a = fade(t, t_noon, t_ideal + 0.5)
        k = np.clip((t - t_noon) / 0.9, 0, 6)
        x = 90 - 15 * k
        ln.set_xdata([x, x])
        ln.set_alpha(a)
        sun.set_offsets([[x, mercy(70)]])
        sun.set_sizes([900 * a])
        lab.set_position((x, mercy(58)))
        lab.set_text(f"NOON  +{int(k)} h" if k >= 1 else "NOON")
        lab.set_alpha(a)
        lab.get_bbox_patch().set_alpha(0.75 * a)
    S.updaters.append(up)
    S.headline("15° of longitude = 1 hour", S.c("fifteen degrees"), t_ideal + 0.2)
    stripes(S, t_ideal + 0.2)
    S.headline("The ideal: 24 stripes, 24 hours", S.c("Twenty four stripes"))
    note(S, "Stripes show IDEAL 15° zones (hours from Greenwich), not real legal time zones.", t_ideal + 0.5)
    S.brand()


def s03_local(S):
    S.graticule(step=5)
    world(S)
    v = V(-1.5, 52.6, 19)
    S.camera([(0, *V(10, 30, 120)), (1.6, *v), (S.T, v[0], v[1], v[2] * 0.95)])
    t_e = S.c("Even in England")
    towns = [(-2.59, 51.45, "Bristol"), (-4.14, 50.37, "Plymouth"), (-1.55, 53.80, "Leeds"),
             (-3.0, 53.41, "Liverpool")]
    for i, (lo, la, n) in enumerate(towns):
        dot(S, lo, la, n, t_e + 0.4 * i, color=CYAN, dy=0.35, size=22)
    dot(S, 0.0, 51.48, "Greenwich", S.c("Royal Observatory"), color=AMBER, dy=0.35, size=24)
    meridian(S, 0.0, S.c("Royal Observatory"), AMBER, "0°", lat0=49.5, lat1=55.8, size=20)
    S.headline("Before time zones: every town on its own sun", S.c("Every town"), t_e)
    S.headline("Each place kept a slightly different time", t_e, S.c("Royal Observatory"))
    S.headline("Royal Observatory, Greenwich: founded 1675", S.c("Royal Observatory"))
    note(S, "Town pins are examples only. Source: Wikipedia, 'Time zone'.", 1.0)
    S.brand()


def s04_railways(S):
    S.graticule()
    world(S)
    va, vb = V(-2, 53, 22), V(-95, 40, 70)
    t_na = S.c("In North America")
    S.camera([(0, *va), (t_na - 0.3, *va), (t_na + 1.4, *vb), (S.T, vb[0], vb[1], vb[2] * 0.96)])
    hl(S, ["United Kingdom"], AMBER, S.c("British railways"), t_na)
    hl(S, ["United States of America", "Canada"], CYAN, t_na + 0.6, peak=0.3)
    S.headline("Railway time: Greenwich time on British trains", S.c("British railways"), S.c("Britain made"))
    S.headline("1880: GMT becomes Britain's legal time", S.c("Britain made"), t_na)
    S.headline("18 Nov 1883: the Day of Two Noons", S.c("standard time"), S.c("Within a year"))
    S.headline("Within a year: 85% of cities over 10,000 people", S.c("Within a year"))
    S.text(0.5, 0.5, "1840s", S.c("eighteen forties"), S.c("Britain made"), size=90, color=AMBER, box=True,
           pop=True)
    note(S, "Source: Wikipedia, 'Time zone' (railway time; 1880 Act; 18 Nov 1883).", 1.0)
    S.brand()


def s05_spread(S):
    S.graticule(proj=pac)
    world(S, proj=pac)
    v = V(180, 15, 380)
    S.camera(still(v, S.T, 0.98))
    t_r = S.c("Today's clocks")
    dot(S, -176.48 + 360, 0.19, "UTC -12", S.c("minus twelve"), color=CYAN, proj=pac, dy=4, ha="right")
    dot(S, -157.4 + 360, 1.9, "UTC +14", S.c("plus fourteen"), color=AMBER, proj=pac, dy=4, ha="left")
    S.text(0.5, 0.27, "26 HOURS", S.c("spread of twenty six"), S.c("nothing like"), size=100, color=AMBER, box=True,
           pop=True)
    S.headline("Clocks run from UTC -12 to UTC +14", t_r, S.c("spread of twenty six"))
    S.headline("More than a full day apart", S.c("more than a full day"), S.c("nothing like"))
    S.caption("Real zone lines bend around borders, islands and politics", S.c("They bend"), color=WHITE)
    for n, c in [("Russia", PINK), ("China", AMBER), ("India", GREEN), ("France", CYAN), ("Kiribati", AMBER)]:
        hl(S, [n], c, S.c("They bend"), peak=0.7, proj=pac)
    note(S, "UTC -12: Baker Island (uninhabited). UTC +14: Kiribati's Line Islands. Source: Wikipedia.", 1.0)
    S.brand()


def s06_odd(S):
    S.graticule(step=10)
    world(S)
    v = V(70, 28, 110)
    S.camera([(0, *V(30, 25, 260)), (1.5, *v), (S.c("Newfoundland") - 0.5, *v),
              (S.c("Newfoundland") + 0.8, *V(-40, 40, 160)), (S.c("Chatham") - 0.6, *V(-40, 40, 160)),
              (S.c("Chatham") + 0.8, *V(175, -42, 60)), (S.c("Count every") - 0.2, *V(175, -42, 60)),
              (S.c("Count every") + 1.2, *WORLD_V), (S.T, *WORLD_V)])
    hl(S, ["India"], GREEN, S.c("India is"), S.c("Count every"))
    hl(S, ["Nepal"], PINK, S.c("Nepal is"), S.c("Count every"))
    hl(S, ["Afghanistan", "Iran", "Myanmar"], AMBER, S.c("Afghanistan, Iran"), S.c("Count every"))
    dot(S, 78, 21, "+5:30", S.c("India is"), color=GREEN, dy=0, size=30, t1=S.c("Count every"))
    dot(S, 84.2, 28.3, "+5:45", S.c("Nepal is"), color=PINK, dy=1.5, size=30, t1=S.c("Count every"))
    dot(S, 66, 33.8, "+4:30", S.c("Afghanistan, Iran"), color=AMBER, dy=1.5, size=26, t1=S.c("Count every"))
    dot(S, 53.5, 32.5, "+3:30", S.c("Afghanistan, Iran"), color=AMBER, dy=1.5, size=26, t1=S.c("Count every"))
    dot(S, 96, 21.5, "+6:30", S.c("Afghanistan, Iran"), color=AMBER, dy=1.5, size=26, t1=S.c("Count every"))
    dot(S, -56.0, 48.5, "Newfoundland  -3:30", S.c("Newfoundland"), color=CYAN, dy=2, size=26,
        t1=S.c("Count every"))
    dot(S, -176.5, -44.0, "Chatham Is.  +12:45", S.c("Chatham"), color=VIOLET, dy=1.2, size=26, ha="right",
        t1=S.c("Count every"))
    S.headline("Not every zone is a whole hour", 0.3, S.c("last country"))
    S.headline("Nepal (1986): last country to adopt a standard offset", S.c("last country"), S.c("Afghanistan, Iran"),
               size=38)
    S.text(0.5, 0.5, "NEARLY 40", S.c("nearly forty"), size=110, color=AMBER, box=True, pop=True)
    S.caption("different clock times in use, UTC -12 to UTC +14", S.c("nearly forty") + 0.4, color=WHITE)
    note(S, "Offsets: Wikipedia, 'Time zone' and 'List of time zones by country' (standard time, not DST).", 1.0)
    S.brand()


def s07_most(S):
    S.graticule()
    world(S)
    S.camera(still(WORLD_V, S.T, 0.98))
    t_f = S.c("It's France")
    hl(S, ["France"], CYAN, t_f, peak=0.95)
    terr = [(-149.5, -17.6, "French Polynesia"), (55.5, -21.1, "Réunion"), (-53.0, 4.0, "French Guiana"),
            (166.0, -21.5, "New Caledonia"), (-176.2, -13.3, "Wallis & Futuna"), (-56.3, 46.9, "St Pierre")]
    for i, (lo, la, n) in enumerate(terr):
        dot(S, lo, la, n, S.c("overseas territories") + 0.25 * i, color=CYAN, dy=3, size=20,
            t1=S.c("Russia and the United States"))
    S.headline("Most time zones? FRANCE", t_f, S.c("Russia and the United States"))
    S.bars([("France", 12, CYAN, S.c("give it twelve")), ("Russia", 11, PINK, S.c("Russia and the United States")),
            ("United States", 11, AMBER, S.c("Russia and the United States") + 0.3),
            ("United Kingdom", 9, GREEN, S.c("United Kingdom")), ("Australia", 9, VIOLET, S.c("United Kingdom") + 0.3)],
           S.c("Russia and the United States") - 0.1, rect=(0.15, 0.1, 0.25, 0.34), unit="zones", dec=0, xmax=16,
           title="Time zones per country", label_left=True)
    S.caption("13 counting France's Antarctic claim", S.c("thirteen"), S.c("Russia and the United States"),
              color=CYAN)
    note(S, "Source: timeanddate.com; Wikipedia, 'List of time zones by country'.", 1.0)
    S.brand()


def s08_russia(S):
    S.graticule(step=15)
    world(S)
    v = V(95, 58, 190)
    S.camera(still(v, S.T, 0.97))
    stripes(S, 0.3, x0=7.5, x1=187.5, labels=False, alpha=0.45)
    hl(S, ["Russia"], PINK, 0.6, peak=0.6)
    dot(S, 20.5, 54.7, "Kaliningrad  UTC+2", S.c("From Kaliningrad"), color=WHITE, dy=2.5, size=24)
    dot(S, 158.65, 53.0, "Kamchatka  UTC+12", S.c("Kamchatka"), color=WHITE, dy=2.5, size=24, ha="right")
    S.headline("10 of 11 zones on one continuous stretch of land", S.c("Ten of its"), S.c("When it's eight"),
               size=40)
    clock(S, 0.25, 0.22, "KALININGRAD", "8:00 AM", S.c("When it's eight"), color=CYAN)
    clock(S, 0.75, 0.22, "KAMCHATKA", "6:00 PM", S.c("six in the evening"), color=AMBER)
    note(S, "Stripes: ideal 15° zones. Source: timeanddate.com (UTC+2 to UTC+12).", 1.0)
    S.brand()


def s09_china(S):
    S.graticule(step=15)
    world(S)
    v = V(105, 36, 90)
    S.camera([(0, *V(100, 30, 200)), (1.4, *v), (S.T, v[0], v[1], v[2] * 0.96)])
    stripes(S, S.c("five geographical"), x0=67.5, x1=142.5, labels=False, step_t=0.25, alpha=0.6,
            colors=("#1d3d63", OCEAN))
    hl(S, ["China"], AMBER, S.c("one clock"), peak=0.55)
    S.headline("China spans 5 geographical time zones", S.c("five geographical"), S.c("one clock"))
    S.headline("One clock: Beijing time, UTC+8", S.c("one clock"), S.c("On the first of January"))
    dot(S, 134.29, 48.36, "Fuyuan", S.c("Fuyuan"), color=CYAN, dy=-4.5, ha="right")
    dot(S, 75.94, 39.15, "Akto", S.c("In Akto"), color=PINK, dy=1.2)
    t_j = S.c("On the first of January")
    S.headline("Sunrise on 1 January, Beijing time", t_j)
    clock(S, 0.80, 0.24, "FUYUAN (EAST)", "6:54 AM", S.c("six fifty four"), color=CYAN)
    clock(S, 0.22, 0.24, "AKTO (WEST)", "10:16 AM", S.c("ten sixteen"), color=PINK)
    S.text(0.22, 0.11, "sunset 7:44 PM", S.c("seven forty four"), size=30, color=PINK, box=True)
    note(S, "Stripes: ideal 15° zones. Source: Wikipedia, 'Time in China'.", 1.0)
    S.brand()


def s10_xinjiang(S):
    S.graticule(step=5)
    world(S)
    v = V(82, 39, 50)
    S.camera([(0, *v), (S.c("Wakhjir") - 0.6, *v), (S.c("Wakhjir") + 1.0, *V(74.5, 37.2, 22)),
              (S.T, *V(74.5, 37.2, 20))])
    hl(S, ["China"], AMBER, 0.3, peak=0.35)
    S.headline("Xinjiang: offices open 10:00 to 19:00 Beijing time", S.c("offices commonly"), S.c("Some local"),
               size=40)
    clock(S, 0.3, 0.25, "BEIJING TIME", "10:00", S.c("ten in the morning"), color=AMBER, t1=S.c("Wakhjir") - 0.4)
    clock(S, 0.7, 0.25, "XINJIANG TIME (UNOFFICIAL)", "8:00", S.c("unofficial"), color=CYAN,
          t1=S.c("Wakhjir") - 0.4)
    S.headline("Unofficial Xinjiang time: UTC+6, used side by side", S.c("unofficial"), S.c("Wakhjir") - 0.3,
               size=40)
    hl(S, ["Afghanistan"], GREEN, S.c("Afghanistan"), peak=0.6)
    dot(S, 74.6, 37.05, "Wakhjir Pass", S.c("Wakhjir"), color=WHITE, dy=0.6)
    S.text(0.25, 0.28, "UTC +4:30", S.c("three and a half"), size=54, color=GREEN, box=True, pop=True)
    S.text(0.75, 0.28, "UTC +8", S.c("three and a half"), size=54, color=AMBER, box=True, pop=True)
    S.caption("A 3.5-hour jump in one step", S.c("single step"), color=WHITE)
    note(S, "Source: Wikipedia, 'Time in China' and 'Time zone'. Pin approximate.", 1.0)
    S.brand()


def s11_india(S):
    india(S, [(0, *INDIA_VIEW), (S.T, INDIA_VIEW[0], INDIA_VIEW[1], INDIA_VIEW[2] * 0.97)])
    meridian(S, 82.5, S.c("eighty two and a half"), AMBER, "82.5° E", lat0=6, lat1=36, size=24)
    pin(S, 82.57, 25.15, "Mirzapur", S.c("Mirzapur"), dy=0.9, dx=1.2, ha="left")
    t_w = S.c("two thousand nine hundred")
    for lon, col in [(68.1, PINK), (97.4, CYAN)]:
        meridian(S, lon, t_w, col, None, lat0=7, lat1=36, lw=2)
    S.headline("India: 2,933+ km wide, over 29° of longitude", t_w, S.c("So in Anjaw"), size=40)
    pin(S, 96.8, 27.9, "Anjaw", S.c("Anjaw"), color=CYAN, dy=0.9, ha="right", dx=-0.6)
    pin(S, 70.0, 23.8, "Rann of Kutch", S.c("Rann of Kutch"), color=PINK, dy=0.9)
    S.headline("Sunrise and sunset almost 2 hours apart", S.c("So in Anjaw"))
    S.caption("One clock: IST, UTC +5:30", 0.6, S.c("two thousand nine hundred"), color=AMBER)
    note(S, "India: official boundary. Edge lines approximate. Source: Wikipedia, 'Indian Standard Time'.", 1.0)


def s12_india_history(S):
    india(S, still(INDIA_VIEW, S.T))
    S.headline("1 Jan 1906: UTC +5:30 adopted", S.c("five and a half"), S.c("But Kolkata"))
    pin(S, 88.36, 22.57, "Calcutta Time until 1948", S.c("Calcutta Time"), color=CYAN, dy=0.9, ha="left", dx=0.6)
    pin(S, 72.88, 19.08, "Bombay Time until 1955", S.c("Bombay Time"), color=PINK, dy=0.9, ha="right", dx=-0.6)
    S.highlight(ST["Assam"], GREEN, S.c("in Assam"), peak=0.8)
    S.headline("Assam tea gardens: 'Bagan Time', IST + 1 hour", S.c("in Assam"))
    clock(S, 0.82, 0.30, "BAGAN TIME", "+1 h", S.c("one hour ahead"), color=GREEN)
    note(S, "Source: Wikipedia, 'Indian Standard Time'; timeanddate.com. India: official boundary.", 1.0)


def s13_india_debate(S):
    india(S, still((84, mercy(23), 44), S.T))
    S.highlight([r for s in ["Assam", "Arunachal Pradesh", "Nagaland", "Manipur", "Mizoram", "Tripura",
                             "Meghalaya"] for r in ST.get(s, [])], CYAN, S.c("second time zone"), peak=0.55)
    S.headline("A second time zone for the east?", 0.3, S.c("Each time"))
    rows = [("late 1980s", "proposal", S.c("late nineteen eighties")),
            ("2001", "committee", S.c("two thousand one")),
            ("2017", "study of an eastern time", S.c("twenty seventeen"))]
    for i, (y, s, t0) in enumerate(rows):
        S.text(0.06, 0.62 - 0.11 * i, y, t0, S.c("Each time") + 0.2, size=40, color=AMBER, ha="left")
        S.text(0.06, 0.575 - 0.11 * i, s, t0 + 0.1, S.c("Each time") + 0.2, size=24, color=WHITE, ha="left", font=REG)
    S.headline("Answer every time: keep one clock", S.c("Each time"))
    S.caption("IST remains India's only official time", S.c("only official"), color=AMBER)
    note(S, "Source: Wikipedia, 'Indian Standard Time'. India: official boundary.", 1.0)


def s14_spain(S):
    S.graticule(step=5)
    world(S)
    v = V(2, 45, 46)
    S.camera(still(v, S.T, 0.95))
    meridian(S, 0.0, S.c("Prime Meridian"), WHITE, "0°", lat0=36, lat1=56, size=22, ly=mercy(52))
    meridian(S, 15.0, S.c("fifteen degrees east"), AMBER, "15° E (CET)", lat0=36, lat1=56, size=22, ly=mercy(52))
    hl(S, ["Spain"], PINK, S.c("Spain and France"), peak=0.6)
    hl(S, ["France"], CYAN, S.c("Spain and France") + 0.2, peak=0.6)
    S.headline("Both on Central European Time (UTC+1)", S.c("Central European"), S.c("France switched"))
    S.headline("France: switched in WWII, never switched back", S.c("France switched"), S.c("The result"), size=40)
    dot(S, -8.72, 42.24, "Vigo", S.c("Vigo"), color=PINK, dy=0.5)
    clock(S, 0.78, 0.2, "SOLAR NOON IN VIGO, SUMMER", "14:41", S.c("fourteen forty one"), color=PINK)
    note(S, "Source: Wikipedia, 'Time zone'. Pin approximate.", 1.0)
    S.brand()


def s15_kiribati(S):
    S.graticule(proj=pac, step=15)
    world(S, proj=pac)
    v = V(190, 0, 80)
    S.camera(still(v, S.T, 0.97))
    hl(S, ["Kiribati"], AMBER, 0.4, peak=0.9, proj=pac)
    islands = [(173.0, 1.4, "Gilbert Is.", WHITE), (-171.7 + 360, -3.0, "Phoenix Is.", CYAN),
               (-157.4 + 360, 1.9, "Line Is.", AMBER)]
    for lo, la, n, c in islands:
        dot(S, lo, la, n, S.c("ran straight through") + 0.3, color=c, proj=pac, dy=1.5)
    # the date line: straight, then bending east around Kiribati
    y = lambda lat: mercy(lat)
    straight = np.array([[180, y(-30)], [180, y(30)]])
    bent = np.array([[180, y(-30)], [180, y(-12)], [210, y(-12)], [210, y(10)], [180, y(10)], [180, y(30)]])
    ln, = S.ax.plot(straight[:, 0], straight[:, 1], color=PINK, lw=4, zorder=22, alpha=0)
    t_m = S.c("The date line moved")

    def up(t):
        a = ease((t - 0.5) / 0.4)
        g = ease2((t - t_m) / 1.6)
        xs = np.array([180, 180, 180 + 30 * g, 180 + 30 * g, 180, 180])
        ln.set_data(xs, bent[:, 1])
        ln.set_alpha(a)
    S.updaters.append(up)
    dl = S.ax.text(181, mercy(-17), "DATE LINE", fontproperties=BOLD, size=26, color=PINK, ha="left", zorder=23, alpha=0)
    t_dl = S.c("did not exist")
    S.updaters.append(lambda t: dl.set_alpha(min(ease((t - 0.5) / 0.4), ease((t_dl - t) / 0.4))))
    S.headline("Until 1994: one country, always in two days", S.c("constantly"), S.c("Then its eastern"), size=40)
    S.headline("UTC -10 / -11  to  UTC +13 / +14", S.c("Then its eastern"), S.c("The date line moved"))
    S.headline("Date line moved 1,000+ km east", t_m, S.c("Five years later"))
    S.caption("Before this, UTC +14 did not exist", S.c("did not exist"), S.c("Five years later"), color=AMBER)
    S.caption("First country to see the year 2000", S.c("Five years later"), color=AMBER)
    note(S, "Date line drawn schematically. Source: Wikipedia, 'UTC+14:00' and 'Line Islands'.", 1.0)
    S.brand()


def s16_samoa(S):
    S.graticule(proj=pac, step=5)
    world(S, proj=pac)
    v = V(188.5, -14.0, 14)
    S.camera(still(v, S.T, 0.95))
    hl(S, ["Samoa"], AMBER, 0.4, peak=0.9, proj=pac)
    hl(S, ["American Samoa"], CYAN, S.c("American Samoa"), peak=0.9, proj=pac)
    dot(S, -171.76 + 360, -13.83, "Samoa  UTC+13", S.c("plus thirteen"), color=AMBER, proj=pac, dy=0.3)
    dot(S, -170.70 + 360, -14.28, "American Samoa  UTC-11", S.c("American Samoa"), color=CYAN, proj=pac, dy=-0.9)
    days = [("THU 29", WHITE), ("FRI 30", RED), ("SAT 31", AMBER)]
    t_d = S.c("Thursday")
    for i, (d, c) in enumerate(days):
        S.text(0.25 + 0.25 * i, 0.72, d, t_d + 0.9 * i if i < 2 else S.c("Saturday"), S.c("Samoa moved"),
               size=56, color=c, box=True, pop=True)
    S.headline("December 2011: Friday the 30th never happened", S.c("Friday the thirtieth"), S.c("Samoa moved"),
               size=40)
    from engine.extras import _strike_for
    stk = S.fig.add_artist(_strike_for(S, 0.5, 0.72, "FRI 30", 56, S.c("never happened")))
    t_off = S.c("Samoa moved")
    S.updaters.append(lambda t: stk.set_alpha(stk.get_alpha() * ease((t_off - t) / 0.35)))
    S.headline("To line up with New Zealand, Australia and Asia", S.c("to improve business"), S.c("Its neighbour"),
               size=40)
    S.caption("Neighbours, a full day apart", S.c("full day apart"), color=AMBER)
    note(S, "Source: Wikipedia, 'Time in Samoa'.", 1.0)
    S.brand()


def s17_newyear(S):
    S.graticule(proj=pac)
    world(S, proj=pac)
    v = V(180, 15, 380)
    S.camera(still(v, S.T, 0.98))
    # midnight sweeping west from the date-line fold to UTC-12
    seq = [(-157.4 + 360, "Kiritimati", "UTC+14", S.c("Kiritimati and")),
           (-171.76 + 360, "Samoa", "UTC+13", S.c("Then Samoa")),
           (174.8, "New Zealand", "", S.c("New Zealand")),
           (135, "Australia", "", S.c("Australia")),
           (100, "Asia", "", S.c("and Asia")),
           (78, "India", "UTC+5:30", S.c("India counts")),
           (0, "London", "UTC+0", S.c("before London")),
           (-80, "the Americas", "", S.c("the Americas")),
           (-169.87 + 360, "Niue, American Samoa", "UTC-11", S.c("Niue and")),
           (-176.5 + 360, "Baker & Howland", "UTC-12", S.c("Baker and Howland"))]
    ylo, yhi = mercy(-75), mercy(75)
    ln, = S.ax.plot([0, 0], [ylo, yhi], color=GOLD, lw=4, zorder=22, alpha=0)
    lab = S.ax.text(0, mercy(64), "", fontproperties=BOLD, size=24, color=GOLD, ha="center", zorder=24, alpha=0,
                    bbox=dict(boxstyle="round,pad=0.3", fc="#07111d", ec="none", alpha=0))
    xs = [s[0] for s in seq]
    ts = [s[3] for s in seq]

    def up(t):
        if t < ts[0]:
            a = 0
            x = xs[0]
            i = 0
        else:
            a = 1
            i = max(k for k in range(len(ts)) if ts[k] <= t)
            if i + 1 < len(ts):
                u = ease2((t - ts[i]) / max(min(ts[i + 1] - ts[i], 1.0), 0.2))
                x = xs[i] + (xs[i + 1] - xs[i]) * u if False else xs[i]
            x = xs[i]
        ln.set_xdata([x, x])
        ln.set_alpha(a)
        lab.set_position((x, mercy(64)))
        nm, off = seq[i][1], seq[i][2]
        lab.set_text(f"MIDNIGHT: {nm}" + (f"  ({off})" if off else ""))
        lab.set_alpha(a)
        lab.get_bbox_patch().set_alpha(0.8 * a)
    S.updaters.append(up)
    S.headline("How New Year's Eve travels", 0.3, S.c("Niue and"))
    S.headline("Last inhabited: Niue and American Samoa", S.c("Niue and"), S.c("Baker and Howland"))
    S.headline("Then uninhabited Baker and Howland islands", S.c("Baker and Howland"), S.c("twenty six hours"))
    S.text(0.5, 0.45, "26 HOURS", S.c("twenty six hours"), size=110, color=AMBER, box=True, pop=True)
    S.caption("Kiritimati is 26 hours ahead of Baker Island", S.c("twenty six hours") + 0.3, color=WHITE)
    note(S, "Midnight line positions approximate. Sources: National Geographic; Wikipedia, 'Line Islands'.", 1.0)
    S.brand()


def s18_outro(S):
    S.fade_in_out(0, 1.0)
    S.graticule()
    world(S)
    S.camera(still(WORLD_V, S.T, 0.97))
    stripes(S, 0.4, alpha=0.4)
    for i, w in enumerate(["RAILWAYS", "TRADE", "BORDERS", "POLITICS"]):
        S.text(0.2 + 0.2 * i, 0.55, w, S.c("railways") + 0.45 * i, S.c("Here's my question"), size=44,
               color=[AMBER, CYAN, PINK, GREEN][i], box=True, pop=True)
    S.headline("Time zones aren't really about the sun", 0.4, S.c("Here's my question"))
    S.headline("A second time zone for India: yes or no?", S.c("Here's my question"), size=44, color=AMBER)
    S.caption("Tell me in the comments  ·  Subscribe to TRUE SCALE", S.c("Tell me"), color=WHITE)
    S.brand()
