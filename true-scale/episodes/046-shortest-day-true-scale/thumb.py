"""Thumbnail for 046: world map with night at the solstice moment; Utqiagvik 0 HOURS vs Hobart 15 HOURS, 'SAME DAY'.
Run from the episode folder."""
import os, sys
sys.path.insert(0, os.path.abspath("../.."))
os.environ.setdefault("TS_DATA", os.path.expanduser("~/.cache/true-scale"))
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from matplotlib.font_manager import FontProperties
from matplotlib.collections import PolyCollection
from engine.geo import load_world, merc, mercy

B = FontProperties(fname="../../fonts/Poppins-Bold.ttf")
C, _ = load_world()
fig = plt.figure(figsize=(12.8, 7.2), dpi=100, facecolor="#0b1a2b")
ax = fig.add_axes([0, 0, 1, 1]); ax.set_axis_off(); ax.set_facecolor("#0b1a2b")
ax.add_collection(PolyCollection([merc(r) for n in C for r in C[n]], facecolors="#2c4262",
                                 edgecolors="#4f6d94", linewidths=0.6))
# night at 21 Dec 2026 20:50 UTC
ny, nx = 300, 600
ys = np.linspace(mercy(-85), mercy(85), ny)
lats = np.degrees(2 * np.arctan(np.exp(np.radians(ys))) - np.pi / 2)
lons = np.linspace(-200, 220, nx)
LO, LA = np.meshgrid(np.radians(lons), np.radians(lats))
d, s = np.radians(-23.44), np.radians(-(20 + 50 / 60 - 12) * 15 + 0.4)
h = np.degrees(np.arcsin(np.sin(LA) * np.sin(d) + np.cos(LA) * np.cos(d) * np.cos(LO - s)))
img = np.zeros((ny, nx, 4)); img[..., :3] = np.array([3, 8, 16]) / 255
img[..., 3] = 0.72 * np.clip((0.833 - h) / 7, 0, 1)
ax.imshow(img, extent=(-200, 220, ys[0], ys[-1]), origin="lower", zorder=3, aspect="auto")
cx, w = 0, 400
cy = mercy(12)
ax.set_xlim(cx - w / 2, cx + w / 2)
ax.set_ylim(cy - w * 0.5625 / 2, cy + w * 0.5625 / 2)
st = [pe.withStroke(linewidth=14, foreground="#07111d")]
for lon, lat, col in [(-156.8, 71.3, "#ff4d8d"), (147.3, -42.9, "#4cc9f0")]:
    p = merc(np.array([[lon, lat]]))[0]
    ax.scatter([p[0]], [p[1]], s=700, color=col, edgecolors="white", linewidths=5, zorder=6)
p = merc(np.array([[-156.8, 71.3]]))[0]
ax.text(p[0] + 8, p[1] - 4, "0 HOURS", fontproperties=B, size=92, color="#ff4d8d", ha="left", va="top",
        path_effects=st, zorder=8)
p = merc(np.array([[147.3, -42.9]]))[0]
ax.text(p[0] - 8, p[1] + 2, "15 HOURS", fontproperties=B, size=92, color="#4cc9f0", ha="right", va="center",
        path_effects=st, zorder=8)
fig.text(0.5, 0.55, "SAME DAY", fontproperties=B, size=140, color="white", ha="center", va="center",
         path_effects=[pe.withStroke(linewidth=18, foreground="#07111d")], zorder=9)
fig.savefig("out/thumbnail.png", dpi=100, facecolor="#0b1a2b")
