"""Thumbnail for 045: Pacific map, Hawaii on 31 DEC directly north of Kiritimati on 1 JAN. Run from the episode folder."""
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


def pac(r):
    b = merc(r)
    if r[:, 0].mean() < -30:
        b[:, 0] += 360
    return b


ax.add_collection(PolyCollection([pac(r) for n in C for r in C[n] if n != "India"], facecolors="#24364d",
                                 edgecolors="#3b5476", linewidths=0.6))
w = 56
cx = -157.6 + 360 + w * 0.08
cy = (mercy(21.3) + mercy(1.9)) / 2
ax.set_xlim(cx - w / 2, cx + w / 2)
ax.set_ylim(cy - w * 0.5625 / 2, cy + w * 0.5625 / 2)
for g in range(150, 260, 10):
    ax.axvline(g, color="#132840", lw=1.2, zorder=0)
for la in range(-20, 41, 10):
    ax.axhline(mercy(la), color="#132840", lw=1.2, zorder=0)
st = [pe.withStroke(linewidth=12, foreground="#07111d")]
hx, hy = -157.9 + 360, mercy(21.3)
kx, ky = -157.4 + 360, mercy(1.9)
ax.plot([hx, kx], [hy - 1.2, ky + 1.2], color="white", lw=4, ls=(0, (3, 2)), alpha=0.8)
ax.scatter([hx], [hy], s=500, color="#4cc9f0", edgecolors="white", linewidths=4, zorder=5)
ax.scatter([kx], [ky], s=500, color="#ffb703", edgecolors="white", linewidths=4, zorder=5)
ax.text(hx - 2.0, hy, "31 DEC", fontproperties=B, size=60, color="#4cc9f0", ha="right", va="center",
        path_effects=st)
ax.text(kx - 2.0, ky, "1 JAN", fontproperties=B, size=60, color="#ffb703", ha="right", va="center",
        path_effects=st)
fig.text(0.97, 0.70, "DUE", fontproperties=B, size=120, color="white", ha="right", path_effects=st)
fig.text(0.97, 0.50, "SOUTH.", fontproperties=B, size=120, color="white", ha="right", path_effects=st)
fig.text(0.97, 0.24, "NEXT DAY", fontproperties=B, size=96, color="#ff4d8d", ha="right", path_effects=st)
fig.savefig("out/thumbnail.png", dpi=100, facecolor="#0b1a2b")
