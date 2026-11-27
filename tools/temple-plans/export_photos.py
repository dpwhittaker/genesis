"""Crops and exports the trip photos used by the Bonus temples handout.

Run from a folder holding album/full/<NNNN>.jpg, the original files from the
"Jordan & Egypt" album (item numbers by capture time; see the session NOTES.md).
Boxes are fractions of the EXIF-rotated image (x0, y0, x1, y1), chosen to leave
out faces. Output: 1400 px JPEGs with no EXIF (the originals carry GPS).
"""
from PIL import Image, ImageOps
import sys
OUT='/home/david/projects/genesis/sessions/bonus-temples-of-egypt/photos/'
crops = {
 '1000':('karnak-model',(0.05,0.43,1.0,0.92)),
 '0718':('edfu-pylon',(0.0,0.12,1.0,0.64)),
 '1028':('karnak-hypostyle',(0.0,0.0,1.0,0.95)),
 # 1024 (karnak-columns) is the full frame with visitors' faces blurred: see blur_faces.py
 '0855':('abu-simbel-sanctuary',(0.15,0.28,0.82,0.93)),
 '0829':('abu-simbel-offering',(0.0,0.2,1.0,0.82)),
 # 0818 (abu-simbel-self-offering) is made separately: see retouch/README.md
 '0282':('anubis-shrine',(0.28,0.44,0.92,1.0)),
 '0284':('canopic-shrine-goddess',(0.02,0.05,0.9,0.95)),
 '0902':('philae-cross',(0.0,0.05,1.0,0.95)),
 '0498':('hanging-church-veil',(0.0,0.0,1.0,0.86)),
 '0790':('abu-simbel-facade',(0.0,0.0,1.0,1.0)),
}
for k,(name,(a,b,c,d)) in crops.items():
    im=ImageOps.exif_transpose(Image.open(f'album/full/{k}.jpg')).convert('RGB')
    W,H=im.size; im=im.crop((int(a*W),int(b*H),int(c*W),int(d*H)))
    im.thumbnail((1400,1400), Image.LANCZOS)
    im.save(OUT+name+'.jpg', quality=82, optimize=True, progressive=True)  # no exif passed -> GPS stripped
    print(name, im.size)
