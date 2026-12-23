"""Put the pre-1935 Lake Mead riverbed (model/lakemead_predam.py) into the Phase 2 long profile.

Adds `z_bed_predam` to data/dem/phase2_profile_modern.npz: equal to z_modern everywhere except in the Lake Mead
reservoir reach, where the DEM holds the reservoir water surface. There each profile point takes the pre-dam bed at
the nearest point of the USGS pre-impoundment thalweg (OFR 03-320 thalweg.shp), if that point is within MAX_KM.
Thalweg points without isopach data are dropped (their "pre-dam" value is just the present floor), and the rest are
smoothed with a 1 km running median to remove single-cell spikes where the state-line trace sits off the channel.
Profile points upstream of the thalweg's coverage (it follows the NV-AZ line and stops near Gregg Basin) keep z_modern
and are listed in `predam_uncovered`.
"""
import numpy as np
from scipy.ndimage import median_filter

MAX_KM = 2.0
P = "data/dem/phase2_profile_modern.npz"
d = dict(np.load(P))
t = np.load("data/dem/lakemead_predam/lakemead_predam_thalweg_profile.npz")
good = np.isfinite(t["sediment"]) & np.isfinite(t["z_predam"])
tl, tn, tz = t["lat"][good], t["lon"][good], median_filter(t["z_predam"][good], size=35, mode="nearest")  # 35 x 30 m ~ 1 km

mile, lat, lon, zm = d["mile"], d["lat"], d["lon"], d["z_modern"]
KY, KX = 111.32, 111.32 * np.cos(np.radians(36.05))
reach = (mile >= 224.0) & (mile <= 291.5) & (np.abs(zm - 330.0) < 20)   # Lake Mead water surface on the DEM
zb = zm.copy(); used = np.zeros(len(mile), bool); dist = np.full(len(mile), np.nan)
for i in np.where(reach)[0]:
    dk = np.hypot((tl - lat[i]) * KY, (tn - lon[i]) * KX); k = np.argmin(dk); dist[i] = dk[k]
    if dk[k] <= MAX_KM:
        zb[i] = min(tz[k], zm[i]); used[i] = True
# Points inside the covered span that are > MAX_KM from the thalweg are places where the traced path cuts across open
# water (e.g. Boulder Basin) instead of following the drowned channel: interpolate them along the profile between
# covered neighbours rather than leaving the 330 m water surface as a spike.
interior = reach & ~used & (mile > mile[used].min()) & (mile < mile[used].max())
zb[interior] = np.interp(mile[interior], mile[used], zb[used]); used_interp = interior
print(f"interior points > {MAX_KM} km from the thalweg, interpolated along the profile: {interior.sum()} "
      f"(miles {', '.join(f'{x:.1f}' for x in mile[interior])})")
used = used | interior
d["z_bed_predam"] = zb
d["predam_used"] = used
d["predam_uncovered"] = reach & ~used
np.savez(P, **d)
print(f"Lake Mead reach points: {reach.sum()}, replaced with pre-dam bed: {used.sum()}, "
      f"not covered by the thalweg (kept as water surface): {(reach & ~used).sum()}")
if used.any():
    print(f"  replaced span: mile {mile[used].min():.1f}-{mile[used].max():.1f} (standard {mile[used].min()+61.5:.1f}-{mile[used].max()+61.5:.1f}); "
          f"bed lowered by {np.min(zm[used]-zb[used]):.0f}-{np.max(zm[used]-zb[used]):.0f} m (mean {np.mean(zm[used]-zb[used]):.0f} m); "
          f"pre-dam bed {zb[used].max():.0f} m upstream to {zb[used].min():.0f} m near Hoover Dam")
unc = reach & ~used
if unc.any():
    print(f"  uncovered span: mile {mile[unc].min():.1f}-{mile[unc].max():.1f}, nearest-thalweg distance {np.nanmin(dist[unc]):.1f}-{np.nanmax(dist[unc]):.1f} km")
