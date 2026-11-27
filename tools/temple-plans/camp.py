"""Figure for page 9: whose tent is in the middle?

Left: Ramesses II's camp at Kadesh, schematic, after the reliefs (Abu Simbel,
Luxor, the Ramesseum) as M. M. Homan describes them (see the source sheet).
Right: Israel's camp, Numbers 2-3: twelve tribes in four groups of three
around the tent of meeting, the Levites between (Numbers 1:53; 3:23-38):
Moses, Aaron and the priests on the east, the Gershonites west, the Kohathites
south, the Merarites north. Entrance (east) on the left, so south is at the top.
"""
import sys
from svg import *

W, H = 1250, 560
out = []


def tribe_block(x, y, w, h, names, side_label, rot=0):
    out.append(rect(x, y, w, h, fill="#eee6d2", stroke=WALL, sw=1))
    cx, cy = x + w / 2, y + h / 2
    if rot:
        out.append(f'<g transform="rotate({rot} {cx:.1f} {cy:.1f})">')
    n = len(names)
    for i, nm in enumerate(names):
        if rot:
            yy = cy - (n - 1) * 11 + i * 22 + 6
            out.append(text(cx, yy, nm, size=19, anchor="middle"))
        else:
            yy = cy - (n - 1) * 11 + i * 22 + 6
            out.append(text(cx, yy, nm, size=19, anchor="middle"))
    if rot:
        out.append("</g>")


# ---------------- Right panel: Israel (Numbers 2-3) ----------------
PX = 640
out.append(text(PX + 300, 34, "Israel’s camp", size=26, anchor="middle", weight="bold"))
out.append(text(PX + 300, 60, "Numbers 2–3: the tent of meeting in the middle", size=18,
                anchor="middle", fill=GREY, style="italic"))
cx, cy = PX + 300, 292
out.append(rect(cx - 232, cy - 200, 464, 400, fill="#f6eedb", stroke=WALL, sw=1.5))
out.append(rect(cx - 146, cy - 96, 292, 192, fill="#efe3c4", stroke=WALL, sw=1,
                extra='stroke-dasharray="5 3"'))
cs = 1.7
out.append(rect(cx - 50 * cs, cy - 25 * cs, 100 * cs, 50 * cs, fill=COURT, stroke=WALL, sw=1.5))
out.append(rect(cx, cy - 5 * cs, 20 * cs, 10 * cs, fill=HALL, stroke="none"))
out.append(rect(cx + 20 * cs, cy - 5 * cs, 10 * cs, 10 * cs, fill=HOLIEST, stroke=HOLIEST_EDGE, sw=1))
ex, wx = cx - 190, cx + 190
out.append(text(ex, cy - 22, "Judah", size=20, anchor="middle", weight="bold"))
out.append(text(ex, cy + 2, "Issachar", size=18, anchor="middle"))
out.append(text(ex, cy + 26, "Zebulun", size=18, anchor="middle"))
out.append(text(cx, cy - 150, "Reuben · Simeon · Gad", size=19, anchor="middle"))
out.append(text(wx, cy - 22, "Ephraim", size=18, anchor="middle"))
out.append(text(wx, cy + 2, "Manasseh", size=18, anchor="middle"))
out.append(text(wx, cy + 26, "Benjamin", size=18, anchor="middle"))
out.append(text(cx, cy + 162, "Dan · Asher · Naphtali", size=19, anchor="middle"))
LEV = "#5b4a2e"
out.append(text(cx - 116, cy - 3, "Moses,", size=15, anchor="middle", fill=LEV, family=SANS))
out.append(text(cx - 116, cy + 15, "Aaron", size=15, anchor="middle", fill=LEV, family=SANS))
out.append(text(cx, cy - 60, "Kohath", size=15, anchor="middle", fill=LEV, family=SANS))
out.append(text(cx + 116, cy + 6, "Gershon", size=15, anchor="middle", fill=LEV, family=SANS))
out.append(text(cx, cy + 72, "Merari", size=15, anchor="middle", fill=LEV, family=SANS))
out.append(text(cx, cy + 116, "the Levites (dashed)", size=15, anchor="middle", fill=GREY, style="italic",
                family=SANS))
out.append(text(cx - 242, cy + 6, "E", size=18, anchor="end", fill=GREY, family=SANS, weight="bold"))
out.append(text(cx, cy + 222, "N", size=18, anchor="middle", fill=GREY, family=SANS, weight="bold"))
out.append(text(cx, H - 20, "At the centre: the Lord’s tent. “The Lord will rule over you” (Judges 8:23).",
                size=18, anchor="middle", fill=INK, style="italic"))

# ---------------- Left panel: Ramesses II at Kadesh ----------------
LX = 20
out.append(text(LX + 300, 34, "Ramesses II’s camp", size=26, anchor="middle", weight="bold"))
out.append(text(LX + 300, 60, "the Kadesh reliefs, c. 1274 BC (schematic)", size=18,
                anchor="middle", fill=GREY, style="italic"))
# shield wall: a 2:1 rectangle of round-topped shields, gate mid-way along the east (left) side
kx0, ky0, kw, kh = 80, 150, 460, 230
kcy = ky0 + kh / 2
out.append(rect(kx0, ky0, kw, kh, fill="#f6eedb", stroke="none"))


def shield(x, y, rot):
    return (f'<path transform="translate({x:.1f} {y:.1f}) rotate({rot})" '
            f'd="M-6,7 V-2 A6,6 0 0 1 6,-2 V7 Z" fill="#b9a27a" stroke="{WALL}" stroke-width="0.9"/>')


n = 23
for i in range(n + 1):                     # top (south) and bottom (north) sides
    x = kx0 + kw * i / n
    out.append(shield(x, ky0, 0))
    out.append(shield(x, ky0 + kh, 180))
m = 12
for i in range(m + 1):                     # east (left) side with a gate; west (right) side
    y = ky0 + kh * i / m
    if abs(y - kcy) > 22:
        out.append(shield(kx0, y, -90))
    out.append(shield(kx0 + kw, y, 90))
# the king's tent near the middle: reception tent (2:1) then a square throne room
tx, ty = kx0 + kw / 2 - 50, kcy - 26
out.append(rect(tx, ty, 104, 52, fill=HALL, stroke=WALL, sw=1.4))
out.append(rect(tx + 104, ty, 52, 52, fill=HOLIEST, stroke=HOLIEST_EDGE, sw=1.4))
# the king's name in a cartouche, two falcons spreading their wings over it
ccx, ccy = tx + 130, kcy + 4
out.append(f'<ellipse cx="{ccx:.1f}" cy="{ccy:.1f}" rx="7" ry="13" fill="#fff3c4" stroke="{HOLIEST_EDGE}" stroke-width="1.4"/>')
for sgn in (-1, 1):
    out.append(path(f"M{ccx + sgn * 9:.1f},{ccy + 8:.1f} Q{ccx + sgn * 22:.1f},{ccy - 4:.1f} {ccx + sgn * 12:.1f},{ccy - 20:.1f}",
                    stroke="#3b3024", sw=3, extra='stroke-linecap="round"'))
label_rows = [
    (kx0 + kw / 2, ky0 - 22, "a wall of shields", "middle"),
    (kx0 - 14, kcy + 6, "gate", "end"),
]
for x, y, s_, a in label_rows:
    out.append(text(x, y, s_, size=18, anchor=a, family=SANS))
out.append(text(kx0 - 14, kcy + 26, "E", size=18, anchor="end", fill=GREY, family=SANS, weight="bold"))
out.append(line(tx + 52, ty + 52, tx + 40, ky0 + kh + 40, stroke=GREY, sw=0.9))
out.append(text(tx + 50, ky0 + kh + 60, "the king’s tent:", size=18, anchor="end", family=SANS))
out.append(text(tx + 50, ky0 + kh + 82, "a reception room…", size=18, anchor="end", family=SANS))
out.append(line(ccx, ccy + 14, ccx - 40, ky0 + kh + 40, stroke=GREY, sw=0.9))
out.append(text(ccx - 56, ky0 + kh + 60, "…and a square throne room,", size=18, family=SANS))
out.append(text(ccx - 56, ky0 + kh + 82, "falcons’ wings over his name", size=18, family=SANS))
for (x, y) in ((kx0 + 90, ky0 + 50), (kx0 + kw - 90, ky0 + 50), (kx0 + 90, ky0 + kh - 36), (kx0 + kw - 90, ky0 + kh - 36)):
    out.append(text(x, y, "soldiers · chariots", size=15, anchor="middle", fill=GREY, style="italic", family=SANS))
out.append(text(LX + 300, H - 20, "At the centre: Pharaoh’s tent, as M. M. Homan reads the reliefs.",
                size=18, anchor="middle", fill=INK, style="italic"))
out.append(line(625, 20, 625, H - 50, stroke="#ddd3bd", sw=1))

svg = svg_doc(W, H, "Whose tent is in the middle? Pharaoh's war camp and Israel's camp",
              "Two camps, each entered from the east (left). Left: Ramesses II's war camp as the Kadesh reliefs show it, schematically: a rectangle walled with shields, twice as long as wide, with a gate in the east side and the king's tent near the middle, a reception room leading to a square throne room where two falcons spread their wings over the king's name. Right: Israel's camp in Numbers 2–3: Judah, Issachar and Zebulun on the east; Reuben, Simeon and Gad on the south; Ephraim, Manasseh and Benjamin on the west; Dan, Asher and Naphtali on the north; the Levites in an inner ring, with Moses and Aaron at the entrance; and the tabernacle at the centre.", "\n".join(out))
open(sys.argv[1], "w").write(svg)
