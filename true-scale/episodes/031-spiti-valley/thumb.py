import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Rectangle
from matplotlib.font_manager import FontProperties
import matplotlib.patheffects as pe
B = FontProperties(fname="../../fonts/Poppins-Bold.ttf")
fig = plt.figure(figsize=(12.8, 7.2), dpi=100, facecolor="#0b1a2b")
ax = fig.add_axes([0, 0, 1, 1]); ax.set_axis_off(); ax.set_xlim(0, 16); ax.set_ylim(0, 9)
for i, c in enumerate(np.linspace(0, 1, 40)):   # cold sky
    ax.axhspan(i * 9 / 40, (i + 1) * 9 / 40, color=plt.cm.colors.to_hex((0.30 - 0.22 * c, 0.50 - 0.30 * c, 0.70 - 0.38 * c)), zorder=0)
def mtn(pts, col, snow_h):
    ax.add_patch(Polygon(pts, fc=col, ec="#07111d", lw=3, zorder=2))
mtn([[-1, 2], [3.5, 7.4], [6.5, 4.6], [9.5, 8.0], [13, 5.0], [17, 6.8], [17, 2]], "#7d8ea3", 0)
for (x0, x1, px, ph) in [(2.3, 4.8, 3.5, 7.4), (8.3, 10.8, 9.5, 8.0), (16.0, 17.5, 17, 6.8)]:
    ax.add_patch(Polygon([[x0, ph - 1.2], [px, ph], [x1, ph - 1.2], [px + 0.3, ph - 0.9], [px - 0.3, ph - 1.1]],
                         fc="#f1f5f9", ec="none", zorder=3))
# bare desert slopes
xs = np.linspace(0, 16, 200)
ax.fill_between(xs, 0, 3.0 + 0.5 * np.sin(xs * 0.9) + 0.3 * np.sin(xs * 2.3), color="#c9a46b", zorder=4)
ax.fill_between(xs, 0, 1.6 + 0.3 * np.sin(xs * 1.4 + 1), color="#a8834f", zorder=5)
# crossed-out raindrop
ax.add_patch(Circle((13.4, 4.9), 1.05, fc="#4cc9f0", ec="#07111d", lw=4, zorder=7))
ax.add_patch(Polygon([[12.62, 5.3], [13.4, 7.1], [14.18, 5.3]], fc="#4cc9f0", ec="none", zorder=7))
ax.plot([12.2, 14.6], [3.9, 6.9], color="#ff5a5f", lw=16, solid_capstyle="round", zorder=8)
st = [pe.withStroke(linewidth=14, foreground="#07111d")]
fig.text(0.05, 0.80, "A DESERT", fontproperties=B, size=96, color="#ffb703", ha="left", va="center", path_effects=st, zorder=10)
fig.text(0.05, 0.62, "IN THE HIMALAYAS", fontproperties=B, size=60, color="white", ha="left", va="center", path_effects=st, zorder=10)
fig.text(0.68, 0.18, "50 mm RAIN A YEAR", fontproperties=B, size=54, color="white", ha="center", va="center", path_effects=st, zorder=10)
fig.savefig("out/thumbnail.png", dpi=100, facecolor="#0b1a2b")
