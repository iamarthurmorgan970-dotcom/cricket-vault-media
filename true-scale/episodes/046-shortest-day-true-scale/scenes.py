"""046 The Shortest Day of the Year at True Scale. Each function takes the Scene S; S.c("phrase") is when it is said.
Maps: Natural Earth on Mercator (India always drawn with its official boundary, engine.india.INDIA_POV).
The night shading is the day/night line at the solstice moment (21 Dec 2026, 20:50 UTC), calculated from the Sun's
declination (-23.44 deg) with the standard NOAA solar formulas. The Delhi sunrise/sunset/solar-noon curves in s12/s13
are calculated with the same formulas (checked against the published figures: Delhi 10 h 19 min, London 7 h 49 min);
every number shown or spoken comes from the sources in out/upload-details.txt. Pins are approximate."""
import math, datetime as D
import numpy as np
from engine.core import *
from engine.core import Scene
from engine.extras import dot, lat_line, myth, RED, GOLD
from engine.india import INDIA_POV, ST, pin, india, INDIA_VIEW, card
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle, Ellipse, Wedge, Polygon as MPoly
from matplotlib.collections import PolyCollection

NOT_INDIA = [n for n in COUNTRIES if n != "India"]
WORLD_V = (10, mercy(15), 380)
SOL_UTC = 20 + 50 / 60          # 21 Dec 2026 20:50 UTC (RMG, EarthSky)
DEC = -23.44


# ------------------------------------------------------------------ helpers
def world(S, fc=LAND, z=1):
    S.world(names=NOT_INDIA, fc=fc, z=z)
    S.ax.add_collection(PolyCollection([merc(r) for r in INDIA_POV], facecolors=fc, edgecolors=EDGE,
                                       linewidths=0.5, zorder=z))


def fade(t, t0, t1=None, d=0.4, T=1e9):
    t1 = T if t1 is None else t1
    return min(ease((t - t0) / d), ease((t1 - t) / d))


def V(lon, lat, w):
    return (lon, mercy(lat), w)


def still(v, T, z=0.97):
    return [(0, *v), (T, v[0], v[1], v[2] * z)]


def title(S, s, t0=0.3, t1=None, color=AMBER):
    S.text(0.04, 0.92, s, t0, t1, size=34, color=color, ha="left", box=True)


def note(S, s, t0=0.5, t1=None):
    S.text(0.015, 0.025, s, t0, t1, size=17, color=MUTED, ha="left", font=REG)


def hm(m):
    m = int(round(m))
    return f"{m // 60} h {m % 60:02d} m"


SUB_LON = -(SOL_UTC - 12) * 15 + 0.4     # subsolar longitude at the solstice moment (EoT ~ +1.7 min)


def night(S, t0=0.0, t1=None, alpha=0.62, z=3.5, sub_lon=SUB_LON, dec=DEC):
    """Night shading on the Mercator map (with a twilight gradient), for the Sun over (sub_lon, dec)."""
    ny, nx = 360, 720
    ys = np.linspace(mercy(-85), mercy(85), ny)
    lats = np.degrees(2 * np.arctan(np.exp(np.radians(ys))) - np.pi / 2)
    lons = np.linspace(-200, 220, nx)
    LO, LA = np.meshgrid(np.radians(lons), np.radians(lats))
    d, s = np.radians(dec), np.radians(sub_lon)
    h = np.degrees(np.arcsin(np.sin(LA) * np.sin(d) + np.cos(LA) * np.cos(d) * np.cos(LO - s)))
    k = np.clip((0.833 - h) / 7.0, 0, 1)
    img = np.zeros((ny, nx, 4))
    img[..., :3] = np.array([3, 8, 16]) / 255
    img[..., 3] = k
    im = S.ax.imshow(img, extent=(-200, 220, ys[0], ys[-1]), origin="lower", zorder=z, alpha=0,
                     interpolation="bilinear", aspect="auto")
    sun = None

    def up(t):
        im.set_alpha(alpha * fade(t, t0, t1, 0.8))
    S.updaters.append(up)
    return im


def sun_dot(S, t0, lon=SUB_LON, lat=DEC, t1=None, label="SUN OVERHEAD"):
    p = merc(np.array([[lon, lat]]))[0]
    sc = S.ax.scatter([p[0]], [p[1]], s=0, color=GOLD, edgecolors=WHITE, linewidths=2, zorder=40)
    glow = S.ax.scatter([p[0]], [p[1]], s=0, color=GOLD, alpha=0.25, zorder=39)
    tx = S.ax.text(p[0], p[1] - 9, label, fontproperties=BOLD, size=22, color=GOLD, ha="center", va="top",
                   zorder=41, alpha=0, bbox=dict(boxstyle="round,pad=0.3", fc="#07111d", ec="none", alpha=0))

    def up(t):
        a = fade(t, t0, t1)
        sc.set_sizes([600 * a])
        glow.set_sizes([(2600 + 500 * math.sin(t * 3)) * a])
        tx.set_alpha(a)
        tx.get_bbox_patch().set_alpha(0.75 * a)
    S.updaters.append(up)


def hbars(S, rows, t0, rect=(0.62, 0.16, 0.33, 0.62), xmax=None, title_s=None, t1=None, size=24):
    """Daylight bars: rows of (label, minutes, colour, t_appear). Value shown as 'x h yy m'."""
    ax = S.fig.add_axes(rect)
    ax.set_axis_off()
    xmax = xmax or max(r[1] for r in rows) * 1.32
    ax.set_xlim(0, xmax)
    ax.set_ylim(-0.6, len(rows) - 0.4)
    bg = FancyBboxPatch((-0.04, -0.05), 1.08, 1.1 + (0.1 if title_s else 0), transform=ax.transAxes,
                        boxstyle="round,pad=0,rounding_size=0.03", fc="#07111d", ec="none", alpha=0, clip_on=False)
    ax.add_patch(bg)
    tt = ax.text(0, 1.04, title_s or "", transform=ax.transAxes, fontproperties=BOLD, size=22, color=MUTED,
                 va="bottom", alpha=0)
    arts = []
    for i, (lab, val, col, ta) in enumerate(rows):
        y = len(rows) - 1 - i
        b = ax.barh(y, 0, height=0.5, color=col, zorder=2)[0]
        name = ax.text(0, y + 0.3, lab, fontproperties=BOLD, size=size - 4, color=WHITE, va="bottom", alpha=0)
        num = ax.text(0, y, "", fontproperties=BOLD, size=size - 2, color=WHITE, va="center", ha="left", alpha=0)
        arts.append((b, val, name, num, ta))
    t1 = S.T + 1 if t1 is None else t1
    t0 = max(t0, min(a[4] for a in arts) - 0.3)

    def up(t):
        fa = fade(t, t0, t1)
        bg.set_alpha(0.85 * fa)
        tt.set_alpha(fa)
        for b, val, name, num, ta in arts:
            g = ease2((t - ta) / 0.9)
            shown = val * g
            b.set_width(shown)
            b.set_alpha(fa)
            name.set_alpha(fa * ease((t - ta) / 0.3))
            num.set_text(hm(shown) if val > 0 else "0 h: no sunrise")
            num.set_position((shown + xmax * 0.015, num.get_position()[1]))
            num.set_alpha(fa * ease((t - ta) / 0.3))
    S.updaters.append(up)
    return ax


# ---- NOAA solar position (for the Delhi curves and the day/night line only)
def _sun(lat, lon, date):
    jd = date.toordinal() + 1721425.0
    T = (jd - 2451545) / 36525
    L0 = (280.46646 + T * (36000.76983 + T * 0.0003032)) % 360
    M = 357.52911 + T * (35999.05029 - 0.0001537 * T)
    e = 0.016708634 - T * (0.000042037 + 0.0000001267 * T)
    r = math.radians
    C = math.sin(r(M)) * (1.914602 - T * (0.004817 + 0.000014 * T)) + math.sin(r(2 * M)) * (0.019993 - 0.000101 * T) \
        + math.sin(r(3 * M)) * 0.000289
    om = 125.04 - 1934.136 * T
    lam = L0 + C - 0.00569 - 0.00478 * math.sin(r(om))
    eps = 23 + (26 + (21.448 - T * (46.815 + T * (0.00059 - T * 0.001813))) / 60) / 60 + 0.00256 * math.cos(r(om))
    dec = math.degrees(math.asin(math.sin(r(eps)) * math.sin(r(lam))))
    y = math.tan(r(eps / 2)) ** 2
    eot = 4 * math.degrees(y * math.sin(2 * r(L0)) - 2 * e * math.sin(r(M)) + 4 * e * y * math.sin(r(M)) *
                           math.cos(2 * r(L0)) - 0.5 * y * y * math.sin(4 * r(L0)) - 1.25 * e * e * math.sin(2 * r(M)))
    ha = math.degrees(math.acos(math.cos(r(90.833)) / (math.cos(r(lat)) * math.cos(r(dec))) -
                                math.tan(r(lat)) * math.tan(r(dec))))
    noon = 720 - 4 * lon - eot
    return noon - 4 * ha, noon, noon + 4 * ha     # minutes after 00:00 UTC


def delhi_curves():
    d0 = D.date(2026, 11, 10)
    days = [d0 + D.timedelta(i) for i in range(85)]
    rise, noon, sset = zip(*[[v + 330 for v in _sun(28.6139, 77.209, d)] for d in days])
    x = np.array([(d - D.date(2026, 12, 21)).days for d in days], float)
    return x, np.array(rise), np.array(noon), np.array(sset)


def clockfmt(m):
    m = int(round(m))
    h, mm = divmod(m, 60)
    return f"{(h - 1) % 12 + 1}:{mm:02d} {'PM' if h >= 12 else 'AM'}"


def curve_panel(S, rect, x, y, color, label, t0, marks=(), ylim=None, t1=None, solstice_t=None):
    """A small line chart of a time-of-day curve (minutes) vs days from 21 Dec, drawn left to right."""
    ax = S.fig.add_axes(rect)
    ax.set_facecolor("#07111d")
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(colors=MUTED, labelsize=14, length=0)
    ax.set_xlim(x[0], x[-1])
    lo, hi = ylim or (y.min() - 6, y.max() + 6)
    ax.set_ylim(lo, hi)
    ticks = [-41, -30, -18, 0, 11, 21, 41]
    names = ["10 Nov", "21 Nov", "3 Dec", "21 Dec", "1 Jan", "11 Jan", "31 Jan"]
    ax.set_xticks(ticks)
    ax.set_xticklabels(names, fontproperties=REG, color=MUTED, size=15)
    yt = np.arange(np.ceil(lo / 5) * 5, hi, 5)
    ax.set_yticks(yt)
    ax.set_yticklabels([clockfmt(v) for v in yt], fontproperties=REG, color=MUTED, size=14)
    ax.grid(color=GRID, lw=0.8)
    ln, = ax.plot([], [], color=color, lw=4.5)
    sol = ax.axvline(0, color=WHITE, lw=2, ls=(0, (5, 4)), alpha=0)
    sol_t = ax.text(0.6, hi - 1, "shortest day", fontproperties=BOLD, size=16, color=WHITE, va="top", alpha=0)
    lab = ax.text(0.01, 1.03, label, transform=ax.transAxes, fontproperties=BOLD, size=24, color=color,
                  va="bottom", alpha=0)
    mk = []
    for (xi, txt, tm, dy, ha) in marks:
        yi = np.interp(xi, x, y)
        p = ax.scatter([xi], [yi], s=0, color=color, edgecolors=WHITE, linewidths=2, zorder=5)
        tx = ax.text(xi, yi + dy, txt, fontproperties=BOLD, size=20, color=WHITE, ha=ha, va="center", alpha=0,
                     zorder=6, bbox=dict(boxstyle="round,pad=0.3", fc="#0b1a2b", ec=color, alpha=0))
        mk.append((p, tx, tm))
    t1 = S.T + 1 if t1 is None else t1
    st = t0 + 0.6 if solstice_t is None else solstice_t

    def up(t):
        a = fade(t, t0, t1)
        ax.patch.set_alpha(0.9 * a)
        for tl in ax.get_xticklabels() + ax.get_yticklabels():
            tl.set_alpha(a)
        ax.xaxis.grid(alpha=a)
        ax.yaxis.grid(alpha=a)
        g = ease2((t - t0) / 2.0)
        n = max(2, int(len(x) * g))
        ln.set_data(x[:n], y[:n])
        ln.set_alpha(a)
        lab.set_alpha(a)
        sa = fade(t, st, t1)
        sol.set_alpha(0.8 * sa)
        sol_t.set_alpha(sa)
        for p, tx, tm in mk:
            b = fade(t, tm, t1)
            p.set_sizes([160 * b])
            tx.set_alpha(b)
            tx.get_bbox_patch().set_alpha(0.9 * b)
    S.updaters.append(up)
    return ax


# ------------------------------------------------------------------ scenes
def s01_hook(S):
    S.fade_in_out(0.4, 0)
    S.graticule()
    world(S)
    S.camera(still(WORLD_V, S.T, 0.96))
    night(S, 0.2)
    dot(S, -156.79, 71.29, "Utqiagvik: no sunrise", S.c("That town"), color=PINK, dx=3, dy=-6, size=24, ha="left")
    dot(S, 77.21, 28.61, "Delhi: 10 h 19 m", S.c("Delhi gets"), color=AMBER, dy=2, size=24)
    dot(S, 147.33, -42.88, "Hobart: 15 h 20 m", S.c("Hobart"), color=CYAN, dy=2, size=24)
    S.headline("Sun set 18 Nov. Next sunrise: 23 Jan.", S.c("the sun went down"), S.c("On the shortest day"), size=40, y=0.3)
    S.headline("The shortest day, three very different lengths", S.c("On the shortest day"), S.c("strangest part"),
               size=40, y=0.3)
    S.text(0.5, 0.5, "Delhi's earliest sunset? Already gone.", S.c("If you live in Delhi"), S.c("Today"), size=52,
           color=AMBER, box=True, pop=True)
    S.caption("The shortest day of the year at true scale", S.c("Today"), color=AMBER)
    note(S, "Shading: night at the solstice moment, 21 Dec 2026 20:50 UTC. Sources: Fox Weather, Business Today, "
            "Greek City Times.", 1.0)
    S.brand()


def s02_moment(S):
    S.graticule()
    world(S)
    S.camera(still(WORLD_V, S.T, 0.97))
    night(S, S.c("At that instant") - 0.5, alpha=0.5)
    lat_line(S, -23.44, S.c("Tropic of Capricorn"), AMBER, label="Tropic of Capricorn  23.4° S")
    sun_dot(S, S.c("the sun stands"))
    S.text(0.27, 0.62, "21 DEC  20:50 GMT", S.c("eight fifty"), S.c("At that instant"), size=60, color=CYAN,
           box=True, pop=True)
    S.text(0.73, 0.62, "22 DEC  2:20 AM IST", S.c("In India"), S.c("At that instant"), size=60, color=AMBER,
           box=True, pop=True)
    S.headline("December solstice 2026: Monday 21 December", S.c("This year"), S.c("At that instant"))
    S.headline("The Sun is overhead at the Tropic of Capricorn", S.c("At that instant"), S.c("not really a day"))
    S.headline("A solstice is a moment, the same instant everywhere", S.c("not really a day"))
    note(S, "Sources: Royal Museums Greenwich; EarthSky; Wikipedia, 'December solstice'.", 1.0)
    S.brand()


def tilt_diagram(S, rect, t0, t1=None, tilt=23.44):
    ax = S.fig.add_axes(rect)
    ax.set_axis_off()
    ax.set_xlim(-2.0, 2.6)
    ax.set_ylim(-1.75, 1.75)
    ax.set_aspect("equal")
    bg = FancyBboxPatch((0, 0), 1, 1, transform=ax.transAxes, boxstyle="round,pad=0.01,rounding_size=0.04",
                        fc="#07111d", ec="none", alpha=0)
    ax.add_patch(bg)
    arts = []
    day = Wedge((0, 0), 1, -90, 90, fc="#2f5d8a", ec="none")
    nite = Wedge((0, 0), 1, 90, 270, fc="#0e1a29", ec="none")
    rim = Circle((0, 0), 1, fill=False, ec=WHITE, lw=2)
    a = math.radians(tilt)
    ux, uy = -math.sin(a), math.cos(a)          # north pole tilted away from the Sun (Sun on the right)
    axis, = ax.plot([-1.45 * ux, 1.45 * ux], [-1.45 * uy, 1.45 * uy], color=WHITE, lw=2.5)
    vert, = ax.plot([0, 0], [-1.45, 1.45], color=MUTED, lw=1.5, ls=(0, (4, 3)))
    ex, ey = math.cos(a), math.sin(a)
    eq, = ax.plot([-ex, ex], [-ey, ey], color=GREEN, lw=2)
    rays = [ax.annotate("", xy=(1.08, yy), xytext=(2.45, yy),
                        arrowprops=dict(arrowstyle="-|>", color=GOLD, lw=2.5, mutation_scale=22))
            for yy in (-0.7, -0.35, 0, 0.35, 0.7)]
    for p in (day, nite, rim):
        ax.add_patch(p)
    tx = [ax.text(1.75, 1.05, "SUNLIGHT", fontproperties=BOLD, size=20, color=GOLD, ha="center"),
          ax.text(-0.25, 1.6, "N", fontproperties=BOLD, size=22, color=WHITE, ha="center", va="center"),
          ax.text(0.2, 1.55, "23.4°", fontproperties=BOLD, size=22, color=AMBER, ha="left", va="center"),
          ax.text(0, -1.65, "December: the north leans away", fontproperties=BOLD, size=18, color=WHITE,
                  ha="center", va="center"),
          ax.text(-1.25, -0.05, "equator", fontproperties=REG, size=16, color=GREEN, ha="right", va="center")]
    allart = [day, nite, rim, axis, vert, eq] + tx
    t1 = S.T + 1 if t1 is None else t1

    def up(t):
        f = fade(t, t0, t1)
        bg.set_alpha(0.9 * f)
        for o in allart:
            o.set_alpha(f)
        for r in rays:
            r.arrow_patch.set_alpha(f)
    S.updaters.append(up)


def s03_tilt(S):
    S.graticule()
    world(S)
    va, vb = (60, mercy(15), 330), WORLD_V
    tw = S.c("This is the whole planet")
    S.camera([(0, *va), (tw - 0.2, *va), (tw + 1.2, *vb), (S.T, vb[0], vb[1], vb[2] * 0.98)])
    tilt_diagram(S, (0.03, 0.14, 0.42, 0.68), S.c("Its axis leans"), tw)
    S.headline("Why? The Earth is tilted", S.c("Why does it"), S.c("In December"))
    S.headline("December: the north leans away from the Sun", S.c("In December"), S.c("Meanwhile"))
    S.headline("The south leans in: long days, summer", S.c("Meanwhile"), tw)
    night(S, tw)
    lat_line(S, 0, tw + 0.3, GREEN, label="Equator")
    sun_dot(S, tw + 0.6)
    S.headline("The whole planet at the solstice moment", tw + 0.2)
    note(S, "Diagram not to scale. Tilt: 23.4° (RMG). Map shading calculated for 21 Dec 2026 20:50 UTC.", 1.0)
    S.brand()


def s04_distance(S):
    ax = S.fig.add_axes((0.3, 0.3, 0.4, 0.5))
    ax.set_axis_off()
    ax.set_aspect("equal")
    ax.set_xlim(-1.35, 1.35)
    ax.set_ylim(-1.2, 1.2)
    e = 0.0167
    th = np.linspace(0, 2 * np.pi, 400)
    rr = (1 - e * e) / (1 + e * np.cos(th))
    xs, ys = rr * np.cos(th), rr * np.sin(th)
    orb, = ax.plot(xs, ys, color=MUTED, lw=2, alpha=0)
    sun = ax.scatter([0], [0], s=0, color=GOLD, zorder=5)
    earth = ax.scatter([xs[0]], [ys[0]], s=0, color=CYAN, edgecolors=WHITE, linewidths=2, zorder=6)
    lab = ax.text(xs[0] + 0.08, 0.12, "3 JAN\nclosest to the Sun", fontproperties=BOLD, size=24, color=CYAN,
                  ha="left", va="bottom", alpha=0)
    t_o = S.c("It is the opposite")
    t_c = S.c("closest point")

    def up(t):
        a = fade(t, t_o)
        orb.set_alpha(0.9 * a)
        sun.set_sizes([1500 * a])
        b = fade(t, t_c)
        earth.set_sizes([400 * b])
        lab.set_alpha(b)
    S.updaters.append(up)
    myth(S, 1, "Winter = further from the Sun", "It's the tilt, not the distance", t_truth=S.c("It is the opposite"))
    S.text(0.5, 0.2, "Northern winter: about as close as we get", S.c("So northern winter"), S.c("It is the tilt"),
           size=34, color=WHITE, box=True)
    note(S, "Orbit drawn to scale: it is almost a circle. Perihelion 3 Jan 2027, 17:00 UTC (EarthSky).", 1.0)
    S.brand()


def s05_latitude(S):
    S.graticule()
    world(S)
    S.camera(still(WORLD_V, S.T, 0.97))
    night(S, 0.3, alpha=0.55)
    lat_line(S, 0, S.c("Near the equator"), GREEN, label="Equator: about 12 h all year")
    lat_line(S, 66.56, S.c("Arctic Circle"), CYAN, label="Arctic Circle")
    lat_line(S, 23.44, S.c("further north"), AMBER, label="Tropic of Cancer")
    S.headline("Your daylight depends on your latitude", S.c("your daylight"), S.c("Near the equator"), y=0.12)
    S.headline("Further north: the night takes over", S.c("further north"), S.c("Arctic Circle"), y=0.12)
    S.headline("Past the Arctic Circle: the Sun may not rise", S.c("Arctic Circle"), y=0.12)
    note(S, "Night shading at the solstice moment (calculated).", 1.0)
    S.brand()


def s06_europe(S):
    S.graticule(step=10)
    world(S)
    v = V(5, 59.5, 64)
    S.camera([(0, *V(10, 30, 200)), (1.5, *v), (S.T, v[0], v[1], v[2] * 0.97)])
    cities = [(-0.13, 51.51, "London", "London"), (10.75, 59.91, "Oslo", "Oslo"),
              (24.94, 60.17, "Helsinki", "Helsinki"), (-21.94, 64.15, "Reykjavik", "Reykjavik")]
    for lo, la, n, ph in cities:
        dot(S, lo, la, n, S.c(ph), color=AMBER, dy=0.8, size=22)
    hbars(S, [("London", 469, CYAN, S.c("London")), ("Oslo", 354, VIOLET, S.c("Oslo")),
              ("Helsinki", 349, PINK, S.c("Helsinki")), ("Reykjavik", 248, AMBER, S.c("Reykjavik"))],
          S.c("London"), rect=(0.04, 0.13, 0.3, 0.42), xmax=720, title_s="Daylight on the shortest day")
    S.headline("London: almost 9 hours less than in June", S.c("almost nine hours"), S.c("Oslo"))
    S.headline("Reykjavik: sunrise after 11 AM", S.c("not rising"))
    note(S, "Sources: RMG (London 7 h 49 m, 8 h 49 m shorter); Wikipedia, 'December solstice' (Oslo 5 h 54 m, "
            "Helsinki 5 h 49 m, Reykjavik 4 h 8 m); AccuWeather (sunrise 11:22).", 1.0)
    S.brand()


def s07_polar(S):
    S.graticule(step=10)
    world(S)
    va, vb = V(-156, 68, 70), V(33, 68, 70)
    tm = S.c("And in Murmansk")
    S.camera([(0, *V(-140, 50, 140)), (1.4, *va), (tm - 0.3, *va), (tm + 1.4, *vb), (S.T, vb[0], vb[1], vb[2] * 0.97)])
    night(S, 0.2, alpha=0.5)
    lat_line(S, 66.56, 0.6, CYAN, x0=-200, x1=-125, label="Arctic Circle")
    lat_line(S, 66.56, tm, CYAN, x0=0, x1=62, label="Arctic Circle")
    dot(S, -156.79, 71.29, "Utqiagvik, Alaska", S.c("In Utqiagvik"), color=PINK, dy=0.8)
    dot(S, 33.08, 68.97, "Murmansk, Russia", tm, color=PINK, dy=0.8)
    S.text(0.5, 0.25, "LAST SUNRISE: 18 NOV", S.c("last rose"), S.c("disappeared"), size=54, color=WHITE, box=True,
           pop=True)
    S.text(0.5, 0.25, "ABOUT 65 DAYS", S.c("disappeared"), S.c("It is not pitch black"), size=80, color=PINK, box=True,
           pop=True)
    S.text(0.5, 0.25, "Midday: a few hours of blue twilight", S.c("It is not pitch black"), tm, size=46, color=CYAN,
           box=True, pop=True)
    S.text(0.5, 0.25, "Shortest day: 0 h of sun", tm + 0.5, size=54, color=PINK, box=True, pop=True)
    S.headline("Utqiagvik: about 4,400 people", S.c("home to"), S.c("disappeared"))
    S.headline("Next sunrise in Utqiagvik: 23 Jan 2027", S.c("disappeared"), S.c("In summer"))
    S.headline("Summer: more than 80 days of midnight sun", S.c("In summer"), tm)
    note(S, "Sources: Fox Weather and WorldAtlas (Nov 2026); Wikipedia, 'December solstice' (Murmansk 0 min).", 1.0)
    S.brand()


def s08_south(S):
    S.graticule(step=10)
    world(S)
    v = V(140, -32, 80)
    S.camera([(0, *V(60, 0, 300)), (1.6, *v), (S.T, v[0], v[1], v[2] * 0.96)])
    night(S, 0.2, alpha=0.4)
    dot(S, 151.21, -33.87, "Sydney", S.c("Sydney"), color=CYAN, dy=0.9)
    dot(S, 147.33, -42.88, "Hobart", S.c("Hobart"), color=CYAN, dy=0.9)
    hbars(S, [("Sydney", 865, CYAN, S.c("Sydney")), ("Hobart", 920, GREEN, S.c("Hobart")),
              ("South Pole", 1440, GOLD, S.c("South Pole"))],
          S.c("Sydney"), rect=(0.05, 0.22, 0.36, 0.42), xmax=1700, title_s="Daylight on 21 December")
    S.headline("In the south: the LONGEST day", S.c("For the southern half"), S.c("Sydney"))
    S.headline("South Pole: the Sun circles all day", S.c("South Pole"), S.c("Christmas"))
    S.headline("Christmas down here: a summer holiday", S.c("Christmas"))
    note(S, "Sources: Greek City Times (Sydney about 14 h 25 m, Hobart about 15 h 20 m); EarthSky (South Pole).", 1.0)
    S.brand()


def s09_india(S):
    v = (80, mercy(21.5), 72)
    india(S, [(0, *v), (S.T, v[0], v[1], v[2] * 0.98)])
    lat_line(S, 8.09, S.c("Kanyakumari"), CYAN, x0=60, x1=100, label="8° N")
    lat_line(S, 34.15, S.c("Leh"), PINK, x0=60, x1=100, label="34° N")
    pin(S, 77.54, 8.09, "Kanyakumari", S.c("Kanyakumari"), color=CYAN, dy=0.9)
    pin(S, 77.58, 34.15, "Leh", S.c("Leh"), color=PINK, dy=0.9)
    S.headline("One country, one clock", S.c("One country"), S.c("On the shortest day"), y=0.085, size=40)
    S.headline("26 degrees of latitude = a difference in daylight", S.c("On the shortest day"), y=0.085, size=40)
    note(S, "India shown with its official boundary. Latitudes approximate.", 1.0)
    S.brand()


IND = [("Leh", 77.58, 34.15, 592, PINK, "Leh gets"), ("Srinagar", 74.80, 34.08, 593, PINK, "Srinagar"),
       ("Delhi", 77.21, 28.61, 619, AMBER, "Delhi"), ("Kolkata", 88.36, 22.57, 645, AMBER, "Kolkata"),
       ("Mumbai", 72.88, 19.08, 659, AMBER, "Mumbai"), ("Chennai", 80.27, 13.08, 681, CYAN, "Chennai"),
       ("Kanyakumari", 77.54, 8.09, 699, CYAN, "And Kanyakumari")]


def s10_india_bars(S):
    v = (90, mercy(21.5), 66)
    india(S, [(0, 80, mercy(21.5), 64), (1.2, *v), (S.T, v[0], v[1], v[2] * 0.99)])
    for n, lo, la, m, c, ph in IND:
        kw = dict(dx=-0.6, ha="right") if n == "Srinagar" else dict(dx=0.6, ha="left") if n == "Leh" else {}
        dot(S, lo, la, n, S.c(ph), color=c, dy=0.5, size=19, **kw)
    hbars(S, [(n, m, c, S.c(ph)) for n, lo, la, m, c, ph in IND], S.c("Leh gets"), rect=(0.6, 0.25, 0.35, 0.66),
          xmax=900, title_s="Daylight on 21 December 2026", size=22)
    S.text(0.775, 0.14, "+1 h 47 m in the south", S.c("an hour and forty seven"), size=48, color=CYAN, box=True,
           pop=True)
    note(S, "Source: Business Today, 30 Nov 2026 (author's calculations); Delhi also Tutiempo (10:20). "
            "Pins approximate.", 1.0)
    S.brand()


def s11_one_clock(S):
    v = (84, mercy(23), 44)
    india(S, [(0, *v), (S.T, v[0], v[1], v[2] * 0.97)])
    pin(S, 94.91, 27.47, "Dibrugarh", S.c("In Dibrugarh"), color=CYAN, dy=0.9)
    pin(S, 72.88, 19.08, "Mumbai", S.c("In Mumbai"), color=AMBER, dy=0.9, ha="center")
    S.text(0.8, 0.45, "Sunrise 5:56 AM\nSunset ~4:20 PM", S.c("the sun rises"), size=40, color=CYAN, box=True,
           pop=True)
    S.text(0.2, 0.62, "Sunrise 7:07 AM\nSunset ~6:05 PM", S.c("it rises at seven"), size=40, color=AMBER, box=True,
           pop=True)
    S.text(0.5, 0.14, "Same clock: sunsets 1 h 45 m apart", S.c("Same date"), size=50, color=WHITE, box=True, pop=True)
    S.headline("East vs west on one clock", S.c("east and west"), S.c("It is one of"))
    S.headline("One reason for the second-time-zone debate", S.c("It is one of"))
    note(S, "Times for 21 Dec 2026. Source: Business Today, 30 Nov 2026. Pins approximate.", 1.0)
    S.brand()


def s12_earliest(S):
    x, rise, noon, sset = delhi_curves()
    t_es, t_lr = S.c("the earliest sunset, at"), S.c("And the latest sunrise")
    curve_panel(S, (0.1, 0.52, 0.82, 0.3), x, sset, AMBER, "Delhi: sunset time", S.c("Now the strange part"),
                marks=[(-18, "Earliest sunset ~5:24 PM, ~3 Dec", t_es, 5.5, "center")],
                ylim=(1035, 1095), solstice_t=S.c("shortest day", 1))
    curve_panel(S, (0.1, 0.1, 0.82, 0.3), x, rise, CYAN, "Delhi: sunrise time", S.c("Now the strange part") + 0.4,
                marks=[(21, "Latest sunrise ~7:15 AM, ~11 Jan", t_lr, -5.5, "center")], ylim=(400, 445),
                solstice_t=S.c("shortest day", 1))
    S.headline("The earliest sunset is NOT on the shortest day", S.c("Now the strange part"), y=0.93, size=40)
    note(S, "Curves calculated (NOAA solar formulas). Labelled times: Business Today, 30 Nov 2026.", 1.0)
    S.brand()


def s13_why(S):
    x, rise, noon, sset = delhi_curves()
    tn = S.c("So solar noon creeps")
    S.text(0.5, 0.6, "Noon to noon: up to 24 h + 29 s", S.c("Around the December solstice"), tn, size=60, color=AMBER,
           box=True, pop=True)
    S.text(0.5, 0.42, "Earth is fastest in its orbit in early January", S.c("partly because"), tn, size=40,
           color=CYAN, box=True)
    curve_panel(S, (0.1, 0.2, 0.82, 0.55), x, noon, GOLD, "Delhi: solar noon (Sun highest)", tn,
                ylim=(725, 760), t1=S.c("The closer you are"))
    S.text(0.5, 0.5, "Nearer the equator: earliest sunset in November", S.c("The closer you are") + 0.2,
           S.c("In New York"), size=46, color=GREEN, box=True, pop=True)
    S.text(0.5, 0.62, "New York, 2024-25", S.c("In New York"), size=44, color=WHITE, box=True, pop=True)
    S.text(0.5, 0.48, "Earliest sunset: 7 December", S.c("the seventh of December"), size=52, color=AMBER, box=True,
           pop=True)
    S.text(0.5, 0.34, "Latest sunrise: 3-4 January", S.c("the latest sunrise"), size=52, color=CYAN, box=True,
           pop=True)
    S.headline("Why? A solar day is not exactly 24 hours", S.c("The reason"), y=0.9, size=42)
    note(S, "Sources: timeanddate.com ('earliest sunset', 'equation of time'); Fox Weather. Curve calculated.", 1.0)
    S.brand()


def s14_summer(S):
    S.graticule()
    world(S)
    S.camera(still((40, mercy(35), 160), S.T, 0.97))
    hbars(S, [("Delhi, June", 838, GOLD, S.c("Delhi swings")), ("Delhi, December", 619, AMBER, S.c("ten hours")),
              ("London, June", 998, GOLD, S.c("London swings")), ("London, December", 469, CYAN, S.c("London swings") + 0.5)],
          S.c("Delhi swings"), rect=(0.3, 0.1, 0.42, 0.6), xmax=1440, title_s="Daylight: June vs December solstice")
    S.text(0.5, 0.86, "Delhi: 3 h 39 m difference", S.c("more than three and a half"), S.c("London swings"), size=46,
           color=AMBER, box=True, pop=True)
    S.text(0.5, 0.86, "London: almost 9 hours difference", S.c("London swings"), S.c("Near the equator"), size=46,
           color=CYAN, box=True, pop=True)
    S.text(0.5, 0.86, "Near the equator: tiny change", S.c("Near the equator"), size=46, color=GREEN, box=True,
           pop=True)
    note(S, "Sources: Tutiempo and Business Today (Delhi 13 h 58 m / 10 h 19 m); RMG (London 7 h 49 m, "
            "8 h 49 m shorter than June, so about 16 h 38 m in June).", 1.0)
    S.brand()


def s15_turn(S):
    S.graticule(step=10)
    world(S)
    v = V(15, 60, 70)
    S.camera([(0, *WORLD_V), (S.c("In Norway") - 0.2, *WORLD_V), (S.c("In Norway") + 1.4, *v),
              (S.T, v[0], v[1], v[2] * 0.97)])
    night(S, 0.2, S.c("In Norway"), alpha=0.5)
    S.headline("From the solstice: the north turns the corner", S.c("And from the solstice"), S.c("People have"))
    S.headline("A turning point marked for a very long time", S.c("People have"), S.c("In Norway"))
    S.highlight(["Norway"], AMBER, S.c("In Norway"), peak=0.7)
    S.text(0.5, 0.3, "YULE  =  JUL", S.c("still gives Christmas"), size=110, color=AMBER, box=True, pop=True)
    S.caption("Norway's word for Christmas comes from the midwinter feast", S.c("still gives Christmas") + 0.5)
    note(S, "Source: Fjord Tours, 'Winter solstice in Norway'.", 1.0)
    S.brand()


def s16_outro(S):
    S.graticule()
    world(S)
    S.camera(still(WORLD_V, S.T, 0.97))
    night(S, 0.2, alpha=0.5)
    dot(S, -156.79, 71.29, "Utqiagvik: no sunrise", S.c("no sunrise"), color=PINK, dx=3, dy=-6, size=24, ha="left")
    dot(S, 77.58, 34.15, "Leh: 9 h 52 m", S.c("under ten hours"), color=AMBER, dy=2, size=24)
    dot(S, 147.33, -42.88, "Hobart: 15 h 20 m", S.c("more than fifteen"), color=CYAN, dy=2, size=24)
    S.text(0.5, 0.17, "South Pole: 24 hours of sun", S.c("a full twenty four"), S.c("Your turn"), size=44, color=GOLD,
           box=True, pop=True)
    S.text(0.5, 0.5, "What time does the sun set\nin YOUR city on 21 December?", S.c("Your turn"), size=56,
           color=AMBER, box=True, pop=True)
    S.caption("Subscribe to True Scale", S.c("subscribe"), color=CYAN)
    S.headline("The shortest day is not one length", S.c("So the shortest day"), S.c("Your turn"), y=0.06, size=40)
    S.brand()
    S.fade_in_out(0, 0.8)


def hold(sid):
    return 0.4
