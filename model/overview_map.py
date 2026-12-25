"""Aerial map for the plain-language overview: images/overview_3_map.svg. ~10 s: python -m model.overview_map
Reservoir = land below 2,700 m in the Upper Colorado and Little Colorado basin (terrain and divides of model/catchment.py). Brown marks = every stretch of its rim lower than that: the gaps to plug.
Canyon = today's river course. Year marks = the 4-year run (python -m model.plugged story). Hatched so it prints in black and white. The 20 lakes are evenly spaced sketches, not sized.
Dotted line = Hopi Lake, the 1,710 m shoreline of the filled terrain used for the lake volume in model/one_drop.py.
The earlier map (Hopi Lake at 1,710 m, 10-year run) is in the git history before this version (2026-12-24)."""
import json, numpy as np, contourpy, rasterio
from scipy import ndimage as ndi
import model.catchment as c
W0, E0, S0, N0 = -115.0, -105.4, 33.6, 43.6; KX, KY = 111.32*np.cos(np.radians(38.5)), 111.32
SC = 500/((E0-W0)*KX); X0, Y0 = 10, 34; H = (N0-S0)*KY*SC; LEVEL, LIP = 2700., 223.5
px = lambda lo, la: (X0+(np.asarray(lo)-W0)*KX*SC, Y0+(N0-np.asarray(la))*KY*SC)
def simplify(p, tol=.6):
    if len(p) < 3: return p
    a, b = p[0], p[-1]; d = b-a; q = p-a; L = np.hypot(*d); e = np.abs(d[0]*q[:, 1]-d[1]*q[:, 0])/L if L > 1e-9 else np.hypot(*q.T); i = int(e.argmax())
    return np.vstack([simplify(p[:i+1], tol)[:-1], simplify(p[i:], tol)]) if e[i] > tol else np.array([a, b])
path = lambda p, z="": "M"+" L".join("%.1f %.1f"%tuple(v) for v in p)+z
def hopi(level=1710.):
    r = rasterio.open("data/dem/dem_12as_upper_basin.tif"); Z = r.read(1).astype(float); s = r.res[0]; L, T = r.bounds.left, r.bounds.top
    B = np.s_[int((T-37.4)/s):int((T-34.0)/s), int((-112.4-L)/s):int((-108.3-L)/s)]; Zb = Z[B]; n = [2*int(round(3000/(s*m)))+1 for m in (111320., 111320.*np.cos(np.radians(36.2)))]
    c3 = ndi.minimum_filter(ndi.maximum_filter(Zb, size=n), size=n); Zb = np.where(ndi.binary_closing((c3-Zb) > 120), c3, Zb)
    lb, _ = ndi.label(Zb <= level, np.ones((3, 3))); m = lb == lb[int((37.4-35.8783)/s), int((-111.4126+112.4)/s)]
    la, lo = T-(B[0].start+np.arange(m.shape[0])+.5)*s, L+(B[1].start+np.arange(m.shape[1])+.5)*s; print("Hopi Lake km2 %.0f"%(m.sum()*s*s*111.32**2*np.cos(np.radians(36.2))))
    return [q for q in contourpy.contour_generator(lo, la, ndi.gaussian_filter(ndi.binary_fill_holes(m).astype(float), 4.)).lines(.5) if len(q) > 200]
if __name__ == "__main__":
    Z, lab, lat, lon, cell = c.load(); LA, LO = np.meshgrid(lat, lon, indexing="ij"); m = ndi.binary_fill_holes(lab == 1); west = (LA > 35.3) & (LA < 36.95) & (LO < -111.95); wet = m & (Z <= LEVEL) & ~west
    lb = ndi.label(wet)[0]; wet = lb == np.bincount(lb[lb > 0]).argmax(); P = c.region(("colorado",), (Z, lab, lat, lon, cell))[2]; s2 = (cell*np.cos(np.radians(LA)))**2; print("reservoir km2", round(float(s2[wet].sum()/1e6)))
    d = np.load("data/dem/phase2_profile_modern.npz"); mi = d["mile"]; R = np.array(px(d["lon"], d["lat"])).T; at = lambda q: np.array([np.interp(q, mi, R[:, 0]), np.interp(q, mi, R[:, 1])]); o = []
    def T(x, y, t, size=13, a="middle", bold=False, halo=True, it=False):
        o.append(f'<text x="{x:.0f}" y="{y:.0f}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" text-anchor="{a}" fill="#222"'+(' font-weight="bold"' if bold else '')+(' font-style="italic"' if it else '')+(' stroke="#fff" stroke-width="4" stroke-linejoin="round" paint-order="stroke"' if halo else '')+f'>{t}</text>')
    def num(x, y, n): o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="#222" stroke="#fff" stroke-width="2"/><text x="{x:.0f}" y="{y+5:.0f}" font-family="Arial, Helvetica, sans-serif" font-size="13" font-weight="bold" text-anchor="middle" fill="#fff">{n}</text>')
    o.append(f'<rect x="{X0}" y="{Y0}" width="500" height="{H:.0f}" fill="#f1e6d2"/>')
    ring = [simplify(np.array(px(q[:, 0], q[:, 1])).T) for q in contourpy.contour_generator(lon, lat, ndi.gaussian_filter(wet.astype(float), 1.)).lines(.5) if len(q) > 40]
    o.append(f'<path d="{" ".join(path(p, " Z") for p in ring)}" fill="url(#water)" fill-rule="evenodd" stroke="#1f5f8b" stroke-width="1.2"/>')
    for a, b in (((W0, 37), (E0, 37)), ((-114.05, 37), (-114.05, 42)), ((-109.045, S0), (-109.045, 41)), ((-114.05, 42), (-111.05, 42)), ((-111.05, 41), (-111.05, N0)), ((-111.05, 41), (E0, 41)), ((-114.05, 37), (-114.05, 36.2))):
        (x1, x2), (y1, y2) = px((a[0], b[0]), (a[1], b[1])); o.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#777" stroke-width="1" stroke-dasharray="8 3 2 3"/>')
    q = P[P[:, 0] < LEVEL]; X, Y = px(q[:, 3], q[:, 2]); o.append(f'<path d="{" ".join("M%.0f %.0fh4v4h-4z"%(x-2, y-2) for x, y in sorted(set(zip(X.round(), Y.round()))))}" fill="#7a3b10"/>')
    o.append(f'<path d="{" ".join(path(simplify(np.array(px(q[:, 0], q[:, 1])).T), " Z") for q in hopi())}" fill="#fff" fill-opacity=".55" stroke="#222" stroke-width="2" stroke-dasharray="1 4" stroke-linecap="round"/>')
    can, low = simplify(R[mi <= LIP]), simplify(R[mi >= LIP]); low = low[(low[:, 1] < Y0+H-4)]
    o += [f'<path d="{path(low)}" fill="none" stroke="#1f5f8b" stroke-width="3" stroke-linejoin="round" marker-end="url(#blue)"/>', f'<path d="{path(can)}" fill="none" stroke="#fff" stroke-width="9" stroke-linejoin="round"/>', f'<path d="{path(can)}" fill="none" stroke="#5a3a1c" stroke-width="5" stroke-linejoin="round"/>']
    for k in range(20): x, y = at(8+k*(LIP-16)/19); o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="#b9def2" stroke="#1f5f8b" stroke-width="1.5"/>')
    D = json.load(open("data/dem/plugged_story.json"))["miles_at_day"]
    for y, day, dx, dy, an in ((1, "365", 0, 22, "middle"), (2, "731", 0, -14, "middle"), (3, "1096", -2, 24, "middle")): x, yy = at(LIP-D[day]); o.append(f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="6" fill="#fff" stroke="#222" stroke-width="2.5"/>'); T(x+dx, yy+dy, f"Year {y}", 12, an, bold=True)
    for n, lo, la, dx, dy, an in (("Flagstaff", -111.651, 35.198, 0, 17, "middle"), ("Gallup", -108.743, 35.528, 0, 17, "middle"), ("Page", -111.456, 36.915, 8, 4, "start"), ("Green River", -110.162, 38.995, 8, 4, "start"), ("Denver", -104.99, 39.74, 0, 0, "end"), ("Salt Lake City", -111.89, 40.76, -8, 4, "end"), ("Las Vegas", -115.14, 36.17, 0, 0, "end")):
        if W0 < lo < E0: x, y = px(lo, la); o.append(f'<rect x="{x-3:.0f}" y="{y-3:.0f}" width="6" height="6" fill="#222"/>'); T(x+dx, y+dy, n, 12, an)
    for n, lo, la in (("UTAH", -113.2, 39.3), ("ARIZONA", -112.9, 34.6), ("NEW MEXICO", -107.0, 34.6), ("COLORADO", -106.6, 38.2), ("WYOMING", -107.2, 43.2), ("IDAHO", -113, 42.8), ("NEVADA", -114.6, 38.2)): T(*px(lo, la), n, 11, it=True)
    T(*px(-109.6, 40.05), "BIG RESERVOIR", 16, bold=True); T(*px(-110.4, 35.55), "Hopi Lake", 12, bold=True)
    cx, cy = at(LIP); T(cx-6, cy+18, "Cliffs", 12, bold=True); num(cx-4, cy-18, 1); num(*(at(0)+[-2, -20]), 3); x, y = px(-112.45, 37.75); num(x, y, 2)
    sx, sy = X0+20, Y0+H-14; k = 100*1.60934*SC; o.append(f'<path d="M{sx:.0f} {sy-6:.0f} V{sy:.0f} H{sx+k:.0f} V{sy-6:.0f}" fill="none" stroke="#222" stroke-width="2"/>'); T(sx+k/2, sy-9, "160 km (100 miles)", 12)
    nx, ny = X0+480, Y0+20; o.append(f'<path d="M{nx} {ny+22:.0f} V{ny} M{nx-6} {ny+9} L{nx} {ny-2} L{nx+6} {ny+9}" fill="none" stroke="#222" stroke-width="2.5"/>'); T(nx, ny+38, "N", 14, bold=True)
    lx, y = X0+520, Y0+30
    for i, t in ((1, ("The water falls over", "the cliffs here, and the", "waterfall starts backing", "up toward the east.")), (2, ("Brown marks: low gaps", "in the rim, plugged with", "sand, logs, brush and", "mud. They break after", "the waterfall reaches 3.")), (3, ("The one gap left open.", "The waterfall gets here", "after about 3½ years, and", "the reservoir drains out."))):
        num(lx+10, y-5, i)
        for l in t: T(lx+30, y, l, 14, "start", halo=False); y += 19
        y += 16
    o.append(f'<circle cx="{lx+10}" cy="{y-5}" r="5" fill="#b9def2" stroke="#1f5f8b" stroke-width="1.5"/>')
    for l in ("Twenty lakes along the", "canyon's path. They burst", "one by one, west to east.", "(Sketched, not to size.)"): T(lx+30, y, l, 14, "start", halo=False); y += 19
    y += 16; o.append(f'<circle cx="{lx+10}" cy="{y-5}" r="6" fill="#fff" stroke="#222" stroke-width="2.5"/>')
    for l in ("How far the waterfall", "had backed up by the", "end of each year."): T(lx+30, y, l, 14, "start", halo=False); y += 19
    y += 16; o.append(f'<path d="M{lx} {y-5} h20" stroke="#222" stroke-width="2.5" stroke-dasharray="1 4" stroke-linecap="round"/>')
    for l in ("Dotted line: Hopi Lake.", "It covered about 1/18 as", "much ground as the big", "reservoir."): T(lx+30, y, l, 14, "start", halo=False); y += 19
    tot = int(Y0+H+10)
    head = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {tot}" width="800" height="{tot}" role="img"><title>Map of the reservoir over Utah, Colorado, Wyoming, Arizona and New Mexico, with the plugged gaps in its rim and the canyon running west from it</title><defs><pattern id="water" width="14" height="8" patternUnits="userSpaceOnUse"><rect width="14" height="8" fill="#b9def2"/><path d="M0 4 Q3.5 1 7 4 T14 4" fill="none" stroke="#1f5f8b" stroke-width=".7"/></pattern><marker id="blue" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#1f5f8b"/></marker></defs><rect width="800" height="{tot}" fill="#fff"/><text x="400" y="22" font-family="Arial, Helvetica, sans-serif" font-size="17" font-weight="bold" text-anchor="middle" fill="#222">The big reservoir and the canyon, seen from above</text>'''
    open("images/overview_3_map.svg", "w", encoding="utf-8", newline="\n").write(head+"\n".join(o)+"</svg>\n")
