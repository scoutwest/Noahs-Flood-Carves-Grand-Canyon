"""How high does rock stand on the south side of the Kaibab outlet?  30 m terrain (data/dem/dem_1as_merged_ns.tif, averaged to 60 m).   python -m model.rock_outlet_kaibab"""
import numpy as np, rasterio
from scipy import ndimage as ndi
from model.rock_outlet import pool
r = rasterio.open("data/dem/dem_1as_merged_ns.tif"); Z = pool(r.read(1), 2, "mean"); s = r.res[0]*2; T, W = r.bounds.top, r.bounds.left; c = (s*111.2)**2*np.cos(np.radians(36)); ij = lambda a, b: (int((T-a)/s), int((b-W)/s)); (i0, j0), (i1, j1) = ij(36.10, -112.25), ij(35.75, -111.75)
print("level | largest body south of the gap, km2 | where it stands")
for L in range(2100, 2321, 20):
    l, n = ndi.label(Z >= L, np.ones((3, 3))); a = np.bincount(l.ravel())*c; a[0] = 0; ids = np.unique(l[i0:i1, j0:j1]); k = ids[a[ids].argmax()]; w = np.argwhere(l == k).mean(0); print(L, round(float(a[k]), 1), round(T-w[0]*s, 2), round(W+w[1]*s, 2))
