"""Can the river remove 13 lava dams in the time available? And a second gorge for the plucking law. ~5 s: python -m model.lava_dams

Second gorge: Ricobayo spillway, Spain, 1934-39 (Anton et al. 2015): jointed granite, ~100 m face, floods of 80-1,500 m3/s. Two uses:
 1. its retreat, with idle time counted, is applied to the lava dams directly (per unit width the Colorado carries as much water or more);
 2. it tests the plucking law behind model/one_drop.py.
Dams (heights, volumes: Dalrymple & Hamblin 1998): length = the wedge, full height at the vents and thinning to nothing downstream, that holds the
published volume in today's canyon. RESULT: the waterfall can retreat in time, but the river cannot carry the blocks unless they are about 0.1 m or less.
From memory, to verify: the cooling rule (0.0115 yr x thickness in m squared)."""
import json, numpy as np, rasterio
from scipy.spatial import cKDTree
import model.one_drop as o, model.phase2_headcut as h
YR, DAY = h.YR, 86400.
# name: height m, volume km3 (None = not published), thickest single flow m, number of flows that thick
DAMS = dict(Prospect=(699, 4.0, 233, 3), Lava_Butte=(560, None, 9, 1), Toroweap=(424, 3.7, 85, 5), Ponderosa=(300, 2.5, 300, 1), Esplanade=(None, 1.8, 50, 7), Buried_Canyon=(None, 1.7, 38, 8),
            Whitmore=(None, None, 9, 1), D_Dam=(191, 1.1, 5, 1), Lava_Falls=(191, 1.2, 191, 1), Black_Ledge=(111, 2.1, 111, 1), Layered_Diabase=(89, .3, 5, 1), Massive_Diabase=(68, .2, 68, 1), Gray_Ledge=(61, .3, 61, 1))
VMISS = (22-18.9)/2                    # the paper's 22 km3 total less the 11 listed volumes, shared by the two unlisted dams

def law(Q, W): return float(h.K*(9810*((Q/W)**2/9.81)**(1/3)-h.b.TAU_C)*DAY)                 # m/day at M = 1

def ricobayo(W=90.):
    """Overflow seasons from the paper: mid-Dec to late June 1933-36, late Jan to mid July 1937, 10 days in 1939."""
    first, alld = 166., 3*190+170+10.; Qs = 150., 400.                                         # season-mean spill is not tabulated: bracketed
    ev = {"22 Mar 1934": (75, 400), "23 Mar 1934": (100, 400)}
    return dict(event_m_day={k: dict(seen=r, law=round(law(Q, W))) for k, (r, Q) in ev.items()}, first_season_m_day=round(230/first, 2), all_overflow_days_m_day=round(270/alld, 2), calendar_m_yr=45,
                law_m_day_at_150_400=[round(law(Q, W), 1) for Q in Qs], M_event=[round(75/law(400, W), 1), round(100/law(400, W), 1)], M_first_season=[round(230/first/law(Q, W), 3) for Q in Qs[::-1]],
                M_all=[round(270/alld/law(Q, W), 3) for Q in Qs[::-1]], power_kW_m2={str(Q): round(9.81*Q/W) for Q in (80, 400, 1000)})

def sections(mile0=117.7, top=700, dz=10):
    """Canyon cross-section area (m2) below each height above the river, per profile node downstream of the vents."""
    d = np.load("data/dem/phase2_profile_modern.npz"); k = np.flatnonzero((d["mile"] >= mile0-1)); la, lo, z, m = d["lat"][k], d["lon"][k], np.minimum.accumulate(d["z_bed_predam"][k]), d["mile"][k]
    r = rasterio.open("data/dem/dem_6as_full_v2.tif"); Z = r.read(1).astype(float); s = r.res[0]; A, B = 111320., 111320*np.cos(np.radians(36.1))
    R, C = np.indices(Z.shape); LA, LO = r.bounds.top-(R+.5)*s, r.bounds.left+(C+.5)*s; w = (LA > la.min()-.1) & (LA < la.max()+.1) & (LO > lo.min()-.1) & (LO < lo.max()+.1) & (Z > 0)
    dist, n = cKDTree(np.c_[la*A, lo*B]).query(np.c_[LA[w]*A, LO[w]*B]); g = dist < 2500; hh = np.maximum(Z[w][g]-z[n[g]], 0); n = n[g]; x = (m-mile0)*h.MI; dx = np.gradient(x)
    H = np.arange(0, top+dz, dz); V = np.array([np.bincount(n, np.clip(t-hh, 0, None)*s*s*A*B, len(x)) for t in H]); j = x >= 0
    ker = np.ones(9)/9; S = np.array([np.convolve(v/dx, ker, "same") for v in V]); return H, x[j], dx[j], S[:, j]

def length(Hd, V, sec):
    H, x, dx, S = sec
    def vol(L): return sum(np.interp(Hd*(1-a/L), H, S[:, i])*b for i, (a, b) in enumerate(zip(x, dx)) if a < L)/1e9
    lo, hi = .3, x[-1]/1e3
    for _ in range(30): m = (lo+hi)/2; lo, hi = (m, hi) if vol(m*1e3) < V else (lo, m)
    return (lo+hi)/2

def carry(alphas, Ds, W=100., Sb=.0015):
    """Rock carried per year (km3), dam x grinding x block size, over the measured pre-dam daily flows (USGS gauge 09402500, 1922-62)."""
    B = json.load(open("data/dem/gauge_grand_canyon_predam.json"))["bins"]; H = [v[0] or 300. for v in DAMS.values()]; q = np.array([b["flow_m3_s"] for b in B])/W; s = np.array([b["share_of_days"] for b in B])
    g = np.meshgrid(q, alphas, H, Ds, indexing="ij"); f = o.ramp(g[0], g[1], g[2], g[3], Sb, 200, 12, 32)[0]*W*YR/1e9; return np.tensordot(s, f, 1).transpose(1, 0, 2)

if __name__ == "__main__":
    fill = json.load(open("data/dem/one_drop.json"))["lava_fill_years"]; sec = sections(); out = dict(ricobayo=ricobayo(), dams={}); rc = out["ricobayo"]
    RATE = dict(calendar=45., overflow_days=rc["all_overflow_days_m_day"]*365.25, first_season=rc["first_season_m_day"]*365.25)
    for n, (Hd, V, thick, nf) in DAMS.items():
        Hd, V = Hd or 300, V or VMISS; L = 135. if n == "Black_Ledge" else length(Hd, V, sec)
        out["dams"][n] = dict(height=Hd, volume=round(V, 2), length_km=round(L, 1), fill_yr=fill[n][1], cool_yr_if_dry=round(.0115*thick**2*nf), **{"retreat_yr_"+k: round(L*1e3/r) for k, r in RATE.items()})
    d = out["dams"].values(); out["sum"] = {k: round(sum(r[k] for r in d)) for k in next(iter(d)) if k != "height"}
    # Years to carry all 22 km3 away. Above about 0.2 m the blocks hardly move and the figure only means "never".
    AL, DS = (.005, .01, .02, .05), (.05, .1, .15, .2, .3); yr = (np.array([v[1] or VMISS for v in DAMS.values()])[:, None, None]/np.maximum(carry(AL, DS), 1e-12)).sum(0)
    out["carry_yr_by_block_and_grinding"] = {f"{D} m": {f"{al*100:g}%/km": float(f"{yr[i, j]:.2g}") if yr[i, j] < 1e5 else "never" for i, al in enumerate(AL)} for j, D in enumerate(DS)}
    print(json.dumps(out, indent=1)); json.dump(out, open("data/dem/lava_dams.json", "w"), indent=1)
