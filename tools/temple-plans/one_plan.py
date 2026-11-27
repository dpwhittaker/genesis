"""Figure for page 1: one plan, five houses, all to one scale (metres).

Every plan is turned so you enter from the LEFT and walk right toward the
inner room. Colours: sand = open court, ochre = roofed hall, gold = the
inner room. Measurements (see the source sheet for references):

  Edfu       Temple of Horus, 237-57 BC, faces south. Length 137 m. Pylon
             69.75 wide x 11.55 deep (Fauerbach). Court 47.9 x 42.7 with 32
             columns on three sides. Pronaos 15.7 x 34.8 inside, 18 columns.
             Temple house 52.6 x 33.5: inner hypostyle (12 columns) c. 13 x 20.4,
             offering hall c. 4.8 x 20, middle hall 4.7 x 10.5, sanctuary
             10.4 x 5.4 (building text) with the naos of Nectanebo II; corridor
             and chapels round it; ambulatory 4.7 wide; enclosure 47.05 wide.
             Plans: Description de l'Egypte (1809) pl. 50; Britannica (1911).
  E-mah      Babylon, temple of Ninmah (Koldewey 1913), rebuilt by Ashurbanipal
             and Nebuchadnezzar II; faces north. c. 52 x 33. Gate-room 4.8 x 9.3,
             court 19.9 x 13.9, antecella 4.75 x 12.9, cella 4.3 x 12.8, podium
             3.5 x 4.3 before a niche; corridors along the sides and back.
  Ain Dara   N. Syria, c. 1300-740 BC; faces south-east. Core 30 x 20, with
             gallery 38 x 32 (Monson 2000; Novak 2012). Portico c. 4.5 x 10 with
             two columns; antechamber 6.0 x 15.8; cella 16.7 x 16.8, podium in
             the back third. Footprints c. 1 m long: a pair on the portico, a left
             foot at the antechamber, a right foot at the cella threshold.
  Tabernacle Exodus 26-27, cubit taken as 18 in (0.457 m), the NET's 1.5 ft.
  Solomon    1 Kings 6, same cubit; walls drawn 6 cubits thick (Ezekiel 41:5).
"""
import sys
from svg import *

W, H = 1250, 830
S = 5.5                      # px per metre
CUBIT = 0.457
PORCH = "#ead3a2"
SIDE = "#e3d5b6"
out = []


def R(ox, oy, x, y, w, h, **kw):
    """rect in metres: x along the axis from the entrance, y across from the centre line"""
    return rect(ox + x * S, oy + y * S, w * S, h * S, **kw)


def C(ox, oy, x, y, r=0.9, fill=WALL):
    return circle(ox + x * S, oy + y * S, r * S, fill=fill)


def label(x, y, s, size=18, anchor="middle", **kw):
    out.append(text(x, y, s, size=size, anchor=anchor, family=SANS, **kw))


def heading(x, y, title, sub):
    out.append(text(x, y, title, size=23, weight="bold"))
    out.append(text(x, y + 22, sub, size=17, fill=GREY, style="italic"))


# ------------------------------------------------------------------ Edfu
ox, oy = 34, 112 + 34.9 * S           # centre line
heading(34, 34, "Edfu, Egypt: the temple of Horus", "built 237–57 BC; the best preserved in Egypt")
# enclosure wall (outer 47.05 wide, 2.1 thick) from the pylon back to 137
out.append(R(ox, oy, 11.55, -23.5, 125.45, 47.0, fill=WALL, stroke="none"))
# ambulatory (open passage between the house and the enclosure wall)
out.append(R(ox, oy, 11.55, -21.4, 123.35, 42.8, fill="#f4ecd8", stroke="none"))
# court
out.append(R(ox, oy, 11.55, -21.4, 47.9, 42.8, fill=COURT, stroke="none"))
for i in range(12):                       # long-side colonnades
    xx = 14.5 + i * 3.75
    for yy in (-18.6, 18.6):
        out.append(C(ox, oy, xx, yy))
for yy in (-15.5, -11.5, -7.5, 7.5, 11.5, 15.5):  # along the pylon (8 incl. corners above)
    out.append(C(ox, oy, 14.5, yy))
# pylon: two towers with the gate between
out.append(R(ox, oy, 0, -34.9, 11.55, 31.4, fill=WALL, stroke="none"))
out.append(R(ox, oy, 0, 3.5, 11.55, 31.4, fill=WALL, stroke="none"))
out.append(R(ox, oy, 2, -3.5, 9.55, 7.0, fill="#8c7a61", stroke="none"))
# pronaos (first hall of columns), 40.7 wide outside
out.append(R(ox, oy, 59.45, -20.35, 17.85, 40.7, fill=WALL, stroke="none"))
out.append(R(ox, oy, 60.5, -17.4, 15.7, 34.8, fill=HALL, stroke="none"))
for r_ in range(3):
    for c_ in range(6):
        out.append(C(ox, oy, 63.5 + r_ * 5, -14.3 + c_ * 5.72, r=1.1))
# temple house 52.6 x 33.5
out.append(R(ox, oy, 77.3, -16.75, 52.6, 33.5, fill=WALL, stroke="none"))
out.append(R(ox, oy, 79.3, -10.2, 13.0, 20.4, fill=HALL, stroke="none"))      # inner hypostyle
for r_ in range(3):
    for c_ in range(4):
        out.append(C(ox, oy, 81.6 + r_ * 4.2, -7.2 + c_ * 4.8, r=0.9))
out.append(R(ox, oy, 93.6, -10.0, 4.8, 20.0, fill=HALL, stroke="none"))       # offering hall
out.append(R(ox, oy, 99.6, -5.25, 4.7, 10.5, fill=HALL, stroke="none"))       # middle hall
# corridor round the sanctuary, and the chapels off it
out.append(R(ox, oy, 105.3, -12.6, 23.0, 25.2, fill=SIDE, stroke="none"))
for k in range(5):
    out.append(R(ox, oy, 106 + k * 4.5, -12.2, 3.8, 4.2, fill="#f4ecd8", stroke="none"))
    out.append(R(ox, oy, 106 + k * 4.5, 8.0, 3.8, 4.2, fill="#f4ecd8", stroke="none"))
out.append(R(ox, oy, 124.0, -4.5, 3.8, 9.0, fill="#f4ecd8", stroke="none"))
out.append(R(ox, oy, 108.5, -2.7, 10.4, 5.4, fill=HOLIEST, stroke=HOLIEST_EDGE, sw=1.2))
out.append(R(ox, oy, 116.0, -0.9, 1.8, 1.8, fill="#3b3024", stroke="none"))    # the naos
# labels
yb = oy + 25.5 * S
label(ox + 5.8 * S, oy - 36.2 * S, "pylon")
label(ox + 35 * S, yb + 22, "open court, 32 columns")
label(ox + 68 * S, yb + 22, "hall of columns")
label(ox + 86 * S, yb + 46, "inner hall")
label(ox + 112 * S, yb + 22, "sanctuary and naos")
label(ox + 127 * S, oy - 25.5 * S, "chapels", anchor="end")
for (x1, x2, y2) in ((35, 35, yb + 4), (68, 68, yb + 4), (86, 86, yb + 28), (112, 113, yb + 4)):
    out.append(line(ox + x1 * S, oy + 21.5 * S if x1 < 60 else oy + (17 if x1 < 77 else 11) * S,
                    ox + x2 * S, y2, stroke=GREY, sw=0.9))
out.append(line(ox + 112 * S, oy + 3 * S, ox + 112 * S, yb + 4, stroke=GREY, sw=0.9))
out.append(line(ox + 118 * S, oy - 12.6 * S, ox + 124 * S, oy - 24 * S, stroke=GREY, sw=0.9))
out.append(text(ox - 6, oy + 6, "→", size=26, anchor="end", fill=GREY, family=SANS))

# ------------------------------------------------------------------ E-mah, Babylon
ox, oy = 905, 100 + 16.5 * S
heading(870, 34, "Babylon: the temple of Ninmah", "rebuilt 7th–6th c. BC (E-mah)")
out.append(R(ox, oy, 0, -16.5, 52, 33, fill=WALL, stroke="none"))
out.append(R(ox, oy, 7.8, -12, 41.5, 3.0, fill=SIDE, stroke="none"))          # side corridors
out.append(R(ox, oy, 7.8, 9, 41.5, 3.0, fill=SIDE, stroke="none"))
out.append(R(ox, oy, 49.3, -12, 1.8, 24, fill=SIDE, stroke="none"))
out.append(R(ox, oy, 2.5, -4.65, 4.8, 9.3, fill=PORCH, stroke="none"))       # gate-room
out.append(R(ox, oy, 7.3, -1.5, 3.5, 3.0, fill=PORCH, stroke="none"))
out.append(R(ox, oy, 10.8, -6.95, 19.9, 13.9, fill=COURT, stroke="none"))    # court
out.append(R(ox, oy, 30.7, -1.5, 3.0, 3.0, fill=COURT, stroke="none"))
out.append(R(ox, oy, 33.7, -6.45, 4.75, 12.9, fill=HALL, stroke="none"))     # antecella
out.append(R(ox, oy, 38.45, -1.5, 3.0, 3.0, fill=HALL, stroke="none"))
out.append(R(ox, oy, 41.45, -6.4, 4.3, 12.8, fill=HOLIEST, stroke=HOLIEST_EDGE, sw=1))  # cella
out.append(R(ox, oy, 42.2, -2.15, 3.5, 4.3, fill="#8a5a2b", stroke="none"))  # statue podium
out.append(C(ox, oy, 20.7, 4.5, r=0.9, fill=WATER))                          # the well
out.append(R(ox, oy, -4, -1, 2, 2, fill="#8a5a2b", stroke="none"))           # altar outside
label(ox + 20.7 * S, oy + 21 * S, "court")
label(ox + 36 * S, oy - 18.5 * S, "antecella")
label(ox + 47 * S, oy + 21 * S, "cella and podium")
out.append(line(ox + 36 * S, oy - 6.45 * S, ox + 36 * S, oy - 17 * S, stroke=GREY, sw=0.9))
out.append(line(ox + 44 * S, oy + 2 * S, ox + 46 * S, oy + 18.5 * S, stroke=GREY, sw=0.9))

# ------------------------------------------------------------------ Ain Dara
ox, oy = 905, 432 + 16 * S
heading(870, 352, "Ain Dara, Syria", "c. 1300–740 BC; Solomon’s closest cousin")
out.append(R(ox, oy, 0, -16, 38, 32, fill=SIDE, stroke=WALL, sw=1))            # gallery
out.append(R(ox, oy, 0, -10.5, 30.5, 21, fill=WALL, stroke="none"))          # core
out.append(R(ox, oy, 0, -5, 4.5, 10, fill=PORCH, stroke="none"))             # portico
for yy in (-3.25, 3.25):
    out.append(C(ox, oy, 2.2, yy, r=0.9))
out.append(R(ox, oy, 5.5, -7.9, 6.0, 15.8, fill=HALL, stroke="none"))        # antechamber
out.append(R(ox, oy, 12.5, -8.4, 11.1, 16.8, fill=HALL, stroke="none"))      # cella, front
out.append(R(ox, oy, 23.6, -8.4, 5.6, 16.8, fill=HOLIEST, stroke=HOLIEST_EDGE, sw=1))  # podium
# the footprints, c. 1 m long
for (fx, fy) in ((1.3, -0.7), (1.3, 0.7), (5.0, -0.5), (12.0, 0.5)):
    out.append(f'<ellipse cx="{ox + fx * S:.1f}" cy="{oy + fy * S:.1f}" rx="{0.55 * S:.1f}" '
               f'ry="{0.25 * S:.1f}" fill="#3b3024"/>')
label(ox + 7 * S, oy + 21 * S, "giant footprints")
out.append(line(ox + 6 * S, oy + 1 * S, ox + 7 * S, oy + 18.5 * S, stroke=GREY, sw=0.9))
label(ox + 18 * S, oy - 18 * S, "antechamber, cella", anchor="middle")
label(ox + 31 * S, oy + 21 * S, "podium", anchor="middle")
out.append(line(ox + 26.4 * S, oy + 4 * S, ox + 30 * S, oy + 18.5 * S, stroke=GREY, sw=0.9))

# ------------------------------------------------------------------ Tabernacle
ox, oy = 60, 640 + 11.4 * S
heading(34, 585, "The tabernacle", "Exodus 26–27")
c = CUBIT
out.append(R(ox, oy, 0, -25 * c, 100 * c, 50 * c, fill=COURT, stroke=WALL, sw=1.6))
out.append(line(ox, oy - 10 * c * S, ox, oy + 10 * c * S, stroke=COURT, sw=4))
out.append(R(ox, oy, 22.5 * c, -2.5 * c, 5 * c, 5 * c, fill="#8a5a2b", stroke="none"))
out.append(C(ox, oy, 38 * c, 0, r=1.8 * c, fill=WATER))
out.append(R(ox, oy, 50 * c, -5 * c, 20 * c, 10 * c, fill=HALL, stroke=WALL, sw=1))
out.append(R(ox, oy, 70 * c, -5 * c, 10 * c, 10 * c, fill=HOLIEST, stroke=HOLIEST_EDGE, sw=1))
label(ox + 60 * c * S, oy + 29 * c * S + 18, "holy place · most holy place")
out.append(text(ox - 6, oy + 6, "→", size=26, anchor="end", fill=GREY, family=SANS))

# ------------------------------------------------------------------ Solomon
ox, oy = 405, 640 + 11.4 * S
heading(380, 585, "Solomon’s temple", "1 Kings 6 · c. 960 BC")
k = c
out.append(R(ox, oy, 10 * k, -26 * k, 83 * k, 52 * k, fill=SIDE, stroke=WALL, sw=1))
out.append(R(ox, oy, 10 * k, -16 * k, 73 * k, 32 * k, fill=WALL, stroke="none"))
out.append(R(ox, oy, 0, -16 * k, 10 * k, 32 * k, fill=WALL, stroke="none"))
out.append(R(ox, oy, 0, -10 * k, 10 * k, 20 * k, fill=PORCH, stroke="none"))
out.append(R(ox, oy, 10 * k, -5 * k, 6 * k, 10 * k, fill=HALL, stroke="none"))
out.append(R(ox, oy, 16 * k, -10 * k, 40 * k, 20 * k, fill=HALL, stroke="none"))
out.append(R(ox, oy, 57 * k, -10 * k, 20 * k, 20 * k, fill=HOLIEST, stroke=HOLIEST_EDGE, sw=1))
for yy in (-6.5, 6.5):
    out.append(C(ox, oy, -3.5 * k, yy * k, r=1.9 * k, fill="#8a5a2b"))
label(ox + 46 * k * S, oy + 29 * k * S + 18, "porch · main hall · inner room")
out.append(text(ox - 22, oy + 6, "→", size=26, anchor="end", fill=GREY, family=SANS))

# ------------------------------------------------------------------ key + scale
kx, ky = 700, 668
out.append(scale_bar(kx, ky + 10, S, 20, "20 metres (65 feet)", size=17))
for i, (col, name) in enumerate(((COURT, "open court"), (HALL, "hall, roofed and dim"),
                                 (HOLIEST, "the inner room"))):
    yy = ky + 2 + i * 34
    kx = 990
    out.append(rect(kx, yy - 16, 26, 20, fill=col, stroke=WALL if col != HOLIEST else HOLIEST_EDGE, sw=1))
    out.append(text(kx + 38, yy, name, size=19, family=SANS))
out.append(text(700, ky + 52, "All five to one scale;", size=17, fill=GREY, style="italic"))
out.append(text(700, ky + 74, "enter from the left (→).", size=17, fill=GREY, style="italic"))

svg = svg_doc(W, H, "One plan, five houses",
              "Five temple floor plans drawn to one scale, each entered from the left. Edfu in Egypt: a "
              "pylon gate, an open court ringed by columns, a hall of columns, an inner hall, smaller halls, "
              "and a small sanctuary holding the granite naos, wrapped by chapels and a corridor. The temple "
              "of Ninmah in Babylon: a gate-room, an open court, an antecella and a broad cella with the "
              "statue's podium. Ain Dara in Syria: a portico with two columns and giant footprints, an "
              "antechamber and a cella with a raised podium at the back, wrapped by a gallery. The "
              "tabernacle: a court of 100 by 50 cubits with the altar, the basin and the tent. Solomon's "
              "temple: two pillars, a porch, a main hall and a square inner room, with side rooms around.",
              "\n".join(out))
open(sys.argv[1], "w").write(svg)
