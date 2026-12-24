"""Would a bigger catchment behind the same outlet drain slowly enough?  (main document, Section 8.12)   python -m model.catchment [coupled | brake]

Terrain: data/dem/dem_z6_continent.tif (model/fetch_dem_continent.py), averaged to about 2 km. Canyons narrower than about 4 km are closed first for heights and storage, as in model/drain_logs.py; divides are found on the lowest ground in each cell.
Catchments are real drainage areas: flooding outward from the river points in SEEDS, meeting at the divides. Unions of neighbours are tried behind one outlet, 5 km wide, over the 2,293 m high ground.
  sealed   the catchment's whole outer rim is taken as at least as high as the water: a wall. Reported: how many km of rim are really lower than the water, and by how much.
  open     water leaves over every real pass as well (critical flow, 1.7 h^1.5 per metre)
Level pool, so water reaches the exits at once: this drains at the fastest. Drain time = time for 63 percent of what stands above the outlet to leave by the outlet."""
import json, os, sys, numpy as np, rasterio
from scipy import ndimage as ndi
from scipy.optimize import brentq
import model.drain_logs as d
SILL, W, YR = 2293., 5000., d.YR; CACHE = "data/dem/_tiles/catchment.npz"
SEEDS = dict(colorado=[(36.2, -111.8)], riogrande=[(31.8, -106.5)], pecos=[(30.7, -101.85)], greatbasin=[(41.1, -112.5), (40.0, -118.6), (38.9, -113.1), (36.2, -116.85), (40.05, -119.55), (40.75, -119.1), (38.7, -118.7), (38.5, -115.7), (43.3, -118.8), (36.43, -117.95), (40.8, -114.1), (40.2, -115.4), (39.9, -118.0)],
    snake=[(45.4, -116.6)], uppermissouri=[(42.45, -96.4)], platte=[(40.68, -99.1)], kansas=[(39.05, -95.2)], arkansas=[(35.4, -94.45)], red=[(33.8, -96.5)], texas=[(30.25, -97.6), (32.2, -98.4)])
def build(f=2):
    from skimage.segmentation import watershed
    r = rasterio.open("data/dem/dem_z6_continent.tif"); Z = r.read(1).astype(float); H, X = Z.shape; lo = Z.reshape(H//f, f, X//f, f).min((1, 3)); Z = Z.reshape(H//f, f, X//f, f).mean((1, 3)); px = r.res[0]*f; T = r.bounds.top; R = 6378137.
    lat = np.degrees(2*np.arctan(np.exp((T-(np.arange(H//f)+.5)*px)/R))-np.pi/2); lon = np.degrees((r.bounds.left+(np.arange(X//f)+.5)*px)/R); Z = ndi.minimum_filter(ndi.maximum_filter(Z, size=3), size=3)
    M = np.zeros(Z.shape, np.int32); M[0] = M[-1] = M[:, 0] = M[:, -1] = 99; M[lo <= -150] = 99
    for k, v in enumerate(SEEDS.values()):
        for a, b in v:
            i, j = abs(lat-a).argmin(), abs(lon-b).argmin(); w = lo[i-4:i+5, j-4:j+5]; u, q = np.unravel_index(w.argmin(), w.shape); M[i-4+u, j-4+q] = k+1
    lab = watershed(lo, M, connectivity=2); lab[lab == 99] = 0; np.savez_compressed(CACHE, Z=Z.astype("float32"), lab=lab.astype(np.int8), lat=lat, lon=lon, px=px)
def load():
    if not os.path.exists(CACHE): build()
    q = np.load(CACHE); return q["Z"].astype(float), q["lab"], q["lat"], q["lon"], float(q["px"])
def region(names, D):
    Z, lab, lat, lon, px = D; m = np.isin(lab, [list(SEEDS).index(n)+1 for n in names]); m = ndi.binary_fill_holes(m); s = px*np.cos(np.radians(lat)); ar = np.broadcast_to((s*s)[:, None], Z.shape)[m]; P = []
    for ax in (0, 1):
        A, B = (m[:-1], m[1:]) if ax == 0 else (m[:, :-1], m[:, 1:]); h = np.maximum(Z[:-1], Z[1:]) if ax == 0 else np.maximum(Z[:, :-1], Z[:, 1:]); I, J = np.nonzero(A != B); P.append(np.c_[h[I, J], s[I], lat[I], lon[J]])
    P = np.concatenate(P); P[:, 1] *= .79; P = P[np.hypot(P[:, 2]-36.2, (P[:, 3]+111.8)*.8) > .9]; return Z[m], ar, P      # within about 80 km of the outlet the rim crosses Grand Canyon itself (1,301 m at Kanab Creek): that is the way out, not another pass; Telegraph Flat lies just outside. .79: a stair-step boundary is on average 4/pi longer than the line it follows
def store(z, ar, g): o = np.argsort(z); zc, ac, az = z[o], np.r_[0, np.cumsum(ar[o])], np.r_[0, np.cumsum((ar*z)[o])]; i = np.searchsorted(zc, g); return g*ac[i]-az[i]
def drain(z, ar, P, L0, sealed, sill=SILL):
    g = np.linspace(sill, L0, 1500); V = store(z, ar, g); mid = (g[1:]+g[:-1])/2; q = d.weir(mid-sill)*W; far = np.ones(len(P), bool)
    b = np.arange(-100., 4500, 10); w = np.histogram(P[far, 0], np.r_[b, 4500], weights=P[far, 1])[0]; u = np.zeros(len(mid)) if sealed else np.array([(d.weir(m-b-5)*w).sum() for m in mid])
    dV = np.diff(V); dt = (dV/(q+u))[::-1]; out = q[::-1]*dt; t, c_ = np.cumsum(dt), np.cumsum(out); T = c_[-1]
    return dict(above_sill_km3=round(dV.sum()/1e9), by_outlet_km3=round(T/1e9), yr_63=float(f"{np.interp(.632*T, c_, t)/YR:.2g}"), start_flow_Mm3s=round(float(d.weir(L0-sill)*W/1e6), 1))
UNIONS = {"Upper Colorado and Little Colorado": ("colorado",), "+ Rio Grande": ("colorado", "riogrande"), "+ Great Basin": ("colorado", "greatbasin"), "+ Rio Grande, Pecos, Great Basin": ("colorado", "riogrande", "pecos", "greatbasin"),
    "+ Platte, Kansas, Arkansas (Plains)": ("colorado", "platte", "kansas", "arkansas"), "+ all of these and Snake": ("colorado", "riogrande", "pecos", "greatbasin", "platte", "kansas", "arkansas", "snake"),
    "+ upper Missouri, Red, Texas: nearly all of the West and Plains": tuple(SEEDS)}
def table():
    D = load(); o = dict(areas={n: round(region((n,), D)[1].sum()/1e9) for n in SEEDS}, runs={})
    for n, u in UNIONS.items():
        z, ar, P = region(u, D); e = dict(area_thousand_km2=round(ar.sum()/1e9), rim_km=round(P[:, 1].sum()/1e3), water_below_sill_km3=round(float(store(z, ar, np.array([SILL]))[0])/1e9))
        for v in (5.4e14, 8e14):
            L0 = brentq(lambda l: np.diff(store(z, ar, np.array([SILL, l])))[0]-v, SILL+1, 12000); low = P[:, 0] < L0; e[f"{v/1e9:.0f}"] = dict(level_m=round(L0), sealed=drain(z, ar, P, L0, True), open=drain(z, ar, P, L0, False), rim_km_too_low=round(P[low, 1].sum()/1e3), mean_wall_m=round(float(((L0-P[low, 0])*P[low, 1]).sum()/P[low, 1].sum())), highest_wall_m=round(float(L0-P[:, 0].min())))
        o["runs"][n] = e
    return o
def coupled(a):
    """The outlet is no longer fixed: model/coupled_notch.py's pool, notch, route and main fall solved together, with this catchment's storage. Rim sealed; limestone below the cliffs left out (favourable)."""
    import model.coupled_notch as c
    n, v, head, falls = a; c.load(); z, ar, P = region(UNIONS[n], load()); g = np.arange(300., 6000., 5.); c.R["g"], c.R["V"] = g, store(z, ar, g)
    if head is None: head = brentq(lambda l: np.diff(store(z, ar, np.array([SILL, l])))[0]-v, SILL+1, 12000)-SILL
    r, H, _, _ = c.run(keep=True, land="today", falls=falls, head=float(head), tmax=20.); out = np.cumsum(H[:, 1]*H[:, 8]); t = H[:, 0]/YR
    low = P[:, 0] < SILL+head; k = np.argmax(H[:, 3] < 2200) if (H[:, 3] < 2200).any() else None
    return f"{n} | " + (f"{v/1e9:,.0f} km3 above the outlet" if v else f"start {head:.0f} m over the outlet (Missoula's flow)")+f" | route falls {falls}", dict(water_through_canyon_km3=r["water_out_km3"], ends=r["ends"], lake_yr=r["lake_yr"], lees_yr=r["lees_yr"], start_level_m=round(SILL+head), above_outlet_km3=round(float(np.diff(store(z, ar, np.array([SILL, SILL+head])))[0]/1e9)), yr_63=round(float(np.interp(.632*out[-1], out, t)), 2),
        start_flow_Mm3s=round(float(H[0, 1]/1e6), 1), peak_flow_Mm3s=r["peak_Mm3s"], crest_cut_yr=round(float(t[k]), 2) if k else None, flow_before_and_after_crest_Mm3s=[round(float(H[max(k-1, 0), 1]/1e6), 1), round(float(H[k:, 1].max()/1e6), 1)] if k else None, rim_km_to_seal=round(P[low, 1].sum()/1e3), mean_wall_m=round(float(((SILL+head-P[low, 0])*P[low, 1]).sum()/P[low, 1].sum())), miles=[r["miles_main"], r["miles_marble"]])
def brake():
    """11Z's sum again (model/drain_logs.py's own basin, 5 km valley, floor 1,710 m): how many times must the outflow be slowed?"""
    B = d.basin(); z, ar, P = B; o = {}
    for v in (228113e9, 5.4e14, 8e14):
        L0 = brentq(lambda l: np.diff(store(z, ar, np.array([d.FL, l])))[0]-v, d.FL+1, 9000); free = d.drain(B, L0, 1, 1e9); e = dict(level_m=round(L0), no_brake_others_sealed=free, no_brake_open=d.drain(B, L0), slowing_needed={})
        for y in (5, 2, 1, .5):
            f = lambda k: d.drain(B, L0, 10**k, 1e9)["yr_to_63pct"]-y; k = brentq(f, 0, 4, xtol=.005); e["slowing_needed"][f"{y} yr"] = dict(times=round(10**k), check=d.drain(B, L0, 10**k, 1e9)["yr_to_63pct"], share_if_all_exits_slowed_alike=d.drain(B, L0, 10**k, 10**k)["share"], share_if_only_ours_slowed=d.drain(B, L0, 10**k, 1)["share"])
        o[f"{v/1e9:,.0f} km3"] = e
    return o
if __name__ == "__main__":
    if "coupled" in sys.argv:
        from concurrent.futures import ProcessPoolExecutor
        load(); J = [(n, v, h, f) for n in UNIONS for v, h in ((5.4e14, None), (8e14, None), (None, 159.)) for f in ("all", "none")]
        with ProcessPoolExecutor(4) as e: o = dict(e.map(coupled, J))
        json.dump(o, open("data/dem/catchment_coupled.json", "w"), indent=1); [print(k, v) for k, v in o.items()]; sys.exit()
    if "brake" in sys.argv: o = brake(); json.dump(o, open("data/dem/brake.json", "w"), indent=1); [print(k, v) for k, v in o.items()]; sys.exit()
    o = table(); json.dump(o, open("data/dem/catchment.json", "w"), indent=1); print(o["areas"])
    for n, e in o["runs"].items(): print(n, e)
