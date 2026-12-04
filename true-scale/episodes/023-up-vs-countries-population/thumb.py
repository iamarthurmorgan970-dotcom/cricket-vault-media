"""Thumbnail: Uttar Pradesh (amber) in India, with '#6 IN THE WORLD'. Run from the episode folder."""
import sys
sys.path.insert(0, "../..")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.collections import PolyCollection
import matplotlib.patheffects as pe
from engine.geo import merc, mercy
from engine.india import ST, INDIA_POV
from shapely.geometry import Polygon as SPoly
from shapely.ops import unary_union

up = ST["Uttar Pradesh"]
g = unary_union([SPoly(r).buffer(0) for r in up]); cx, cy = g.centroid.x, g.centroid.y
B = FontProperties(fname="../../fonts/Poppins-Bold.ttf")
fig = plt.figure(figsize=(12.8, 7.2), dpi=100, facecolor="#0b1a2b")
ax = fig.add_axes([0, 0, 1, 1]); ax.set_axis_off(); ax.set_facecolor("#0b1a2b")
w = 30.0
ax.set_xlim(cx - 0.36 * w, cx + 0.64 * w)
ax.set_ylim(mercy(cy) - w * 0.33, mercy(cy) + w * 0.23)
ax.add_collection(PolyCollection([merc(r) for r in INDIA_POV], facecolors="#24364d", edgecolors="#3b5476", lw=1))
ax.add_collection(PolyCollection([merc(r) for rs in ST.values() for r in rs], facecolors="#24364d", edgecolors="#3b5476", lw=1))
ax.add_collection(PolyCollection([merc(r) for r in up], facecolors="#ffb703", edgecolors="white", lw=4, zorder=3))
st = [pe.withStroke(linewidth=18, foreground="#07111d")]
fig.text(0.375, 0.57, "UP", fontproperties=B, size=84, color="#07111d", ha="center", va="center")
fig.text(0.72, 0.70, "#6", fontproperties=B, size=230, color="#ffb703", ha="center", va="center", path_effects=st)
fig.text(0.72, 0.33, "IN THE", fontproperties=B, size=80, color="white", ha="center", va="center", path_effects=st)
fig.text(0.72, 0.15, "WORLD", fontproperties=B, size=104, color="#7ae582", ha="center", va="center", path_effects=st)
fig.text(0.03, 0.05, "TRUE SCALE", fontproperties=B, size=34, color="#ffb703", ha="left", path_effects=st)
fig.savefig("out/thumbnail.png", dpi=100, facecolor="#0b1a2b")
