import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
from matplotlib.font_manager import FontProperties
import matplotlib.patheffects as pe
B = FontProperties(fname="../../fonts/Poppins-Bold.ttf")
fig = plt.figure(figsize=(12.8, 7.2), dpi=100, facecolor="#0b1a2b")
ax = fig.add_axes([0, 0, 1, 1]); ax.set_axis_off(); ax.set_xlim(0, 16); ax.set_ylim(0, 9)
for i, c in enumerate(np.linspace(0, 1, 40)):
    ax.axhspan(i * 9 / 40, (i + 1) * 9 / 40, color=plt.cm.colors.to_hex((0.04 + 0.12 * c, 0.10 + 0.08 * c, 0.17 + 0.12 * c)), zorder=0)
def mtn(x0, x1, peak, h, col, snow=0.28):
    ax.add_patch(Polygon([[x0, 0], [peak, h], [x1, 0]], fc=col, ec="#07111d", lw=3, zorder=2))
    s = snow
    ax.add_patch(Polygon([[peak - (peak - x0) * s, h * (1 - s)], [peak, h], [peak + (x1 - peak) * s, h * (1 - s)],
                          [peak + 0.3, h * (1 - s) + 0.35], [peak - 0.2, h * (1 - s) + 0.1], [peak - 0.6, h * (1 - s) + 0.4]],
                         fc="#f1f5f9", ec="none", zorder=3))
# left: valley between two slopes, greyed, with a red X
mtn(-2.5, 5.0, 1.0, 5.6, "#3d5a4a", 0.5)
mtn(3.0, 9.0, 6.6, 5.0, "#3d5a4a", 0.5)
ax.plot([1.6, 6.0], [2.0, 5.4], color="#ff5a5f", lw=22, solid_capstyle="round", zorder=6)
ax.plot([1.6, 6.0], [5.4, 2.0], color="#ff5a5f", lw=22, solid_capstyle="round", zorder=6)
# right: bright snowy summit with a flag
mtn(7.6, 17.5, 12.0, 5.6, "#2b8fb3", 0.35)
ax.plot([12.0, 12.0], [5.6, 6.6], color="white", lw=4, zorder=5)
ax.add_patch(Polygon([[12.0, 6.6], [12.9, 6.3], [12.0, 6.0]], fc="#ffb703", ec="none", zorder=5))
rng = np.random.default_rng(3)
xs, ys = rng.uniform(0, 16, 90), rng.uniform(0, 9, 90)
ax.scatter(xs, ys, s=rng.uniform(6, 30, 90), color="white", alpha=0.6, zorder=4)
st = [pe.withStroke(linewidth=12, foreground="#07111d")]
fig.text(0.24, 0.10, "HAR KI DUN", fontproperties=B, size=60, color="#7ae582", ha="center", path_effects=st, zorder=10)
fig.text(0.735, 0.10, "CHANDRASHILA", fontproperties=B, size=50, color="#4cc9f0", ha="center", path_effects=st, zorder=10)
fig.text(0.5, 0.85, "ONLY ONE IN WINTER", fontproperties=B, size=80, color="#ffb703", ha="center", va="center", path_effects=st, zorder=10)
fig.savefig("out/thumbnail.png", dpi=100, facecolor="#0b1a2b")
