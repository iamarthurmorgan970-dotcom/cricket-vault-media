import sys, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Rectangle, Ellipse, Circle
import matplotlib.patheffects as pe

B = FontProperties(fname="../../fonts/Poppins-Bold.ttf")
OCHRE, CHALK = "#c2402c", "#f3e7cf"
fig = plt.figure(figsize=(12.8, 7.2), dpi=100, facecolor="#0b1a2b")
ax = fig.add_axes([0, 0, 1, 1]); ax.set_axis_off()
ax.set_xlim(0, 12.8); ax.set_ylim(0, 7.2)
rng = np.random.default_rng(2)
for k in range(50):
    u = k / 50
    c = np.array([0.78, 0.52, 0.34]) * (0.8 + 0.2 * np.sin(u * 4))
    ax.add_patch(Rectangle((0, 7.2 * u), 12.8, 7.2 / 50 + 0.01, fc=np.clip(c, 0, 1), ec="none"))
for _ in range(60):
    ax.add_patch(Ellipse((rng.uniform(0, 12.8), rng.uniform(0, 7.2)), rng.uniform(0.6, 2.4), rng.uniform(0.15, 0.4),
                         fc=["#c98d5f", "#a96c45", "#d49c6c"][rng.integers(3)], ec="none", alpha=0.35))
ax.add_patch(Rectangle((0, 0), 12.8, 7.2, fc="#000000", ec="none", alpha=0.18))


def line(xs, ys, lw=7, c=OCHRE):
    ax.plot(xs, ys, color=c, lw=lw, solid_capstyle="round")


# one big charging bison painted on the right
x, y, s = 10.2, 4.3, 1.6
ax.add_patch(Ellipse((x, y), 2.0 * s, 0.9 * s, fc=OCHRE, ec=OCHRE))
ax.add_patch(Ellipse((x - 1.25 * s, y + 0.15 * s), 0.7 * s, 0.5 * s, fc=OCHRE, ec=OCHRE))
line([x - 1.2 * s, x - 1.45 * s], [y + 0.35 * s, y + 0.75 * s], 9)
line([x - 1.45 * s, x - 1.6 * s], [y + 0.35 * s, y + 0.7 * s], 9)
line([x + 0.1 * s, x - 0.2 * s], [y + 0.45 * s, y + 0.8 * s], 16)
line([x + s, x + 1.35 * s], [y + 0.1 * s, y - 0.2 * s], 7)
for k in (-0.32, -0.18, 0.18, 0.32):
    line([x + k * 2 * s, x + k * 2 * s + 0.05 * s], [y - 0.27 * s, y - 0.45 * s - 0.55 * s], 10)
# small dancers in white along the bottom
for i in range(6):
    hx, hy, hs = 7.6 + i * 0.85, 0.35, 0.75
    ax.add_patch(Circle((hx, hy + 1.35 * hs), 0.13, fc=CHALK, ec=CHALK))
    line([hx, hx], [hy + 1.2 * hs, hy + 0.55 * hs], 5, CHALK)
    line([hx - 0.3 * hs, hx, hx + 0.3 * hs], [hy + 1.35 * hs, hy + 1.0 * hs, hy + 1.35 * hs], 4, CHALK)
    line([hx - 0.3 * hs, hx, hx + 0.3 * hs], [hy, hy + 0.55 * hs, hy + 0.1 * hs], 4, CHALK)
st = [pe.withStroke(linewidth=16, foreground="#07111d")]
fig.text(0.04, 0.72, "STONE AGE", fontproperties=B, size=118, color="white", ha="left", path_effects=st)
fig.text(0.04, 0.42, "ART", fontproperties=B, size=190, color="#ffb703", ha="left", path_effects=st)
fig.text(0.04, 0.12, "BHIMBETKA, INDIA", fontproperties=B, size=52, color="#4cc9f0", ha="left", path_effects=st)
fig.savefig("out/thumbnail.png", dpi=100, facecolor="#0b1a2b")
