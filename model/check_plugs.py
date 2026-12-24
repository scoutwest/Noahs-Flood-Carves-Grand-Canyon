"""Re-check the missing-plugs findings (Sections 8.16, 8.17) by a second method.   python -m model.check_plugs [map]

Default: gap heights from the finer 12-arc-second terrain by lowest-pass search (the first method used a ~2 km grid and drainage divides),
the list of low gaps, and the arithmetic. Prints each claim beside the recomputed value; writes data/dem/check_plugs.json.
map: downloads the USGS Kanab map (I-2655) to outputs/plug_check/ and draws Telegraph Flat with the gap marked. Needs pymupdf."""
import heapq, json, os, sys
import numpy as np, rasterio
from rasterio.windows import from_bounds

LEVEL = 2700.
MAP_URL = "https://pubs.usgs.gov/imap/2655/i-2655.pdf"
# name: box (W, S, E, N), a point inside the reservoir side, a point outside (lat, lon), height claimed
PASSES = {"Telegraph Flat": ((-112.45, 36.95, -111.95, 37.30), (37.117, -112.06), (37.00, -112.36), 1751.),
          "near Show Low": ((-110.5, 33.9, -109.8, 34.6), (34.45, -110.10), (34.00, -110.20), 2037.)}


def lowest_pass(box, a, b):
    """Highest point on the lowest route from a to b: (height, lat, lon)."""
    r = rasterio.open("data/dem/dem_12as_upper_basin.tif")
    w = from_bounds(*box, r.transform); Z = r.read(1, window=w).astype(float); T = r.window_transform(w)
    rc = lambda p: (int((p[0] - T.f) / T.e), int((p[1] - T.c) / T.a))
    s, g = rc(a), rc(b); seen = {s: None}; Q = [(Z[s], s)]
    while Q:
        e, p = heapq.heappop(Q)
        if p == g: break
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                q = (p[0] + di, p[1] + dj)
                if 0 <= q[0] < Z.shape[0] and 0 <= q[1] < Z.shape[1] and q not in seen:
                    seen[q] = p; heapq.heappush(Q, (max(e, Z[q]), q))
    path = [g]
    while seen[path[-1]] is not None: path.append(seen[path[-1]])
    k = max(path, key=lambda q: Z[q])
    return float(Z[k]), float(T.f + T.e * (k[0] + .5)), float(T.c + T.a * (k[1] + .5))


def gaps():
    """Separate low places on the ~2 km rim, at least ~40 km apart: (height, lat, lon)."""
    from . import catchment as c
    P = c.region(("colorado",), c.load())[2]; q = P[P[:, 0] < LEVEL]; q = q[np.argsort(q[:, 0])]; out = []
    for h, w, la, lo in q:
        if all(np.hypot(la - b, (lo - d) * .79) > .35 for _, b, d in out): out.append((float(h), float(la), float(lo)))
    return out, float(q[q[:, 0] < LEVEL - 437, 1].sum() / q[:, 1].sum())


def draw_map():
    import urllib.request, pymupdf
    os.makedirs("outputs/plug_check", exist_ok=True); f = "outputs/plug_check/i-2655.pdf"
    if not os.path.exists(f): urllib.request.urlretrieve(MAP_URL, f)
    p = pymupdf.open(f)[0]
    # neat line of the map, 113-112 W and 37.5-37 N, read from the sheet: good to about 1 km
    X = lambda lo: 160 + (lo + 113) * 2517; Y = lambda la: 177 + (37.5 - la) * 3144
    h, la, lo = lowest_pass(*PASSES["Telegraph Flat"][:3]); x, y = X(lo), Y(la)
    p.draw_circle((x, y), 12, color=(1, 0, 0), width=3)
    p.get_pixmap(matrix=pymupdf.Matrix(2.4, 2.4), clip=pymupdf.Rect(x - 230, y - 200, x + 230, y + 200)).save("outputs/plug_check/telegraph_flat.png")
    print(f"gap {h:.0f} m at {la:.3f}, {lo:.3f} drawn in outputs/plug_check/telegraph_flat.png")


def main():
    if sys.argv[1:] == ["map"]: return draw_map()
    o = dict(passes={}, gaps=[]); g, share = gaps()
    print("Gap heights: claimed (2 km grid) against 12-arc-second terrain")
    for n, (box, a, b, claim) in PASSES.items():
        h, la, lo = lowest_pass(box, a, b); o["passes"][n] = dict(claimed_m=claim, fine_m=h, plug_m=LEVEL - h, lat=la, lon=lo)
        print(f"  {n}: {claim:.0f} -> {h:.0f} m at {la:.3f}, {lo:.3f}; plug {LEVEL - h:.0f} m")
    t = o["passes"]["Telegraph Flat"]["fine_m"]
    o["wear_needed_mm_yr"] = dict(rock_only=437 / 4370 * 1e3, plug_and_rock=(LEVEL - t) / 4370 * 1e3)
    print("Wear needed, mm a year (claimed 100 and 217):", {k: round(v) for k, v in o["wear_needed_mm_yr"].items()}, "| fastest measured 8.5")
    print(f"Separate low gaps (claimed 34): {len(g)}; rim share with plugs over 437 m (claimed 0.31): {share:.2f}")
    o["gaps"] = g; o["share_over_437"] = share
    for h, la, lo in g: print(f"  {h:.0f} m  plug {LEVEL - h:.0f} m  {la:.2f}, {lo:.2f}")
    json.dump(o, open("data/dem/check_plugs.json", "w"), indent=1)


if __name__ == "__main__":
    main()
