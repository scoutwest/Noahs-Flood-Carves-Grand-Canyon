"""What do published geologic maps show at all 34 low gaps?  (main document, Section 8.18)   about 6 min: python -m model.gap_maps

Ray's prediction: the plugs left only scattered, disconnected hills. RULE, fixed before running: 13 x 13 points 2 km apart round each gap, finest map Macrostrat holds at each point. A point counts as LOOSE if its map
unit is named or described as gravel, sand, alluvium, terrace, conglomerate and so on and is Quaternary or Tertiary; as a HILL if it stands 30 m or more above the median ground within 5 km.
  candidate  loose AND hill. A candidate is a place to look, not evidence: the map's own explanation decides (rule of 8.16)."""
import json, sys, time, urllib.request, numpy as np, rasterio
from concurrent.futures import ThreadPoolExecutor
from model.check_plugs import gaps
API = "https://macrostrat.org/api/v2/geologic_units/map?lat={:.4f}&lng={:.4f}&scale=large&format=json"; ALT = API.replace("large", "medium")
KEY = ("gravel", "sand and", "alluvi", "terrace", "colluvi", "surficial", "eolian", "dune", "glacial", "landslide", "pediment", "conglomerate", "unconsolidated")
def ask(p):
    for u in (API, ALT):
        for k in range(4):
            try:
                with urllib.request.urlopen(urllib.request.Request(u.format(*p), headers={"User-Agent": "python-urllib"}), timeout=40) as r: d = json.load(r)["success"]["data"]
                break
            except Exception: d = None; time.sleep(1+k)
        if d: return d[0]
    return None if d is None else {}
def main():
    r = rasterio.open("data/dem/dem_12as_upper_basin.tif"); Z = r.read(1); T = r.transform
    def z(la, lo, n=0): i, j = int((la-T.f)/T.e), int((lo-T.c)/T.a); return float(Z[i, j]) if not n else float(np.nanmedian(Z[max(i-n, 0):i+n+1, max(j-n, 0):j+n+1]))
    out = []
    with ThreadPoolExecutor(6) as ex:
        for h, la, lo in gaps()[0]:
            P = [(la+i*.018, lo+j*.0225) for i in range(-6, 7) for j in range(-6, 7)]; R = list(ex.map(ask, P)); U = {}; hills = {}; nl = 0; got = 0
            for p, u in zip(P, R):
                if not u: continue
                got += 1; n = u.get("name") or u.get("strat_name") or "?"; txt = " ".join(str(u.get(k) or "") for k in ("name", "strat_name", "lith", "descrip")).lower(); U[n] = U.get(n, 0)+1; age = (u.get("t_int_name") or "")+"/"+(u.get("b_int_name") or ""); young = float(u.get("t_age") or 0) < 66
                loose = young and any(k in (n+" "+str(u.get("lith"))).lower() for k in KEY); nl += loose; H = z(*p)-z(*p, 13)
                if loose and H >= 30: hills.setdefault(n+" | "+str(u.get("lith"))[:80]+" | "+age, []).append((round(p[0], 3), round(p[1], 3), round(z(*p)), round(H)))
            e = dict(gap_m=round(h), plug_m=round(2700-h), lat=la, lon=lo, points=got, loose=nl, top_units=sorted(U.items(), key=lambda q: -q[1])[:6], loose_hills=hills); out.append(e); print(e["gap_m"], round(la, 2), round(lo, 2), f"pts {got} loose {nl}", {k: len(v) for k, v in hills.items()}, "| top:", e["top_units"][:3], flush=True)
    json.dump(out, open("data/dem/gap_maps.json", "w"), indent=1)
if __name__ == "__main__": main()
