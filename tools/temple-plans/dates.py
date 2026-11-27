"""Figure for page 9: which Pharaoh? The proposed dates for Joseph and the Exodus.

A timeline from 1950 to 1150 BC. Top band: Egypt's dynasties and the kings
named in the debate. Below: one row per view, with where it puts Joseph's rise
and the Exodus. A vertical line marks the Merneptah Stele (c. 1208 BC), which
every view has to fit.

Regnal dates follow I. Shaw (ed.), The Oxford History of Ancient Egypt (2000):
12th Dynasty 1985-1773; 13th 1773-after 1650; 15th (Hyksos) c. 1650-1550;
18th 1550-1295; 19th 1295-1186. Senusret III 1870-1831; Ahmose 1550-1525;
Hatshepsut 1473-1458; Thutmose III 1479-1425; Amenhotep II 1427-1400;
Seti I 1294-1279; Ramesses II 1279-1213; Merneptah 1213-1203.

The views (see the source sheet):
  Early date: 1 Kings 6:1, 480 years before Solomon's 4th year (c. 966) = 1446.
    Joseph: 430 years in Egypt (Exodus 12:40, Hebrew) -> Jacob arrives 1876,
    Joseph rises c. 1885 (Senusret II/III); or 215 years (Greek and Samaritan
    texts, Galatians 3:17, Josephus Ant. 2.318) -> c. 1661-1670.
  Late date: Exodus 1:11 "Rameses" = Pi-Ramesses -> c. 1260 under Ramesses II.
    Joseph: + 430 -> c. 1700 (13th Dynasty / Hyksos).
  Hyksos: Josephus, Against Apion 1.103 (after Manetho) -> the expulsion under
    Ahmose, c. 1550; Joseph under the Semitic rulers of the Delta, c. 1700-1550.
Usage: python3 dates.py out.svg
"""
import sys
from svg import *

W, H = 1250, 470
X0, X1 = 212, 1228          # 1950 BC .. 1150 BC
Y_OLD, Y_NEW = 1950, 1150


def X(year_bc):
    return X0 + (Y_OLD - year_bc) * (X1 - X0) / (Y_OLD - Y_NEW)


out = []

# ---- century axis
AX = 26
for y in range(1900, 1149, -100):
    out.append(line(X(y), AX, X(y), H - 34, stroke="#e4dccb", sw=1))
    out.append(text(X(y), AX - 6, f"{y} BC", size=18, anchor="middle", fill=GREY, family=SANS))

# ---- dynasty band
DY, DH = 40, 50
dyn = [(1985, 1773, "12th Dynasty", "(Middle Kingdom)", "#e9dcc0"),
       (1773, 1650, "13th Dynasty", "", "#efe5cf"),
       (1650, 1550, "Hyksos", "(15th Dynasty)", "#e2cfa6"),
       (1550, 1295, "18th Dynasty", "(New Kingdom)", "#e9dcc0"),
       (1295, 1186, "19th Dynasty", "", "#efe5cf"),
       (1186, 1150, "20th", "", "#e9dcc0")]
for a, b, nm, sub, col in dyn:
    xa, xb = max(X(a), X0), X(b)
    out.append(rect(xa, DY, xb - xa, DH, fill=col, stroke=WALL, sw=1))
    out.append(text((xa + xb) / 2, DY + (22 if sub else 31), nm, size=20, anchor="middle", weight="bold"))
    if sub:
        out.append(text((xa + xb) / 2, DY + 42, sub, size=16, anchor="middle", fill=GREY, family=SANS))
out.append(text(X0 - 12, DY + 31, "Egypt", size=21, anchor="end", weight="bold"))

# ---- kings named in the debate: a tick on the band and a label below it
KY = DY + DH
kings = [(1870, 1831, "Senusret III", 0, "start"), (1550, 1525, "Ahmose", 0, "start"),
         (1473, 1458, "Hatshepsut", 1, "end"), (1479, 1425, "Thutmose III", 0, "start"),
         (1427, 1400, "Amenhotep II", 2, "start"), (1294, 1279, "Seti I", 1, "start"),
         (1279, 1213, "Ramesses II", 0, "start"), (1213, 1203, "Merneptah", 2, "start")]
for a, b, nm, row, anc in kings:
    out.append(rect(X(a), KY, X(b) - X(a), 7, fill=HOLIEST, stroke="none"))
    ty = KY + 27 + row * 22
    out.append(line(X(a), KY + 7, X(a), ty - 16, stroke=GREY, sw=0.8))
    out.append(text(X(a) + (-4 if anc == "end" else 0), ty, nm, size=18, anchor=anc, family=SANS))
out.append(text(X0 - 12, KY + 27, "kings in", size=17, anchor="end", fill=GREY, family=SANS))
out.append(text(X0 - 12, KY + 47, "the debate", size=17, anchor="end", fill=GREY, family=SANS))

# ---- the views
JOS = "#2f5d3a"      # Joseph
EXO = "#9a3412"      # Exodus
ry0, rh = 216, 74


def joseph(a, b, y, label=None, anchor="middle"):
    """Joseph's rise: a bar for a range (a > b), or a dot for one date."""
    if b is None:
        out.append(circle(X(a), y, 7, fill=JOS))
    else:
        out.append(rect(X(a), y - 6, X(b) - X(a), 12, fill=JOS, stroke="none", extra='opacity="0.75"'))
    if label:
        x = X(a) + (0 if b is None else (X(b) - X(a)) / 2) - (10 if anchor == "start" else 0)
        out.append(text(x, y + 27, label, size=17, anchor=anchor, fill=JOS, family=SANS))


def exodus(a, y, label):
    s = 9
    out.append(path(f"M{X(a):.1f},{y - s:.1f} L{X(a) + s:.1f},{y:.1f} L{X(a):.1f},{y + s:.1f} "
                    f"L{X(a) - s:.1f},{y:.1f} Z", fill=EXO, stroke="none"))
    out.append(text(X(a), y + 27, label, size=17, anchor="middle", fill=EXO, family=SANS))


views = [
    ("The early date", "1 Kings 6:1"),
    ("The late date", "Exodus 1:11"),
    ("The Hyksos", "Josephus"),
]
for i, (nm, why) in enumerate(views):
    y = ry0 + i * rh
    out.append(line(X0, y, X1, y, stroke="#cfc4ac", sw=1, extra='stroke-dasharray="3 4"'))
    out.append(text(X0 - 12, y - 2, nm, size=21, anchor="end", weight="bold"))
    out.append(text(X0 - 12, y + 18, why, size=15, anchor="end", fill=GREY, family=SANS))

# early date
y = ry0
joseph(1885, None, y, "Joseph, c. 1885 (430 yrs)", anchor="start")
joseph(1670, None, y, "or c. 1670 (215 yrs)")
exodus(1446, y, "Exodus 1446")
# late date
y = ry0 + rh
joseph(1700, None, y, "Joseph, c. 1700")
exodus(1260, y, "Exodus c. 1260")
# Hyksos
y = ry0 + 2 * rh
joseph(1700, 1550, y, "Joseph under the Semitic kings of the Delta")
exodus(1550, y, "")
out.append(text(X(1550) + 14, y + 5, "Exodus = the Hyksos expelled, c. 1550", size=17, fill=EXO, family=SANS))

# ---- the fixed point
mx = X(1208)
out.append(line(mx, KY + 70, mx, H - 8, stroke=INK, sw=2))
out.append(text(mx - 10, H - 32, "1208 BC: Merneptah’s stele", size=18, anchor="end", weight="bold", family=SANS))
out.append(text(mx - 10, H - 13, "names Israel, already in Canaan", size=18, anchor="end", family=SANS))

# ---- key
ky = H - 18
out.append(circle(X0 + 8, ky - 5, 7, fill=JOS))
out.append(text(X0 + 22, ky, "Joseph rises in Egypt", size=18, family=SANS))
s = 9
kx = X0 + 260
out.append(path(f"M{kx:.1f},{ky - 5 - s:.1f} L{kx + s:.1f},{ky - 5:.1f} L{kx:.1f},{ky - 5 + s:.1f} "
                f"L{kx - s:.1f},{ky - 5:.1f} Z", fill=EXO, stroke="none"))
out.append(text(kx + 16, ky, "the Exodus", size=18, family=SANS))

svg = svg_doc(W, H, "Which Pharaoh? The dates proposed for Joseph and the Exodus",
              "A timeline from 1950 to 1150 BC. Top: Egypt's 12th Dynasty (the Middle Kingdom), "
              "13th Dynasty, the Hyksos (15th Dynasty), the 18th Dynasty (the New Kingdom), the "
              "19th and 20th, with the kings named in the debate: Senusret III, Ahmose, Hatshepsut, "
              "Thutmose III, Amenhotep II, Seti I, Ramesses II and Merneptah. Below, three views. "
              "The early date (1 Kings 6:1) puts the Exodus in 1446 BC and Joseph about 1885 BC, or "
              "about 1670 BC if Israel was 215 years in Egypt. The late date (Exodus 1:11, the city "
              "of Rameses) puts the Exodus about 1260 BC under Ramesses II and Joseph about 1700 BC. "
              "The Hyksos view (Josephus) makes the Exodus the expulsion of the Hyksos about 1550 BC, "
              "with Joseph under the Semitic kings of the Delta. A line at 1208 BC marks "
              "Merneptah's stele, which names Israel already in Canaan.", "\n".join(out))
open(sys.argv[1], "w").write(svg)
