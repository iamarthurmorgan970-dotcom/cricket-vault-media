"""032 History's Biggest Empires at Their True Size. Each function takes the Scene S; S.c("phrase") is when the
narrator says it. Every map is Equal Earth (equal area). Empires are shown as CIRCLES OF THE SAME AREA, not as
borders: the circle is placed over the empire's heartland only as a reference, and the screen says so.
Figures: Wikipedia "List of largest empires" (Taagepera-based tables), Britannica (Mongol empire), Guinness
(largest contiguous empire), Wikipedia "Demographics of the British Empire", Wikipedia "Mughal Empire",
History.com (Britain overtook Russia c. 1840), High Commission of India fact sheet (India 3,287,590 km²).
India is always drawn with engine.india.INDIA_POV."""
from engine.core import *
from engine.core import Scene
from engine.india import INDIA_POV
from engine.extras import dot
from matplotlib.patches import Circle, Polygon as MPoly

NOT_INDIA = [n for n in COUNTRIES if n != "India"]
EE = equal_earth
GOLD, RED = "#ffd166", "#ff5a5f"

# projected units per km² (Equal Earth is equal-area: the whole globe = 510.07M km²)
_lat = np.linspace(-90, 90, 721)
_edge = np.vstack([EE(np.column_stack([np.full_like(_lat, 180.0), _lat])),
                   EE(np.column_stack([np.full_like(_lat, -180.0), _lat[::-1]]))])
_x, _y = _edge[:, 0], _edge[:, 1]
GLOBE_UNITS = 0.5 * abs(np.dot(_x, np.roll(_y, 1)) - np.dot(_y, np.roll(_x, 1)))
PER_MKM2 = GLOBE_UNITS / 510.07          # units per million km²


def radius(mkm2):
    return np.sqrt(mkm2 * PER_MKM2 / np.pi)


def P(lon, lat):
    return EE(np.array([[lon, lat]]))[0]


def fade(S, arts, t0, t1=None, peak=1.0, dur=0.6):
    t1 = S.T + 1 if t1 is None else t1

    def up(t):
        a = min(ease((t - t0) / dur), ease((t1 - t) / dur)) * peak
        for x in arts:
            x.set_alpha(a)
    S.updaters.append(up)


def basemap(S, keys=None, india_hl=None):
    lines = []
    for lat in range(-80, 81, 20):
        lon = np.linspace(-180, 180, 181)
        lines.append(EE(np.column_stack([lon, np.full_like(lon, lat)])))
    for lon in range(-180, 181, 30):
        lat = np.linspace(-90, 90, 91)
        lines.append(EE(np.column_stack([np.full_like(lat, lon), lat])))
    S.ax.add_collection(LineCollection(lines, colors=GRID, linewidths=0.8, zorder=0.5))
    S.ax.add_patch(MPoly(_edge, closed=True, fc="none", ec=EDGE, lw=1.5, zorder=0.6))
    S.world(proj=EE, names=NOT_INDIA, lw=0.4)
    S.rings(INDIA_POV, proj=EE, fc=LAND, ec=EDGE, lw=0.4, z=1.1, alpha=1)
    if india_hl:
        S.highlight(INDIA_POV, PINK, india_hl[0], india_hl[1], proj=EE, peak=0.9, z=4.5)
    S.camera(keys or [(0, 0, 0, 390), (S.T, 0, 0, 378)])


def blob(S, lon, lat, mkm2, color, label, t0, t1=None, sub=None, grow=1.2, size=26, fill=0.38, dy=0):
    """A circle with exactly the empire's area, growing in at t0."""
    cx, cy = P(lon, lat)
    r = radius(mkm2)
    c = Circle((cx, cy), r, fc=(0, 0, 0, 0), ec=(0, 0, 0, 0), lw=2.5, zorder=6)
    S.ax.add_patch(c)
    tx = S.ax.text(cx, cy + dy, label, fontproperties=BOLD, size=size, color=WHITE, ha="center", va="center",
                   zorder=8, alpha=0, bbox=dict(boxstyle="round,pad=0.3", fc="#07111d", ec="none", alpha=0))
    st = S.ax.text(cx, cy + dy - size * 0.32, sub or "", fontproperties=BOLD, size=size * 0.75, color=color,
                   ha="center", va="top", zorder=8, alpha=0)
    t1 = S.T + 1 if t1 is None else t1

    def up(t):
        a = min(ease((t - t0) / 0.4), ease((t1 - t) / 0.4))
        c.set_radius(r * max(ease2((t - t0) / grow), 0.001))
        c.set_facecolor((*matplotlib.colors.to_rgb(color), fill * a))
        c.set_edgecolor((*matplotlib.colors.to_rgb(color), a))
        tx.set_alpha(a)
        tx.get_bbox_patch().set_alpha(0.7 * a)
        st.set_alpha(a)
    S.updaters.append(up)
    return c


def note(S, t0, t1=None, s="Circle = the empire's area, not its borders"):
    S.text(0.5, 0.035, s, t0, t1, size=22, color=MUTED, font=REG)


# ------------------------------------------------------------------ scenes
def s01_hook(S):
    basemap(S)
    blob(S, 14, 40, 5.0, AMBER, "ROME", S.c("At its peak"), sub="≈ 5.0M km²")
    blob(S, -60, 10, 35.5, PINK, "BIGGEST EMPIRE", S.c("The biggest empire"), sub="≈ 35.5M km²", size=30)
    S.headline("ROME ISN'T EVEN IN THE TOP 10", S.c("and Rome doesn't"), S.c("Today,"), color=AMBER)
    S.caption("≈ 7× bigger than Rome", S.c("about seven times"), S.c("Today,"), color=PINK)
    S.headline("HISTORY'S BIGGEST EMPIRES AT TRUE SIZE", S.c("Today,"))
    note(S, S.c("At its peak"))
    S.brand()
    S.fade_in_out(0.4, 0.3)


def s02_title(S):
    basemap(S)
    S.text(0.5, 0.57, "HISTORY'S BIGGEST EMPIRES", 0.2, size=72, pop=True, box=True)
    S.text(0.5, 0.44, "AT THEIR TRUE SIZE", 0.5, size=90, color=AMBER, pop=True, box=True)
    S.fade_in_out(0.3, 0.4)


def s03_rules(S):
    t_map = S.c("One more rule")
    # Mercator world that fades out, Equal Earth world that fades in
    mpc = S.world(proj=merc, lw=0.4, alpha=1)
    S.rings(INDIA_POV, proj=merc, fc=LAND, ec=EDGE, lw=0.4, z=1.1, alpha=1)
    merc_arts = [mpc, S.ax.collections[-1]]
    lines = []
    for lat in range(-80, 81, 20):
        lon = np.linspace(-180, 180, 181)
        lines.append(EE(np.column_stack([lon, np.full_like(lon, lat)])))
    eq = [S.world(proj=EE, names=NOT_INDIA, lw=0.4, alpha=0),
          S.rings(INDIA_POV, proj=EE, fc=LAND, ec=EDGE, lw=0.4, z=1.1, alpha=0)]
    t_eq = S.c("Every map in this")
    for a in merc_arts:
        a.set_alpha(0.18)

    def up(t):
        m = 0.18 if t < t_map else (1.0 if t < t_eq else max(1 - (t - t_eq) / 0.8, 0))
        for a in merc_arts:
            a.set_alpha(m)
        for a in eq:
            a.set_alpha(ease((t - t_eq) / 0.8))
    S.updaters.append(up)
    S.camera([(0, 0, 10, 400), (S.T, 0, 5, 390)])
    S.headline("HOW DO YOU MEASURE AN EMPIRE?", 0.3, t_map)
    S.text(0.5, 0.68, "Land it CONTROLLED, not land it claimed", S.c("It counts the dry"), t_map, size=46,
           color=AMBER, box=True, pop=True)
    S.text(0.5, 0.55, "c. 1800: ≈ 20% of the world's land claimed but not controlled", S.c("Around eighteen"),
           t_map, size=36, color=WHITE, box=True)
    S.text(0.5, 0.42, "Estimates differ: we show ranges", S.c("And every figure"), t_map, size=40, color=CYAN,
           box=True)
    S.caption("Based on Rein Taagepera's estimates", S.c("political scientist"), t_map, color=MUTED, size=28)
    S.headline("MERCATOR: LAND NEAR THE POLES BLOWN UP", t_map, t_eq, color=PINK)
    S.headline("EQUAL AREA: TRUE SIZE", t_eq, color=GREEN)
    S.brand()
    S.fade_in_out(0.3, 0.3)


def s04_rome(S):
    basemap(S, keys=[(0, 0, 0, 390), (S.c("Here is that"), 45, 30, 200), (S.T, 45, 30, 190)],
            india_hl=(S.c("India today"), None))
    blob(S, 14, 40, 5.0, AMBER, "ROME, 117 AD", S.c("In the year"), sub="≈ 5.0M km²", size=24)
    S.headline("THE ROMAN EMPIRE AT ITS PEAK", 0.3, S.c("What made Rome"))
    S.bars([("Roman Empire (117)", 5.0, AMBER, S.c("one and a half")),
            ("India today", 3.29, PINK, S.c("India today"))],
           S.c("one and a half"), rect=(0.06, 0.14, 0.36, 0.22), xmax=7)
    S.headline("≈ 30% OF ALL PEOPLE (c. 150 AD)", S.c("What made Rome"), color=GREEN)
    note(S, S.c("Here is that"))
    S.brand()
    S.fade_in_out(0.3, 0.3)


def s05_ancient(S):
    basemap(S, keys=[(0, 60, 11, 236), (S.T, 60, 11, 226)])
    blob(S, 55, 31, 5.5, VIOLET, "PERSIA", S.c("the Achaemenid"), sub="≈ 5.5M km²", size=22)
    blob(S, 108, 33, 6.5, CYAN, "HAN CHINA", S.c("Eastern Han"), sub="≈ 6.5M km²", size=22)
    blob(S, 14, 40, 5.0, AMBER, "ROME", 0.4, sub="≈ 5.0M km²", size=22)
    S.headline("ROME WASN'T THE FIRST GIANT", 0.3)
    S.bars([("Achaemenid Persia (500 BC)", 5.5, VIOLET, S.c("the Achaemenid")),
            ("Alexander's Macedonia (323 BC)", 5.2, GOLD, S.c("Alexander the Great")),
            ("Roman Empire (117 AD)", 5.0, AMBER, S.c("Alexander the Great") + 0.6),
            ("Eastern Han China (100 AD)", 6.5, CYAN, S.c("Eastern Han"))],
           S.c("the Achaemenid"), rect=(0.06, 0.12, 0.4, 0.44), xmax=8.5)
    note(S, 0.6)
    S.brand()
    S.fade_in_out(0.3, 0.3)


def s06_india(S):
    basemap(S, keys=[(0, 76, 20, 130), (S.T, 76, 20, 122)], india_hl=(S.c("India today"), None))
    blob(S, 77, 25, 4.0, GOLD, "MUGHALS 1690", S.c("about four million"), sub="≈ 4.0M km²", size=24, fill=0.25)
    S.headline("INDIA'S OWN GIANTS", 0.3, S.c("And the Mughal"))
    S.headline("MUGHAL EMPIRE > INDIA TODAY", S.c("That's bigger"), color=GOLD)
    S.bars([("Maurya (c. 250 BC)", [(3.4, AMBER), (1.6, "#8a6a1a")], AMBER, S.c("The Maurya")),
            ("Delhi Sultanate (1312)", 3.2, CYAN, S.c("The Delhi")),
            ("Mughal Empire (1690)", 4.0, GOLD, S.c("about four million")),
            ("India today", 3.29, PINK, S.c("India today"))],
           S.c("The Maurya"), rect=(0.05, 0.12, 0.33, 0.44), xmax=6.5)
    S.text(0.05, 0.62, "Maurya: 3.4 to 5.0M km² (estimates vary)", S.c("The Maurya"), S.c("about four million"),
           size=22, color=AMBER, ha="left")
    S.caption("c. 1700: about 1 in 4 people on Earth", S.c("Around the year"), color=GOLD)
    note(S, S.c("about four million"), S.c("Around the year"))
    S.brand()
    S.fade_in_out(0.3, 0.3)


def s07_caliphates(S):
    basemap(S, keys=[(0, 30, 28, 240), (S.T, 30, 28, 228)])
    blob(S, 44, 30, 6.4, CYAN, "RASHIDUN 655", S.c("the Rashidun"), S.c("Just sixty"), sub="≈ 6.4M km²", size=22)
    blob(S, 40, 30, 11.1, GREEN, "UMAYYAD 720", S.c("Just sixty"), sub="≈ 11.1M km²", size=24)
    blob(S, 14, 40, 5.0, AMBER, "ROME", 0.4, sub="5.0M", size=20)
    S.headline("THE SCALE JUMPS", 0.3)
    S.bars([("Rome (117)", 5.0, AMBER, 0.6),
            ("Rashidun (655)", 6.4, CYAN, S.c("the Rashidun")),
            ("Umayyad (720)", 11.1, GREEN, S.c("Just sixty")),
            ("Abbasid (750)", 11.1, VIOLET, S.c("The Abbasids"))],
           0.6, rect=(0.06, 0.14, 0.36, 0.44), xmax=14)
    S.caption("More than double Rome, in under a century", S.c("That's more than"), color=GREEN)
    note(S, 0.6)
    S.brand()
    S.fade_in_out(0.3, 0.3)


def s08_mongol(S):
    basemap(S, keys=[(0, 60, 35, 300), (S.T, 60, 35, 285)])
    blob(S, 80, 45, 24.0, PINK, "MONGOL EMPIRE", S.c("Estimates put"), sub="23 to 24M km²", size=30, fill=0.3)
    S.headline("THE MONGOLS: FOUNDED 1206", 0.3, S.c("Estimates put"))
    dot(S, 140, 38, "PACIFIC", S.c("Pacific Ocean"), color=CYAN, proj=EE, dy=3, t1=S.c("Estimates put") + 1)
    dot(S, 28, 45, "DANUBE", S.c("Danube River"), color=CYAN, proj=EE, dy=3, t1=S.c("Estimates put") + 1)
    dot(S, 51, 27, "PERSIAN GULF", S.c("Persian Gulf"), color=CYAN, proj=EE, dy=-8, t1=S.c("Estimates put") + 1)
    S.headline("LARGEST CONTIGUOUS LAND EMPIRE IN HISTORY", S.c("That makes it"), color=PINK)
    S.caption("One unbroken block: ≈ 5× Rome", S.c("One unbroken"), color=AMBER)
    note(S, S.c("Estimates put"), S.c("One unbroken"))
    S.brand()
    S.fade_in_out(0.3, 0.3)


def s09_split(S):
    basemap(S, keys=[(0, 60, 35, 300), (S.T, 75, 35, 260)])
    blob(S, 80, 45, 24.0, PINK, "", 0.0, S.c("One of those") + 0.5, fill=0.12, grow=0.01)
    blob(S, 108, 34, 11.0, CYAN, "YUAN (CHINA)", S.c("One of those"), sub="≈ 11.0M km²", size=24)
    blob(S, 14, 40, 5.0, AMBER, "ROME", S.c("more than twice"), sub="5.0M", size=20)
    S.headline("IT DIDN'T STAY IN ONE PIECE", 0.3, S.c("One of those"))
    S.text(0.5, 0.75, "1260: Kublai Khan takes the throne, a turning point", S.c("Britannica calls"),
           S.c("One of those"), size=34, box=True, color=WHITE)
    S.headline("ONE FRAGMENT > 2× ROME", S.c("A single fragment"), color=CYAN)
    note(S, 0.5)
    S.brand()
    S.fade_in_out(0.3, 0.3)


def s10_qing_spain(S):
    basemap(S, keys=[(0, 60, 30, 300), (S.T, 55, 30, 290)])
    blob(S, 100, 38, 14.7, GOLD, "QING 1790", S.c("China's Qing"), sub="≈ 14.7M km²", size=24)
    S.headline("THE 1700s AND 1800s", 0.3)
    S.bars([("Qing dynasty (1790)", 14.7, GOLD, S.c("China's Qing")),
            ("People's Republic of China (1950)", 9.7, RED, S.c("the People's")),
            ("Spanish Empire (1810)", 13.7, VIOLET, S.c("the Spanish Empire"))],
           S.c("China's Qing"), rect=(0.06, 0.14, 0.36, 0.33), xmax=19)
    S.text(0.75, 0.2, "c. 1800: ≈ 37% of the world's people", S.c("And by eighteen"), S.c("Meanwhile"),
           size=32, color=GOLD, box=True)
    note(S, S.c("China's Qing"))
    S.brand()
    S.fade_in_out(0.3, 0.3)


def s11_russia(S):
    basemap(S, keys=[(0, 70, 40, 320), (S.T, 75, 45, 300)])
    S.highlight(["Russia"], RED, S.c("And Russia today"), proj=EE, peak=0.85, z=4.5)
    S.headline("RUSSIA: AN EMPIRE BUILT OVER LAND", 0.3)
    S.bars([("Mongol Empire (peak)", 24.0, PINK, S.c("almost the size")),
            ("Russian Empire (1895)", 22.8, AMBER, S.c("By eighteen ninety")),
            ("Soviet Union (1945)", 22.3, VIOLET, S.c("The Soviet Union")),
            ("Russia today", 17.1, RED, S.c("And Russia today"))],
           S.c("By eighteen ninety"), rect=(0.06, 0.17, 0.36, 0.44), xmax=29)
    S.caption("≈ a quarter less than the old empire", S.c("That's about a quarter"), color=RED)
    S.brand()
    S.fade_in_out(0.3, 0.3)


def s12_british(S):
    basemap(S)
    blob(S, -40, 15, 35.5, PINK, "BRITISH EMPIRE 1920", S.c("By nineteen twenty"), sub="≈ 35.5M km²", size=30,
         fill=0.32)
    S.headline("NUMBER 1: THE BRITISH EMPIRE", 0.3)
    S.text(0.5, 0.78, "c. 1840: overtakes Russia as the largest", S.c("Around eighteen forty"),
           S.c("By nineteen twenty"), size=36, box=True, color=AMBER)
    S.text(0.74, 0.3, "≈ 1/4 of all land\noutside Antarctica", S.c("roughly a quarter"), size=36, box=True,
           color=WHITE)
    S.caption("1913: ≈ 412 million people, about 23% of the world", S.c("And in nineteen thirteen"), color=GREEN)
    note(S, S.c("By nineteen twenty"), S.c("And in nineteen thirteen"))
    S.brand()
    S.fade_in_out(0.3, 0.3)


def s13_lineup(S):
    S.headline("PEAK LAND AREA, MILLION KM²", 0.3, y=0.93, size=40)
    rows = [("British", 35.5, PINK, S.c("British")),
            ("Mongol", 24.0, PINK, S.c("Mongol")),
            ("Russian", 22.8, AMBER, S.c("Russian")),
            ("Qing", 14.7, GOLD, S.c("Qing")),
            ("Spanish", 13.7, VIOLET, S.c("Spanish")),
            ("French (colonial)", 11.5, CYAN, S.c("French colonial")),
            ("Abbasid", 11.1, GREEN, S.c("Abbasid")),
            ("Umayyad", 11.1, GREEN, S.c("Umayyad")),
            ("Yuan", 11.0, CYAN, S.c("Yuan")),
            ("Achaemenid", 5.5, MUTED, S.c("next to Persia")),
            ("Macedonian", 5.2, MUTED, S.c("Alexander and")),
            ("Ottoman", 5.2, MUTED, S.c("the Ottomans")),
            ("ROME", 5.0, AMBER, S.c("Rome, at five"))]
    S.bars(rows, 0.5, rect=(0.27, 0.07, 0.62, 0.78), xmax=42, label_left=True, unit="")
    S.text(0.75, 0.42, "9 empires over 10M km²", S.c("That's nine"), S.c("Rome, at five"), size=34, color=WHITE,
           box=True)
    S.text(0.72, 0.2, "British ≈ 7× Rome", S.c("The British Empire was"), size=44, color=PINK, box=True,
           pop=True)
    S.text(0.5, 0.86, "Not every empire on the list is shown", S.c("Then a big gap"), size=24, color=MUTED, font=REG)
    S.brand()
    S.fade_in_out(0.3, 0.3)


def s14_people(S):
    S.headline("BY SHARE OF THE WORLD'S PEOPLE", 0.3, y=0.9)
    S.bars([("Qing (1800)", 37, GOLD, S.c("The Qing ruled")),
            ("Mongol (1290)", 31, PINK, S.c("The Mongols")),
            ("Rome (150)", 30, AMBER, S.c("Rome, about")),
            ("Mughal (1700)", 24, GOLD, S.c("The Mughals")),
            ("British (1938)", 23, PINK, S.c("And the British"))],
           S.c("The Qing ruled"), rect=(0.3, 0.2, 0.55, 0.55), xmax=45, label_left=True, unit="%", dec=0)
    S.caption("Biggest by land is NOT biggest by people", S.c("Land and people"), color=AMBER)
    S.brand()
    S.fade_in_out(0.3, 0.3)


def s15_caveat(S):
    basemap(S)
    S.headline("ONE HONEST CAVEAT", 0.3)
    S.text(0.5, 0.7, "Estimates for each empire's single best year", S.c("These numbers"), size=40, box=True)
    S.text(0.5, 0.58, "Edges are fuzzy: indirect rule, thinly populated land", S.c("the edges are hard"),
           size=36, box=True, color=MUTED)
    S.bars([("Maurya Empire", [(3.4, AMBER), (1.6, "#8a6a1a")], AMBER, S.c("like the Maurya"))],
           S.c("like the Maurya"), rect=(0.3, 0.32, 0.4, 0.08), xmax=6.5)
    S.text(0.5, 0.25, "3.4 to 5.0M km²", S.c("like the Maurya"), size=32, color=AMBER)
    S.caption("A rough ranking, not a scoreboard", S.c("So treat the order"), color=CYAN)
    S.brand()
    S.fade_in_out(0.3, 0.3)


def s16_outro(S):
    basemap(S)
    S.headline("WHICH SURPRISED YOU MOST?", 0.3, color=AMBER)
    S.text(0.5, 0.66, "Rome out of the top 10", S.c("Rome falling"), size=46, box=True, color=AMBER)
    S.text(0.5, 0.53, "Mughals bigger than India today", S.c("the Mughals beating"), size=46, box=True, color=GOLD)
    S.text(0.5, 0.40, "Mongols: one unbroken empire", S.c("or the Mongols"), size=46, box=True, color=PINK)
    S.text(0.5, 0.2, "SUBSCRIBE TO TRUE SCALE", S.c("subscribe"), size=56, box=True, pop=True)
    S.fade_in_out(0.3, 0.6)
