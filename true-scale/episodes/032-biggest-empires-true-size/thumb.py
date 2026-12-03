import sys, os
sys.path.insert(0, os.path.abspath("../.."))
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Circle
from matplotlib.collections import PolyCollection
import matplotlib.patheffects as pe
from engine.geo import load_world, equal_earth
from engine.india import INDIA_POV
B = FontProperties(fname="../../fonts/Poppins-Bold.ttf")
C, _ = load_world()
fig = plt.figure(figsize=(12.8, 7.2), dpi=100, facecolor="#0b1a2b")
ax = fig.add_axes([0, 0, 1, 1]); ax.set_axis_off(); ax.set_facecolor("#0b1a2b")
rings = [equal_earth(r) for n in C if n != "India" for r in C[n]] + [equal_earth(r) for r in INDIA_POV]
ax.add_collection(PolyCollection(rings, facecolors="#24364d", edgecolors="#3b5476", linewidths=0.5))
cx, cy, w = 10, 20, 250
ax.set_xlim(cx - w / 2, cx + w / 2); ax.set_ylim(cy - w * 0.28125, cy + w * 0.28125)
# circles of true area (Equal Earth units; same scale as the video)
lat = np.linspace(-90, 90, 721)
e = np.vstack([equal_earth(np.column_stack([np.full_like(lat, 180.0), lat])),
               equal_earth(np.column_stack([np.full_like(lat, -180.0), lat[::-1]]))])
G = 0.5 * abs(np.dot(e[:, 0], np.roll(e[:, 1], 1)) - np.dot(e[:, 1], np.roll(e[:, 0], 1))) / 510.07
r = lambda a: np.sqrt(a * G / np.pi)
bx, by = equal_earth(np.array([[-62, 8]]))[0]
rx, ry = equal_earth(np.array([[14, 40]]))[0]
ax.add_patch(Circle((bx, by), r(35.5), fc=(1, 0.30, 0.55, 0.55), ec="#ff4d8d", lw=5))
ax.add_patch(Circle((rx, ry), r(5.0), fc=(1, 0.72, 0.01, 0.75), ec="#ffb703", lw=5))
st = [pe.withStroke(linewidth=14, foreground="#07111d")]
ax.text(bx, by, "7×\nBIGGER", fontproperties=B, size=62, color="white", ha="center", va="center",
        linespacing=0.9, path_effects=st)
fig.text(0.97, 0.62, "ROME?", fontproperties=B, size=110, color="#ffb703", ha="right", path_effects=st)
fig.text(0.97, 0.42, "NOT EVEN", fontproperties=B, size=80, color="white", ha="right", path_effects=st)
fig.text(0.97, 0.24, "TOP 10", fontproperties=B, size=96, color="#ff4d8d", ha="right", path_effects=st)
fig.savefig("out/thumbnail.png", dpi=100, facecolor="#0b1a2b")
