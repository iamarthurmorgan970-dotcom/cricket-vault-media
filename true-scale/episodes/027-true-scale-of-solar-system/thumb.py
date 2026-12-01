import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Circle
import matplotlib.patheffects as pe
B = FontProperties(fname="../../fonts/Poppins-Bold.ttf")
fig = plt.figure(figsize=(12.8, 7.2), dpi=100, facecolor="#060d18")
ax = fig.add_axes([0, 0, 1, 1]); ax.set_axis_off()
ax.set_xlim(0, 16); ax.set_ylim(0, 9)
rng = np.random.default_rng(5)
ax.scatter(rng.uniform(0, 16, 260), rng.uniform(0, 9, 260), s=rng.uniform(0.5, 7, 260), color="white", alpha=0.45, lw=0)
# a marble Earth in a hand-sized circle (left), a long dashed line to a pink star (right)
for k, a in ((1.5, 0.12), (1.2, 0.25)):
    ax.add_patch(Circle((2.4, 4.3), 1.25 * k, color="#4c9ff0", alpha=a, lw=0))
ax.add_patch(Circle((2.4, 4.3), 1.25, color="#4c9ff0", lw=0))
ax.add_patch(Circle((2.05, 4.7), 0.35, color="white", alpha=0.35, lw=0))
ax.plot([3.9, 14.4], [4.3, 4.3], color="#ffb703", lw=5, ls=(0, (4, 3)))
ax.scatter([15.0], [4.3], s=2600, marker="*", color="#ff4d8d", edgecolors="white", linewidths=2, zorder=5)
st = [pe.withStroke(linewidth=14, foreground="#060d18")]
fig.text(0.62, 0.76, "EARTH = MARBLE", fontproperties=B, size=78, color="white", ha="center", path_effects=st)
fig.text(0.62, 0.20, "STAR: 31,500 KM", fontproperties=B, size=74, color="#ff4d8d", ha="center", path_effects=st)
fig.savefig("out/thumbnail.png", dpi=100, facecolor="#060d18")
