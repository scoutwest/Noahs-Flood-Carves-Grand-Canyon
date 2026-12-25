"""Lists the gaps found by model/rock_outlet.py.   python -m model.rock_outlet_list rim|necks|plugs FILL [least body of high ground, km2]"""
import glob, json, sys, numpy as np
TMP = "data/dem/_tiles/rock_"
def load(how):
    q = np.load(TMP+how+".npz"); P = [np.load(f) for f in glob.glob(f"{TMP}rim_{how}_[0-9].npz")]; lv = np.concatenate([p["lv"] for p in P]); o = np.argsort(lv); return dict(h=q["h"], s=q["s"], lat=q["lat"], lon=q["lon"], lv=lv[o], A=np.concatenate([p["A"] for p in P])[o])
def km(a, b, c, d): return np.hypot((a-c)*111.2, (b-d)*111.2*np.cos(np.radians(a)))
def gaps(R, body=100., wide=5.):
    """Every gap on the rim: highest level at which it is still wide km or less between two bodies of ground above that level."""
    h, la, lo = R["h"], R["lat"], R["lon"]; n = len(h); best = {}
    for L, A in zip(R["lv"], R["A"]):
        rock = (h >= L) & (A >= body)
        if rock.sum() < 2: continue
        i = np.flatnonzero(rock); a, b = i, np.roll(i, -1); ln = (b-a) % n; k = np.flatnonzero(ln > 1)
        for a_, b_ in zip(a[k], b[k]):
            w = km(la[a_], lo[a_], la[b_], lo[b_])
            if w > wide: continue
            j = np.arange(a_+1, a_+1+(b_-a_-1) % n) % n; m = j[h[j].argmin()]
            best[m] = (int(L), round(float(w), 2))
    return sorted([(L-round(float(h[m])), round(float(h[m])), L, w, round(float(la[m]), 3), round(float(lo[m]), 3)) for m, (L, w) in best.items()], reverse=True)
def rows_necks(how, body=100., wide=5., kind="necks", deep=100):
    N = [tuple(r) for f in glob.glob(f"{TMP}{kind}_{how}_[0-9].json") for r in json.load(open(f))]; N = [r for r in N if len(r[5]) and r[5][0] >= body and r[4] <= wide and (len(r[5]) == 1 or r[5][1] >= body)]; N.sort(key=lambda r: r[3]-r[0]); out = []
    for L, la, lo, z, w, a in N:
        if L-z >= deep and all(km(la, lo, q[4], q[5]) > 6 for q in out): out.append((L-z, z, L, w, la, lo, a))
    return out
def plugs(R, L, near=None):
    d = np.diff(R["s"]); h = np.maximum(R["h"][1:], R["h"][:-1]); q = h < L; p = L-h; return dict(level=L, km=round(d[q].sum()*.948), mean_m=round(float((p*d)[q].sum()/max(d[q].sum(), 1e-9))), tallest_m=round(float(p.max())))
if __name__ == "__main__":
    a = sys.argv; body = float(a[3]) if len(a) > 3 else 100.
    if a[1] in ("necks", "near"): r = rows_necks(a[2], body, kind=a[1], deep=100 if a[1] == "necks" else 20)
    else: R = load(a[2]); r = gaps(R, body) if a[1] == "rim" else [plugs(R, L) for L in (2000, 2300, 2500, 2700, 3000)]
    print(len(r), "depth, floor, level, opening km, lat, lon"); [print(*(x.items() if a[1] == 'plugs' else x)) for x in (r if a[1] == "plugs" else [x for x in r if x[0] >= 100 or a[1] == 'near'][:70])]
