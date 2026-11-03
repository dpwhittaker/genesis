"""Draw the Session 13 map: down to Egypt and back (Genesis 12:10-13:4).

    ~/ml-env/bin/python egypt.py   ->  ../../sessions/13-down-to-egypt/down-to-egypt.svg

The handout's first page: the title, then this map. Above, the whole road,
the Negev to the Nile Delta, with Bethel in the corner for the altar at both
ends of the story (12:8; 13:3-4). Below, the eastern Delta close up, and beside
it a painting of visitors from the east arriving in Egypt (Beni Hasan, c. 1890
BC) above the key. The thread the map carries is the handout's: Abram's road
down and up is the road his children would take ("Go and pave the way before
your descendants," Genesis Rabbah 40:6), so what later happened on the same
ground is in blue, as on the Session 12 map. Same base layers and helpers as
Sessions 11-12 (build_map.py, basemap.py, abram.py). Places and their sources:
the Session 13 sheet "The way to Egypt".

The painting is the Metropolitan Museum's facsimile 33.8.17 (Norman de Garis
Davies, 1931; Open Access, CC0), fetched once into ./met/ and embedded.
"""
import base64, os, urllib.request
from build_map import text, SERIF, WATER_TEXT, RIVER, GREEN, SEA, SHORE
from abram import altar, tent, dot, stack, arrows, line, panel, nest, gc_miles, poly, ROAD, LATER, INK, GREY

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'sessions', '13-down-to-egypt', 'down-to-egypt.svg')
MET = os.path.join(HERE, 'met')
MET_URL = 'https://images.metmuseum.org/CRDImages/eg/original/DT272586.jpg'
W = 860
TRAD = '#6d3f8f'          # where ancient readers set the story
SITE = '#1f1f1f'

# --- places (lon, lat): Pleiades, except Tell Hebua (Wikidata) ---------------------
BETHEL, AI = (35.2383, 31.9283), (35.2616, 31.9167)
HEBRON, BEERSHEBA = (35.1022, 31.5248), (34.8408, 31.2452)
GERAR, KADESH, GAZA = (34.6064, 31.3819), (34.4138, 30.6433), (34.4517, 31.5202)
RAPHIA, ELARISH, OSTRAKINE = (34.2425, 31.2907), (33.7969, 31.1118), (33.4306, 31.1159)
BORG, HEBUA, DAPHNAE = (32.4147, 30.9230), (32.3746, 30.9352), (32.1735, 30.8600)
AVARIS, TANIS = (31.8229, 30.7863), (31.8836, 30.9755)
MASKHUTA, RETABA = (32.0996, 30.5534), (31.9644, 30.5486)
BUBASTIS, HELIOPOLIS = (31.5111, 30.5724), (31.3075, 30.1294)

# Genesis names no road. Two ran from the Negev to the eastern Delta: the coast
# road (Egypt's "Ways of Horus"; Exodus 13:17's "way to the land of the
# Philistines") to the border fort at Tjaru, and a desert road to the Wadi
# Tumilat, perhaps "the way to Shur" (Genesis 16:7). Both dashed. The desert
# road's waypoints (Nitzana, Jebel Libni, Bir Gifgafa) are rough.
COAST = [BEERSHEBA, GERAR, RAPHIA, ELARISH, OSTRAKINE, (33.05, 31.08), (32.62, 30.95), BORG,
         HEBUA, DAPHNAE, (31.98, 30.83), AVARIS]
SHUR = [BEERSHEBA, (34.43, 30.88), (33.90, 30.70), (33.20, 30.50), (32.62, 30.60),
        (32.40, 30.60), (32.20, 30.565), MASKHUTA, RETABA, (31.78, 30.61), (31.80, 30.71), AVARIS]
HOME = [BETHEL, (35.2032, 31.7070), HEBRON, BEERSHEBA]   # the ridge road, 12:9 and 13:3
# The Nile's eastern branches in the 2nd millennium BC, approximate: anchored at
# Bubastis, Avaris, Daphnae and Tanis (sources on the sheet), interpolated
# between. The Pelusiac then ran into a lagoon by Tjaru, not yet to Pelusium.
PELUSIAC = [(31.23, 30.12), (31.38, 30.35), BUBASTIS, (31.65, 30.68), (31.80, 30.785),
            (31.98, 30.84), DAPHNAE, (32.30, 30.90), (32.44, 30.955)]
TANITIC = [(31.50, 30.60), (31.62, 30.75), (31.75, 30.88), TANIS, (31.95, 31.10), (32.00, 31.25)]
LAGOON = [(32.42, 30.93), (32.52, 30.90), (32.64, 30.94), (32.70, 31.01), (32.62, 31.06),
          (32.49, 31.04), (32.42, 30.99)]
# The Wadi Tumilat, a strip watered by the Nile flood from the Delta to Lake Timsah.
TUMILAT = [(31.70, 30.585), (31.95, 30.577), (32.10, 30.576), (32.27, 30.592),
           (32.27, 30.545), (32.10, 30.533), (31.95, 30.530), (31.70, 30.538)]

def miles(pts): return 10 * round(gc_miles(pts) / 10)

def water(fr, uid):
    """The ancient branches with their green banks, the Wadi Tumilat, the lagoon."""
    ppd = abs(fr(32, 30)[1] - fr(32, 31)[1])          # pixels per degree of latitude
    out = f'<g clip-path="url(#landclip{uid})"><path d="{poly(fr, TUMILAT)}Z" fill="{GREEN}"/>'
    for br in (PELUSIAC, TANITIC):
        out += (f'<path d="{poly(fr, br)}" fill="none" stroke="{GREEN}" stroke-width="{ppd * 0.07:.1f}" '
                f'stroke-linecap="round" stroke-linejoin="round"/>')
    out += (f'<path d="{poly(fr, LAGOON)}Z" fill="{SEA}" stroke="{SHORE}" stroke-width="0.8" '
            f'stroke-dasharray="3 2"/></g>')
    for br in (PELUSIAC, TANITIC):
        out += (f'<path d="{poly(fr, br)}" fill="none" stroke="{RIVER}" stroke-width="1.7" '
                f'stroke-dasharray="6 3"/>')
    return out

# --- panel A: the whole road --------------------------------------------------------
DELTA_BOX = (31.15, 29.93, 32.62, 31.33)

def road_panel():
    box = (31.0, 30.45, 35.45, 32.02)
    fr, base = panel(box, W, (33.2, 31.2), 3, 0.35, 1.2, 1/60, 1.2, True, 'A')
    P = lambda p: fr(*p)
    out = [base, water(fr, 'A')]
    out.append(line(fr, HOME, ROAD, 3.2))
    out.append(line(fr, COAST, ROAD, 3.0, '9 5'))
    out.append(line(fr, SHUR, ROAD, 3.0, '9 5'))
    out.append(arrows(fr, COAST[:-3], 92, ROAD, 4.6))
    out.append(arrows(fr, SHUR[:-5], 92, ROAD, 4.6))
    out.append(arrows(fr, HOME[::-1], 70, ROAD, 4.6))
    corners = [(DELTA_BOX[0], DELTA_BOX[1]), (DELTA_BOX[2], DELTA_BOX[1]),
               (DELTA_BOX[2], DELTA_BOX[3]), (DELTA_BOX[0], DELTA_BOX[3])]
    out.append(f'<polygon points="{" ".join("%.1f,%.1f" % P(c) for c in corners)}" fill="none" '
               f'stroke="#444" stroke-width="1" stroke-dasharray="3 2"/>')
    out.append(text(*fr(33.6, 31.68), 'THE GREAT SEA', 17, WATER_TEXT, 'middle', italic=True,
                    halo=False, spacing=3))
    out.append(text(*fr(33.12, 30.9), 'WILDERNESS OF SHUR', 13.5, '#a39a86', 'middle', italic=True,
                    halo=False, spacing=2.5))
    x, y = fr(33.62, 31.22)
    out.append(stack(x, y, [('the coast road', 13, ROAD, True, True),
                            ('Egypt’s “Ways of Horus”', 12, ROAD, True, False)], anchor='middle'))
    x, y = fr(33.62, 30.63)
    out.append(text(x, y - 9, '“the way to Shur” (16:7)?', 13, ROAD, 'middle', italic=True,
                    weight='bold', rotate=-19))
    # Bethel and Ai: the altar at both ends
    xb, yb = P(BETHEL); xa, ya = P(AI)
    out.append(dot(xb, yb, 4.2, INK)); out.append(dot(xa, ya, 4.2, INK))
    out.append(tent(xb - 18, yb - 1, 6)); out.append(altar(xb - 34, yb - 1, 5.5))
    out.append(stack(xb - 46, yb + 2, [('Bethel and Ai', 15, INK, False, True),
                                        ('his altar (12:8), and back', 12.5, INK, True, False),
                                        ('to it (13:3–4)', 12.5, INK, True, False)], anchor='end'))
    for name, p, dx, dy, anchor in [('Hebron', HEBRON, 8, 4, 'start'), ('Gaza', GAZA, -8, 4, 'end')]:
        x, y = P(p); out.append(dot(x, y, 3.2, GREY)); out.append(text(x + dx, y + dy, name, 13, GREY, anchor))
    x, y = P(BEERSHEBA)
    out.append(dot(x, y, 4.2, INK)); out.append(text(x + 9, y + 5, 'Beersheba', 14, INK))
    out.append(stack(*fr(34.98, 31.06), [('THE NEGEV', 14, ROAD, False, True),
                                          ('12:9; 13:1', 12, INK, True, False)]))
    x, y = P(GERAR)
    out.append(dot(x, y, 3.4, INK)); out.append(text(x + 2, y - 9, 'Gerar', 13.5, INK, 'middle'))
    out.append(stack(*fr(34.3, 31.16), [('the same story again:', 12, LATER, True, False),
                                         ('Abraham (20); Isaac (26)', 12, LATER, True, False)], anchor='middle'))
    x, y = P(KADESH)
    out.append(dot(x, y, 3.2, GREY))
    out.append(stack(x + 8, y + 4, [('Kadesh', 13, GREY, False, False),
                                     ('Israel’s camp (Num 20:1)', 12, LATER, True, False)]))
    x, y = fr(33.12, 30.855)
    out.append(stack(x, y, [('Hagar flees toward Shur (16:7);', 12, LATER, True, False),
                            ('Israel walks into it from the', 12, LATER, True, False),
                            ('sea (Exodus 15:22)', 12, LATER, True, False)], anchor='middle'))
    for p in (HEBUA, MASKHUTA): out.append(dot(*P(p), 3.0, INK))
    x, y = P(AVARIS); out.append(dot(x, y, 4.2, INK))
    out.append(text(x - 8, y - 8, 'Avaris', 13.5, INK, 'end', weight='bold'))
    out.append(text(*fr(31.6, 31.62), 'EGYPT', 15, '#8a7f66', 'middle', weight='bold', spacing=4, halo=False))
    return fr.height, ''.join(out)

# --- panel B: the eastern Delta ------------------------------------------------------------
def delta_panel(width):
    fr, base = panel(DELTA_BOX, width, (31.885, 30.63), 1.5, 0.3, 1.3, 1/120, 1.5, True, 'B')
    P = lambda p: fr(*p)
    out = [base, water(fr, 'B')]
    out.append(line(fr, COAST[-5:], ROAD, 3.4, '10 6'))
    out.append(line(fr, SHUR[-7:], ROAD, 3.4, '10 6'))
    out.append(arrows(fr, COAST[-5:], 80, ROAD, 5))
    out.append(arrows(fr, SHUR[-7:], 80, ROAD, 5))
    out.append(text(*fr(31.40, 30.40), 'Pelusiac branch', 12, WATER_TEXT, 'middle', italic=True, rotate=-50))
    out.append(text(*fr(31.995, 31.19), 'Tanitic branch', 12, WATER_TEXT, 'middle', italic=True, rotate=-72))
    out.append(text(*fr(32.56, 31.0), 'lagoon', 11.5, WATER_TEXT, 'middle', italic=True, halo=False))
    out.append(stack(*fr(31.98, 30.36), [('GOSHEN', 14, LATER, True, True),
                                          ('Jacob’s family (45:10; 47:4)', 12, LATER, True, False)],
                     anchor='middle'))
    out.append(text(*fr(32.45, 30.30), 'Bitter Lakes', 11.5, WATER_TEXT, 'middle', italic=True, halo=False))
    out.append(text(*fr(32.32, 30.62), 'L. Timsah', 11, WATER_TEXT, 'middle', italic=True, halo=False))
    out.append(stack(*fr(32.08, 30.70), [('WADI TUMILAT', 12, SITE, False, True),
                                          ('Tjeku, the herders’ gate', 12, SITE, True, False)], anchor='middle'))
    x, y = P(AVARIS)
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="none" stroke="{ROAD}" stroke-width="2.2"/>')
    out.append(dot(x, y, 5, SITE))
    out.append(stack(x - 14, y - 50, [('AVARIS', 17, SITE, False, True),
                                       ('once “the door of the two roads”:', 12.5, SITE, True, False),
                                       ('people from Canaan lived', 12.5, SITE, True, False),
                                       ('here, c. 1830–1530 BC', 12.5, SITE, True, False),
                                       ('later Rameses (Ex 1:11; 12:37)', 12.5, LATER, True, False)],
                     anchor='end'))
    x, y = P(TANIS)
    out.append(dot(x, y, 4.6, TRAD))
    out.append(stack(x - 10, y - 66, [('ZOAN (Tanis)', 15, TRAD, False, True),
                                       ('where the Genesis Apocryphon', 12, TRAD, True, False),
                                       ('sets the story (cf. Jubilees);', 12, TRAD, True, False),
                                       ('built only c. 1070 BC', 12, TRAD, True, False)], anchor='end'))
    x, y = P(HELIOPOLIS)
    out.append(dot(x, y, 4.6, TRAD))
    out.append(stack(x + 10, y - 40, [('ON (Heliopolis)', 15, TRAD, False, True),
                                       ('Pseudo-Eupolemus: Abram', 12, TRAD, True, False),
                                       ('lived with its priests', 12, TRAD, True, False),
                                       ('Joseph’s wife from On (41:45)', 12, LATER, True, False)]))
    x, y = P(BUBASTIS)
    out.append(dot(x, y, 3.2, GREY)); out.append(text(x - 7, y + 4, 'Bubastis', 12.5, GREY, 'end'))
    x, y = P(HEBUA)
    out.append(dot(x, y, 4, SITE))
    out.append(stack(x - 2, y + 18, [('Tjaru', 14, SITE, False, True),
                                      ('the border fort', 12, GREY, True, False)], anchor='middle'))
    x, y = P(MASKHUTA)
    out.append(dot(x, y, 3.6, SITE))
    out.append(text(x + 7, y + 17, 'Sukkoth? (Ex 12:37)', 12, LATER, 'start', italic=True))
    x, y = P(RETABA)
    out.append(dot(x, y, 3.6, SITE))
    out.append(text(x - 6, y + 17, 'Pithom? (Ex 1:11)', 12, LATER, 'end', italic=True))
    out.append(stack(10, fr.height - 24, [('↓ to Memphis and Itjtawy, Pharaoh’s court in', 12, GREY, True, False),
                                           ('the Middle Kingdom: 75–90 miles from Avaris', 12, GREY, True, False)]))
    return fr.height, ''.join(out)

# --- the painting and the key -------------------------------------------------------------
def painting(w):
    from PIL import Image
    os.makedirs(MET, exist_ok=True)
    big, small = os.path.join(MET, 'aamu-orig.jpg'), os.path.join(MET, 'aamu-1100.jpg')
    if not os.path.exists(small):
        if not os.path.exists(big):
            urllib.request.urlretrieve(MET_URL, big)
        im = Image.open(big).convert('RGB')
        im.resize((1100, round(im.size[1] * 1100 / im.size[0])), Image.LANCZOS).save(small, quality=82, optimize=True)
    iw, ih = Image.open(small).size
    h = w * ih / iw
    b64 = base64.b64encode(open(small, 'rb').read()).decode()
    out = (f'<image x="0" y="0" width="{w:.0f}" height="{h:.1f}" preserveAspectRatio="xMidYMid meet" '
           f'href="data:image/jpeg;base64,{b64}"/>'
           f'<rect x="0.5" y="0.5" width="{w - 1:.0f}" height="{h - 1:.1f}" fill="none" stroke="#555" stroke-width="1"/>')
    y = h + 15
    for s in ['Visitors from the east arrive in Egypt, c. 1890 BC:',
              'Abisha (right), “ruler of a foreign land,” and his 37',
              'Aamu (“Asiatics”), in a tomb at Beni Hasan.',
              'Facsimile by N. de Garis Davies (the Met, CC0).']:
        out += text(2, y, s, 12, GREY, italic=True, halo=False); y += 14.5
    return out, y

def key(w):
    rows = [('abram', 'Abram in the land (12:9; 13:1–3)'),
            ('abramd', 'roads to Egypt: Genesis names neither'),
            ('altar', 'his altar (12:8; 13:4)'),
            ('trad', 'where ancient readers set the story'),
            ('ring', 'a town of people from Canaan'),
            ('later', 'later on the same ground'),
            ('nile', 'Nile branches then (approximate)'),
            ('green', 'fertile land')]
    g, y = [], 0
    for kind, s in rows:
        y += 21
        sx, sy = 20, y - 5
        g.append({'abram': f'<path d="M5,{sy} L35,{sy}" stroke="{ROAD}" stroke-width="3.2"/>',
                  'abramd': f'<path d="M5,{sy} L35,{sy}" stroke="{ROAD}" stroke-width="3.2" stroke-dasharray="9 5"/>',
                  'altar': altar(sx, sy, 5.5),
                  'trad': dot(sx, sy, 5, TRAD),
                  'ring': f'<circle cx="{sx}" cy="{sy}" r="8" fill="none" stroke="{ROAD}" stroke-width="2"/>' + dot(sx, sy, 4.4, SITE),
                  'later': text(sx, sy + 5, 'Aa', 14, LATER, 'middle', italic=True, halo=False),
                  'nile': f'<path d="M5,{sy} L35,{sy}" stroke="{RIVER}" stroke-width="1.8" stroke-dasharray="6 3"/>',
                  'green': f'<rect x="11" y="{sy - 7}" width="18" height="14" fill="{GREEN}" '
                           f'stroke="#9fb0ba" stroke-width="0.8"/>'}[kind])
        g.append(text(46, y, s, 14, INK, halo=False))
    return ''.join(g), y

def render():
    ha, a = road_panel()
    bw, gap = 480, 12
    hb, b = delta_panel(bw)
    cw = W - bw - gap
    pic, hp = painting(cw)
    k, hk = key(cw)
    print(f'right column: painting {hp:.0f} + key {hk:.0f} = {hp + 8 + hk:.0f} (panel {hb:.0f})')
    H = ha + gap + hb
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.0f}" font-family="{SERIF}" '
           f'role="img" aria-labelledby="t d">',
           '<title id="t">Down to Egypt and back (Genesis 12:10–13:4)</title>',
           '<desc id="d">Above: the road from Bethel and Ai through the Negev to the Nile Delta, by the '
           'coast road to the border fort at Tjaru or by the desert road to the Wadi Tumilat, with later events '
           'on the same ground in blue. Below left: the eastern Delta, showing Avaris, where people from Canaan '
           'lived c. 1830–1530 BC; Zoan (Tanis) and On (Heliopolis), where ancient readers set the story; '
           'and Goshen, Pithom, Sukkoth and Rameses from Exodus. Below right: a painting from a tomb at Beni '
           'Hasan, c. 1890 BC, of Asiatic visitors arriving in Egypt, and the key.</desc>',
           f'<rect width="{W}" height="{H:.0f}" fill="#fffdf6"/>',
           nest(0, 0, W, ha, a), nest(0, ha + gap, bw, hb, b),
           f'<g transform="translate({bw + gap} {ha + gap})">{pic}</g>',
           f'<g transform="translate({bw + gap} {ha + gap + hb - hk - 4:.1f})">{k}</g>', '</svg>']
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    s = '\n'.join(svg)
    open(OUT, 'w').write(s)
    print('wrote', os.path.normpath(OUT), W, round(H), f'{len(s)//1024} KB', 'coast', miles(COAST),
          'shur', miles(SHUR), 'home', miles(HOME))

if __name__ == '__main__':
    render()
