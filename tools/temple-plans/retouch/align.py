"""Fit g = s*i + t (per axis) mapping original-image coords to Gemini-image coords."""
import sys, numpy as np
from PIL import Image
from scipy import ndimage, optimize
I = np.asarray(Image.open(sys.argv[1]).convert('L'), float)
G = np.asarray(Image.open(sys.argv[2]).convert('L'), float)
f = 4  # work at 1/4 scale
Is = ndimage.zoom(I, 1/f, order=1); Gs = ndimage.zoom(G, 1/f, order=1)
h, w = Is.shape
yy, xx = np.mgrid[0:h, 0:w]
valid = xx > 0.22 * w       # leave out the arm strip on the left
def warp(p, src, shape):
    sx, sy, tx, ty = p
    hh, ww = shape
    y, x = np.mgrid[0:hh, 0:ww]
    return ndimage.map_coordinates(src, [sy * y + ty, sx * x + tx], order=1, mode='nearest')
def cost(p):
    W = warp(p, Gs, Is.shape)
    a = Is[valid]; b = W[valid]
    a = (a - a.mean()) / a.std(); b = (b - b.mean()) / b.std()
    return np.mean((a - b) ** 2)
p0 = [G.shape[1] / I.shape[1], G.shape[0] / I.shape[0], 0, 0]
print('start cost', cost(p0))
best = None
for dx in (-8, 0, 8):
    for dy in (-8, 0, 8):
        r = optimize.minimize(cost, [p0[0], p0[1], dx, dy], method='Nelder-Mead',
                              options={'xatol': 1e-4, 'fatol': 1e-6, 'maxiter': 600})
        if best is None or r.fun < best.fun: best = r
sx, sy, tx, ty = best.x
print('fit', best.fun, 'sx %.5f sy %.5f tx %.2f ty %.2f (full-res tx %.1f ty %.1f)' % (sx, sy, tx, ty, tx * f, ty * f))
np.save(sys.argv[3], np.array([sx, sy, tx * f, ty * f]))
