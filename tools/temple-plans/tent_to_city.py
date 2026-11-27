"""Figure for page 2: Israel's sanctuary from the tabernacle to the new Jerusalem.

Five panels, each plan scaled to fit its panel (each has its own scale bar). The
entrance is on the LEFT in every plan: these sanctuaries face east, so east is
left, and (the map turned half round) south is at the top.

Measurements, all in cubits (1 cubit is taken as 1.5 ft, the NET's conversion):
  Tabernacle  Exodus 26-27: court 100 x 50, gate 20 on the east; tent 30 x 10
              (20 frames of 1.5 on each long side); veil under the clasps, so the
              most holy place is 10 x 10 (x 10 high); altar 5 x 5. The tent's
              usual placement: most holy place centred in the western half-court.
  Solomon     1 Kings 6-7: porch 10 deep x 20; main hall 40 x 20; inner
              sanctuary 20 x 20 x 20 (6:20); side chambers 5/6/7 wide; pillars
              12 cubits round (7:15); the Sea 10 across, at the south-east (7:23,39);
              bronze altar 20 x 20 (2 Chronicles 4:1). Wall thickness is not given;
              drawn at 6, as in Ezekiel 41:5. No court dimensions are given.
  Herod       Mishnah Middot: mount 500 x 500, largest space south, then east,
              north, west (2:1); Court of Women 135 x 135 (2:5); inner court
              187 x 135 (5:1-2); altar 32 x 32 (3:1); sanctuary 100 x 100, 70 wide
              behind (4:6-7); holy place 40 x 20, holy of holies 20 x 20 (4:7).
  Ezekiel     Ezekiel 40-42: wall 500 x 500 (42:15-20); gates 50 x 25 on E, N, S
              (40:6-37), 100 apart (40:19, 23, 27); inner court 100 x 100 with the
              altar (40:47); temple 100 long (41:13): porch 20 x 12, nave 40 x 20,
              inner room 20 x 20 (40:48-41:4); building to the west 70 x 90 inside
              5-cubit walls (41:12); the river from under the threshold, south of
              the altar, east under the east gate (47:1-2).
  Revelation  21:16 a cube of 12,000 stadia; 12 gates, three on each side (21:12-13);
              no temple (21:22). Not to scale.
"""
import math
import sys
from svg import *

W, H = 1250, 470
PANEL_W = W / 5
TOP = 74           # plan area starts here
PLAN_H = 250       # plan area height
MID = TOP + PLAN_H / 2
CUBIT_FT = 1.5

out = []


def panel_head(i, title, sub):
    cx = PANEL_W * i + PANEL_W / 2
    out.append(text(cx, 30, title, size=24, anchor="middle", weight="bold"))
    out.append(text(cx, 54, sub, size=17, anchor="middle", fill=GREY, style="italic"))


def panel_foot(i, gold, sbar_units, s, extra_rows=()):
    cx = PANEL_W * i + PANEL_W / 2
    y = TOP + PLAN_H + 26
    if sbar_units:
        out.append(scale_bar(cx - sbar_units * s / 2, y, s, sbar_units,
                             f"{sbar_units} cubits ({int(sbar_units * CUBIT_FT)} ft)"))
    y += 34
    # gold swatch + most-holy-place size
    out.append(text(cx, y, gold, size=19, anchor="middle", fill=HOLIEST_EDGE, weight="bold"))
    for k, r in enumerate(extra_rows):
        out.append(text(cx, y + 24 + 22 * k, r, size=17, anchor="middle", fill=GREY,
                        family=SANS))


def callout(x1, y1, x2, y2, s, anchor="start", size=18):
    out.append(line(x1, y1, x2, y2, stroke=GREY, sw=0.9))
    dx = 4 if anchor == "start" else -4
    out.append(text(x2 + dx, y2 + 5, s, size=size, anchor=anchor, fill=INK, family=SANS))


# ---------- 1. Tabernacle ----------
panel_head(0, "Tabernacle", "Exodus 25–27")
s = 2.15
ox = PANEL_W * 0 + (PANEL_W - 100 * s) / 2 + 6
oy = MID - 25 * s
X = lambda c: ox + c * s
Y = lambda c: oy + c * s
out.append(rect(X(0), Y(0), 100 * s, 50 * s, fill=COURT, stroke=WALL, sw=2))
out.append(line(X(0), Y(15), X(0), Y(35), stroke=COURT, sw=4))          # the gate, 20 wide
out.append(rect(X(22.5), Y(22.5), 5 * s, 5 * s, fill="#8a5a2b", stroke="none"))   # altar
out.append(circle(X(38), Y(25), 1.8 * s, fill=WATER))                    # basin
out.append(rect(X(50), Y(20), 20 * s, 10 * s, fill=HALL, stroke=WALL, sw=1.2))
out.append(rect(X(70), Y(20), 10 * s, 10 * s, fill=HOLIEST, stroke=HOLIEST_EDGE, sw=1.2))
callout(X(25), Y(22), X(20), Y(-14), "altar", anchor="middle")
callout(X(38), Y(23), X(45), Y(-14), "basin", anchor="middle")
callout(X(75), Y(30), X(75), Y(64), "most holy", anchor="middle")
callout(X(0), Y(35), X(8), Y(64), "gate", anchor="middle")
panel_foot(0, "10 × 10 × 10 cubits", 20, s, ["a tent amid the camp"])

# ---------- 2. Solomon ----------
panel_head(1, "Solomon’s temple", "1 Kings 6–7 · c. 960 BC")
s = 1.62
x0, x1 = -45, 93
ox = PANEL_W * 1 + (PANEL_W - (x1 - x0) * s) / 2 - x0 * s
oy = MID + 6
X = lambda c: ox + c * s
Y = lambda c: oy + c * s
out.append(rect(X(10), Y(-26), 83 * s, 52 * s, fill="#e6d7b5", stroke=WALL, sw=1.2))  # side rooms
out.append(rect(X(10), Y(-16), 73 * s, 32 * s, fill=WALL, stroke="none"))
out.append(rect(X(0), Y(-16), 10 * s, 32 * s, fill=WALL, stroke="none"))
out.append(rect(X(0), Y(-10), 10 * s, 20 * s, fill=HALL, stroke="none"))                # porch
out.append(rect(X(16), Y(-10), 40 * s, 20 * s, fill=HALL, stroke="none"))               # main hall
out.append(rect(X(10), Y(-5), 6 * s, 10 * s, fill=HALL, stroke="none"))
out.append(rect(X(57), Y(-10), 20 * s, 20 * s, fill=HOLIEST, stroke=HOLIEST_EDGE, sw=1.2))
for yy in (-6.5, 6.5):
    out.append(circle(X(-3.5), Y(yy), 1.9 * s, fill="#8a5a2b"))                         # Yakin, Boaz
out.append(rect(X(-45), Y(-10), 20 * s, 20 * s, fill="#8a5a2b", stroke="none"))          # altar
out.append(circle(X(-12), Y(-31), 5 * s, fill=WATER))                                     # the Sea
callout(X(-35), Y(10), X(-35), Y(42), "altar", anchor="middle")
callout(X(-12), Y(-36), X(-12), Y(-56), "the Sea", anchor="middle")
callout(X(-3.5), Y(8), X(6), Y(58), "Yakin, Boaz", anchor="middle")
callout(X(67), Y(-10), X(67), Y(-56), "inner room", anchor="middle")
panel_foot(1, "20 × 20 × 20 cubits", 20, s, ["no court size given"])

# ---------- 3. Herod (Mishnah Middot) ----------
panel_head(2, "Second Temple", "Herod’s · Mishnah Middot")
s = 0.44
ox = PANEL_W * 2 + (PANEL_W - 500 * s) / 2
oy = MID - 250 * s
X = lambda c: ox + c * s
Y = lambda c: oy + c * s
out.append(rect(X(0), Y(0), 500 * s, 500 * s, fill="#f6eedb", stroke=WALL, sw=2))
out.append(rect(X(116), Y(218), 346 * s, 159 * s, fill="none", stroke="#9a3412", sw=1.4,
                extra='stroke-dasharray="4 3"'))
out.append(rect(X(128), Y(230), 135 * s, 135 * s, fill=COURT, stroke=WALL, sw=1.2))
out.append(rect(X(263), Y(230), 187 * s, 135 * s, fill=COURT, stroke=WALL, sw=1.2))
out.append(rect(X(285), Y(281.5), 32 * s, 32 * s, fill="#8a5a2b", stroke="none"))
out.append(path(f"M{X(339)},{Y(247.5)} H{X(355)} V{Y(262.5)} H{X(439)} V{Y(332.5)} H{X(355)} "
                f"V{Y(347.5)} H{X(339)} Z", fill=WALL, stroke="none"))
out.append(rect(X(361), Y(287.5), 40 * s, 20 * s, fill=HALL, stroke="none"))
out.append(rect(X(402), Y(287.5), 20 * s, 20 * s, fill=HOLIEST, stroke=HOLIEST_EDGE, sw=1))
out.append(text(X(250), Y(70), "Court of the Gentiles", size=18, anchor="middle", family=SANS))
callout(X(170), Y(218), X(150), Y(150), "the fence", anchor="middle")
callout(X(195), Y(365), X(120), Y(445), "Court of Women", anchor="middle")
callout(X(301), Y(313), X(380), Y(445), "altar", anchor="middle")
out.append(text(X(494), Y(488), "N↓", size=15, anchor="end", fill=GREY, family=SANS))
panel_foot(2, "20 × 20 cubits", 100, s, ["mount 500 × 500 cubits"])

# ---------- 4. Ezekiel ----------
panel_head(3, "Ezekiel’s temple", "a vision, Ezekiel 40–48")
s = 0.44
ox = PANEL_W * 3 + (PANEL_W - 500 * s) / 2
oy = MID - 250 * s
X = lambda c: ox + c * s
Y = lambda c: oy + c * s
out.append(rect(X(0), Y(0), 500 * s, 500 * s, fill="#f6eedb", stroke=WALL, sw=2))
out.append(rect(X(200), Y(200), 100 * s, 100 * s, fill=COURT, stroke=WALL, sw=1.2))
gates = [(0, 237.5, 50, 25), (150, 237.5, 50, 25),
         (237.5, 450, 25, 50), (237.5, 300, 25, 50),
         (237.5, 0, 25, 50), (237.5, 150, 25, 50)]
for gx, gy, gw, gh in gates:
    out.append(rect(X(gx), Y(gy), gw * s, gh * s, fill=WALL, stroke="none"))
out.append(rect(X(244), Y(244), 12 * s, 12 * s, fill="#8a5a2b", stroke="none"))
out.append(rect(X(300), Y(225), 100 * s, 50 * s, fill=WALL, stroke="none"))
out.append(rect(X(306), Y(240), 12 * s, 20 * s, fill=HALL, stroke="none"))
out.append(rect(X(324), Y(240), 40 * s, 20 * s, fill=HALL, stroke="none"))
out.append(rect(X(366), Y(240), 20 * s, 20 * s, fill=HOLIEST, stroke=HOLIEST_EDGE, sw=1))
out.append(rect(X(410), Y(200), 80 * s, 100 * s, fill="#cfc2a6", stroke=WALL, sw=1))
river = (f"M{X(304)},{Y(266)} C{X(285)},{Y(266)} {X(275)},{Y(262)} {X(262)},{Y(266)} "
         f"S{X(220)},{Y(268)} {X(200)},{Y(266)} L{X(0)},{Y(266)} "
         f"C{X(-15)},{Y(266)} {X(-22)},{Y(280)} {X(-24)},{Y(300)}")
out.append(path(river, stroke=WATER, sw=3, extra='stroke-linecap="round"'))
callout(X(100), Y(268), X(90), Y(380), "river", anchor="middle")
callout(X(250), Y(244), X(250), Y(110), "altar", anchor="middle")
callout(X(250), Y(25), X(130), Y(60), "gates", anchor="middle")
out.append(text(X(494), Y(488), "N↓", size=15, anchor="end", fill=GREY, family=SANS))
panel_foot(3, "20 × 20 cubits", 100, s, ["wall 500 × 500"])

# ---------- 5. Revelation: the city as a cube (not to scale) ----------
panel_head(4, "New Jerusalem", "a vision, Revelation 21–22")
cx = PANEL_W * 4 + PANEL_W / 2
cy = MID + 22
s3 = math.sqrt(3) / 2
u = 82
top_face = [(cx, cy - u - u / 2), (cx + u * s3, cy - u), (cx, cy - u + u / 2), (cx - u * s3, cy - u)]
left_face = [(cx - u * s3, cy - u), (cx, cy - u / 2), (cx, cy + u / 2), (cx - u * s3, cy)]
right_face = [(cx, cy - u / 2), (cx + u * s3, cy - u), (cx + u * s3, cy), (cx, cy + u / 2)]


def poly(pts, fill, stroke=HOLIEST_EDGE, sw=1.5):
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"
    return path(d, fill=fill, stroke=stroke, sw=sw)


out.append(poly(top_face, "#e2b53c"))
out.append(poly(left_face, HOLIEST))
out.append(poly(right_face, "#a8780e"))
for (x0_, y0_, x1_, y1_) in ((cx - u * s3, cy, cx, cy + u / 2), (cx, cy + u / 2, cx + u * s3, cy)):
    for k in (1, 2, 3):
        t = k / 4
        gx = x0_ + (x1_ - x0_) * t
        gy = y0_ + (y1_ - y0_) * t
        out.append(path(f"M{gx - 5:.1f},{gy:.1f} v-14 a5,5 0 0 1 10,0 v14 Z",
                        fill="#fff3c4", stroke=HOLIEST_EDGE, sw=1))
out.append(path(f"M{cx - u * s3 / 2 + 6:.1f},{cy - u - u / 4 + 3:.1f} L{cx + u * s3 / 2 - 6:.1f},{cy - u + u / 4 - 3:.1f}",
                stroke=WATER, sw=3, extra='stroke-linecap="round"'))
out.append(text(cx, cy + u / 2 + 30, "not to scale", size=17, anchor="middle", fill=GREY,
                style="italic", family=SANS))
panel_foot(4, "12,000 stadia each way", 0, 1, ["about 1,400 miles (21:16)", "“I saw no temple…”"])

for i in range(1, 5):
    out.append(line(PANEL_W * i, 14, PANEL_W * i, H - 14, stroke="#ddd3bd", sw=1))

svg = svg_doc(W, H, "From a tent to a city: Israel's sanctuary, from the tabernacle to the new Jerusalem",
              "Five floor plans, entrance on the left. The tabernacle: a court of 100 by 50 cubits with a tent "
              "whose most holy place is a cube of 10 cubits. Solomon's temple: porch, main hall and an inner "
              "sanctuary that is a cube of 20 cubits, with the pillars Yakin and Boaz, the bronze altar and the "
              "Sea. The Second Temple as Mishnah Middot measures it: a mount of 500 by 500 cubits, the fence "
              "beyond which no foreigner might go, the Court of Women, the inner court with its altar and the "
              "sanctuary, whose holy of holies is still 20 by 20. Ezekiel's visionary temple: a 500-cubit square "
              "with gates on three sides, an inner court with the altar, a most holy place of 20 by 20, and a "
              "river running out under the east gate. The new Jerusalem: a golden cube of 12,000 stadia with "
              "three gates on each side, the river down its street, and no temple.",
              "\n".join(out))
open(sys.argv[1], "w").write(svg)
