"""Thumbnail: Northeast India (amber) with the UK outline at true size on top, 'BIGGER THAN THE UK'. Run from the episode folder."""
import sys
sys.path.insert(0, "../..")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.collections import PolyCollection
import matplotlib.patheffects as pe
from engine.geo import merc, mercy
from engine.core import COUNTRIES, move
from engine.india import ST, INDIA_POV
from shapely.geometry import Polygon as SPoly
from shapely.ops import unary_union

NE8 = ["Arunachal Pradesh", "Assam", "Nagaland", "Manipur", "Mizoram", "Tripura", "Meghalaya", "Sikkim"]
ne = [r for s in NE8 for r in ST[s]]
def cen(rr):
    g = unary_union([SPoly(r).buffer(0) for r in rr]); return (g.centroid.x, g.centroid.y)
cx, cy = cen(ne)
uk = COUNTRIES["United Kingdom"]
uk_m = move(uk, cen(uk), (cx + 0.3, cy + 0.2), 1.0)
B = FontProperties(fname="../../fonts/Poppins-Bold.ttf")
fig = plt.figure(figsize=(12.8, 7.2), dpi=100, facecolor="#0b1a2b")
ax = fig.add_axes([0, 0, 1, 1]); ax.set_axis_off(); ax.set_facecolor("#0b1a2b")
w = 26.0
ax.set_xlim(cx - 0.33 * w, cx + 0.67 * w)
ax.set_ylim(mercy(cy) - w * 0.29, mercy(cy) + w * 0.27)
ax.add_collection(PolyCollection([merc(r) for n in COUNTRIES for r in COUNTRIES[n]], facecolors="#1a2a3f", edgecolors="#2f4560", lw=1))
ax.add_collection(PolyCollection([merc(r) for r in INDIA_POV], facecolors="#24364d", edgecolors="#3b5476", lw=1))
ax.add_collection(PolyCollection([merc(r) for rs in ST.values() for r in rs], facecolors="#24364d", edgecolors="#3b5476", lw=1))
ax.add_collection(PolyCollection([merc(r) for r in ne], facecolors="#ffb703", edgecolors="#ffb703", lw=2, zorder=3))
ax.add_collection(PolyCollection([merc(r) for r in uk_m], facecolors="#4cc9f0", edgecolors="white", lw=2.5,
                                 alpha=0.55, zorder=4))
st = [pe.withStroke(linewidth=18, foreground="#07111d")]
fig.text(0.76, 0.70, "BIGGER", fontproperties=B, size=120, color="#ffb703", ha="center", va="center", path_effects=st)
fig.text(0.76, 0.46, "THAN", fontproperties=B, size=90, color="white", ha="center", va="center", path_effects=st)
fig.text(0.76, 0.22, "THE UK", fontproperties=B, size=120, color="#4cc9f0", ha="center", va="center", path_effects=st)
fig.text(0.03, 0.92, "INDIA'S NORTHEAST", fontproperties=B, size=40, color="#ffb703", ha="left", path_effects=st)
fig.savefig("out/thumbnail.png", dpi=100, facecolor="#0b1a2b")
