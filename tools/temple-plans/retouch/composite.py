"""Blend Gemini's restoration into the original photo only where the arm and phone were.
Usage: composite.py ORIGINAL GEMINI FIT.npy OUT.png MASK_PREVIEW.png"""
import sys, numpy as np, cv2
I = cv2.imread(sys.argv[1]); G = cv2.imread(sys.argv[2])
sx, sy, tx, ty = np.load(sys.argv[3])
h, w = I.shape[:2]
warp = np.array([[sx, 0, tx], [0, sy, ty]], np.float32)       # original -> gemini coords
Ig = cv2.cvtColor(I, cv2.COLOR_BGR2GRAY).astype(np.float32)
Gg = cv2.cvtColor(G, cv2.COLOR_BGR2GRAY).astype(np.float32)
gh, gw = Gg.shape
tmask = np.zeros((gh, gw), np.uint8); tmask[:, int(0.25 * gw):] = 255   # ignore the arm strip (mask is in Gemini's frame)
crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6)
try:
    cc, warp = cv2.findTransformECC(Ig, Gg, warp, cv2.MOTION_AFFINE, crit, tmask, 5)
    print('ECC correlation %.4f' % cc, 'warp', np.round(warp, 4).tolist())
except cv2.error as e:
    print('ECC failed, using the scipy fit:', str(e)[:120])
Ga = cv2.warpAffine(G, warp, (w, h), flags=cv2.INTER_CUBIC + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)

# where the arm/phone is: large difference in the left strip
lab_i = cv2.cvtColor(I, cv2.COLOR_BGR2LAB).astype(np.float32)
lab_g = cv2.cvtColor(Ga, cv2.COLOR_BGR2LAB).astype(np.float32)
diff = np.linalg.norm(cv2.GaussianBlur(lab_i, (0, 0), 6) - cv2.GaussianBlur(lab_g, (0, 0), 6), axis=2)
region = np.zeros((h, w), bool); region[int(0.45 * h):, :int(0.24 * w)] = True
m = ((diff > 28) & region).astype(np.uint8) * 255
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41)))
# keep the largest blob (the arm), fill it, grow it a little
n, lab, st, _ = cv2.connectedComponentsWithStats(m)
if n > 1:
    k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); m = (lab == k).astype(np.uint8) * 255
cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
m = np.zeros_like(m); cv2.drawContours(m, cnts, -1, 255, -1)
m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61)))
print('mask bbox', cv2.boundingRect(m), 'area %.1f%%' % (100 * (m > 0).mean()))

# colour-match Gemini to the original in a ring around the mask
ring = (cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (151, 151))) > 0) & (m == 0)
out_g = Ga.astype(np.float32).copy()
for c in range(3):
    a = Ga[..., c][ring].astype(np.float32); b = I[..., c][ring].astype(np.float32)
    A = np.vstack([a, np.ones_like(a)]).T; gain, off = np.linalg.lstsq(A, b, rcond=None)[0]
    out_g[..., c] = out_g[..., c] * gain + off
    print('channel', c, 'gain %.3f off %.1f' % (gain, off))
alpha = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 14)[..., None]
C = (I.astype(np.float32) * (1 - alpha) + out_g * alpha).clip(0, 255).astype(np.uint8)
cv2.imwrite(sys.argv[4], C)
prev = I.copy(); prev[m > 0] = (0.5 * prev[m > 0] + [0, 0, 127]).astype(np.uint8)
cv2.imwrite(sys.argv[5], cv2.resize(prev, (w // 3, h // 3)))
