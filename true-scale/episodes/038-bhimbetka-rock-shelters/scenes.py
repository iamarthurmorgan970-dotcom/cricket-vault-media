"""Scenes for 038 Bhimbetka: India's Stone Age art gallery. S.c("phrase") is when the narrator says it.
The rock walls, shelter cross-section and painted figures are original illustrations in the general style of
Indian rock art, not copies of specific Bhimbetka paintings. Map pin positions are approximate."""
from engine.core import *
from engine.india import *
from matplotlib.patches import Polygon as MPoly, FancyBboxPatch, Rectangle, Ellipse, Circle as Circ, Wedge

BHOPAL = (77.41, 23.26)
BHIM = (77.61, 22.94)
MP_VIEW = (78.2, mercy(23.6), 13.0)
BHIM_VIEW = (77.5, mercy(23.1), 4.5)

OCHRE, OCHRE_D, CHALK = "#b8412f", "#8e2f22", "#efe4cf"
ROCK = ["#c98d5f", "#b97b50", "#d49c6c", "#a96c45", "#c4865a"]


# ------------------------------------------------------------------ helpers
def note(S, s, t0, x=0.985, y=0.065, size=18):
    if y < 0.08:
        x = min(x, 0.86)
    S.text(x, y, s, t0, size=size, color=MUTED, ha="right", font=REG)


def tc(S, t):
    return S.c(t) if isinstance(t, str) else t


def card(S, text, t0, y=0.2, color=WHITE, t1=None, size=34, x=0.5, ha="center"):
    t0, t1 = tc(S, t0), (tc(S, t1) if t1 is not None else None)
    return S.text(x, y, text, t0, t1, size=size, color=color, box=True, ha=ha)


def fade(S, arts, t0, t1=None, peak=1.0, dur=0.5):
    t1 = S.T + 1 if t1 is None else t1
    for a in arts:
        a.set_alpha(0)

    def up(t):
        a = float(np.clip(min(ease((t - t0) / dur), ease((t1 - t) / dur)), 0, 1)) * peak
        for x in arts:
            x.set_alpha(a)
    S.updaters.append(up)


def stage(S):
    S.ax.set_xlim(0, 16)
    S.ax.set_ylim(0, 9)
    S.brand()


def rockwall(S, dim=1.0, seed=3):
    """Illustrated sandstone wall under an overhang, forest floor below. Not to scale."""
    stage(S)
    ax = S.ax
    for k in range(36):
        u = k / 36
        c = np.array([0.80, 0.56, 0.38]) * (0.75 + 0.25 * np.sin(u * 3.1)) * dim + \
            np.array([0.03, 0.07, 0.11]) * (1 - dim)
        ax.add_patch(Rectangle((0, 1.2 + 7.8 * u), 16, 7.8 / 36 + 0.01, fc=np.clip(c, 0, 1), ec="none", zorder=0))
    rng = np.random.default_rng(seed)
    for _ in range(70):
        x, y = rng.uniform(0, 16), rng.uniform(1.4, 8.4)
        ax.add_patch(Ellipse((x, y), rng.uniform(0.6, 2.6), rng.uniform(0.15, 0.5), angle=rng.uniform(-8, 8),
                             fc=ROCK[rng.integers(len(ROCK))], ec="none", alpha=0.35 * dim, zorder=0.2))
    for y in (2.6, 4.9, 7.1):      # bedding planes of the sandstone
        xs = np.linspace(0, 16, 60)
        ax.plot(xs, y + 0.08 * np.sin(xs * 1.3 + y), color="#7d4b2c", lw=2, alpha=0.5 * dim, zorder=0.3)
    # overhang shadow at the top
    for k in range(10):
        ax.add_patch(Rectangle((0, 8.2 + 0.08 * k), 16, 0.09, fc="#1d120c", ec="none", alpha=min(0.09 * (k + 1), 0.9) * dim,
                               zorder=0.4))
    ax.add_patch(Rectangle((0, 0), 16, 1.25, fc="#22301f", ec="none", zorder=0.5))
    for x in np.linspace(0.3, 15.7, 22):
        ax.add_patch(Ellipse((x, 1.25), rng.uniform(0.5, 0.9), rng.uniform(0.3, 0.55), fc="#2e4a2a", ec="none",
                             alpha=dim, zorder=0.6))


def _legs(ax, pts, color, lw, z):
    return [ax.plot(*zip(*p), color=color, lw=lw, solid_capstyle="round", zorder=z)[0] for p in pts]


def animal(ax, x, y, s, kind="bison", color=OCHRE, z=5, flip=False, fill=True):
    """Stylised rock-art animal: body with stripe infill, legs, head. Returns artists."""
    f = -1 if flip else 1
    out = []
    bw, bh = 2.0 * s, 0.9 * s
    if kind == "rhino":
        bw, bh = 2.3 * s, 1.0 * s
    if kind == "boar":
        bw, bh = 1.8 * s, 0.85 * s
    body = Ellipse((x, y), bw, bh, fc=color if fill and kind != "rhino" else "none", ec=color, lw=4, zorder=z)
    ax.add_patch(body)
    out.append(body)
    if kind in ("rhino", "bear") or not fill:
        for k in np.linspace(-0.35, 0.35, 6):      # stripe infill typical of the style
            xx = x + k * bw
            hh = bh / 2 * np.sqrt(max(1 - (2 * k) ** 2, 0)) * 0.9
            out += ax.plot([xx, xx], [y - hh, y + hh], color=color, lw=2.5, zorder=z)
    hx = x + f * bw / 2
    head = Ellipse((hx + f * 0.25 * s, y + 0.15 * s), 0.7 * s, 0.5 * s, fc=color, ec=color, lw=2, zorder=z)
    ax.add_patch(head)
    out.append(head)
    if kind == "bison":
        out += ax.plot([hx + f * 0.2 * s, hx + f * 0.45 * s], [y + 0.35 * s, y + 0.75 * s], color=color, lw=4, zorder=z)
        out += ax.plot([hx + f * 0.45 * s, hx + f * 0.6 * s], [y + 0.35 * s, y + 0.7 * s], color=color, lw=4, zorder=z)
        out += ax.plot([x - f * bw * 0.1, x + f * bw * 0.2], [y + bh * 0.5, y + bh * 0.8], color=color, lw=6, zorder=z)
    if kind == "rhino":
        out += ax.plot([hx + f * 0.5 * s, hx + f * 0.75 * s], [y + 0.2 * s, y + 0.6 * s], color=color, lw=4, zorder=z)
    if kind == "boar":
        out += ax.plot([hx + f * 0.3 * s, hx + f * 0.7 * s], [y + 0.3 * s, y + 0.8 * s], color=color, lw=4, zorder=z)
        out += ax.plot([hx + f * 0.1 * s, hx + f * 0.35 * s], [y + 0.3 * s, y + 0.85 * s], color=color, lw=4, zorder=z)
    out += ax.plot([x - f * bw / 2, x - f * (bw / 2 + 0.35 * s)], [y + 0.1 * s, y - 0.2 * s], color=color, lw=3, zorder=z)
    legs = [[(x + k * bw, y - bh * 0.3), (x + k * bw + 0.05 * s, y - bh * 0.5 - 0.55 * s)] for k in (-0.32, -0.18, 0.18, 0.32)]
    out += _legs(ax, legs, color, 4, z)
    return out


def human(ax, x, y, s, color=OCHRE, z=5, pose=0, bow=False):
    """Stick figure; pose 0 standing, 1 dancing, 2 running."""
    out = []
    hd = Circ((x, y + 1.35 * s), 0.17 * s, fc=color, ec=color, zorder=z)
    ax.add_patch(hd)
    out.append(hd)
    out += ax.plot([x, x], [y + 1.2 * s, y + 0.55 * s], color=color, lw=4, zorder=z)
    if pose == 1:
        arms = [[(x, y + 1.0 * s), (x - 0.35 * s, y + 1.35 * s)], [(x, y + 1.0 * s), (x + 0.35 * s, y + 1.35 * s)]]
        legs = [[(x, y + 0.55 * s), (x - 0.3 * s, y)], [(x, y + 0.55 * s), (x + 0.3 * s, y + 0.1 * s)]]
    elif pose == 2:
        arms = [[(x, y + 1.0 * s), (x + 0.45 * s, y + 0.95 * s)], [(x, y + 1.0 * s), (x - 0.35 * s, y + 0.7 * s)]]
        legs = [[(x, y + 0.55 * s), (x + 0.4 * s, y)], [(x, y + 0.55 * s), (x - 0.4 * s, y + 0.1 * s)]]
    else:
        arms = [[(x, y + 1.0 * s), (x - 0.3 * s, y + 0.7 * s)], [(x, y + 1.0 * s), (x + 0.3 * s, y + 0.7 * s)]]
        legs = [[(x, y + 0.55 * s), (x - 0.2 * s, y)], [(x, y + 0.55 * s), (x + 0.2 * s, y)]]
    out += _legs(ax, arms + legs, color, 3.5, z)
    if bow:
        out += ax.plot([x + 0.45 * s, x + 0.45 * s], [y + 0.6 * s, y + 1.3 * s], color=color, lw=2.5, zorder=z)
        out += ax.plot([x + 0.45 * s, x + 1.1 * s], [y + 0.95 * s, y + 0.95 * s], color=color, lw=2, zorder=z)
    return out


def rider(ax, x, y, s, color=CHALK, z=5, mount="horse"):
    out = animal(ax, x, y, s * (1.25 if mount == "elephant" else 0.9), "horse", color, z, fill=True)
    if mount == "elephant":
        out += ax.plot([x + 1.45 * s, x + 1.6 * s], [y + 0.1 * s, y - 0.7 * s], color=color, lw=5, zorder=z)
    out += human(ax, x, y + 0.35 * s, s * 0.7, color, z)
    out += ax.plot([x + 0.3 * s, x + 0.9 * s], [y + 0.9 * s, y + 1.6 * s], color=color, lw=2.5, zorder=z)  # spear
    return out


def dancers(ax, x0, y, n, s, color=OCHRE, gap=0.7, z=5):
    out = []
    for i in range(n):
        out += human(ax, x0 + i * gap * s * 1.4, y, s, color, z, pose=1)
    return out


def farmer(ax, x, y, s, color=CHALK, z=5):
    out = human(ax, x, y, s, color, z, pose=2)
    out += ax.plot([x + 0.4 * s, x + 1.0 * s], [y + 0.9 * s, y + 0.1 * s], color=color, lw=3, zorder=z)
    for k in range(4):
        xx = x + 1.4 * s + k * 0.3 * s
        out += ax.plot([xx, xx], [y, y + 0.6 * s], color=color, lw=2, zorder=z)
        out += ax.plot([xx, xx + 0.15 * s], [y + 0.4 * s, y + 0.6 * s], color=color, lw=2, zorder=z)
    return out


def tree_god(ax, x, y, s, color=CHALK, z=5):
    out = ax.plot([x, x], [y, y + 1.6 * s], color=color, lw=4, zorder=z)
    for k, h in enumerate((0.7, 1.0, 1.3)):
        out += ax.plot([x, x - 0.6 * s + 0.1 * k * s], [y + h * s, y + (h + 0.4) * s], color=color, lw=3, zorder=z)
        out += ax.plot([x, x + 0.6 * s - 0.1 * k * s], [y + h * s, y + (h + 0.4) * s], color=color, lw=3, zorder=z)
    return out


def info_dim(S, t0=0):
    r = Rectangle((0, 0), 16, 9, fc="#07111d", ec="none", zorder=3, alpha=0)
    S.ax.add_patch(r)
    fade(S, [r], t0, peak=0.55)


# ------------------------------------------------------------------ scenes
def s01_hook(S):
    rockwall(S)
    ax = S.ax
    fade(S, animal(ax, 3.2, 6.4, 1.2, "rhino", CHALK, fill=False), S.c("Stone Age rhinos"))
    fade(S, animal(ax, 7.6, 6.8, 0.9, "bear", CHALK, flip=True, fill=False), S.c("and bears"))
    fade(S, dancers(ax, 9.6, 5.1, 6, 0.75), S.c("hunters and dancers"))
    fade(S, human(ax, 2.0, 3.6, 0.9, OCHRE, pose=2, bow=True) + animal(ax, 4.8, 4.0, 0.7, "bison", OCHRE),
         S.c("hunters and dancers") + 0.4)
    fade(S, farmer(ax, 6.6, 3.5, 0.75, CHALK), S.c("Then farmers"))
    fade(S, rider(ax, 10.6, 2.6, 0.75, CHALK) + rider(ax, 13.4, 2.7, 0.75, CHALK, mount="elephant"),
         S.c("Then warriors"))
    S.headline("45 km FROM BHOPAL · HUNDREDS OF ROCK SHELTERS", 0.6, S.c("On some"), size=40)
    S.headline("PAINTED AGAIN AND AGAIN FOR THOUSANDS OF YEARS", S.c("On some"), S.c("This is"), size=38,
               color=AMBER)
    S.text(0.5, 0.82, "BHIMBETKA", S.c("This is Bhimbetka"), S.c("In the next"), size=110, pop=True, box=True)
    card(S, "OFTEN DESCRIBED AS INDIA'S OLDEST ART GALLERY", "often described", 0.66, AMBER, "In the next", 36)
    rows = [("How it was found", "how it was found"), ("How old the paintings really are", "how old"),
            ("Vs the world's famous cave art", "how they compare"), ("How to see them yourself", "how you can")]
    info = Rectangle((0, 0), 16, 9, fc="#07111d", ec="none", zorder=4, alpha=0)
    ax.add_patch(info)
    fade(S, [info], S.c("In the next"), peak=0.5)
    for i, (s, ph) in enumerate(rows):
        S.text(0.06, 0.78 - i * 0.11, f"{i + 1} · {s}", S.c(ph), size=40, ha="left", box=True)
    note(S, "Illustration in the style of rock art, not a copy of a real panel", 0.5, y=0.03, x=0.8)
    S.fade_in_out(0.6, 0)


def s02_title(S):
    rockwall(S, dim=0.8, seed=5)
    ax = S.ax
    fade(S, animal(ax, 3.0, 2.6, 0.9, "bison", OCHRE) + dancers(ax, 10.6, 2.0, 5, 0.6), 0.0, peak=0.8, dur=0.1)
    S.text(0.5, 0.64, "BHIMBETKA", 0.3, size=140, pop=True, box=True)
    S.text(0.5, 0.45, "INDIA'S STONE AGE ART GALLERY", 0.8, size=50, color=AMBER, pop=True, box=True)
    S.text(0.5, 0.93, "TRUE SCALE", 0.0, size=28, color=CYAN)


def s03_where(S):
    t_mp = S.c("Madhya Pradesh")
    india(S, [(0, *INDIA_VIEW), (t_mp, *MP_VIEW), (S.c("forty-five"), *BHIM_VIEW), (S.c("From Bhopal"), *BHIM_VIEW),
              (S.T, 77.5, mercy(23.1), 4.2)])
    S.highlight(ST["Madhya Pradesh"], AMBER, t_mp, S.c("forty-five"), peak=0.5, lw=1.5)
    state_tag(S, "MADHYA PRADESH", t_mp)
    pin(S, *BHOPAL, "BHOPAL", S.c("south of Bhopal") - 0.6, color=CYAN, dy=0.5, size=24)
    pin(S, *BHIM, "BHIMBETKA", S.c("south of Bhopal"), dy=-2.4, size=26)
    a, b = merc(np.array([BHOPAL]))[0], merc(np.array([BHIM]))[0]
    ln, = S.ax.plot([a[0], b[0]], [a[1], b[1]], color=WHITE, lw=3, ls="--", zorder=25, alpha=0)
    fade(S, [ln], S.c("south of Bhopal"))
    card(S, "≈ 45 km SOUTH OF BHOPAL · RAISEN DISTRICT", "south of Bhopal", 0.2, WHITE, "foothills", 36)
    card(S, "VINDHYA FOOTHILLS", "foothills", 0.2, AMBER, "Ratapani", 40)
    card(S, "SURROUNDED BY RATAPANI WILDLIFE SANCTUARY", "Ratapani", 0.2, GREEN, "From Bhopal", 36)
    card(S, "≈ 1-1.5 HOURS BY ROAD · NEAR BHIYAPURA", "From Bhopal", 0.2, CYAN, None, 36)
    note(S, "Pins approximate · Britannica, MP Tourism, Incredible India", t_mp, y=0.035, x=0.8)


def shelter(S, dim=1.0):
    """Cross-section of a sandstone overhang (illustration)."""
    stage(S)
    ax = S.ax
    ax.add_patch(Rectangle((0, 0), 16, 9, fc="#0e1f33", ec="none", zorder=0))
    hill = MPoly([(0, 1.2), (4.5, 1.2), (4.6, 4.2), (3.2, 4.6), (3.0, 6.6), (9.5, 7.2), (12, 6.3), (16, 5.2),
                  (16, 1.2)], closed=True, fc="#b97b50", ec="#6e3f22", lw=3, zorder=2, alpha=dim)
    roof = MPoly([(3.0, 6.6), (10.5, 6.9), (13.5, 6.0), (13.5, 5.3), (9.5, 5.6), (4.6, 5.1), (3.2, 4.6)],
                 closed=True, fc="#c98d5f", ec="#6e3f22", lw=3, zorder=3, alpha=dim)
    ax.add_patch(hill)
    ax.add_patch(roof)
    ax.add_patch(Rectangle((0, 0), 16, 1.25, fc="#22301f", ec="none", zorder=1))
    floor = MPoly([(4.6, 1.2), (13.5, 1.2), (13.5, 5.3), (9.5, 5.6), (4.6, 5.1)], closed=True, fc="#2a1c14",
                  ec="none", zorder=2.5, alpha=dim)
    ax.add_patch(floor)
    return hill, roof


def s04_name(S):
    shelter(S)
    ax = S.ax
    S.headline("BHIMBAITHKA = \"SITTING PLACE OF BHIMA\"", 0.4, S.c("And these are not"), size=44, color=AMBER)
    card(S, "LEGEND · FROM THE MAHABHARATA", "the strongest", 0.78, WHITE, "And these are not", 34)
    S.headline("NOT DEEP CAVES: ROCK SHELTERS", S.c("And these are not"), None, size=46)
    t_o = S.c("huge sandstone")
    ar, = ax.plot([], [], color=AMBER, lw=0)
    card(S, "SANDSTONE OVERHANG", "huge sandstone", 0.68, AMBER, None, 32, x=0.62)
    sun = Circ((15, 8.2), 0.5, fc="#ffd27a", ec="none", zorder=4)
    ax.add_patch(sun)
    rays = [ax.plot([15 - 0.6 * k, 12.3 - 0.6 * k], [7.7, 6.3], color="#ffd27a", lw=2, ls="--", zorder=4)[0]
            for k in range(3)]
    fade(S, [sun] + rays, S.c("shaded from the sun"))
    people = human(ax, 7.0, 1.3, 1.0, CHALK, 6) + human(ax, 8.4, 1.3, 0.9, CHALK, 6, pose=1) + \
        human(ax, 10.0, 1.3, 1.0, CHALK, 6, pose=2)
    fade(S, people, S.c("A perfect place to live"))
    paint = animal(ax, 7.0, 4.4, 0.55, "bison", OCHRE, z=6) + dancers(ax, 9.6, 3.8, 3, 0.45, OCHRE, z=6)
    fade(S, paint, S.c("a perfect wall"))
    card(S, "DRY · SHADED · OPEN TO THE LIGHT", "Dry underneath", 0.12, WHITE, None, 34)
    note(S, "Illustration, not to scale", t_o, y=0.035)


def s05_discovery(S):
    stage(S)
    ax = S.ax
    S.headline("HOW BHIMBETKA WAS FOUND", 0.3, size=48)
    ax.plot([1.2, 14.8], [4.0, 4.0], color="#3b5476", lw=5, zorder=2)
    ev = [(2.6, "1888", "First mentioned as a\nBuddhist site\n(from local Adivasi\ncommunities)", "eighteen eighty-eight", CYAN),
          (6.9, "1957", "V. S. Wakankar\nrecognises the\nshelters", "nineteen fifty-seven", AMBER),
          (11.2, "1971", "Excavations begin;\nresearch focuses on\nBhimbetka hill", "nineteen seventy-one", GREEN)]
    for x, yr_, txt, ph, col in ev:
        t0 = S.c(ph)
        d = Circ((x, 4.0), 0.28, fc=col, ec=WHITE, lw=3, zorder=5)
        ax.add_patch(d)
        a = ax.text(x, 4.75, yr_, fontproperties=BOLD, size=54, color=col, ha="center", va="bottom", zorder=5)
        b = ax.text(x, 3.3, txt, fontproperties=BOLD, size=26, color=WHITE, ha="center", va="top", zorder=5,
                    linespacing=1.25)
        fade(S, [d, a, b], t0)
    card(S, "Before that: known only to the people living nearby", 0.6, 0.18, MUTED, "eighteen eighty-eight", 30)
    note(S, "Sources: Ministry of Culture (indiaculture.gov.in), Britannica", 0.5)


def s06_howmany(S):
    rockwall(S, dim=0.35, seed=9)
    S.headline("HOW MANY SHELTERS? SOURCES DISAGREE", 0.3, size=44)
    t0 = S.c("Britannica says")
    S.bars([("Britannica: \"some 700\"", 700, CYAN, t0),
            ("ASI figure (2026 news report)", 650, AMBER, S.c("six hundred and fifty")),
            ("Tourism sites: \"750+\" over 7 hills, ≈10 km", 750, GREEN, S.c("Tourism sites"))],
           t0, rect=(0.08, 0.36, 0.5, 0.42), xmax=1000, unit="", dec=0)
    t_h = S.c("On Bhimbetka hill")
    S.text(0.8, 0.66, "BHIMBETKA HILL", t_h, size=34, color=MUTED, box=True)
    S.text(0.8, 0.54, "243 investigated", S.c("two hundred and forty-three"), size=44, box=True)
    S.text(0.8, 0.43, "133 with paintings", S.c("one hundred and thirty-three"), size=44, color=OCHRE_D if False else AMBER,
           box=True)
    card(S, "CORE AREA ≈ 1,892 HECTARES ACROSS 5 HILLS", "protected core", 0.18, WHITE, None, 38)
    note(S, "Britannica; Free Press Journal (Feb 2026, ASI); MP Tourism; Incredible India", t0, y=0.035)


def s07_layers(S):
    stage(S)
    ax = S.ax
    S.headline("ONE ROCK, MANY LAYERS OF TIME", 0.3, size=46)
    layers = [("LATE PALAEOLITHIC · OLD STONE AGE", "large outline rhinos and bears", "the oldest", "#7d4b2c"),
              ("MESOLITHIC · MIDDLE STONE AGE", "smaller, adds human activities", "Mesolithic", "#93593a"),
              ("CHALCOLITHIC", "agriculture", "Chalcolithic", "#a96c45"),
              ("EARLY HISTORICAL", "religious motifs, tree gods, sky chariots", "Early historical", "#bf7f52"),
              ("UP TO THE MEDIEVAL AGE", "7 periods (tourism sources)", "seven different", "#d49c6c")]
    for i, (name, desc, ph, col) in enumerate(layers):
        y = 1.0 + i * 1.35
        t0 = S.c(ph)
        r = FancyBboxPatch((0.8, y), 14.4, 1.2, boxstyle="round,pad=0,rounding_size=0.15", fc=col, ec="#3a2414",
                           lw=2, zorder=2)
        ax.add_patch(r)
        a = ax.text(1.2, y + 0.82, name, fontproperties=BOLD, size=28, color=WHITE, va="center", zorder=3)
        b = ax.text(1.2, y + 0.33, desc, fontproperties=REG, size=24, color="#fff3e0", va="center", zorder=3)
        arts = [r, a, b]
        if i == 0:
            arts += animal(ax, 11.6, y + 0.6, 0.38, "rhino", CHALK, z=4, fill=False) + \
                animal(ax, 13.8, y + 0.6, 0.34, "bear", CHALK, z=4, fill=False, flip=True)
        if i == 1:
            arts += dancers(ax, 11.4, y + 0.15, 4, 0.55, CHALK, z=4) + human(ax, 14.4, y + 0.15, 0.55, CHALK, 4, 2, True)
        if i == 2:
            arts += farmer(ax, 12.0, y + 0.15, 0.6, CHALK, 4)
        if i == 3:
            arts += tree_god(ax, 12.8, y + 0.1, 0.6, CHALK, 4)
        if i == 4:
            arts += rider(ax, 12.6, y + 0.45, 0.4, CHALK, 4)
        fade(S, arts, t0)
    ax.text(0.45, 1.0, "OLDEST", fontproperties=BOLD, size=18, color=MUTED, rotation=90, va="bottom")
    note(S, "Periods: Britannica · \"seven periods\": Incredible India", 0.5, y=0.03)


def s08_paint(S):
    rockwall(S, seed=11)
    ax = S.ax
    sw = [("RED", OCHRE), ("WHITE", CHALK), ("GREEN", "#6f8f4e"), ("YELLOW", "#d9a530")]
    for i, (n, c) in enumerate(sw):
        p = Circ((1.4 + i * 1.6, 7.6), 0.5, fc=c, ec="#2a1c14", lw=3, zorder=6)
        ax.add_patch(p)
        tx = ax.text(1.4 + i * 1.6, 6.8, n, fontproperties=BOLD, size=20, color=WHITE, ha="center", va="top",
                     zorder=6)
        fade(S, [p, tx], S.c("mostly red") + (0 if i < 2 else 1.2) + 0.2 * i)
    card(S, "ALL NATURAL PIGMENTS", "natural pigments", 0.62, AMBER, "And the subjects", 34, x=0.2)
    fade(S, animal(ax, 9.0, 7.2, 0.8, "bison", OCHRE), S.c("bison"))
    fade(S, animal(ax, 12.5, 7.4, 0.6, "boar", OCHRE, flip=True) + animal(ax, 14.4, 6.2, 0.5, "horse", CHALK),
         S.c("tigers, deer"))
    fade(S, animal(ax, 6.0, 5.4, 0.9, "rhino", CHALK, fill=False), S.c("elephants"))
    fade(S, human(ax, 1.4, 2.0, 0.8, OCHRE, pose=2, bow=True) + animal(ax, 4.0, 2.6, 0.6, "bison", OCHRE),
         S.c("people hunting"))
    fade(S, dancers(ax, 6.6, 1.8, 6, 0.8, OCHRE), S.c("dancing together"))
    fade(S, rider(ax, 12.0, 2.6, 0.7, CHALK) + rider(ax, 14.3, 4.1, 0.6, CHALK, mount="elephant"),
         S.c("riders on horses"))
    card(S, "A DIARY OF DAILY LIFE", "diary", 0.9, WHITE, "In later", 44, x=0.66)
    card(S, "LATER LAYERS: BATTLES", "In later layers", 0.9, AMBER, None, 44, x=0.66)
    note(S, "Illustration in the style of rock art · subjects per Incredible India, Vajiram (2026)", 0.5, y=0.03)


def s09_famous(S):
    rockwall(S, dim=0.55, seed=13)
    ax = S.ax
    t_z, t_b, t_s = S.c("Zoo Rock"), S.c("At Boar Rock"), S.c("And one painting")
    # panel 1 Zoo Rock: dense animals
    zoo = []
    rng = np.random.default_rng(4)
    for k in range(9):
        zoo += animal(ax, 1.3 + (k % 3) * 1.6, 3.2 + (k // 3) * 1.3, 0.38, ["bison", "boar", "horse", "rhino"][k % 4],
                      [OCHRE, CHALK][k % 2], z=5, flip=bool(k % 2), fill=k % 4 != 3)
    fade(S, zoo, t_z)
    S.text(0.17, 0.82, "ZOO ROCK", t_z, size=40, color=AMBER, box=True)
    S.text(0.17, 0.2, "Most densely painted\nMesolithic to medieval", S.c("most densely"), size=24, box=True)
    # panel 2 Boar rock
    boar = animal(ax, 8.0, 4.6, 1.3, "boar", OCHRE) + human(ax, 10.2, 2.6, 0.45, OCHRE, pose=2) + \
        human(ax, 10.9, 2.6, 0.45, OCHRE)
    fade(S, boar, t_b)
    S.text(0.5, 0.82, "BOAR ROCK", t_b, size=40, color=AMBER, box=True)
    S.text(0.5, 0.2, "A horned boar towers\nover tiny humans", S.c("towers over"), size=24, box=True)
    # panel 3: bison charging, revealed by light
    bis = animal(ax, 13.6, 4.6, 0.9, "bison", OCHRE, z=5, flip=True) + human(ax, 11.9, 3.0, 0.6, OCHRE, pose=2)
    light = Wedge((16.5, 9.5), 9, 200, 250, fc="#ffe6a8", ec="none", zorder=4.5, alpha=0)
    ax.add_patch(light)
    fade(S, bis, S.c("charging"), peak=0.35)
    fade(S, bis, S.c("only see it"), peak=1.0, dur=1.0)
    fade(S, [light], S.c("only see it"), peak=0.25, dur=1.0)
    S.text(0.83, 0.82, "THE CHARGING BISON", t_s, size=36, color=AMBER, box=True)
    S.text(0.83, 0.2, "Best seen when the\nsun hits just right", S.c("only see it"), size=24, box=True)
    note(S, "Illustrations, not copies · descriptions: MP Tourism", 0.5, y=0.03)


def s10_tools(S):
    shelter(S, dim=0.9)
    ax = S.ax
    S.headline("PEOPLE WERE HERE BEFORE THE PAINTINGS", 0.3, S.c("The largest shelter"), size=42)
    axe = MPoly([(1.6, 2.2), (2.4, 3.6), (2.0, 5.0), (1.2, 3.6)], closed=True, fc="#8f8a7a", ec=WHITE, lw=3,
                zorder=6)
    ax.add_patch(axe)
    fade(S, [axe], S.c("Acheulean"), S.c("The largest shelter"))
    card(S, "OLDEST FINDS: ACHEULEAN STONE TOOLS", "Acheulean", 0.72, AMBER, "The largest shelter", 36)
    card(S, "the hand-axe tradition of early humans", "hand axe", 0.62, WHITE, "The largest shelter", 28)
    S.headline("THE AUDITORIUM: THE LARGEST SHELTER", S.c("The largest shelter"), None, size=42)
    arches = []
    for x in (6.0, 8.6, 11.2):
        arches.append(Wedge((x, 5.3), 1.3, 0, 180, width=0.25, fc="#e0b285", ec="#6e3f22", lw=2, zorder=4))
    for a in arches:
        ax.add_patch(a)
    fade(S, arches, S.c("cathedral-like"))
    cups = []
    for i in range(7):
        c = Circ((9.2 + i * 0.5, 3.4 + 0.25 * np.sin(i)), 0.2, fc="#3a2414", ec="#e0b285", lw=1.5, zorder=6)
        ax.add_patch(c)
        cups.append(c)
    fade(S, cups, S.c("cup-shaped"))
    card(S, "CUPULES: \"believed to be around 1 lakh (100,000) years old\"", "believed", 0.2, AMBER, None, 32)
    card(S, "MP Tourism estimate, not a precise date", "estimate", 0.11, MUTED, None, 26)
    note(S, "Britannica; MP Tourism; Incredible India · illustration", 0.5, y=0.03)


def s11_age(S):
    rockwall(S, dim=0.4, seed=17)
    S.headline("HOW OLD ARE THE PAINTINGS, REALLY?", 0.3, size=48)
    card(S, "TOURISM BOARDS: \"up to 30,000 years\"", "Tourism boards", 0.68, CYAN, None, 40)
    card(S, "BRITANNICA: oldest are Late Palaeolithic", "Britannica is", 0.56, AMBER, None, 40)
    S.text(0.5, 0.4, "NO PRECISE DATE YET", S.c("nobody has"), size=64, color=WHITE, box=True, pop=True)
    card(S, "JAN 2024: ASI BEGINS ABSOLUTE DATING AT BHIMBETKA", "January twenty twenty-four", 0.22, GREEN, None, 36)
    note(S, "MP Tourism, Incredible India; Britannica; Free Press Journal (Jan 2024)", 0.5, y=0.035)


def s12_world(S):
    stage(S)
    ax = S.ax
    S.headline("BHIMBETKA VS THE WORLD'S FAMOUS CAVE ART", 0.3, size=42)
    rows = [("Hand stencil, Muna (off Sulawesi), Indonesia", 67800, None, "at least sixty-seven", AMBER,
             "≥ 67,800 yrs · oldest known (Jan 2026)"),
            ("Figures with a pig, Sulawesi, Indonesia", 51200, None, "fifty-one thousand", AMBER, "≈ 51,200 yrs"),
            ("Ice Age paintings, France and Spain", 30000, 40000, "thirty thousand to forty", CYAN, "≈ 30,000-40,000 yrs"),
            ("Lascaux, France (radiocarbon)", 17000, None, "seventeen thousand", CYAN, "≈ 17,000 yrs")]
    x0, xs = 1.0, 9.5 / 70000
    for i, (lab, v, v2, ph, col, txt) in enumerate(rows):
        y = 6.3 - i * 1.3
        t0 = S.c(ph)
        r = Rectangle((x0, y), 0, 0.6, fc=col, ec="none", zorder=3)
        ax.add_patch(r)
        r2 = Rectangle((x0 + v * xs, y), 0, 0.6, fc=col, ec="none", alpha=0.4, zorder=3)
        ax.add_patch(r2)
        a = ax.text(x0, y + 0.72, lab, fontproperties=BOLD, size=24, color=WHITE, va="bottom", zorder=4)
        b = ax.text(x0 + (v2 or v) * xs + 0.2, y + 0.3, txt, fontproperties=BOLD, size=24, color=WHITE,
                    va="center", zorder=4)

        def up(t, r=r, r2=r2, a=a, b=b, t0=t0, v=v, v2=v2):
            g = ease2((t - t0) / 1.0)
            r.set_width(v * xs * g)
            r2.set_width(((v2 or v) - v) * xs * g)
            for z in (a, b):
                z.set_alpha(ease((t - t0) / 0.4))
            r.set_alpha(ease((t - t0) / 0.3))
        a.set_alpha(0)
        b.set_alpha(0)
        S.updaters.append(up)
    t_b = S.c("Bhimbetka's unique")
    r = FancyBboxPatch((1.0, 0.6), 14.0, 1.2, boxstyle="round,pad=0,rounding_size=0.2", fc="#3a2414", ec=AMBER,
                       lw=3, zorder=3)
    ax.add_patch(r)
    tx = ax.text(8.0, 1.2, "BHIMBETKA: oldest Late Palaeolithic, still being dated · painted from the Stone Age into history",
                 fontproperties=BOLD, size=23, color=WHITE, ha="center", va="center", zorder=4)
    fade(S, [r, tx], t_b)
    note(S, "NBC News / Nature (Jan 2026); Britannica (Lascaux); Britannica (Bhimbetka)", 0.5, y=0.03)


def s13_unesco(S):
    rockwall(S, dim=0.45, seed=19)
    ax = S.ax
    badge = Circ((8, 5.3), 1.9, fc="#0b1a2b", ec=AMBER, lw=6, zorder=5)
    ax.add_patch(badge)
    t1 = S.c("Interest keeps")
    a = ax.text(8, 5.8, "UNESCO", fontproperties=BOLD, size=50, color=WHITE, ha="center", va="center", zorder=6)
    b = ax.text(8, 4.7, "2003", fontproperties=BOLD, size=60, color=AMBER, ha="center", va="center", zorder=6)
    fade(S, [badge, a, b], S.c("two thousand and three"), t1)
    card(S, "ROCK SHELTERS OF BHIMBETKA · WORLD HERITAGE SITE", "World Heritage", 0.2, WHITE, t1, 36)
    card(S, "AUG 2026 · BRICS DELEGATES TOUR THE SHELTERS", "August twenty twenty-six", 0.72, CYAN, None, 36)
    card(S, "FEB 2026 PLAN · ROCK ART ECO MUSEUM", "February twenty twenty-six", 0.56, AMBER, None, 40)
    card(S, "Bamboo and grass · immersive tech for shelters visitors can't reach", "bamboo", 0.44, WHITE, None, 30)
    card(S, "DETAILED PROJECT REPORT EXPECTED BY 2028", "expected by", 0.28, GREEN, None, 36)
    note(S, "Britannica; Free Press Journal (10 Aug 2026; 8 Feb 2026)", 0.5, y=0.035)


def s14_visit(S):
    india(S, [(0, 77.5, mercy(23.1), 5.0), (S.T, 77.5, mercy(23.1), 4.6)])
    ax = S.ax
    pin(S, *BHOPAL, "BHOPAL: JUNCTION + RAJA BHOJ AIRPORT", S.c("nearest railway"), color=CYAN, dy=0.4, size=22)
    pin(S, *BHIM, "BHIMBETKA", 0.4, dy=-1.6, size=24)
    card(S, "STAY IN BHOPAL · DAY TRIP", "Most people", 0.84, WHITE, None, 34, x=0.27)
    card(S, "OPEN 7 AM - 6 PM", "open from seven", 0.74, AMBER, None, 36, x=0.27)
    t_n, t_m = S.c("In November"), S.c("In May")
    for k, (lab, lo, hi, t0, col) in enumerate([("NOV", 11.1, 32.9, t_n, CYAN), ("MAY", 22.0, 44.3, t_m, PINK)]):
        S.text(0.74, 0.5 - k * 0.12, lab, t0, size=30, color=col, box=True)
        S.text(0.88, 0.5 - k * 0.12, f"{lo:.0f}-{hi:.0f} °C", t0, size=40, color=WHITE, box=True)
    card(S, "COOLER WINTER MONTHS ARE MOST COMFORTABLE", "So the cooler", 0.16, GREEN, None, 36)
    note(S, "Incredible India (temperatures, timings), MP Tourism · pins approximate", 0.5, y=0.035)


def s15_caveat(S):
    stage(S)
    ax = S.ax
    S.headline("ONE HONEST CAVEAT", 0.3, size=48, color=AMBER)
    n, cols = 650, 50
    xs = np.array([1.0 + (i % cols) * 0.28 for i in range(n)])
    ys = np.array([6.6 - (i // cols) * 0.3 for i in range(n)])
    c = np.array([MUTED] * n, dtype=object)
    sc = ax.scatter(xs, ys, s=30, c=list(c), zorder=3, alpha=0)
    hi = ax.scatter(xs[:20], ys[:20], s=70, c=AMBER, zorder=4, alpha=0)
    t0 = S.c("only about twenty")
    fade(S, [sc], S.c("You won't see"), peak=0.6)
    fade(S, [hi], t0)
    card(S, "≈ 20 PAINTED SHELTERS OPEN DAILY · OF ≈ 650 (ASI FIGURE)", t0, 0.2, AMBER, "And these paintings", 34)
    card(S, "DON'T TOUCH · NO FLASH · STAY ON THE PATH", "Don't touch", 0.2, WHITE, None, 42)
    card(S, "The rest: deep in the sanctuary forest", "The rest lie", 0.31, GREEN, "And these paintings", 30)
    note(S, "Free Press Journal (Feb 2026), quoting ASI figures", 0.5, y=0.035)


def s16_outro(S):
    rockwall(S, seed=23)
    ax = S.ax
    fade(S, animal(ax, 3.0, 6.6, 0.9, "bison", OCHRE) + dancers(ax, 9.0, 6.0, 6, 0.6) +
         rider(ax, 13.0, 3.0, 0.6, CHALK), 0.0, peak=0.7, dur=0.2)
    info_dim(S, S.c("Now a question"))
    S.headline("BHIMBETKA: STONE AGE TO HISTORY, ON STONE", 0.3, S.c("Now a question"), size=42)
    S.text(0.5, 0.66, "OPEN MORE SHELTERS?", S.c("Should more"), size=64, color=AMBER, box=True, pop=True)
    S.text(0.5, 0.5, "OR KEEP THEM PROTECTED?", S.c("or should they"), size=64, color=CYAN, box=True, pop=True)
    card(S, "TELL ME IN THE COMMENTS", "Tell me", 0.34, WHITE, None, 40)
    S.text(0.5, 0.16, "SUBSCRIBE TO TRUE SCALE", S.c("subscribe"), size=54, color=WHITE, box=True, pop=True)
    S.fade_in_out(0, 0.8)


def hold(sid):
    return {"s02_title": 1.0, "s07_layers": 1.0, "s12_world": 1.5, "s16_outro": 1.5}.get(sid, 0.4)
