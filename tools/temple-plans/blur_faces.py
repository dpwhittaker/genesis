"""Exports album item 1024 (Karnak, hall of columns, angled view) with visitors' faces blurred.

David prefers blurring faces to cropping people out (2026-11-27): here the
visitors at the column's foot are what show the scale. Run from the folder that
holds album/full/1024.jpg. Face boxes are fractions of the EXIF-rotated image.
"""
from PIL import Image, ImageOps, ImageFilter, ImageDraw

OUT = '/home/david/projects/genesis/sessions/bonus-temples-of-egypt/photos/karnak-columns.jpg'
FACES = [(0.000, 0.758, 0.037, 0.797), (0.100, 0.774, 0.136, 0.802), (0.231, 0.764, 0.263, 0.797),
         (0.266, 0.750, 0.302, 0.794), (0.316, 0.768, 0.354, 0.802), (0.893, 0.893, 0.927, 0.932)]

im = ImageOps.exif_transpose(Image.open('album/full/1024.jpg')).convert('RGB')
W, H = im.size
mask = Image.new('L', (W, H), 0)
d = ImageDraw.Draw(mask)
for a, b, c, e in FACES:
    pad = 0.006
    d.ellipse([int((a - pad) * W), int((b - pad) * H), int((c + pad) * W), int((e + pad) * H)], fill=255)
out = Image.composite(im.filter(ImageFilter.GaussianBlur(16)), im, mask.filter(ImageFilter.GaussianBlur(10)))
out.thumbnail((1400, 1400), Image.LANCZOS)
out.save(OUT, quality=82, optimize=True, progressive=True)  # no exif passed -> GPS stripped
print(OUT, out.size)
