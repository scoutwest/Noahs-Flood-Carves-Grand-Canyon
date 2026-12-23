"""Aerial map for the plain-language overview: images/overview_3_map.svg. ~10 s: python -m model.overview_map
Lake outline = the 1,710 m shoreline of the filled terrain used for the lake volume in model/water_ledger.py (same fill, same level).
Canyon = today's river course. Year marks = miles cut in the 5.4-year example of Section 8. Hatched so it prints in black and white."""
import numpy as np, rasterio, contourpy
from scipy import ndimage as ndi
W0, E0, S0, N0 = -114.95, -108.75, 34.2, 37.45; KX, KY = 111.32*np.cos(np.radians(36.0)), 111.32
SC = 780/((E0-W0)*KX); X0, Y0 = 10, 34; H = (N0-S0)*KY*SC
px = lambda lo, la: (X0+(np.asarray(lo)-W0)*KX*SC, Y0+(N0-np.asarray(la))*KY*SC)
CUT = {1: 54.4, 2: 96.8, 3: 141.8, 4: 176.7}; LIP = 223.5; LEVEL = 1710.

def lake():
    r = rasterio.open("data/dem/dem_12as_upper_basin.tif"); Z = r.read(1).astype(float); s = r.res[0]; L, T = r.bounds.left, r.bounds.top
    B = np.s_[int((T-37.4)/s):int((T-34.0)/s), int((-112.4-L)/s):int((-108.3-L)/s)]; Zb = Z[B]; n = [2*int(round(3000/(s*m)))+1 for m in (111320., 111320.*np.cos(np.radians(36.2)))]
    c3 = ndi.minimum_filter(ndi.maximum_filter(Zb, size=n), size=n); Zb = np.where(ndi.binary_closing((c3-Zb) > 120), c3, Zb)
    sd = (int((37.4-35.8783)/s), int((-111.4126+112.4)/s)); lb, _ = ndi.label(Zb <= LEVEL, np.ones((3, 3))); m = lb == lb[sd]
    la, lo = T-(B[0].start+np.arange(m.shape[0])+.5)*s, L+(B[1].start+np.arange(m.shape[1])+.5)*s
    edge = [m[0].any(), m[-1].any(), m[:, 0].any(), m[:, -1].any()]
    print("lake km2 %.0f"%(m.sum()*s*s*111.32**2*np.cos(np.radians(36.2))), "lat", la[m.any(1)][[-1, 0]], "lon", lo[m.any(0)][[0, -1]], "touches window edge", edge)
    return lo, la, ndi.gaussian_filter(ndi.binary_fill_holes(m).astype(float), 1.5), m
def simplify(p, tol=.7):
    if len(p) < 3: return p
    a, b = p[0], p[-1]; d = b-a; q = p-a; L = np.hypot(*d); e = np.abs(d[0]*q[:, 1]-d[1]*q[:, 0])/L if L > 1e-9 else np.hypot(*q.T); i = int(e.argmax())
    return np.vstack([simplify(p[:i+1], tol)[:-1], simplify(p[i:], tol)]) if e[i] > tol else np.array([a, b])
path = lambda p, z="": "M"+" L".join("%.1f %.1f"%tuple(v) for v in p)+z

if __name__ == "__main__":
    lo, la, g, m = lake(); d = np.load("data/dem/phase2_profile_modern.npz"); mi = d["mile"]; R = np.array(px(d["lon"], d["lat"])).T; o = []
    at = lambda q: np.array([np.interp(q, mi, R[:, 0]), np.interp(q, mi, R[:, 1])])
    def T(x, y, t, size=13, a="middle", bold=False, halo=True, it=False):
        o.append(f'<text x="{x:.0f}" y="{y:.0f}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" text-anchor="{a}" fill="#222"'+(' font-weight="bold"' if bold else '')+(' font-style="italic"' if it else '')+(' stroke="#fff" stroke-width="4" stroke-linejoin="round" paint-order="stroke"' if halo else '')+f'>{t}</text>')
    def num(x, y, n): o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="#222" stroke="#fff" stroke-width="2"/><text x="{x:.0f}" y="{y+5:.0f}" font-family="Arial, Helvetica, sans-serif" font-size="14" font-weight="bold" text-anchor="middle" fill="#fff">{n}</text>')
    o.append(f'<rect x="{X0}" y="{Y0}" width="780" height="{H:.0f}" fill="#f1e6d2"/>')
    ring = [simplify(np.array(px(c[:, 0], c[:, 1])).T) for c in contourpy.contour_generator(lo, la, g).lines(.5) if len(c) > 60]
    o.append(f'<path d="{" ".join(path(p, " Z") for p in ring)}" fill="url(#water)" fill-rule="evenodd" stroke="#1f5f8b" stroke-width="1.8"/>')
    for a, b in (((W0, 37), (E0, 37)), ((-114.05, 37), (-114.05, N0)), ((-109.045, S0), (-109.045, N0)), ((-114.05, 37), (-114.05, 36.2))):
        (x1, x2), (y1, y2) = px((a[0], b[0]), (a[1], b[1])); o.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#777" stroke-width="1.2" stroke-dasharray="8 3 2 3"/>')
    can, low = simplify(R[mi <= LIP]), simplify(R[mi >= LIP]); 
    o += [f'<path d="{path(low)}" fill="none" stroke="#1f5f8b" stroke-width="3" stroke-linejoin="round" marker-end="url(#blue)"/>', f'<path d="{path(can)}" fill="none" stroke="#fff" stroke-width="11" stroke-linejoin="round"/>', f'<path d="{path(can)}" fill="none" stroke="#5a3a1c" stroke-width="7" stroke-linejoin="round"/>']
    cx, cy = at(LIP); o.append(f'<path d="M{cx-2:.0f} {cy-46:.0f} L{cx+3:.0f} {cy+46:.0f}" stroke="#222" stroke-width="4"/>'+"".join(f'<line x1="{cx+k*.054:.1f}" y1="{cy+k:.0f}" x2="{cx+k*.054-9:.1f}" y2="{cy+k:.0f}" stroke="#222" stroke-width="2"/>' for k in range(-42, 47, 12)))
    for y, c in CUT.items():
        x, yy = at(LIP-c); o.append(f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="5.5" fill="#fff" stroke="#222" stroke-width="2"/>'); dx, dy, a = {1: (11, 6, "start"), 2: (-4, -13, "middle"), 3: (11, -8, "start"), 4: (11, 4, "start")}[y]; T(x+dx, yy+dy, f"Year {y}", 13, a, bold=True)
    for n, lon, lat, dx, dy, a in (("Flagstaff", -111.651, 35.198, 8, 5, "start"), ("Winslow", -110.697, 35.024, 0, 18, "middle"), ("Grand Canyon Village", -112.14, 36.054, -4, 20, "middle"), ("Page", -111.456, 36.915, 8, 5, "start")):
        x, y = px(lon, lat); o.append(f'<rect x="{x-3.5:.0f}" y="{y-3.5:.0f}" width="7" height="7" fill="#222"/>'); T(x+dx, y+dy, n, 12, a)
    for n, lon, lat in (("NEVADA", -114.55, 36.75), ("UTAH", -112.6, 37.2), ("ARIZONA", -113.1, 34.75), ("NEW MEXICO", -108.9, 0)):
        if lat: T(*px(lon, lat), n, 13, it=True)
    lx, ly = px(lo[m.any(0)].mean(), 0)[0], px(0, la[np.nonzero(m)[0]].mean())[1]; lx = px(lo[np.nonzero(m)[1]].mean(), 0)[0]; T(lx, ly, "HOPI LAKE", 20, bold=True)
    bx, by = at(0); num(cx-22, cy-58, 1); num(*(at(100)+[0, 26]), 2); num(bx+2, by-22, 3); num(*(at(262)+[-18, -14]), 4)
    sx, sy = X0+30, Y0+H-22; k = 100*1.60934*SC; o.append(f'<path d="M{sx:.0f} {sy-6:.0f} V{sy:.0f} H{sx+k:.0f} V{sy-6:.0f}" fill="none" stroke="#222" stroke-width="2"/>'); T(sx+k/2, sy-9, "100 miles", 12)
    for x1, x2, yy, t in ((170, 330, 160, "Waterfall moves this way"), (385, 225, 330, "Water flows this way")):
        o.append(f'<line x1="{x1}" y1="{yy}" x2="{x2}" y2="{yy}" stroke="#222" stroke-width="5" marker-end="url(#dark)"/>'); T((x1+x2)/2, yy-10, t, 13)
    T(cx+4, cy+66, "Cliffs", 13, bold=True); T(X0+762, 300, "N.M.", 13, it=True)
    nx, ny = X0+755, Y0+24; o.append(f'<path d="M{nx} {ny+22:.0f} V{ny} M{nx-6} {ny+9} L{nx} {ny-2} L{nx+6} {ny+9}" fill="none" stroke="#222" stroke-width="2.5"/>'); T(nx, ny+38, "N", 14, bold=True)
    y = Y0+H+24
    for i, t in enumerate(("Flood water drains west and falls over the cliffs. The waterfall starts here.", "The waterfall backs up toward the lake, leaving the canyon behind it. Circles show how far it got.", "After about 5 1/2 years it reaches the lake. The edge gives way and the lake bursts out.", "The lake drains west through the new canyon, and on toward the sea.")):
        num(X0+12, y-5+i*26, i+1); T(X0+32, y+i*26, t, 14, "start", halo=False)
    tot = int(y+3*26+16)
    head = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {tot}" width="800" height="{tot}" role="img"><title>Map of northern Arizona showing Hopi Lake in the east, the canyon running west from it, and the cliffs where the waterfall began</title><defs><pattern id="water" width="14" height="8" patternUnits="userSpaceOnUse"><rect width="14" height="8" fill="#b9def2"/><path d="M0 4 Q3.5 1 7 4 T14 4" fill="none" stroke="#1f5f8b" stroke-width="1.1"/></pattern><marker id="blue" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#1f5f8b"/></marker><marker id="dark" viewBox="0 0 10 10" refX="4" refY="5" markerWidth="3.4" markerHeight="3.4" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#222"/></marker></defs><rect width="800" height="{tot}" fill="#fff"/><text x="400" y="22" font-family="Arial, Helvetica, sans-serif" font-size="17" font-weight="bold" text-anchor="middle" fill="#222">Hopi Lake and the canyon, seen from above</text>'''
    open("images/overview_3_map.svg", "w", encoding="utf-8", newline="\n").write(head+"\n".join(o)+"</svg>\n")
