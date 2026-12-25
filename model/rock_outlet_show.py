"""Table of the fine-terrain results.   python -m model.rock_outlet_show [least body, km2]"""
import glob, json, sys
from model.rock_outlet import TMP
def width(r, floor, L):
    """Floor width, mean width with the floor raised to the pass."""
    y = [a+r["floor"] for a, _ in r["section"]]; w = [b for _, b in r["section"]]; import numpy as np; d = L-floor; g = np.linspace(floor, L, 60); W = np.interp(g, y, w); return round(float(np.interp(floor+max(20, .1*d), y, w))), round(float(W.mean()))
def rows(body=100.):
    """Highest rock-walled level of every gap, deepest first."""
    o = []
    for f in sorted(glob.glob(TMP+"fine_*.json")):
        for c in json.load(open(f)):
            ok = [(L, r) for L, r in c["levels"] if r and r["pass_m"] and min(r["bodies_km2"]) >= body and r["opening_m"] <= 5000 and L > r["pass_m"]+20]
            if ok: L, r = max(ok, key=lambda x: x[0]-x[1]["pass_m"]); F = max(r["floor"], r["pass_m"]); a, b = width(r, F, L); o.append(dict(at=r["at"], floor=F, narrows=r["floor"], level=L, depth=L-F, floor_width=a, mean_width=b, opening=r["opening_m"], bodies=r["bodies_km2"], ends=r["ends"], section=r["section"], coarse=c["coarse"]))
            else: o.append(dict(coarse=c["coarse"], depth=0))
    return sorted(o, key=lambda x: -x["depth"])
if __name__ == "__main__":
    for r in rows(float(sys.argv[1]) if len(sys.argv) > 1 else 100.): print({k: v for k, v in r.items() if k not in ("section", "ends")})
