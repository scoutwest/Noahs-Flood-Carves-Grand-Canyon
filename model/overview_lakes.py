"""The chain of lakes with the waterfall halfway, seen from above: images/overview_5_lakes.svg. A few seconds: python -m model.overview_lakes
River course = today's, from real elevation data. The waterfall is drawn at the halfway point; no run is used. The lakes are evenly spaced sketches, numbered in the order they burst; their number, shapes and sizes are NOT modelled.
The twenty-lake picture is in the git history before 2026-12-25: twenty lakes of Hopi Lake's size do not fit (main document, 8.15)."""
import numpy as np, contourpy
from model.overview_map import simplify, path
W0, E0, S0, N0 = -114.25, -111.45, 35.55, 36.75; KY = 111.32; KX = KY*np.cos(np.radians(36.15)); SC = 780/((E0-W0)*KX); X0, Y0 = 10, 34; H = (N0-S0)*KY*SC; LIP = 223.5; N = 6
F = 'font-family="Arial, Helvetica, sans-serif"'
if __name__ == "__main__":
    d = np.load("data/dem/phase2_profile_modern.npz"); mi = d["mile"]; R = np.c_[X0+(d["lon"]-W0)*KX*SC, Y0+(N0-d["lat"])*KY*SC]
    at = lambda q: np.array([np.interp(q, mi, R[:, 0]), np.interp(q, mi, R[:, 1])]); wf = LIP/2; o = []
    def T(x, y, t, z=14, a="middle", b=0): o.append(f'<text x="{x:.0f}" y="{y:.0f}" {F} font-size="{z}" text-anchor="{a}" fill="#222"'+(' font-weight="bold"' if b else '')+f' stroke="#fff" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{t}</text>')
    line = lambda a, b: simplify(np.array([at(q) for q in np.linspace(a, b, 400)]), .5)
    o.append(f'<rect x="{X0}" y="{Y0}" width="780" height="{H:.0f}" fill="#f1e6d2"/>')
    o.append(f'<path d="{path(line(0, wf))}" fill="none" stroke="#1f5f8b" stroke-width="2.5"/>')
    o.append(f'<path d="{path(line(wf, LIP))}" fill="none" stroke="#5a3a1c" stroke-width="13" stroke-linejoin="round"/><path d="{path(line(wf, LIP))}" fill="none" stroke="#d6cfaa" stroke-width="4" stroke-linejoin="round"/>')
    step = LIP/N; gx, gy = np.meshgrid(np.arange(X0, X0+780.), np.arange(Y0, Y0+H)); full = 0; late = []
    for k in range(N):                                             # k = 0 is the western lake, the first to burst
        dam = LIP-k*step-1.; tail = dam-step*.72; mid = at(dam-step*.33)
        if dam > wf:
            o.append(f'<circle cx="{mid[0]:.0f}" cy="{mid[1]:.0f}" r="10" fill="#fff" stroke="#222" stroke-width="1.5" stroke-dasharray="3 3"/>'); T(mid[0], mid[1]+4, k+1, 11); continue
        full += 1; f = np.full(gx.shape, -99.)
        for s in np.linspace(0, 1, 40): c = at(dam-s*(dam-tail)); f = np.maximum(f, 4+11*(1-s)**.8-np.hypot(gx-c[0], gy-c[1]))
        ring = max(contourpy.contour_generator(gx[0], gy[:, 0], f).lines(0.), key=len); o.append(f'<path d="{path(simplify(ring, .4), " Z")}" fill="url(#water)" stroke="#1f5f8b" stroke-width="1.5"/>')
        p, q = at(dam+.8), at(dam-1.5); u = (p-q)/np.hypot(*(p-q)); n = np.array([-u[1], u[0]]); c = at(dam)+u*13; a, b = c+n*15, c-n*15
        o.append(f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="#7a3b10" stroke-width="6" stroke-linecap="round"/>'); late.append((mid[0], mid[1]+5, k+1))
    for x, y, t in late: T(x, y, t, 13, b=1)
    print("full", full, "burst", N-full)
    w = at(wf); o.append(f'<circle cx="{w[0]:.0f}" cy="{w[1]:.0f}" r="8" fill="#fff" stroke="#c00000" stroke-width="4"/>')
    W = at(LIP); E = at(0)
    T(w[0], Y0+38, "The waterfall, about halfway", 15, b=1); T(w[0], Y0+56, "It creeps east and undercuts the next dam", 13); o.append(f'<path d="M{w[0]:.0f} {Y0+63:.0f} V{w[1]-13:.0f}" stroke="#222" stroke-width="1.3"/>')
    T(W[0]+5, W[1]-28, "Cliffs", 14, b=1); T(X0+350, Y0+H-105, "Canyon already cut", 15, b=1); T(X0+350, Y0+H-87, "Lakes here have burst", 13)
    T(X0+560, Y0+H-60, "Lakes still full", 15, b=1); T(X0+560, Y0+H-42, "Each waits behind its own log dam", 13); T(E[0]+12, E[1]-48, "To the big", 13, b=1); T(E[0]+12, E[1]-32, "reservoir", 13, b=1)
    k = 25*1.60934*SC; sx, sy = X0+20, Y0+H-10; o.append(f'<path d="M{sx} {sy-6:.0f} V{sy:.0f} H{sx+k:.0f} V{sy-6:.0f}" fill="none" stroke="#222" stroke-width="2"/>'); T(sx+k/2, sy-9, "40 km (25 miles)", 12)
    o.append(f'<path d="M{X0+755} {Y0+36} V{Y0+14} M{X0+749} {Y0+23} L{X0+755} {Y0+12} L{X0+761} {Y0+23}" fill="none" stroke="#222" stroke-width="2.5"/>'); T(X0+755, Y0+52, "N", 14, b=1)
    y = Y0+H+24; o.append(f'<circle cx="24" cy="{y-5:.0f}" r="9" fill="#fff" stroke="#222" stroke-width="1.5" stroke-dasharray="3 3"/>'); T(40, y, "Burst and drained", 14, "start")
    o.append(f'<rect x="196" y="{y-14:.0f}" width="22" height="17" rx="7" fill="url(#water)" stroke="#1f5f8b" stroke-width="1.5"/>'); T(225, y, "Full, muddy lake", 14, "start"); o.append(f'<path d="M362 {y-14:.0f} v17" stroke="#7a3b10" stroke-width="6" stroke-linecap="round"/>'); T(374, y, "Log dam", 14, "start"); T(462, y, "Numbers: the order in which they burst", 14, "start")
    tot = int(y+14); head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {tot}" width="800" height="{tot}" role="img"><title>Map of the canyon path: the western lakes have burst, the waterfall is halfway, and the eastern lakes are still full behind log dams</title><defs><pattern id="water" width="14" height="8" patternUnits="userSpaceOnUse"><rect width="14" height="8" fill="#d6cfaa"/><path d="M0 4 Q3.5 1 7 4 T14 4" fill="none" stroke="#5f5a3a" stroke-width=".7"/><circle cx="3.5" cy="6.3" r=".8" fill="#6b4a22"/><circle cx="10.5" cy="1.6" r=".8" fill="#6b4a22"/></pattern></defs><rect width="800" height="{tot}" fill="#fff"/><text x="400" y="22" {F} font-size="17" font-weight="bold" text-anchor="middle" fill="#222">Lakes waiting to burst, one after another</text>'
    open("images/overview_5_lakes.svg", "w", encoding="utf-8", newline="\n").write(head+"\n".join(o)+"</svg>\n"); print(tot)
