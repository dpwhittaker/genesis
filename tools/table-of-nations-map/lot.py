"""Draw the Session 14 map: the ridge and the plain (Genesis 13).

    ~/ml-env/bin/python lot.py   ->  ../../sessions/14-abram-and-lot/the-ridge-and-the-plain.svg

One printed page under the handout's title: a shaded-relief map of the hill
country from Bethel to Hebron and the Jordan plain below it, and a
cross-section from the ridge down to the Jordan. The thread the map carries is
the handout's: two ways to lift up your eyes. Lot looks east and down to the
plain "well watered everywhere… like the land of Egypt" (13:10); God tells
Abram to look north, south, east and west "from the place where you stand"
(13:14) - the rain-watered hill country that Deuteronomy 11:10-12 sets against
Egypt.

Base layers: relief from SRTM elevations (U.S. Geological Survey, public
domain), fetched once as Terrain Tiles (terrarium PNG, z11) into ./dem/; green
from the Koppen-Geiger climate map (Beck et al. 2023, CC BY 4.0), as on the
Session 11-13 maps; the Jordan from Natural Earth. Places and their sources:
the Session 14 sheet "The ridge and the plain".
"""
import base64, io, math, os, urllib.request
import numpy as np
from scipy import ndimage
from basemap import Albers, Frame, load, lines, simplify, koppen
from build_map import text, SERIF, WATER_TEXT, SEA, LAND, GREEN, RIVER, SHORE

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'sessions', '14-abram-and-lot', 'the-ridge-and-the-plain.svg')
DEM = os.path.join(HERE, 'dem')

ABRAM, LOT, SPEAK, LATER, READERS, INK, GREY = ('#9a3412', '#52606d', '#b7791f', '#2f5d8a',
                                               '#6b3f8f', '#222', '#555')
PLAIN_GREEN = '#c3e2b4'      # watered by springs and the river
W = 860

# --- elevation: SRTM via Terrain Tiles (terrarium encoding) ---------------------------
Z, TX, TY = 11, (1220, 1229), (828, 839)      # lon 34.45-36.21, lat 30.75-32.55
TILE_URL = 'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{}/{}/{}.png'
NPIX = 2 ** Z * 256

def dem():
    cache = os.path.join(DEM, 'mosaic.npy')
    if os.path.exists(cache):
        return np.load(cache)
    from PIL import Image
    os.makedirs(DEM, exist_ok=True)
    H = np.zeros(((TY[1] - TY[0] + 1) * 256, (TX[1] - TX[0] + 1) * 256), np.float32)
    for x in range(TX[0], TX[1] + 1):
        for y in range(TY[0], TY[1] + 1):
            p = os.path.join(DEM, f'{Z}_{x}_{y}.png')
            if not os.path.exists(p):
                urllib.request.urlretrieve(TILE_URL.format(Z, x, y), p)
            a = np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
            H[(y - TY[0]) * 256:(y - TY[0] + 1) * 256, (x - TX[0]) * 256:(x - TX[0] + 1) * 256] = \
                a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
    np.save(cache, H)
    return H

H = dem()

def merc(lon, lat):
    """lon/lat (arrays) -> fractional (row, col) in the mosaic."""
    lon, lat = np.asarray(lon, float), np.radians(np.asarray(lat, float))
    col = (lon + 180) / 360 * NPIX - TX[0] * 256
    row = (1 - np.log(np.tan(lat) + 1 / np.cos(lat)) / math.pi) / 2 * NPIX - TY[0] * 256
    return row, col

def elev(lon, lat):
    r, c = merc(lon, lat)
    return ndimage.map_coordinates(H, [np.atleast_1d(r), np.atleast_1d(c)], order=1)

# --- geometry helpers -----------------------------------------------------------------
R_EARTH = 6371000.0

def dist(a, b):
    p1, p2 = math.radians(a[1]), math.radians(b[1]); dl = math.radians(b[0] - a[0])
    return R_EARTH * math.acos(min(1, math.sin(p1) * math.sin(p2) + math.cos(p1) * math.cos(p2) * math.cos(dl)))

def miles(a, b):
    return dist(a, b) / 1609.344

def ft(m):
    return m * 3.28084

def inverse(fr, px, py):
    """Pixel -> lon/lat for a Frame over an Albers projection (vectorised)."""
    a = fr.proj
    x = px / fr.k + fr.x0
    y = fr.y1 - py / fr.k
    rho = np.sqrt(x * x + (a.rho0 - y) ** 2)
    th = np.arctan2(x, a.rho0 - y)
    lon = np.degrees(a.l0 + th / a.n)
    lat = np.degrees(np.arcsin(np.clip((a.C - (rho * a.n) ** 2) / (2 * a.n), -1, 1)))
    return lon, lat

# --- places (lon, lat); identifications and sources on the sheet ------------------------
BETHEL, AI = (35.2383, 31.9283), (35.2616, 31.9167)
CAMP = (35.250, 31.922)                       # "between Bethel and Ai" (12:8; 13:3)
ASUR = (35.2786, 31.9806)                     # Baal-hazor / Tell Asur: the Apocryphon's Ramath-Hazor
JERUSALEM, HEBRON = (35.2350, 31.7772), (35.1022, 31.5248)
MAMRE = (35.1048, 31.5570)                    # Ramat el-Khalil (OSM node 5529109623)
JERICHO = (35.4440, 31.8713)                  # Tell es-Sultan
NEBO = (35.7253, 31.7681)
HAMMAM = (35.6733, 31.8403)                   # Tall el-Hammam
SHECHEM = (35.2821, 32.2135)

BOX = (34.97, 31.47, 35.82, 32.085)            # w, s, e, n
CENTER = (35.40, 31.74)

def frame(width):
    proj = Albers(CENTER[0], CENTER[1] - 2, CENTER[1] - 2, CENTER[1] + 2)
    return Frame(BOX, width, proj, *CENTER)

# --- the relief raster ------------------------------------------------------------------
def hexrgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)

def relief(fr, scale=2):
    """The base map as a JPEG data URI: cream land, green where the climate is
    not desert, blue-green on the floor of the Jordan plain, the Dead Sea, all
    under a soft hillshade."""
    from PIL import Image
    w, h = int(round(fr.width * scale)), int(round(fr.height * scale))
    py, px = np.mgrid[0:h, 0:w].astype(float)
    lon, lat = inverse(fr, (px + 0.5) / scale, (py + 0.5) / scale)
    r, c = merc(lon, lat)
    E = ndimage.map_coordinates(H, [r, c], order=1)
    # ground metres per output pixel
    mpp = 1 / (fr.k * scale) * (dist((CENTER[0], CENTER[1]), (CENTER[0] + 0.1, CENTER[1])) /
                                (fr.proj(CENTER[0] + 0.1, CENTER[1])[0] - fr.proj(*CENTER)[0]))
    # hillshade, light from the north-west
    Es = ndimage.gaussian_filter(E, 0.8)
    gy, gx = np.gradient(Es, mpp)
    zf = 1.6
    slope = np.arctan(zf * np.hypot(gx, gy))
    aspect = np.arctan2(-gx, gy)
    shade = np.zeros_like(E)
    for az, alt, wt in ((315, 42, 0.65), (270, 50, 0.2), (0, 55, 0.15)):
        a, z = math.radians(az), math.radians(90 - alt)
        shade += wt * (np.cos(z) * np.cos(slope) + np.sin(z) * np.sin(slope) * np.cos(a - aspect))
    flat = math.cos(math.radians(90 - 45))
    f = np.clip(0.80 + 0.55 * (shade - flat), 0.48, 1.12)
    # colours
    kg, kw, kn, ks = koppen()
    kr = np.clip(((kn - lat) / ks).astype(int), 0, kg.shape[0] - 1)
    kc = np.clip(((lon - kw) / ks).astype(int), 0, kg.shape[1] - 1)
    k = kg[kr, kc]
    rain = (k == 8) | (k == 9)                 # Csa, Csb: a Mediterranean climate
    rain = ndimage.gaussian_filter(rain.astype(float), 3 * scale) > 0.5
    sea = dead_sea_mask(E, lon, lat)
    plain = plain_mask(E, lon, lat, scale)
    img = np.empty(E.shape + (3,))
    img[:] = hexrgb(LAND)
    img[rain] = hexrgb(GREEN)
    img[plain] = hexrgb(PLAIN_GREEN)
    img *= np.where(plain, 0.35 + 0.65 * f, f)[..., None]
    img[sea] = hexrgb(SEA)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=84, optimize=True, progressive=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode(), sea, plain, (w, h)

def dead_sea_mask(E, lon, lat):
    m = E <= -406
    lab, n = ndimage.label(m)
    # the component under the middle of the north basin
    r, c = np.unravel_index(np.argmin((lon - 35.50) ** 2 + (lat - 31.62) ** 2), E.shape)
    sea = lab == lab[r, c]
    return ndimage.binary_closing(ndimage.binary_fill_holes(sea), iterations=2)

PLAIN_C, PLAIN_R = (35.565, 31.855), (0.175, 0.125)    # the "round" (kikkar) of the Jordan

def plain_mask(E, lon, lat, scale):
    """The floor of the round plain north of the Dead Sea: ground below -170 m
    within an oval around the lower Jordan, smoothed."""
    oval = ((lon - PLAIN_C[0]) / PLAIN_R[0]) ** 2 + ((lat - PLAIN_C[1]) / PLAIN_R[1]) ** 2
    m = (E < -170) & (oval < 1) & (lat > 31.74)
    m = ndimage.binary_opening(m, iterations=2 * scale)
    return ndimage.gaussian_filter(m.astype(float), 2.5 * scale) > 0.5

# --- symbols (as on the Session 12-13 maps) ---------------------------------------------
def star(x, y, r, color=SPEAK):
    pts = []
    for i in range(8):
        a = math.pi / 4 * i - math.pi / 2
        rr = r if i % 2 == 0 else r * 0.38
        pts.append(f'{x + rr*math.cos(a):.1f},{y + rr*math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{color}" stroke="#fffdf6" stroke-width="1"/>'

def altar(x, y, s, color=ABRAM):
    return (f'<g fill="{color}" stroke="#fffdf6" stroke-width="0.8">'
            f'<rect x="{x - s:.1f}" y="{y - s*0.55:.1f}" width="{2*s:.1f}" height="{s*1.1:.1f}"/>'
            f'<rect x="{x - s*1.35:.1f}" y="{y + s*0.55:.1f}" width="{2.7*s:.1f}" height="{s*0.6:.1f}"/></g>')

def tent(x, y, s, color=ABRAM):
    return (f'<path d="M{x - s*1.3:.1f},{y + s:.1f} L{x:.1f},{y - s:.1f} L{x + s*1.3:.1f},{y + s:.1f} Z" '
            f'fill="{color}" stroke="#fffdf6" stroke-width="0.8"/>')

def tree(x, y, s, color='#3f6b35'):
    """A broad oak: trunk and a rounded crown."""
    return (f'<g stroke="#fffdf6" stroke-width="0.8">'
            f'<rect x="{x - s*0.18:.1f}" y="{y - s*0.2:.1f}" width="{s*0.36:.1f}" height="{s*1.1:.1f}" fill="#6b4a2b"/>'
            f'<ellipse cx="{x:.1f}" cy="{y - s*0.55:.1f}" rx="{s*1.05:.1f}" ry="{s*0.75:.1f}" fill="{color}"/></g>')

def dot(x, y, r, color):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{color}" stroke="#fffdf6" stroke-width="1"/>'

def stack(x, y, rows, anchor='start', lh=1.2, halo=True):
    """rows: (string, size, color, italic, bold), stacked downward from y."""
    out = ''
    for s, size, color, italic, bold in rows:
        out += text(x, y, s, size, color, anchor, italic=italic, weight='bold' if bold else 'normal',
                    halo=halo)
        y += size * lh
    return out

def poly(fr, pts):
    return 'M' + ' L'.join('%.1f,%.1f' % fr(*p) for p in pts)

def line(fr, pts, color, width, dash=None, opacity=1):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<path d="{poly(fr, pts)}" fill="none" stroke="{color}" stroke-width="{width}"{d} '
            f'stroke-linecap="round" stroke-linejoin="round" opacity="{opacity}"/>')

def arrowhead(x, y, ang, size, color):
    return (f'<path d="M{-size:.1f},{-size*0.75:.1f} L{size*0.7:.1f},0 L{-size:.1f},{size*0.75:.1f} Z" '
            f'fill="{color}" transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})"/>')

def end_arrow(fr, pts, size, color):
    (x1, y1), (x2, y2) = fr(*pts[-2]), fr(*pts[-1])
    return arrowhead(x2, y2, math.degrees(math.atan2(y2 - y1, x2 - x1)), size, color)

def arrows(fr, pts, every, color, size):
    px = [fr(*p) for p in pts]
    out, acc, nxt = '', 0.0, every * 0.5
    for (x1, y1), (x2, y2) in zip(px, px[1:]):
        L = math.hypot(x2 - x1, y2 - y1)
        while L and acc + L >= nxt:
            t = (nxt - acc) / L
            x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
            ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
            out += (f'<path d="M{-size:.1f},{-size*0.8:.1f} L{size*0.6:.1f},0 L{-size:.1f},{size*0.8:.1f}" '
                    f'fill="none" stroke="{color}" stroke-width="{size*0.45:.1f}" stroke-linejoin="round" '
                    f'transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})"/>')
            nxt += every
        acc += L
    return out

def jordan(fr):
    """The Jordan's Natural Earth centerline inside the box, smoothed a little."""
    out = []
    for f in load('ne_10m_rivers_lake_centerlines')['features']:
        if f['properties'].get('name') != 'Jordan':
            continue
        for ln in lines(f['geometry']):
            run = [p for p in ln if BOX[0] <= p[0] <= BOX[2] and 31.772 <= p[1] <= BOX[3] + 0.05]
            if len(run) > 1:
                out.append(poly(fr, run))
    return ''.join(f'<path d="{d}" fill="none" stroke="{RIVER}" stroke-width="2.2" stroke-linejoin="round"/>'
                   for d in out)

# --- the section line ---------------------------------------------------------------------
def dest(p, az, d):
    p1, l1, t = math.radians(p[1]), math.radians(p[0]), math.radians(az); dr = d / R_EARTH
    p2 = math.asin(math.sin(p1) * math.cos(dr) + math.cos(p1) * math.sin(dr) * math.cos(t))
    l2 = l1 + math.atan2(math.sin(t) * math.sin(dr) * math.cos(p1), math.cos(dr) - math.sin(p1) * math.sin(p2))
    return math.degrees(l2), math.degrees(p2)

def bearing(a, b):
    p1, p2 = math.radians(a[1]), math.radians(b[1]); dl = math.radians(b[0] - a[0])
    return (math.degrees(math.atan2(math.sin(dl) * math.cos(p2),
                                    math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl))) + 360) % 360

SECTION_AZ = bearing(CAMP, JERICHO)               # the line runs through the camp and Jericho
SECTION_KM = (-11.0, 50.0)                        # km from the camp, west to east
SEC_A, SEC_B = dest(CAMP, SECTION_AZ, SECTION_KM[0] * 1000), dest(CAMP, SECTION_AZ, SECTION_KM[1] * 1000)

# --- the routes ---------------------------------------------------------------------------
# Lot: down from the ridge to Jericho and out into the plain. Genesis names no road.
LOT_ROUTE = [CAMP, (35.282, 31.912), (35.318, 31.902), (35.360, 31.889), (35.400, 31.879),
             JERICHO, (35.500, 31.858)]
# Abram: the ridge road south, through Jerusalem and Bethlehem, to Hebron and Mamre.
ABRAM_ROUTE = [CAMP, (35.232, 31.865), JERUSALEM, (35.2032, 31.7070), (35.160, 31.640),
               (35.118, 31.580), MAMRE]
MILES = {'down': round(miles(CAMP, JERICHO)),
         'mamre': round(sum(miles(a, b) for a, b in zip(ABRAM_ROUTE, ABRAM_ROUTE[1:])))}

# --- panel A: the map -----------------------------------------------------------------------
def ft_label(m):
    v = 50 * round(ft(m) / 50)
    return (f'{abs(v):,.0f} ft below sea level' if v < 0 else f'{v:,.0f} ft')

def key(w):
    rows = [('abram', 'Abram, to Mamre (13:18)'), ('lot', 'Lot, down to the plain (13:11)'),
            ('star', 'God speaks (13:14)'), ('altar', 'Abram’s tent and altars'),
            ('tree', 'the oaks of Mamre'), ('readers', 'where an ancient reader sets it'),
            ('later', 'later on the same ground'), ('green', 'watered by rain'),
            ('plain', 'watered by springs and river'), ('sec', 'the section below')]
    g, y = [], 6
    for kind, s in rows:
        y += 19.5
        sx, sy = 22, y - 5
        g.append({'abram': f'<path d="M8,{sy} L36,{sy}" stroke="{ABRAM}" stroke-width="3.2"/>',
                  'lot': f'<path d="M8,{sy} L36,{sy}" stroke="{LOT}" stroke-width="3" stroke-dasharray="7 4"/>',
                  'star': star(sx, sy, 8.5), 'altar': tent(sx - 7, sy + 1, 5) + altar(sx + 8, sy, 4.6),
                  'tree': tree(sx, sy + 4, 7.5),
                  'readers': text(sx, sy + 5, 'Aa', 13.5, READERS, 'middle', italic=True, halo=False),
                  'later': text(sx, sy + 5, 'Aa', 13.5, LATER, 'middle', italic=True, halo=False),
                  'green': f'<rect x="12" y="{sy - 7}" width="20" height="14" fill="{GREEN}" stroke="#9fb0ba" stroke-width="0.8"/>',
                  'plain': f'<rect x="12" y="{sy - 7}" width="20" height="14" fill="{PLAIN_GREEN}" stroke="#9fb0ba" stroke-width="0.8"/>',
                  'sec': f'<path d="M8,{sy} L36,{sy}" stroke="#555" stroke-width="1.1" stroke-dasharray="2 3"/>'}[kind])
        g.append(text(44, y, s, 13.5, INK, halo=False))
    h = y + 10
    return (f'<rect width="{w}" height="{h}" fill="#fffdf6" fill-opacity="0.94" stroke="#777" stroke-width="0.8"/>'
            + ''.join(g)), h

def map_panel():
    fr = frame(W)
    uri, sea, plain, (iw, ih) = relief(fr)
    out = [f'<image href="{uri}" x="0" y="0" width="{W}" height="{fr.height:.1f}" preserveAspectRatio="none"/>',
           jordan(fr)]
    P = lambda p: fr(*p)
    e = lambda p: float(elev(*p)[0])

    # the section line
    out.append(line(fr, [SEC_A, SEC_B], '#555', 1.1, '2 3', 0.9))
    for lab, p, dx, dy in (('A', SEC_A, -9, 5), ('B', SEC_B, 0, -8)):
        x, y = P(p)
        out.append(text(x + dx, y + dy, lab, 14, '#444', 'middle', weight='bold'))

    # region names
    out.append(stack(26, 425, [('THE HILL COUNTRY', 15, '#3f5f2e', False, True),
                               ('watered by rain: “a land that', 12.5, '#3f5f2e', True, False),
                               ('drinks in water from the rains”', 12.5, '#3f5f2e', True, False),
                               ('(Deut 11:11)', 12.5, '#3f5f2e', True, False)]))
    out.append(text(392, 492, 'THE WILDERNESS', 14, '#6f6857', 'middle', weight='bold', spacing=1))
    out.append(text(*fr(35.505, 31.60), 'DEAD SEA', 15, WATER_TEXT, 'middle', italic=True, halo=False,
                    spacing=2, rotate=-82))
    out.append(text(*fr(35.535, 31.545), '“the Salt Sea” (14:3)', 12, WATER_TEXT, 'middle', italic=True,
                    halo=False, rotate=-82))
    out.append(text(*fr(35.583, 31.985), 'Jordan', 13, WATER_TEXT, 'middle', italic=True, rotate=-82))
    out.append(stack(612, 318, [('THE PLAIN OF THE JORDAN', 13.5, '#24501f', False, True),
                                ('the kikkar, “the round”: “well watered', 12, '#24501f', True, False),
                                ('everywhere… like the garden of the LORD,', 12, '#24501f', True, False),
                                ('like the land of Egypt” (13:10)', 12, '#24501f', True, False)],
                     anchor='middle'))
    out.append(text(770, 500, 'MOAB', 15, LATER, 'middle', weight='bold', spacing=2))
    out.append(text(770, 516, 'Lot’s descendants (19:37)', 12, LATER, 'middle', italic=True))

    # the offer: left = north, right = south
    xc, yc = P(CAMP)
    out.append(line(fr, [(35.249, 31.945), (35.246, 32.0), (35.244, 32.07)], ABRAM, 2, '5 4', 0.9))
    out.append(end_arrow(fr, [(35.246, 32.0), (35.244, 32.075)], 7, ABRAM))
    out.append(stack(272, 22, [('“to the left”: north', 13, ABRAM, True, True)], anchor='end'))
    out.append(stack(258, 300, [('“to the right”: south', 13, ABRAM, True, True),
                                ('Abram’s offer (13:9)', 12, ABRAM, True, False)], anchor='end'))

    # Abram's ridge road to Mamre
    out.append(line(fr, ABRAM_ROUTE, ABRAM, 3.4))
    out.append(arrows(fr, ABRAM_ROUTE, 70, ABRAM, 5))
    # Lot's road down
    out.append(line(fr, LOT_ROUTE, LOT, 3.2, '8 5'))
    out.append(end_arrow(fr, LOT_ROUTE, 9, LOT))

    # Jerusalem
    x, y = P(JERUSALEM)
    out.append(dot(x, y, 3.4, '#6b6b6b'))
    out.append(text(x + 9, y + 5, 'Jerusalem', 14, GREY))

    # God's word at the camp: four directions
    sx, sy = xc, yc
    for ang in (0, 90, 180, 270):
        a = math.radians(ang)
        x2, y2 = sx + 34 * math.sin(a), sy - 34 * math.cos(a)
        out.append(f'<path d="M{sx:.1f},{sy:.1f} L{x2:.1f},{y2:.1f}" stroke="{SPEAK}" stroke-width="2.4"/>')
        out.append(arrowhead(x2, y2, ang - 90, 6, SPEAK))
    out.append(star(sx, sy, 10))
    out.append(stack(250, 70, [('“Lift up your eyes and look', 14, INK, True, True),
                               ('from the place where you are,', 14, INK, True, True),
                               ('north, south, east, and west”', 14, INK, True, True),
                               ('(13:14, literally)', 12.5, GREY, True, False)], anchor='end'))
    xb, yb = P(BETHEL); xa, ya = P(AI)
    out.append(dot(xb, yb, 4.2, INK)); out.append(dot(xa, ya, 4.2, INK))
    out.append(text(xb - 9, yb - 4, 'Bethel', 17, INK, 'end', weight='bold'))
    out.append(text(xa + 9, ya + 14, 'Ai', 17, INK, 'start', weight='bold'))
    out.append(tent(xb - 14, yb + 17, 6)); out.append(altar(xb + 1, yb + 18, 5))
    out.append(stack(xb - 24, yb + 16, [('tent and altar,', 12.5, ABRAM, True, False),
                                         ('“the place where he had', 12.5, ABRAM, True, False),
                                         ('first built” it (13:3–4);', 12.5, ABRAM, True, False),
                                         (ft_label(e(BETHEL)), 12, GREY, False, False)], anchor='end'))

    # Ramath-Hazor, the Apocryphon's lookout
    x, y = P(ASUR)
    out.append(dot(x, y, 4, READERS))
    out.append(stack(x + 9, y - 30, [('Ramath-Hazor', 13.5, READERS, False, True),
                                      ('the Genesis Apocryphon’s', 12, READERS, True, False),
                                      ('lookout (1QapGen XXI 8–12);', 12, READERS, True, False),
                                      ('3,330 ft', 12, GREY, False, False)]))     # surveyed 1,016 m

    # Lot
    out.append(stack(308, 300, [('Lot “lifted up his eyes', 13.5, LOT, True, True),
                                ('and saw” (13:10, literally);', 13.5, LOT, True, True),
                                ('he chose, and “traveled', 13.5, LOT, True, True),
                                ('toward the east” (13:11)', 13.5, LOT, True, True)]))
    x, y = P(JERICHO)
    out.append(dot(x, y, 4, '#6b6b6b'))
    out.append(stack(x - 9, y - 22, [('Jericho', 14, GREY, False, False),
                                      (ft_label(e(JERICHO)), 12, GREY, False, False)], anchor='end'))
    out.append(text(x - 9, y + 13, 'later: Joshua (Josh 6)', 12, LATER, 'end', italic=True))
    x, y = P(HAMMAM)
    out.append(dot(x, y, 4, LOT))
    out.append(stack(x + 8, y - 10, [('Sodom?', 13.5, LOT, False, True),
                                      ('one proposal:', 12, LOT, True, False),
                                      ('Tall el-Hammam', 12, LOT, True, False)]))

    # Hebron, Mamre
    xm, ym = P(MAMRE); xh, yh = P(HEBRON)
    out.append(dot(xh, yh, 3.6, '#6b6b6b'))
    out.append(text(xh - 9, yh + 5, 'Hebron', 14, GREY, 'end'))
    # three short lines, anchored at the dot: Georgia (most readers' screens) runs wide
    for i, s in enumerate(('later: Machpelah,', 'the family grave', '(23:19)')):
        out.append(text(xh - 9, yh + 20 + 14 * i, s, 12, LATER, 'end', italic=True))
    out.append(tree(xm - 1, ym - 4, 10)); out.append(altar(xm + 17, ym + 2, 5.5))
    out.append(stack(xm + 30, ym - 16, [('the oaks of Mamre', 15.5, INK, False, True),
                                         ('“he built an altar to the LORD', 12.5, ABRAM, True, False),
                                         ('there” (13:18); ' + ft_label(e(MAMRE)), 12.5, ABRAM, True, False),
                                         ('later: “The LORD appeared to', 12, LATER, True, False),
                                         ('Abraham by the oaks of Mamre” (18:1)', 12, LATER, True, False)]))
    out.append(stack(196, 520, [(f'about {MILES["mamre"]} miles', 13, ABRAM, False, True),
                                ('along the ridge', 12, ABRAM, True, False)], anchor='end'))

    # Nebo
    x, y = P(NEBO)
    out.append(dot(x, y, 3.6, LATER))
    out.append(stack(852, y + 18, [('Mount Nebo: Moses is shown', 12, LATER, True, False),
                                   ('“the plain of the valley of', 12, LATER, True, False),
                                   ('Jericho… as far as Zoar”', 12, LATER, True, False),
                                   ('(Deut 34:3)', 12, LATER, True, False)], anchor='end'))
    # off the map, south
    out.append(stack(518, fr.height - 22, [('↓ Zoar, and the southern proposals', 11.5, LOT, True, False),
                                           ('for Sodom: 40–60 miles south', 11.5, LOT, True, False)],
                     anchor='middle', lh=1.15))
    # the key
    kw = 240           # fits the longest row in Georgia, which is wider than Times
    k, kh = key(kw)
    out.append(f'<g transform="translate({W - kw - 1} {fr.height - kh - 1:.0f})">{k}</g>')
    return fr.height, ''.join(out)

# --- panel B: the cross-section ----------------------------------------------------------------
def profile_panel(width, height):
    km0, km1 = SECTION_KM
    ks = np.arange(km0, km1 + 0.001, 0.1)
    pts = [dest(CAMP, SECTION_AZ, k * 1000) for k in ks]
    lon = np.array([p[0] for p in pts]); lat = np.array([p[1] for p in pts])
    E = elev(lon, lat)
    kg, kw, kn, ksz = koppen()
    k = kg[((kn - lat) / ksz).astype(int), ((lon - kw) / ksz).astype(int)]
    rain = (k == 8) | (k == 9)
    oval = ((lon - PLAIN_C[0]) / PLAIN_R[0]) ** 2 + ((lat - PLAIN_C[1]) / PLAIN_R[1]) ** 2
    plain = (E < -170) & (oval < 1)
    top, bot = 26, height - 20
    zmin, zmax = -480, 1150
    X = lambda km: 14 + (km - km0) / (km1 - km0) * (width - 28)
    Y = lambda z: bot - (z - zmin) / (zmax - zmin) * (bot - top)
    xs, ys = X(ks), Y(E)
    vex = ((width - 28) / (km1 - km0) / 1000) and ((bot - top) / (zmax - zmin)) / ((width - 28) / ((km1 - km0) * 1000))
    out = [f'<rect width="{width}" height="{height}" fill="#fffdf6"/>']
    ground = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in zip(xs, ys)) + f' L{xs[-1]:.1f},{bot + 20} L{xs[0]:.1f},{bot + 20} Z'
    out.append(f'<clipPath id="groundclip"><path d="{ground}"/></clipPath>')
    out.append(f'<path d="{ground}" fill="{LAND}"/>')
    # coloured spans
    def spans(mask):
        s, i = [], 0
        while i < len(mask):
            if mask[i]:
                j = i
                while j < len(mask) and mask[j]: j += 1
                s.append((i, j - 1)); i = j
            else:
                i += 1
        return s
    g = '<g clip-path="url(#groundclip)">'
    for mask, col in ((rain, GREEN), (plain, PLAIN_GREEN)):
        for a, b in spans(mask):
            g += f'<rect x="{xs[a]:.1f}" y="{top - 10}" width="{xs[b] - xs[a] + 0.6:.1f}" height="{height}" fill="{col}"/>'
    out.append(g + '</g>')
    out.append('<path d="' + 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in zip(xs, ys))
               + '" fill="none" stroke="#6d5f4a" stroke-width="1.4" stroke-linejoin="round"/>')
    # sea level
    out.append(f'<path d="M14,{Y(0):.1f} L{width - 14},{Y(0):.1f}" stroke="{WATER_TEXT}" stroke-width="1" '
               f'stroke-dasharray="5 4"/>')
    out.append(text(width - 16, Y(0) - 5, 'sea level', 12, WATER_TEXT, 'end', italic=True))
    # the camp, Jericho, the Jordan
    i0 = int(np.argmin(abs(ks)))
    xc, yc = xs[i0], ys[i0]
    out.append(tent(xc - 9, yc - 10, 6)); out.append(altar(xc + 8, yc - 9, 5))
    out.append(stack(40, yc - 24, [('the ridge between Bethel and Ai, ' + ft_label(float(E[i0])), 13, ABRAM, False, True)]))
    ij = int(np.argmin(abs(ks - dist(CAMP, JERICHO) / 1000)))
    out.append(dot(xs[ij], ys[ij], 3.6, '#6b6b6b'))
    out.append(stack(xs[ij] + 8, ys[ij] + 17, [('Jericho, ' + ft_label(float(E[ij])), 12.5, GREY, False, True)]))
    ir = int(np.argmin(E))
    out.append(stack(xs[ir] + 40, ys[ir] - 9, [('the Jordan, ' + ft_label(float(E[ir])), 12, WATER_TEXT, True, False)],
                     anchor='start'))
    out.append(f'<path d="M{xs[ir]:.1f},{ys[ir] - 2:.1f} L{xs[ir] + 36:.1f},{ys[ir] - 12:.1f}" stroke="{WATER_TEXT}" stroke-width="0.8"/>')
    # the descent
    out.append(stack(X(9), Y(-250), [(f'Lot went down about {50 * round(ft(E[i0] - E[ij]) / 50):,.0f} ft', 13, LOT, True, True),
                                     (f'in {MILES["down"]} miles', 13, LOT, True, True)], anchor='middle'))
    out.append(stack(X(-6.5), Y(160), [('rain-fed', 12.5, '#4d6b3a', True, False)], anchor='middle'))
    out.append(stack(X(13), Y(700), [('the wilderness', 12.5, '#7a7365', True, False)], anchor='middle'))
    out.append(stack(X(31), Y(130), [('springs and river', 12.5, '#2f5d2a', True, False)], anchor='middle'))
    out.append(stack(X(47.5), Y(940), [('Moab', 13, LATER, False, True)], anchor='middle'))
    out.append(text(14, 16, 'A', 14, '#444', weight='bold', halo=False))
    out.append(text(width - 14, 16, 'B', 14, '#444', 'end', weight='bold', halo=False))
    out.append(text(width - 30, 18, f'From the ridge to the Jordan: the section A–B (heights exaggerated ×{vex:.0f})',
                    13, '#444', 'end', italic=True, halo=False))
    return ''.join(out)

def nest(x, y, w, h, body):
    return (f'<svg x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" viewBox="0 0 {w:.0f} {h:.0f}">'
            f'{body}<rect x="0.75" y="0.75" width="{w-1.5:.1f}" height="{h-1.5:.1f}" fill="none" '
            f'stroke="#555" stroke-width="1.5"/></svg>')

def render(key_xy=None):
    ha, a = map_panel()
    hp = 176
    gap = 10
    H_ = ha + gap + hp
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H_:.0f}" font-family="{SERIF}" '
           f'role="img" aria-labelledby="t d">',
           '<title id="t">The ridge and the plain (Genesis 13)</title>',
           '<desc id="d">A shaded-relief map of the central hill country from north of Bethel to Hebron, the '
           'wilderness east of it, and the Jordan plain and the north half of the Dead Sea, with a cross-section '
           'below. A star with four arrows at the altar between Bethel and Ai marks God’s word to Abram (13:14). '
           'Dashed arrows show Abram’s offer: to the left (north) or to the right (south) along the ridge. Lot’s '
           'dashed line runs east and down past Jericho into the round plain of the Jordan, watered by springs and '
           'river; Abram’s line runs south along the ridge to the oaks of Mamre near Hebron. Also marked: '
           'Ramath-Hazor (Tell Asur), where the Genesis Apocryphon has Abram view the land; Tall el-Hammam, one '
           'proposed site for Sodom; Jericho, Mount Nebo, Moab and Machpelah. The section runs from the ridge '
           '(about 2,750 ft) down to Jericho (about 700 ft below sea level) and the Jordan (about 1,250 ft below) '
           'and up into Moab. Relief: SRTM (USGS, public domain); green: Köppen-Geiger climate zones (Beck et al. '
           '2023, CC BY 4.0).</desc>',
           f'<rect width="{W}" height="{H_:.0f}" fill="#fffdf6"/>',
           nest(0, 0, W, ha, a), nest(0, ha + gap, W, hp, profile_panel(W, hp)),
           '</svg>']
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    s = '\n'.join(svg)
    open(OUT, 'w').write(s)
    print(f'wrote {os.path.normpath(OUT)}: {W}x{H_:.0f} (map {ha:.0f}, section {hp}), {len(s)//1024} KB; miles {MILES}')

if __name__ == '__main__':
    render()
