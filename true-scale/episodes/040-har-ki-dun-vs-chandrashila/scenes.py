"""Har Ki Dun vs Deoriatal-Chandrashila. Each function takes the Scene S; S.c("phrase") is when the narrator says it.
Map pins are approximate."""
from engine.core import *
from engine.india import *
from engine.extras import peaks_chart, GOLD

HK, CS = GREEN, CYAN
# approximate locations (lon, lat)
SANKRI = (78.18, 31.08)
OSLA = (78.36, 31.13)
HKD = (78.43, 31.16)
SWARG = (78.52, 31.09)
PUROLA = (78.08, 30.88)
SARI = (79.10, 30.50)
DEORIATAL = (79.12, 30.53)
CHOPTA = (79.20, 30.47)
TUNGNATH = (79.215, 30.49)
CHANDRASHILA = (79.225, 30.50)
CHAUKHAMBA = (79.05, 30.75)
MAKKUMATH = (79.16, 30.44)
DEHRADUN = (78.03, 30.32)
RISHIKESH = (78.27, 30.09)
UK_VIEW = (79.0, mercy(30.2), 6.2)


def P(lonlat):
    return merc(np.array([lonlat]))[0]


def dashed(S, a, b, t0, color=GOLD, lw=3, t1=None, dur=1.0):
    pa, pb = P(a), P(b)
    ln, = S.ax.plot([pa[0], pa[0]], [pa[1], pa[1]], color=color, lw=lw, ls=(0, (5, 4)), zorder=25, alpha=0)
    t1 = S.T + 1 if t1 is None else t1

    def up(t):
        g = ease2((t - t0) / dur)
        ln.set_data([pa[0], pa[0] + (pb[0] - pa[0]) * g], [pa[1], pa[1] + (pb[1] - pa[1]) * g])
        ln.set_alpha(min(1.0 if g > 0 else 0, ease((t1 - t) / 0.4)))
    S.updaters.append(up)


def board(S, rows, title=None, y0=0.66, dy=0.115, t_head=0.3, a_x=0.45, b_x=0.78, label_x=0.05,
          a_name="HAR KI DUN", b_name="CHANDRASHILA"):
    bg = FancyBboxPatch((0.03, y0 - dy * (len(rows) - 0.4)), 0.94, 0.22 + dy * (len(rows) - 0.4),
                        transform=S.fig.transFigure, boxstyle="round,pad=0,rounding_size=0.02", fc="#07111d",
                        ec="none", alpha=0, zorder=40)
    S.fig.add_artist(bg)
    S.updaters.append(lambda t: bg.set_alpha(0.75 * ease((t - t_head) / 0.4)))
    if title:
        S.text(0.5, 0.91, title, t_head, size=46, pop=True)
    S.text(a_x, y0 + 0.12, a_name, t_head, size=34, color=HK)
    S.text(b_x, y0 + 0.12, b_name, t_head, size=34, color=CS)
    for i, (lab, a, b, ph) in enumerate(rows):
        t0 = S.c(ph) if isinstance(ph, str) else ph
        y = y0 - i * dy
        S.text(label_x, y, lab, t0, size=26, color=MUTED, ha="left", font=BOLD)
        S.text(a_x, y, a, t0 + 0.2, size=30, color=WHITE)
        S.text(b_x, y, b, t0 + 0.5, size=30, color=WHITE)


def uk_map(S, keys=None):
    india(S, keys or [(0, *UK_VIEW), (S.T, UK_VIEW[0], UK_VIEW[1], UK_VIEW[2] * 0.92)])
    S.highlight(ST["Uttarakhand"], "#3a5a85", 0.0, peak=0.6, lw=1.5)


def peak_mark(S, lonlat, label, t0, color=WHITE, dy=0.06, size=20):
    p = P(lonlat)
    sc = S.ax.scatter([p[0]], [p[1]], marker="^", s=0, color=color, edgecolors="#07111d", linewidths=1.5, zorder=26)
    tx = S.ax.text(p[0], p[1] + dy, label, fontproperties=BOLD, size=size, color=color, ha="center", va="bottom",
                   zorder=27, alpha=0)

    def up(t):
        a = ease((t - t0) / 0.4)
        sc.set_sizes([300 * a])
        tx.set_alpha(a)
    S.updaters.append(up)


# ------------------------------------------------------------------ scenes
def s01_hook(S):
    uk_map(S, [(0, 78.7, mercy(30.8), 9), (S.T, 78.7, mercy(30.8), 6.0)])
    pin(S, *HKD, "HAR KI DUN", S.c("than Har Ki Dun"), color=HK, dy=2.0)
    pin(S, *CHANDRASHILA, "CHANDRASHILA", S.c("The summit of"), color=CS, dy=2.0)
    S.headline("THE 'EASY' TREK GOES HIGHER", S.c("The summit of"), S.c("Yet Chandrashila"), y=0.88, color=AMBER)
    S.headline("BEGINNERS START HERE", S.c("Yet Chandrashila"), S.c("and Har Ki Dun is"), y=0.88, color=CS)
    S.headline("NOT RECOMMENDED FROM DECEMBER", S.c("and Har Ki Dun is"), S.c("Two Uttarakhand"), y=0.88,
               color=HK)
    S.headline("ONE IS A TRUE WINTER TREK", S.c("Two Uttarakhand"), S.c("Har Ki Dun or"), y=0.88, color=AMBER)
    S.headline("WHICH ONE, AND WHEN?", S.c("Har Ki Dun or"), y=0.1, size=52)
    S.fade_in_out(0.6, 0)


def s02_title(S):
    S.world(fc="#1a2a3e", ec="#22364f")
    S.ax.add_collection(PolyCollection([merc(r) for r in INDIA_POV], facecolors="#22385a", edgecolors="#2f4a70",
                                       linewidths=0.8))
    S.ax.add_collection(PolyCollection([merc(r) for rs in ST.values() for r in rs], facecolors="#22385a",
                                       edgecolors="#2f4a70", linewidths=0.6))
    S.camera([(0, 79, mercy(30), 16), (S.T, 79, mercy(30), 13)])
    S.text(0.5, 0.63, "HAR KI DUN", 0.3, size=86, color=HK, pop=True)
    S.text(0.5, 0.51, "vs", 0.6, size=50, color=WHITE)
    S.text(0.5, 0.39, "CHANDRASHILA", 0.9, size=86, color=CS, pop=True)
    S.text(0.5, 0.26, "Deoriatal · Tungnath · Chandrashila", 1.3, size=32, color=MUTED, font=REG)
    S.text(0.5, 0.88, "TRUE SCALE  ·  TREK vs TREK", 0.0, size=28, color=AMBER)


def p01_where(S):
    t_z = S.c("Har Ki Dun starts")
    india(S, [(0, *INDIA_VIEW), (t_z, *UK_VIEW), (S.T, UK_VIEW[0], UK_VIEW[1], 5.8)], hl=["Uttarakhand"],
          hl_color=AMBER, t_hl=0.6)
    state_tag(S, "UTTARAKHAND", 0.5)
    pin(S, *SANKRI, "Sankri", t_z + 0.6, color=HK, dy=1.6)
    pin(S, *DEHRADUN, "Dehradun", S.c("from Dehradun"), color=WHITE, ring=False, dy=-2.6, size=22)
    dashed(S, DEHRADUN, SANKRI, S.c("from Dehradun") + 0.3, color=HK, dur=1.5)
    pin(S, *SARI, "Sari", S.c("called Sari"), color=CS, dy=1.6)
    pin(S, *RISHIKESH, "Rishikesh", S.c("from Rishikesh"), color=WHITE, ring=False, dy=-2.6, dx=0.8, ha="left", size=22)
    dashed(S, RISHIKESH, SARI, S.c("from Rishikesh") + 0.3, color=CS, dur=1.5)
    S.text(0.5, 0.15, "Har Ki Dun: from Sankri (also Kedarkantha's base)", t_z, S.c("Getting there"),
           size=32, color=HK, box=True)
    S.text(0.5, 0.15, "Dehradun to Sankri: ≈ 200 km, 9–10 hours", S.c("Getting there"), S.c("Chandrashila starts"),
           size=32, color=HK, box=True)
    S.text(0.5, 0.15, "Chandrashila: from Sari, Rudraprayag district", S.c("Chandrashila starts"),
           S.c("That's about"), size=32, color=CS, box=True)
    S.text(0.5, 0.15, "Rishikesh to Sari: ≈ 190 km, 7–8 hours", S.c("That's about"), size=32, color=CS, box=True)


def p02_hkd(S):
    t_z = S.c("You walk up")
    uk_map(S, [(0, *UK_VIEW), (t_z, 78.33, mercy(31.10), 1.6), (S.T, 78.33, mercy(31.10), 1.45)])
    S.headline("HAR KI DUN: A VALLEY TREK", 0.4, y=0.9, color=HK)
    pin(S, *SANKRI, "Sankri", t_z + 0.3, color=WHITE, ring=False, size=22, dy=-1.2)
    pin(S, *OSLA, "Osla", S.c("like Osla"), color=WHITE, ring=False, size=22, dy=-1.2)
    pin(S, *HKD, "HAR KI DUN", S.c("At the end"), color=HK, dy=1.0)
    dashed(S, SANKRI, OSLA, S.c("You walk up") + 0.5, color=HK, dur=2.0)
    dashed(S, OSLA, HKD, S.c("At the end"), color=HK, dur=1.0)
    card(S, "No summit: a walk up a river valley", "You don't climb", 0.15, WHITE, S.c("past old"))
    card(S, "Wooden villages: Osla · Seema", "past old", 0.15, WHITE, S.c("deep inside"))
    card(S, "Govind National Park ≈ 958 km²", "deep inside", 0.15, GREEN, S.c("At the end"))
    card(S, "A cradle-shaped hanging valley ≈ 3,566 m", "At the end", 0.15, AMBER, S.c("Guides often"))
    card(S, "'Valley of the gods'  ·  ≈ 5 days of walking", "Guides often", 0.15, HK)


def p03_legend(S):
    ax = S.ax
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 9)
    from matplotlib.patches import Polygon as MPoly
    pk = MPoly([[5, 1.2], [9.2, 7.3], [9.8, 6.6], [10.4, 7.0], [14.5, 1.2]], closed=True, fc="#2c4262",
               ec="#4f6d94", lw=2, zorder=2)
    ax.add_patch(pk)
    snow = MPoly([[8.0, 5.6], [9.2, 7.3], [9.8, 6.6], [10.4, 7.0], [11.3, 5.6], [10.5, 5.9], [9.8, 5.4],
                  [9.0, 5.9]], closed=True, fc="#e8f4ff", ec="none", zorder=3)
    ax.add_patch(snow)
    ax.add_patch(Rectangle((0, 0), 16, 1.2, color="#1d3a2c", zorder=2))
    # steps rising up the ridge
    steps = [(6.0 + 0.45 * k, 1.5 + 0.62 * k) for k in range(9)]
    sts = []
    for i, (x, y) in enumerate(steps):
        r = Rectangle((x, y), 0.5, 0.12, color=GOLD, zorder=4, alpha=0)
        ax.add_patch(r)
        sts.append(r)
    t_st = S.c("stairway to heaven")

    def up(t):
        for i, r in enumerate(sts):
            r.set_alpha(ease((t - t_st - 0.15 * i) / 0.3))
    S.updaters.append(up)
    S.headline("SWARGAROHINI ≈ 6,250 m", S.c("At the head"), y=0.92, color=AMBER)
    S.text(0.04, 0.74, "'The stairway to heaven'", t_st, S.c("In Osla"), size=34, color=GOLD, ha="left", box=True)
    S.text(0.04, 0.64, "Mahabharata: the Pandavas' last walk", S.c("In the Mahabharata"), S.c("In Osla"), size=30,
           color=WHITE, ha="left", box=True)
    S.text(0.04, 0.54, "Only Yudhishthira (and a dog) made it", S.c("Only Yudhishthira"), S.c("In Osla"), size=30,
           color=WHITE, ha="left", box=True)
    S.caption("Osla: a temple to Someshwar, a form of Shiva", S.c("In Osla"), color=HK)
    S.caption("Source: Wikipedia (Swargarohini), Indiahikes", 0.5, S.c("In Osla"), color=MUTED, size=22)
    S.brand()


def p04_dc(S):
    t_z = S.c("From Sari")
    uk_map(S, [(0, *UK_VIEW), (t_z, 79.15, mercy(30.58), 1.4), (S.T, 79.15, mercy(30.58), 1.3)])
    S.headline("DEORIATAL–CHANDRASHILA", 0.4, y=0.9, color=CS)
    pin(S, *SARI, "Sari ≈ 2,000 m", t_z + 0.3, color=WHITE, ring=False, size=22, dy=-1.5, dx=-1, ha="right")
    pin(S, *DEORIATAL, "Deoriatal ≈ 2,440 m", S.c("climbs to Deoriatal"), color=CS, size=22, dy=1.0, dx=-1,
        ha="right")
    dashed(S, SARI, DEORIATAL, S.c("a three kilometre"), color=CS)
    peak_mark(S, CHAUKHAMBA, "CHAUKHAMBA", S.c("reflection of Chaukhamba"), color=AMBER, dy=0.012)
    pin(S, *CHOPTA, "Chopta", S.c("Rohini Bugyal to Chopta"), color=WHITE, ring=False, size=22, dy=-1.5, dx=1,
        ha="left")
    dashed(S, DEORIATAL, CHOPTA, S.c("The trail then"), color=CS, dur=2.0)
    pin(S, *TUNGNATH, "Tungnath", S.c("it climbs to Tungnath"), color=AMBER, size=22, dy=0.6, dx=1, ha="left")
    card(S, "A lake · a temple · a summit  ·  ≈ 4 days walking", "is a lake", 0.12, CS, t_z)
    card(S, "Sari to Deoriatal: ≈ 3 km", "a three kilometre", 0.12, WHITE, S.c("On a still"))
    card(S, "On still, clear days: Chaukhamba in the water", "On a still", 0.12, AMBER, S.c("The trail then"))
    card(S, "Forest · Rohini Bugyal · Chopta · Tungnath", "The trail then", 0.12, WHITE)


def p05_tungnath(S):
    t_z = 0.0
    uk_map(S, [(0, 79.2, mercy(30.48), 0.5), (S.T, 79.2, mercy(30.48), 0.42)])
    pin(S, *TUNGNATH, "TUNGNATH ≈ 3,680 m", 0.5, color=AMBER, size=24, dy=-1.6, dx=1.5, ha="left")
    pin(S, *CHANDRASHILA, "CHANDRASHILA", S.c("one and a half"), color=CS, size=24, dy=0.8, dx=1.5, ha="left")
    dashed(S, TUNGNATH, CHANDRASHILA, S.c("one and a half"), color=CS)
    pin(S, *MAKKUMATH, "Makkumath (winter seat)", S.c("winter seat at Makkumath"), color=PINK, size=22, dy=-1.6,
        dx=-1.0, ha="right")
    dashed(S, TUNGNATH, MAKKUMATH, S.c("carried down"), color=PINK, dur=1.5)
    S.headline("HIGHEST OF THE FIVE PANCH KEDAR", S.c("It's the highest"), S.c("From there"), y=0.9, color=AMBER)
    S.headline("+1.5 km TO THE SUMMIT", S.c("From there"), S.c("One thing"), y=0.9, color=CS)
    S.headline("CLOSED FOR WINTER: 6 NOV 2026", S.c("One thing"), y=0.9, color=PINK)
    card(S, "Often called the world's highest Shiva temple", "often called", 0.12, AMBER, S.c("From there"))
    card(S, "Doors reopen in spring  ·  Source: PTI, 6 Nov 2026", "In winter", 0.12, WHITE)


def p06_height(S):
    peaks_chart(S, [("HAR KI DUN", "valley end", 3.566, HK, "Har Ki Dun, about"),
                    ("CHANDRASHILA", "summit", 3.69, CS, "Chandrashila summit")],
                "HIGHEST POINT", ymax_km=5.2, width=14)
    S.text(0.5, 0.78, "Chandrashila: ≈ 3,690 m, some guides say 4,000 m", S.c("although some"), S.c("Either way"),
           size=32, color=CS, box=True)
    S.text(0.5, 0.78, "The beginner trek's summit is higher", S.c("Either way"), size=34, color=AMBER, box=True)
    S.brand()


def p07_climb(S):
    ax = S.ax
    ax.set_xlim(0, 16)
    ax.set_ylim(-2.0, 5.0)
    S.text(0.5, 0.92, "HOW MUCH YOU ACTUALLY CLIMB", 0.3, size=44, pop=True)
    S.text(0.5, 0.855, "Base village to highest point, metres above sea level", 0.6, size=24, color=MUTED, font=REG)
    ax.plot([0, 16], [0, 0], color=MUTED, lw=2)
    for k in range(1, 5):
        ax.plot([0, 16], [k, k], color="#16283c", lw=1, zorder=0)
        ax.text(0.15, k + 0.05, f"{k},000 m", fontproperties=REG, size=16, color=MUTED, va="bottom")
    cols = [("HAR KI DUN", "from Sankri", 1.95, 3.566, 1600, HK, "Sankri sits", "so Har Ki Dun means", 4.6),
            ("CHANDRASHILA", "from Sari", 2.0, 3.69, 1700, CS, "Sari sits", "so Chandrashila means", 10.6)]
    for name, sub, base, top, gain, col, ph_b, ph_g, cx in cols:
        tb, tg = S.c(ph_b), S.c(ph_g)
        bb = Rectangle((cx - 1.4, 0), 2.8, 0, color="#3b5476", zorder=3)
        gb = Rectangle((cx - 1.4, base), 2.8, 0, color=col, zorder=3, alpha=0.9)
        ax.add_patch(bb)
        ax.add_patch(gb)
        lb = ax.text(cx, 0, "", fontproperties=BOLD, size=24, color=WHITE, ha="center", va="center", zorder=5)
        lg = ax.text(cx, 0, "", fontproperties=BOLD, size=30, color="#07111d", ha="center", va="center", zorder=5)
        nm = ax.text(cx, -0.15, f"{name}\n{sub}", fontproperties=BOLD, size=22, color=col, ha="center", va="top",
                     zorder=5, alpha=0)

        def up(t, bb=bb, gb=gb, lb=lb, lg=lg, nm=nm, tb=tb, tg=tg, base=base, top=top, cx=cx, gain=gain):
            g1 = ease2((t - tb) / 1.0)
            bb.set_height(base * g1)
            lb.set_position((cx, base * g1 / 2))
            lb.set_text(f"start ≈ {base * 1000 * g1:,.0f} m" if g1 > 0.05 else "")
            nm.set_alpha(ease((t - tb) / 0.4))
            g2 = ease2((t - tg) / 1.0)
            gb.set_height((top - base) * g2)
            lg.set_position((cx, base + (top - base) * g2 / 2))
            lg.set_text(f"+ {gain * g2:,.0f} m" if g2 > 0.05 else "")
        S.updaters.append(up)
    S.caption("ALMOST THE SAME CLIMB: THE DIFFERENCE IS DISTANCE", S.c("That's almost"), color=AMBER, size=32)
    S.brand()


def p08_days(S):
    S.graticule(step=5)
    board(S, [("Typical trip", "7 days", "6 days", "usually sold"),
              ("Days on foot", "≈ 5", "≈ 4", "with five days"),
              ("Distance", "≈ 37–50 km", "≈ 32 km", "Indiahikes puts"),
              ("Rating", "Moderate", "Moderate", "Both are rated"),
              ("Fitness", "5 km < 35 min", "5 km < 35 min", "run five")],
          title="DISTANCE AND DAYS", y0=0.66, dy=0.11)
    S.caption("Distances vary by operator and where the road ends", S.c("and other operators"),
              S.c("Both are rated"), color=AMBER, size=30)
    S.caption("Source: Indiahikes trek guides", S.c("Both are rated"), color=MUTED, size=26)
    S.brand()


def p09_views(S):
    peaks_chart(S, [("HAR KI DUN", "where you stand", 3.566, HK, "From Har Ki Dun"),
                    ("SWARGAROHINI", "≈ 6,250 m", 6.252, VIOLET, "you look up"),
                    ("CHANDRASHILA", "where you stand", 3.69, CS, "From Chandrashila"),
                    ("CHAUKHAMBA I", "≈ 7,138 m", 7.138, AMBER, "Chaukhamba rises")],
                "THE VIEW, TO SCALE", ymax_km=9.4, width=16)
    S.text(0.5, 0.78, "Har Ki Dun: at the foot of the mountain", S.c("One trek puts"), S.c("The other puts"),
           size=32, color=HK, box=True)
    S.text(0.5, 0.78, "Chandrashila: Nanda Devi · Trishul · Kedarnath · Chaukhamba", S.c("The other puts"),
           size=30, color=CS, box=True)
    S.brand()


MONTHS = "J F M A M J J A S O N D".split()


def p10_when(S):
    S.graticule(step=5)
    S.text(0.5, 0.92, "WHEN YOU CAN GO", 0.3, size=46, pop=True)
    x0, wbox, y_a, y_b = 0.2, 0.062, 0.62, 0.38
    for i, m in enumerate(MONTHS):
        S.text(x0 + (i + 0.5) * wbox, 0.78, m, 0.4, size=26, color=MUTED)
    S.text(0.04, y_a, "HAR KI\nDUN", 0.4, size=24, color=HK, ha="left")
    S.text(0.04, y_b, "CHANDRA-\nSHILA", 0.4, size=24, color=CS, ha="left")

    def cell(i, y, color, t0, alpha=0.9):
        r = FancyBboxPatch((x0 + i * wbox + 0.004, y - 0.06), wbox - 0.008, 0.12, transform=S.fig.transFigure,
                           boxstyle="round,pad=0,rounding_size=0.008", fc=color, ec="none", alpha=0, zorder=40)
        S.fig.add_artist(r)
        S.updaters.append(lambda t: r.set_alpha(alpha * ease((t - t0) / 0.4)))

    for i in range(12):
        cell(i, y_a, "#2c4262", 0.5)
        cell(i, y_b, "#2c4262", 0.5)
    t_hk = S.c("Indiahikes recommends")
    for i in (2, 3, 4, 5, 8, 9, 10):
        cell(i, y_a, HK, t_hk + 0.05 * i, 0.8)
    t_no = S.c("from December onwards")
    for i in (11, 0, 1):
        cell(i, y_a, RED_X, t_no, 0.85)
    t_cs = S.c("Chandrashila is the opposite")
    for i in (2, 3, 8, 9, 10):
        cell(i, y_b, CS, t_cs + 0.05 * i, 0.7)
    t_sn = S.c("from December to February")
    for i in (11, 0, 1):
        cell(i, y_b, "#e8f4ff", t_sn, 0.95)
    for i in (6, 7):
        cell(i, y_b, "#55606e", S.c("in July and August"), 0.95)
    S.text(0.5, 0.2, "Har Ki Dun: Mar–Jun and Sep–Nov", t_hk, t_no, size=30, color=HK, box=True)
    S.text(0.5, 0.2, "Dec onwards: 'not safe' (Indiahikes)", t_no, S.c("One operator"), size=30, color=RED_X,
           box=True)
    S.text(0.5, 0.2, "One operator: shut after December until mid-March", S.c("One operator"), t_cs, size=28,
           color=RED_X, box=True)
    S.text(0.5, 0.2, "Chandrashila: white = heavy snow, Dec–Feb (peak Jan)", t_sn, S.c("It only closes"),
           size=28, color=CS, box=True)
    S.text(0.5, 0.2, "Grey = closed in the monsoon (landslides)", S.c("It only closes"), size=28, color=WHITE,
           box=True)
    S.brand()


RED_X = "#ff5a5f"


def p11_cold(S):
    S.graticule(step=5)
    board(S, [("Winter nights", "−10 to −15 °C*", "−6 to −10 °C", "Indiahikes lists"),
              ("Summit gear", "–", "microspikes in deep snow", "needs microspikes"),
              ("Time in the cold", "5 days in a valley", "1 summit morning", "That's five days")],
          title="WINTER: HOW COLD?", y0=0.6, dy=0.14)
    S.caption("*one operator's figure for winter (Bikat Adventures)", S.c("one operator lists"), color=MUTED,
              size=26)
    S.brand()


def p12_remote(S):
    uk_map(S, [(0, 78.7, mercy(30.75), 2.6), (S.T, 78.7, mercy(30.75), 2.4)])
    S.headline("HOW REMOTE?", 0.3, S.c("no mobile reception"), y=0.12)
    pin(S, *PUROLA, "Purola: last ATM", S.c("the last cash"), color=GOLD, size=22, dy=-1.4, dx=-0.5, ha="right")
    pin(S, *SANKRI, "Sankri: last signal", S.c("no mobile reception"), color=HK, size=22, dy=-0.3, dx=-1.0, ha="right")
    pin(S, *HKD, "Har Ki Dun", S.c("Once you're in"), color=HK, size=22, dy=1.2, dx=1, ha="left")
    pin(S, *CHOPTA, "Chopta: on the road", S.c("Chopta is on"), color=CS, size=22, dy=0.4, dx=1.0, ha="left")
    pin(S, *SARI, "Sari", S.c("back to Sari"), color=WHITE, ring=False, size=22, dy=-0.6, dx=-1.0, ha="right")
    dashed(S, CHOPTA, SARI, S.c("back to Sari"), color=CS)
    card(S, "Har Ki Dun: no reception after Sankri", "no mobile reception", 0.12, HK, S.c("Chandrashila stays"))
    card(S, "Chopta to Sari: ≈ 21 km, ≈ 1.5 hours by road", "Chandrashila stays", 0.12, CS, S.c("That makes it"))
    card(S, "Easier to turn back", "That makes it", 0.12, AMBER)


def p13_who(S):
    S.graticule(step=5)
    board(S, [("Experience", "suits multi-day walkers", "no prior trekking needed", "suitable for beginners"),
              ("Rated", "Moderate", "Moderate", "also rated moderate"),
              ("Feel", "long, isolated, quiet", "short, varied, near road", "so it suits"),
              ("Crowds", "few people in autumn", "popular", "rarely meet")],
          title="WHO IS IT FOR?", y0=0.62, dy=0.13)
    S.caption("Source: Indiahikes", S.c("rarely meet"), color=MUTED, size=26)
    S.brand()


def p14_verdict(S):
    S.graticule(step=5)
    S.text(0.5, 0.92, "THE VERDICT", 0.3, size=50, pop=True)
    for x, name, col, ph, items in [
            (0.27, "PICK CHANDRASHILA IF...", CS, "Pick Chandrashila",
             [("you want snow this winter", "snow this winter"), ("it's your first Himalayan trek", "first Himalayan"),
              ("you have only 6 days", "only six days"), ("you want a summit + a wall of peaks", "a summit with")]),
            (0.73, "PICK HAR KI DUN IF...", HK, "Pick Har Ki Dun",
             [("you want a long, quiet valley", "a long, quiet"), ("you can go in spring or autumn", "spring or autumn"),
              ("villages and legends", "villages and legends"), ("no signal = a feature", "out of signal")])]:
        S.text(x, 0.77, name, S.c(ph), size=36, color=col, box=True, pop=True)
        for i, (txt, p) in enumerate(items):
            S.text(x, 0.62 - i * 0.11, txt, S.c(p), size=28, color=WHITE)
    S.caption("Check the latest conditions with your operator", S.c("Either way"), color=AMBER)
    S.brand()


def s99_outro(S):
    uk_map(S, [(0, 78.7, mercy(30.8), 5.0), (S.T, 78.7, mercy(30.8), 4.6)])
    pin(S, *HKD, "HAR KI DUN", 0.3, color=HK, dy=1.5)
    pin(S, *CHANDRASHILA, "CHANDRASHILA", 0.5, color=CS, dy=1.5)
    S.text(0.5, 0.88, "WHICH WOULD YOU PICK?", S.c("Which would"), size=50, box=True, pop=True)
    S.text(0.5, 0.1, "SUBSCRIBE TO TRUE SCALE", S.c("subscribe"), size=52, box=True, pop=True)
    S.fade_in_out(0, 1.5)


def hold(sid):
    return 0.0
