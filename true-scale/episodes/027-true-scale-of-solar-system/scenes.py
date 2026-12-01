"""027 The True Scale of the Solar System. Each function takes the Scene S; S.c("phrase") is when the narrator says it.
Sizes and distances: NASA Planetary Fact Sheet (Nov 2026). Sun: NASA Sun facts + Stanford Solar Center. Voyager 1:
NASA SVS and EarthSky (Nov 2026). Proxima: NASA. Marble model: Earth = 1 cm, so 1 cm = 12,756 km. Every model
number below is computed from those figures (see out/upload-details.txt)."""
import numpy as np
from engine.core import *
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch
from matplotlib.lines import Line2D

EARTH_D = 12756.0
D = {"Mercury": 4879, "Venus": 12104, "Earth": 12756, "Mars": 6792, "Jupiter": 142984, "Saturn": 120536,
     "Uranus": 51118, "Neptune": 49528, "Pluto": 2376, "Moon": 3475}
DIST = {"Mercury": 57.9e6, "Venus": 108.2e6, "Earth": 149.6e6, "Mars": 228.0e6, "Jupiter": 778.5e6,
        "Saturn": 1432.0e6, "Uranus": 2867.0e6, "Neptune": 4515.0e6, "Pluto": 5906.4e6}
COL = {"Sun": AMBER, "Mercury": "#b8b0a6", "Venus": "#e9c46a", "Earth": "#4c9ff0", "Mars": "#e76f51",
       "Jupiter": "#d9a066", "Saturn": "#e6cf8a", "Uranus": "#9fe3e8", "Neptune": "#5a7cf0", "Pluto": "#c9b8a5",
       "Moon": "#cfd6dd"}
SPACE = "#060d18"


def model_m(km):
    """real km -> metres in the marble model (Earth = 1 cm)."""
    return km / EARTH_D / 100.0


# ------------------------------------------------------------------ helpers
def base(S, stars=True, xl=(0, 16), yl=(0, 9)):
    S.ax.set_facecolor(SPACE)
    S.fig.set_facecolor(SPACE)
    S.ax.set_xlim(*xl)
    S.ax.set_ylim(*yl)
    if stars:
        rng = np.random.default_rng(27)
        n = 320
        S.ax.scatter(rng.uniform(0, 1, n), rng.uniform(0, 1, n), s=rng.uniform(0.5, 6, n), color=WHITE,
                     alpha=0.35, transform=S.ax.transAxes, zorder=0, linewidths=0)
    S.brand()


def fade(S, arts, t0, t1=None, peak=1.0, dur=0.5, box=False):
    t1 = S.T + 1 if t1 is None else t1

    def up(t):
        a = min(ease((t - t0) / dur), ease((t1 - t) / dur)) * peak
        for x in arts:
            x.set_alpha(a)
            if box and hasattr(x, "get_bbox_patch") and x.get_bbox_patch() is not None:
                x.get_bbox_patch().set_alpha(0.8 * a)
    S.updaters.append(up)


def ball(S, x, y, r, name, t0, t1=None, glow=False, z=5, grow=0.8):
    c = Circle((x, y), r, color=COL.get(name, name), zorder=z, alpha=0, lw=0)
    S.ax.add_patch(c)
    g = None
    if glow:
        g = [Circle((x, y), r * k, color=COL.get(name, name), zorder=z - 1, alpha=0, lw=0) for k in (1.12, 1.3)]
        for q in g:
            S.ax.add_patch(q)
    t1 = S.T + 1 if t1 is None else t1

    def up(t):
        a = min(ease((t - t0) / 0.4), ease((t1 - t) / 0.4))
        c.set_radius(r * (0.3 + 0.7 * ease2((t - t0) / grow)))
        c.set_alpha(a)
        if g:
            g[0].set_alpha(0.25 * a)
            g[1].set_alpha(0.10 * a)
    S.updaters.append(up)
    return c


def label(S, x, y, s, t0, t1=None, size=22, color=WHITE, ha="center", va="top", box=False, font=BOLD):
    kw = dict(fontproperties=font, size=size, color=color, ha=ha, va=va, zorder=40, alpha=0)
    if box:
        kw["bbox"] = dict(boxstyle="round,pad=0.3", fc="#07111d", ec="none", alpha=0)
    tx = S.ax.text(x, y, s, **kw)
    fade(S, [tx], t0, t1, box=box)
    return tx


def stat(S, x, y, big, small, t0, color=AMBER, t1=None, bsize=64, ssize=24):
    S.text(x, y, big, t0, t1, size=bsize, color=color, pop=True)
    S.text(x, y - 0.065, small, t0 + 0.2, t1, size=ssize, color=MUTED, font=REG)


def walk(S, items, keys, unit_fmt, ticks_at, top_note=None, sun=True):
    """A straight 'walk' from the Sun along x (data units = metres in the model). items:
    (name, x, label, sub, cue time, side). keys: camera (t, x_left, x_right). Labels use point offsets so the
    camera can zoom without moving them."""
    ax = S.ax

    def cam(t):
        if t <= keys[0][0]:
            a, b = keys[0][1:]
        elif t >= keys[-1][0]:
            a, b = keys[-1][1:]
        else:
            for (t0, a0, b0), (t1, a1, b1) in zip(keys, keys[1:]):
                if t0 <= t <= t1:
                    u = ease2((t - t0) / max(t1 - t0, 1e-6))
                    a = np.exp(np.log(a0 + 1e-9) + (np.log(a1 + 1e-9) - np.log(a0 + 1e-9)) * u) if a0 > 0 and a1 > 0 \
                        else a0 + (a1 - a0) * u
                    b = np.exp(np.log(b0) + (np.log(b1) - np.log(b0)) * u)
                    break
        w = b - a
        ax.set_xlim(a, b)
        ax.set_ylim(-w * 9 / 16 * 0.5, w * 9 / 16 * 0.5)
    S.updaters.insert(0, cam)
    ax.axhline(0, color="#3b5476", lw=3, zorder=2)
    # ticks (fixed list, shown when on screen)
    tk = []
    for v in ticks_at:
        ln = ax.axvline(v, ymin=0.47, ymax=0.53, color="#3b5476", lw=2, zorder=2)
        tx = ax.annotate(unit_fmt(v), (v, 0), xytext=(0, -26), textcoords="offset points", ha="center", va="top",
                         fontproperties=REG, size=17, color=MUTED, zorder=3)
        tk.append((v, ln, tx))

    def tup(t):
        a, b = ax.get_xlim()
        w = b - a
        for v, ln, tx in tk:
            # show a tick only when the spacing between ticks is comfortable at this zoom
            vis = a <= v <= b and (v == 0 or v / w > 0.06)
            ln.set_visible(vis)
            tx.set_visible(vis)
    S.updaters.append(tup)
    if sun:
        sd = ax.scatter([0], [0], s=520, color=AMBER, zorder=6, edgecolors="#fff3c4", linewidths=2)
        ax.scatter([0], [0], s=1500, color=AMBER, zorder=5, alpha=0.18, linewidths=0)
        ax.annotate("SUN", (0, 0), xytext=(0, 26), textcoords="offset points", ha="center", va="bottom",
                    fontproperties=BOLD, size=24, color=AMBER, zorder=7)
    for it in items:
        name, x, lab, sub, t0, side = it[:6]
        th = it[6] if len(it) > 6 else None
        dot = ax.scatter([x], [0], s=0, color=COL.get(name, WHITE), zorder=6, edgecolors=WHITE, linewidths=1.5)
        dy = 30 if side > 0 else -58
        va = "bottom" if side > 0 else "top"
        stem = ax.annotate("", (x, 0), xytext=(0, dy * 0.8), textcoords="offset points",
                           arrowprops=dict(arrowstyle="-", color=COL.get(name, WHITE), lw=1.5, alpha=0))
        l1 = ax.annotate(lab, (x, 0), xytext=(0, dy + (24 if side > 0 else 0)), textcoords="offset points",
                         ha="center", va=va, fontproperties=BOLD, size=24, color=COL.get(name, WHITE), zorder=8,
                         alpha=0)
        l2 = ax.annotate(sub, (x, 0), xytext=(0, dy + (0 if side > 0 else -32)), textcoords="offset points",
                         ha="center", va=va, fontproperties=BOLD, size=20, color=WHITE, zorder=8, alpha=0)

        def up(t, dot=dot, l1=l1, l2=l2, stem=stem, t0=t0, th=th):
            a = ease((t - t0) / 0.4)
            if th is not None:
                a *= ease((th - t) / 0.4)
            dot.set_sizes([150 * a])
            l1.set_alpha(a)
            l2.set_alpha(a)
            stem.arrow_patch.set_alpha(a)
        S.updaters.append(up)
    if top_note:
        S.text(0.5, 0.80, top_note, 0.4, size=24, color=MUTED, font=REG)


def m_fmt(v):
    return "0" if v == 0 else (f"{v:,.0f} m" if v < 1000 else f"{v / 1000:,.0f} km")


# ------------------------------------------------------------------ scenes
def s01_hook(S):
    base(S)
    ball(S, 1.6, 4.5, 0.45, "Earth", 0.2, glow=True)
    label(S, 1.6, 3.85, "EARTH", 0.4, color=COL["Earth"])
    t_ld = S.c("one light-day")
    ln, = S.ax.plot([], [], color=CYAN, lw=3, ls=(0, (6, 4)), zorder=3)
    probe = S.ax.scatter([2.1], [4.5], s=0, marker="D", color=WHITE, zorder=6)
    plab = S.ax.text(2.1, 4.85, "VOYAGER 1", fontproperties=BOLD, size=22, color=WHITE, ha="center", alpha=0,
                     zorder=7)

    def up(t):
        g = ease2((t - 1.0) / max(t_ld - 0.5, 1))
        x = 2.1 + (13.6 - 2.1) * g
        ln.set_data([2.1, x], [4.5, 4.5])
        a = min(ease((t - 0.8) / 0.4), ease((S.c("Now shrink") - t) / 0.5))
        ln.set_alpha(a)
        probe.set_offsets([[x, 4.5]])
        probe.set_sizes([110 * a])
        plab.set_position((x, 4.8))
        plab.set_alpha(a)
    S.updaters.append(up)
    t_sh = S.c("Now shrink")
    S.headline("18 NOV 2026: VOYAGER 1 REACHES ONE LIGHT-DAY", 0.6, t_sh)
    S.text(0.55, 0.34, "≈ 25.9 BILLION KM FROM EARTH", S.c("twenty-five point nine"), t_sh, size=46, color=CYAN,
           box=True, pop=True)
    S.text(0.55, 0.22, "LAUNCHED 1977 · 49 YEARS OF TRAVEL", S.c("forty-nine years"), t_sh, size=34, color=AMBER,
           box=True)
    # marble scale
    S.headline("IF EARTH WERE A 1 CM MARBLE", t_sh + 0.3, y=0.88, color=AMBER)
    stat(S, 0.38, 0.55, "≈ 20 KM", "Voyager 1 from the marble", S.c("only about twenty"), color=WHITE)
    stat(S, 0.72, 0.55, "> 30,000 KM", "the nearest star", S.c("nearest star"), color=PINK)
    S.caption("TODAY: THE SOLAR SYSTEM AT TRUE SCALE", S.c("Today"), color=WHITE)
    S.fade_in_out(0.2, 0.3)


def s02_title(S):
    base(S)
    xs = np.linspace(2.2, 13.8, 8)
    for x, n in zip(xs, ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]):
        ball(S, x, 2.0, 0.12 + 0.5 * (D[n] / 142984) ** 0.6, n, 0.1, z=3)
    S.text(0.5, 0.60, "THE TRUE SCALE OF", 0.2, size=64, pop=True)
    S.text(0.5, 0.47, "THE SOLAR SYSTEM", 0.5, size=96, color=AMBER, pop=True)
    S.fade_in_out(0.3, 0.4)


def s03_poster(S):
    base(S)
    # the familiar textbook poster: big Sun edge, planets evenly spaced, sizes squashed
    ball(S, -3.2, 4.5, 4.6, "Sun", 0.2, glow=True, z=3)
    names = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]
    rs = [0.22, 0.32, 0.34, 0.27, 0.85, 0.72, 0.5, 0.48]
    xs = np.linspace(2.4, 14.8, 8)
    for i, (n, r, x) in enumerate(zip(names, rs, xs)):
        ball(S, x, 4.5, r, n, 0.5 + 0.15 * i)
        label(S, x, 4.5 - max(r, 0.3) - 0.25, n.upper(), 0.7 + 0.15 * i, size=17, color=MUTED)
    stamp = S.fig.text(0.62, 0.78, "NOT TO SCALE", fontproperties=BOLD, size=74, color=PINK, ha="center",
                       va="center", rotation=8, alpha=0, zorder=80,
                       bbox=dict(boxstyle="round,pad=0.3", fc="none", ec=PINK, lw=5, alpha=0))
    t_w = S.c("wrong in two ways")

    def up(t):
        a = ease((t - t_w) / 0.3)
        stamp.set_alpha(a)
        stamp.get_bbox_patch().set_alpha(a)
        stamp.set_fontsize(74 * (1.25 - 0.25 * ease2((t - t_w) / 0.3)))
    S.updaters.append(up)
    S.text(0.5, 0.24, "SIZES: SQUASHED", S.c("sizes are squashed"), S.c("Draw the sizes right"), size=40,
           color=WHITE, box=True)
    S.text(0.5, 0.14, "DISTANCES: SQUASHED EVEN MORE", S.c("distances are squashed"), S.c("Draw the sizes right"),
           size=40, color=AMBER, box=True)
    S.caption("SO: SIZES FIRST, THEN DISTANCES", S.c("one at a time"), color=CYAN)
    S.fade_in_out(0.3, 0.4)


def s04_sizes(S):
    base(S)
    k = 3.6 / 142984            # Jupiter = 3.6 units wide
    y0 = 2.9
    pos = {"Mercury": 0.8, "Venus": 1.85, "Earth": 2.95, "Mars": 4.0, "Jupiter": 6.25, "Saturn": 9.95,
           "Uranus": 12.75, "Neptune": 14.75}
    cues = {"Earth": "Earth is about", "Mercury": "Mercury", "Venus": "Venus", "Mars": "Mars",
            "Neptune": "Neptune and Uranus", "Uranus": "Neptune and Uranus", "Saturn": "Saturn",
            "Jupiter": "And Jupiter"}
    S.headline("PLANET SIZES, TO SCALE", 0.2)
    S.text(0.5, 0.82, "Diameters from NASA's Planetary Fact Sheet", 0.5, size=24, color=MUTED, font=REG)
    S.ax.plot([0.2, 15.8], [y0, y0], color="#3b5476", lw=2, zorder=2)
    for n, x in pos.items():
        r = D[n] * k / 2
        t0 = S.c(cues[n])
        ball(S, x, y0 + r, r, n, t0)
        label(S, x, y0 - 0.15, n.upper(), t0 + 0.1, size=19, color=COL[n])
        label(S, x, y0 - 0.55, f"{D[n]:,} km", t0 + 0.2, size=17, color=WHITE, font=REG)
    # eleven Earths across Jupiter
    t11 = S.c("eleven Earths")
    re = EARTH_D * k / 2
    xj, yj = pos["Jupiter"], y0 + 1.8
    for i in range(11):
        ball(S, xj - 1.8 + re + i * 2 * re, yj, re, "Earth", t11 + 0.08 * i, z=8)
    S.caption("JUPITER ≈ 11 EARTHS ACROSS", t11 + 0.4, color=AMBER)
    S.fade_in_out(0.3, 0.4)


def s05_sun(S):
    base(S)
    r_sun = 3.4
    k = 2 * r_sun / 1.39e6
    sx, sy = 4.2, 4.9
    ball(S, sx, sy, r_sun, "Sun", 0.3, glow=True, grow=1.4)
    label(S, sx, sy - r_sun - 0.25, "SUN ≈ 1.39 MILLION KM", 0.8, size=24, color=AMBER)
    rj, rE = D["Jupiter"] * k / 2, EARTH_D * k / 2
    ball(S, sx + r_sun + 0.6, sy - r_sun + rj, rj, "Jupiter", 0.5)
    label(S, sx + r_sun + 0.6, sy - r_sun - 0.25, "JUPITER", 0.7, size=17, color=COL["Jupiter"])
    S.ax.scatter([sx + r_sun + 1.3], [sy - r_sun + rE], s=10, color=COL["Earth"], zorder=6)
    label(S, sx + r_sun + 1.45, sy - r_sun + 0.35, "EARTH", 0.9, size=17, color=COL["Earth"], ha="left")
    stat(S, 0.76, 0.76, "109", "Earths across", S.c("one hundred and nine"))
    stat(S, 0.76, 0.53, "1.3 MILLION", "Earths to fill it (NASA)", S.c("one point three million"), color=CYAN,
         bsize=56)
    stat(S, 0.76, 0.30, "99.8%", "of the solar system's mass (NASA)", S.c("ninety-nine point eight"), color=PINK)
    # mass bar: Sun vs everything else
    t_r = S.c("rounding error")
    bx = S.fig.add_axes([0.58, 0.08, 0.36, 0.05])
    bx.set_axis_off()
    bx.set_xlim(0, 100)
    bx.set_ylim(0, 1)
    b1 = bx.barh(0.5, 99.8, height=1, color=AMBER, alpha=0)[0]
    b2 = bx.barh(0.5, 0.2, left=99.8, height=1, color=CYAN, alpha=0)[0]
    tx = S.fig.text(0.94, 0.15, "everything else: 0.2%", fontproperties=BOLD, size=20, color=CYAN, ha="right",
                    alpha=0)
    fade(S, [b1, b2, tx], t_r)
    S.fade_in_out(0.3, 0.4)


def s06_marble(S):
    base(S)
    S.headline("THE MARBLE MODEL: EARTH = 1 CM", 0.2, color=AMBER)
    # top: sizes, true ratio (Sun 109x Earth)
    r_sun = 1.7
    rE = r_sun / 109
    t_s = S.c("the Sun is a ball")
    ball(S, 5.0, 5.3, r_sun, "Sun", t_s, glow=True)
    label(S, 5.0, 3.35, "SUN: ≈ 1.1 M BALL", t_s + 0.2, size=26, color=AMBER)
    t_m = S.c("about the size of a marble")
    S.ax.scatter([10.5], [5.3], s=4, color=COL["Earth"], zorder=6)
    ring = Circle((10.5, 5.3), 0.18, fill=False, ec=COL["Earth"], lw=2, alpha=0, zorder=6)
    S.ax.add_patch(ring)
    fade(S, [ring], t_m)
    label(S, 10.5, 4.95, "EARTH: 1 CM MARBLE", t_m + 0.2, size=26, color=COL["Earth"])
    label(S, 10.5, 4.45, "(shown at the same scale as the Sun)", t_m + 0.4, size=17, color=MUTED, font=REG)
    # bottom: distance, true ratio
    t_d = S.c("one hundred and seventeen metres")
    y = 1.9
    x0, x1 = 1.2, 14.8
    ln, = S.ax.plot([], [], color=WHITE, lw=2.5, ls=(0, (5, 4)), zorder=3)
    sun_d = Circle((x0, y), (x1 - x0) * 1.09 / 117.3 / 2, color=AMBER, zorder=5, alpha=0)
    S.ax.add_patch(sun_d)
    ed = S.ax.scatter([x1], [y], s=0, color=COL["Earth"], zorder=5)

    def up(t):
        g = ease2((t - t_d + 0.6) / 1.4)
        ln.set_data([x0, x0 + (x1 - x0) * g], [y, y])
        a = ease((t - t_d + 0.8) / 0.4)
        ln.set_alpha(a)
        sun_d.set_alpha(a)
        ed.set_sizes([25 * ease((t - t_d - 0.6) / 0.3)])
    S.updaters.append(up)
    label(S, (x0 + x1) / 2, y + 0.55, "≈ 117 METRES", t_d + 0.4, size=40, color=WHITE, va="bottom")
    label(S, x0, y - 0.35, "SUN", t_d, size=18, color=AMBER)
    label(S, x1, y - 0.35, "EARTH", t_d + 0.6, size=18, color=COL["Earth"])
    S.caption("THE SUN AND THE EARTH, TRUE SCALE", S.c("That's the Sun"), color=AMBER)
    S.fade_in_out(0.3, 0.4)


def s07_moon(S):
    base(S)
    k = 0.45 / EARTH_D              # Earth (1 cm) = 0.45 units
    ex, y = 1.0, 7.5
    mx = ex + 384000 * k
    ball(S, ex, y, EARTH_D * k / 2, "Earth", 0.2)
    t_m = S.c("The Moon")
    ball(S, mx, y, D["Moon"] * k / 2, "Moon", t_m + 0.3)
    label(S, ex, y - 0.4, "EARTH 1 CM", 0.4, size=20, color=COL["Earth"])
    label(S, mx, y - 0.3, "MOON < 3 MM", t_m + 0.5, size=20, color=COL["Moon"])
    br, = S.ax.plot([ex, ex, mx, mx], [y + 0.55, y + 0.7, y + 0.7, y + 0.55], color=CYAN, lw=3, alpha=0)
    lb = S.ax.text((ex + mx) / 2, y + 0.82, "EARTH AND MOON, TRUE SCALE: ≈ 30 CM in the model · ≈ 384,000 km real", fontproperties=BOLD,
                   size=26, color=CYAN, ha="center", va="bottom", alpha=0)
    fade(S, [br], S.c("thirty centimetres"))
    fade(S, [lb], 0.3)
    # the seven planets laid side by side from Earth's centre
    t_p = S.c("Add up")
    names = ["Jupiter", "Saturn", "Uranus", "Neptune", "Venus", "Mars", "Mercury"]
    x = ex
    yp = 4.3
    for i, n in enumerate(names):
        r = D[n] * k / 2
        ball(S, x + r, yp, r, n, t_p + 0.25 * i, z=5 + i % 2)
        x += 2 * r
    gl, = S.ax.plot([mx, mx], [yp - 2.6, y], color=COL["Moon"], lw=2, ls=(0, (3, 3)), alpha=0)
    fade(S, [gl], t_p)
    S.text(0.5, 0.165, "7 PLANETS SIDE BY SIDE ≈ 387,941 KM", t_p + 1.8, size=34, color=WHITE, box=True)
    S.caption("AT THE AVERAGE DISTANCE: ABOUT 4,000 KM TOO MANY", S.c("At the average distance"), color=PINK)
    S.fade_in_out(0.3, 0.4)


def _items(names, t_fn, sides):
    out = []
    for n, s in zip(names, sides):
        m = model_m(DIST[n])
        sz = D[n] / EARTH_D
        size = f"{sz * 10:.1f} mm" if sz < 1 else f"{sz:.1f} cm"
        out.append((n, m, n.upper(), f"{size} · {m:,.0f} m" if m < 1000 else f"{size} · {m / 1000:.1f} km",
                    t_fn(n), s))
    return out


def s08_inner(S):
    base(S, xl=(0, 16), yl=(-4.5, 4.5))
    cue = {"Mercury": "Mercury", "Venus": "Venus", "Earth": "Earth at", "Mars": "And Mars"}
    items = _items(["Mercury", "Venus", "Earth", "Mars"], lambda n: S.c(cue[n]), [1, -1, 1, -1])
    walk(S, items, [(0, -25, 225), (S.T, -25, 225)], m_fmt, [0, 50, 100, 150, 200],
         top_note="Marble model · dots not to size")
    S.headline("THE WALK: THE ROCKY PLANETS", 0.2)
    S.caption("ALL FOUR ROCKY PLANETS: WITHIN ≈ 180 M OF THE SUN", S.c("All four"), color=GREEN)
    S.fade_in_out(0.3, 0.4)


def s09_outer(S):
    base(S, xl=(0, 16), yl=(-4.5, 4.5))
    cue = {"Jupiter": "Jupiter", "Saturn": "Saturn", "Uranus": "Uranus", "Neptune": "And Neptune",
           "Pluto": "Pluto"}
    names = ["Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto"]
    items = _items(names, lambda n: 0.0 if n in ("Earth", "Mars") else S.c(cue[n]), [1, -1, 1, -1, 1, -1, 1])
    items[0] = ("Earth", items[0][1], "", "", 0.0, 1)
    items[1] = ("Mars", items[1][1], "", "", 0.0, -1)
    t_j = S.c("Jupiter")
    walk(S, items, [(0, -25, 225), (t_j - 0.4, -25, 225), (t_j + 1.6, -60, 900), (S.c("Saturn") - 0.3, -60, 900),
                    (S.c("Saturn") + 1.2, -250, 3200), (S.c("And Neptune") - 0.3, -250, 3200),
                    (S.c("And Neptune") + 1.3, -350, 5300)],
         m_fmt, [0, 100, 200, 500, 1000, 2000, 3000, 4000, 5000], top_note="Marble model · dots not to size")
    S.headline("KEEP WALKING: THE GIANTS", 0.2)
    S.fade_in_out(0.3, 0.4)


def s10_empty(S):
    base(S)
    S.ax.set_aspect("equal")
    ax = S.ax
    R = 4000

    def cam(t):
        w = 16500 - 1000 * ease2(t / S.T)
        ax.set_xlim(-w / 2, w / 2)
        ax.set_ylim(600 - w * 9 / 32, 600 + w * 9 / 32)
    S.updaters.insert(0, cam)
    rng = np.random.default_rng(3)
    orbs = []
    for n in ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]:
        m = model_m(DIST[n])
        o = Circle((0, 0), m, fill=False, ec="#3b5476", lw=1.3, alpha=0, zorder=2)
        ax.add_patch(o)
        orbs.append(o)
        a = rng.uniform(0, 2 * np.pi)
        p = ax.scatter([m * np.cos(a)], [m * np.sin(a)], s=30, color=COL[n], zorder=4, alpha=0)
        orbs.append(p)
    sun = ax.scatter([0], [0], s=60, color=AMBER, zorder=5, alpha=0)
    orbs.append(sun)
    t_e = S.c("Everything else")
    fade(S, orbs, 0.3, t_e + 3.0, dur=1.0)
    edge = Circle((0, 0), model_m(DIST["Neptune"]), fill=False, ec=CYAN, lw=2.5, ls=(0, (6, 4)), alpha=0, zorder=3)
    ax.add_patch(edge)
    fade(S, [edge], S.c("A circle"), t_e + 3.0)
    S.headline("THE WHOLE MODEL: ≈ 7 KM ACROSS", 0.3)
    S.caption("BIGGEST BALL AFTER THE SUN: JUPITER, ≈ 11 CM", S.c("The biggest"), t_e, color=AMBER)
    S.caption("EVERYTHING ELSE: EMPTY SPACE", t_e + 0.2, color=WHITE)
    S.text(0.14, 0.5, "Orbits drawn as lines\ndots greatly enlarged", 0.5, t_e + 3.0, size=22, color=MUTED, font=REG)
    S.fade_in_out(0.3, 0.4)


def s11_light(S):
    base(S)
    S.headline("HOW LONG LIGHT TAKES", 0.2)
    S.text(0.5, 0.82, "Speed of light ≈ 300,000 km per second", 0.4, size=26, color=MUTED, font=REG)
    rows = [("MOON TO EARTH", "≈ 1.3 S", 1.3 / 60, "Light from the Moon", COL["Moon"]),
            ("SUN TO EARTH", "≈ 8 MIN 20 S", 8.32, "Sunlight takes", COL["Earth"]),
            ("SUN TO JUPITER", "≈ 43 MIN", 43.3, "forty-three minutes", COL["Jupiter"]),
            ("SUN TO NEPTUNE", "≈ 4 H 10 MIN", 251.0, "four hours to reach", COL["Neptune"])]
    bx = S.fig.add_axes([0.30, 0.22, 0.52, 0.52])
    bx.set_axis_off()
    bx.set_xlim(0, 260)
    bx.set_ylim(-0.6, 3.6)
    for i, (name, txt, v, ph, c) in enumerate(rows):
        yy = 3 - i
        t0 = S.c(ph)
        b = bx.barh(yy, 0, height=0.5, color=c, alpha=0)[0]
        n = S.fig.text(0.28, 0.22 + 0.52 * (yy + 0.6) / 4.2, name, fontproperties=BOLD, size=26, color=WHITE,
                       ha="right", va="center", alpha=0)
        val = bx.text(0, yy, txt, fontproperties=BOLD, size=28, color=c, va="center", ha="left", alpha=0)

        def up(t, b=b, n=n, val=val, t0=t0, v=v):
            a = ease((t - t0) / 0.4)
            g = ease2((t - t0) / 1.2)
            b.set_width(max(v * g, 0.4))
            b.set_alpha(a)
            n.set_alpha(a)
            val.set_alpha(a)
            val.set_position((max(v * g, 0.4) + 4, val.get_position()[1]))
        S.updaters.append(up)
    S.caption("YOU SEE NEPTUNE AS IT WAS ABOUT 4 HOURS AGO", S.c("When you look"), color=CYAN)
    S.fade_in_out(0.3, 0.4)


def s12_years(S):
    base(S)
    S.headline("ONE YEAR ON EACH WORLD", 0.2)
    S.text(0.5, 0.82, "Orbital period in Earth years (NASA)", 0.4, size=26, color=MUTED, font=REG)
    rows = [("Earth", 365.2 / 365.25, COL["Earth"], S.c("Earth does")),
            ("Jupiter", 4331 / 365.25, COL["Jupiter"], S.c("Jupiter")),
            ("Saturn", 10747 / 365.25, COL["Saturn"], S.c("Saturn")),
            ("Uranus", 30589 / 365.25, COL["Uranus"], S.c("Uranus")),
            ("Neptune", 59800 / 365.25, COL["Neptune"], S.c("Neptune about")),
            ("Pluto", 90560 / 365.25, COL["Pluto"], S.c("And Pluto"))]
    S.bars(rows, 0.5, rect=(0.22, 0.14, 0.62, 0.6), xmax=300, unit="yrs", label_left=True, dec=0)
    S.fade_in_out(0.3, 0.4)


def s13_voyager(S):
    base(S, xl=(0, 16), yl=(-4.5, 4.5))
    au = 149.6e6
    pts = [("Jupiter", 778.5e6 / au), ("Saturn", 1432e6 / au), ("Uranus", 2867e6 / au), ("Neptune", 4515e6 / au)]
    ax = S.ax
    ax.set_xlim(-12, 198)
    ax.set_ylim(-59, 59)
    ax.axhline(0, color="#3b5476", lw=3, zorder=2)
    ax.scatter([0], [0], s=300, color=AMBER, zorder=6)
    ax.annotate("SUN", (0, 0), xytext=(0, 22), textcoords="offset points", ha="center", fontproperties=BOLD,
                size=22, color=AMBER)
    for i, (n, x) in enumerate(pts):
        ax.scatter([x], [0], s=70, color=COL[n], zorder=6)
        if n in ("Saturn", "Neptune"):
            ax.annotate(n.upper(), (x, 0), xytext=(0, -24 if i % 2 else 22), textcoords="offset points",
                        ha="center", va="top" if i % 2 else "bottom", fontproperties=BOLD, size=17, color=COL[n])
    for v in (0, 50, 100, 150):
        ax.annotate(f"{v} AU", (v, 0), xytext=(0, -60), textcoords="offset points", ha="center",
                    fontproperties=REG, size=17, color=MUTED)
    t_l = S.c("It launched")
    t_ld = S.c("reached one light-day")
    tr, = ax.plot([], [], color=WHITE, lw=2.5, ls=(0, (5, 4)), zorder=3)
    pr = ax.scatter([0], [0], s=0, marker="D", color=WHITE, zorder=7)
    vl = ax.annotate("VOYAGER 1", (0, 0), xytext=(0, 18), textcoords="offset points", ha="center", va="bottom",
                     fontproperties=BOLD, size=20, color=WHITE, alpha=0, zorder=8)

    def up(t):
        g = ease2((t - t_l) / max(t_ld - t_l + 1.0, 1))
        x = 173.1 * g
        tr.set_data([0, x], [0, 0])
        pr.set_offsets([[x, 0]])
        pr.set_sizes([120 * ease((t - t_l) / 0.4)])
        vl.xy = (x, 0)
        vl.set_alpha(ease((t - t_l) / 0.4))
    S.updaters.append(up)
    S.headline("VOYAGER 1", 0.2)
    S.text(0.25, 0.75, "LAUNCHED 5 SEP 1977", t_l, size=34, color=WHITE, box=True)
    S.text(0.25, 0.64, "≈ 11 MILES/S ≈ 17.7 KM/S", S.c("eleven miles"), size=30, color=CYAN, box=True)
    S.text(0.68, 0.75, "2012: ENTERS INTERSTELLAR SPACE", S.c("In twenty twelve"), size=30, color=GREEN, box=True)
    S.text(0.86, 0.36, "18 NOV 2026", t_ld, size=32, color=AMBER, box=True)
    S.text(0.86, 0.28, "1 LIGHT-DAY ≈ 173 AU", t_ld + 0.3, size=30, color=AMBER, box=True)
    S.caption("A COMMAND: ≈ 1 DAY THERE, ≈ 1 DAY BACK", S.c("A command"), color=PINK)
    S.text(0.5, 0.16, "1 AU = Earth-Sun distance", 0.6, S.c("A command") - 0.2, size=20, color=MUTED, font=REG)
    S.fade_in_out(0.3, 0.4)


def km_fmt(v):
    return "0" if v == 0 else f"{v / 1000:,.0f} km"


def s14_marble_voyager(S):
    base(S, xl=(0, 16), yl=(-4.5, 4.5))
    vm = model_m(25.9e9)
    items = [("Neptune", model_m(DIST["Neptune"]), "NEPTUNE", "3.5 km", 0.2, -1),
             ("Voyager", vm, "VOYAGER 1", "≈ 20 km", S.c("Voyager, after"), 1)]
    COL["Voyager"] = WHITE
    t_v = S.c("Voyager, after")
    walk(S, items, [(0, -350, 5000), (t_v - 0.2, -350, 5000), (t_v + 1.6, -1500, 23500)], km_fmt,
         [0, 5000, 10000, 15000, 20000], top_note="Marble model: Earth = 1 cm")
    S.headline("VOYAGER 1 IN THE MARBLE MODEL", 0.2)
    S.caption("THE FARTHEST WE'VE EVER SENT ANYTHING: ≈ 20 KM", S.c("It's the farthest"), color=AMBER)
    S.fade_in_out(0.3, 0.4)


def s15_star(S):
    base(S, xl=(0, 16), yl=(-4.5, 4.5))
    pm = model_m(4.24 * 9.5e12)
    vm = model_m(25.9e9)
    COL["Proxima"] = PINK
    COL["Voyager"] = WHITE
    t_p = S.c("On our marble scale")
    items = [("Voyager", vm, "VOYAGER 1", "20 km", 0.0, -1, t_p + 0.3),
             ("Proxima", pm, "PROXIMA CENTAURI", "≈ 31,500 km", t_p + 1.2, 1)]
    walk(S, items, [(0, -1500, 23500), (t_p - 0.2, -1500, 23500), (t_p + 2.2, -1.2e6, 3.8e7)], km_fmt,
         [0, 10000, 20000, 1e7, 2e7, 3e7], sun=True)
    S.headline("THE NEAREST STAR", 0.2)
    S.text(0.5, 0.18, "NASA: 4.24 light-years · 1 light-year ≈ 9.5 trillion km", S.c("NASA puts"), S.c("two and a half times"),
           size=28, color=WHITE, box=True)
    # three real Earths for scale along the line (12,756 km each, in model metres = km * 1000)
    t_e = S.c("two and a half times")
    for i in range(3):
        c = Circle(((i + 0.5) * EARTH_D * 1000, 0), EARTH_D * 1000 / 2, fill=False, ec=COL["Earth"], lw=2.5,
                   alpha=0, zorder=3)
        S.ax.add_patch(c)
        fade(S, [c], t_e + 0.2 * i, peak=0.9)
    S.text(0.5, 0.18, "≈ 2.5 × THE WIDTH OF THE REAL EARTH (circles)", t_e + 0.1, size=32, color=COL["Earth"], box=True)
    S.caption("AT VOYAGER'S AVERAGE PACE SO FAR: ≈ 76,000 YEARS", S.c("seventy-six thousand"), color=AMBER)
    S.fade_in_out(0.3, 0.4)


def s16_recap(S):
    base(S)
    S.headline("THE SOLAR SYSTEM IF EARTH WERE A MARBLE", 0.2, color=AMBER)
    lines = [("SUN: 1.1 M BALL, 117 M AWAY", "the Sun is", AMBER),
             ("JUPITER: ≈ 610 M OUT", "Jupiter", COL["Jupiter"]),
             ("NEPTUNE: ≈ 3.5 KM", "Neptune", COL["Neptune"]),
             ("VOYAGER 1: ≈ 20 KM", "Our most distant", WHITE),
             ("NEAREST STAR: ≈ 31,500 KM", "the next star", PINK)]
    for i, (s, ph, c) in enumerate(lines):
        S.text(0.5, 0.72 - i * 0.115, s, S.c(ph), size=44, color=c, box=True, pop=True)
    S.fade_in_out(0.3, 0.4)


def s17_outro(S):
    base(S)
    opts = [("The Sun holds 99.8% of the mass", "The Sun holding", AMBER),
            ("Neptune's 4-hour light delay", "Neptune's", CYAN),
            ("Nearest star: 31,500 km on a marble scale", "the nearest star", PINK)]
    S.headline("WHICH SURPRISED YOU MOST?", 0.3)
    for i, (s, ph, c) in enumerate(opts):
        S.text(0.5, 0.68 - i * 0.12, f"{i + 1}. {s}", S.c(ph), size=44, color=c, box=True, pop=True)
    S.text(0.5, 0.2, "SUBSCRIBE TO TRUE SCALE", S.c("subscribe"), size=54, color=WHITE, box=True, pop=True)
    S.fade_in_out(0.3, 0.8)
