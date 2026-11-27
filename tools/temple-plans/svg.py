"""Tiny SVG helpers shared by the temple-plan figures (Bonus: the temples of Egypt)."""
from html import escape

# Palette: the three zones every plan shares, plus walls, water and ink.
COURT = "#efe3c4"      # open court
HALL = "#d8b06a"       # hall / holy place
HOLIEST = "#c08a12"    # sanctuary / most holy place
HOLIEST_EDGE = "#7a5200"
WALL = "#6b5a45"
WATER = "#5d8fb3"
INK = "#222"
GREY = "#666"
PAPER = "#fffdf6"
SERIF = "Georgia, 'Times New Roman', serif"
SANS = "-apple-system, 'Helvetica Neue', Helvetica, Arial, sans-serif"


def rect(x, y, w, h, fill="none", stroke=WALL, sw=1.2, extra=""):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')


def line(x1, y1, x2, y2, stroke=WALL, sw=1.2, extra=""):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{stroke}" stroke-width="{sw}" {extra}/>')


def circle(cx, cy, r, fill=WALL, stroke="none", sw=1, extra=""):
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.2f}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}" {extra}/>')


def text(x, y, s, size=18, anchor="start", fill=INK, weight="normal", style="normal",
         family=SERIF, extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'fill="{fill}" font-weight="{weight}" font-style="{style}" '
            f'font-family="{family}" {extra}>{escape(s)}</text>')


def lines_text(x, y, rows, size=18, lh=1.25, **kw):
    """Several lines of text, one <text> each."""
    return "".join(text(x, y + i * size * lh, r, size=size, **kw) for i, r in enumerate(rows))


def path(d, fill="none", stroke=WALL, sw=1.2, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def scale_bar(x, y, px_per_unit, units, label, size=16):
    w = units * px_per_unit
    out = [line(x, y, x + w, y, stroke=INK, sw=1.6),
           line(x, y - 5, x, y + 5, stroke=INK, sw=1.6),
           line(x + w, y - 5, x + w, y + 5, stroke=INK, sw=1.6),
           text(x + w / 2, y - 8, label, size=size, anchor="middle", fill=GREY, family=SANS)]
    return "".join(out)


def svg_doc(w, h, title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'font-family="{SERIF}" role="img" aria-labelledby="t d">\n'
            f'<title id="t">{escape(title)}</title>\n<desc id="d">{escape(desc)}</desc>\n'
            f'<rect width="{w}" height="{h}" fill="{PAPER}"/>\n' + body + "\n</svg>\n")
