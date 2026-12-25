"""Pre-1935 (pre-Hoover Dam) floor of Lake Mead, following notes/ComputeLakeMeadPre1935Dem.md.

Pre-dam surface = present-day floor (USGS OFR 03-320 present30m) - post-impoundment sediment (isogrid isopach).
Twichell, D.C., Cross, V.A., and Belew, S.D., 2003, Mapping the floor of Lake Mead (Nevada and Arizona): Preliminary
discussion and GIS data release. USGS Open-File Report 03-320. https://pubs.usgs.gov/of/2003/of03-320/

Run from the project root: python -m model.lakemead_predam
"""
import json, os
import numpy as np, rasterio, fiona
from rasterio.features import rasterize
from rasterio.warp import reproject, Resampling, calculate_default_transform
from shapely.geometry import shape, mapping
from shapely.ops import transform as shp_transform, unary_union
from pyproj import Transformer

D = "data/dem/lakemead_predam"; S = f"{D}/src"
ND = -9999.0
GT = dict(driver="GTiff", dtype="float32", nodata=ND, tiled=True, blockxsize=256, blockysize=256,
          compress="deflate", predictor=3)

# ---- master grid: present-day floor + land, 30 m, NAD83 UTM 11N (EPSG:26911), metres
pr = rasterio.open(f"{S}/present30m/present30m.asc")
present = pr.read(1, masked=True).astype("float64").filled(np.nan)
crs = rasterio.crs.CRS.from_epsg(26911); tr = pr.transform; H, W = present.shape

# ---- isopach (25 m) -> master grid, bilinear, NoData kept as NoData (NaN source nodata, NaN init)
ir = rasterio.open(f"{S}/isogrid/isogrid.asc")
iso_src = ir.read(1, masked=True).astype("float32").filled(np.nan)
iso = np.full((H, W), np.nan, dtype="float32")
reproject(iso_src, iso, src_transform=ir.transform, src_crs=crs, src_nodata=np.nan,
          dst_transform=tr, dst_crs=crs, dst_nodata=np.nan, resampling=Resampling.bilinear)

# ---- lake mask: BNDTYPE == water minus BNDTYPE == island (shapefile is NAD83 geographic -> UTM 11N)
to_utm = Transformer.from_crs("EPSG:4269", "EPSG:26911", always_xy=True).transform
water, islands = [], []
with fiona.open(f"{S}/lakebnds/lakebnds.shp") as c:
    for f in c:
        g = shp_transform(to_utm, shape(f["geometry"]))
        (water if f["properties"]["BNDTYPE"] == "water" else islands).append(g)
lake_geom = unary_union(water).difference(unary_union(islands))
lake = rasterize([(mapping(lake_geom), 1)], out_shape=(H, W), transform=tr, fill=0, dtype="uint8").astype(bool)
lake_full_area_km2 = lake_geom.area / 1e6
lake_in_grid_km2 = lake.sum() * 900 / 1e6

# ---- compute
sed = np.where(np.isnan(iso), np.nan, np.clip(iso, 0, None))
has = ~np.isnan(sed)
predam = present.copy()
inl = lake & has
predam[inl] = present[inl] - sed[inl]
gap = lake & ~has
sed_out = np.where(lake & has, sed, np.where(lake, np.nan, 0.0))   # 0 outside lake, NoData on lake gap

assert np.all(predam[~np.isnan(predam)] <= present[~np.isnan(predam)] + 1e-6)

def write(path, arr, **kw):
    prof = dict(GT, height=H, width=W, count=1, crs=crs, transform=tr); prof.update(kw)
    a = np.where(np.isnan(arr), ND, arr).astype(prof["dtype"]) if prof["dtype"] == "float32" else arr.astype(prof["dtype"])
    with rasterio.open(path, "w", **prof) as d: d.write(a, 1)

write(f"{D}/lakemead_full_predam_1935_dem_utm11.tif", predam)
write(f"{D}/lakemead_full_sediment_thickness_utm11.tif", sed_out)
write(f"{D}/lakemead_full_isopach_coverage_gap_utm11.tif", gap.astype("uint8"), dtype="uint8", nodata=255, predictor=2)

# UTM 12N copy (EPSG:32612, WGS84), 30 m, bilinear
dst = rasterio.crs.CRS.from_epsg(32612)
t12, w12, h12 = calculate_default_transform(crs, dst, W, H, *pr.bounds, resolution=30)
p12 = np.full((h12, w12), np.nan, dtype="float32")
reproject(predam.astype("float32"), p12, src_transform=tr, src_crs=crs, src_nodata=np.nan,
          dst_transform=t12, dst_crs=dst, dst_nodata=np.nan, resampling=Resampling.bilinear)
with rasterio.open(f"{D}/lakemead_full_predam_1935_dem_utm12.tif", "w",
                   **dict(GT, height=h12, width=w12, count=1, crs=dst, transform=t12)) as d:
    d.write(np.where(np.isnan(p12), ND, p12).astype("float32"), 1)

# ---- stats per basin (boxes in UTM 11N easting, from the report's basin names; approximate, stated as such)
cols = tr.c + (np.arange(W) + .5) * tr.a
E = np.broadcast_to(cols, (H, W))
basins = {"Boulder Basin / Black Canyon (E < 715 km)": E < 715e3,
          "Boulder-Virgin Canyons, Virgin Basin (715-745 km)": (E >= 715e3) & (E < 745e3),
          "Gregg Basin / Temple Bar / eastern lake (E >= 745 km)": E >= 745e3}
stats = {}
for n, m in basins.items():
    k = lake & m & has
    g = lake & m & ~has
    stats[n] = dict(lake_km2=round((lake & m).sum() * 9e-4, 1), gap_km2=round(g.sum() * 9e-4, 1),
                    sed_min=round(float(np.nanmin(sed[k])), 2), sed_max=round(float(np.nanmax(sed[k])), 2),
                    sed_mean=round(float(np.nanmean(sed[k])), 2),
                    predam_min=round(float(np.nanmin(predam[lake & m])), 1), predam_max_in_lake=round(float(np.nanmax(predam[lake & m])), 1))
# Hoover Dam check: sediment near the dam (within 1 km of 36.016 N, -114.737 W)
hx, hy = Transformer.from_crs("EPSG:4326", "EPSG:26911", always_xy=True).transform(-114.737, 36.016)
rows = tr.f + (np.arange(H) + .5) * tr.e
near = (np.hypot(E - hx, np.broadcast_to(rows[:, None], (H, W)) - hy) < 1000) & lake
out = dict(lake_polygon_area_km2=round(lake_full_area_km2, 1), lake_area_on_grid_km2=round(lake_in_grid_km2, 1),
           gap_km2=round(gap.sum() * 9e-4, 1), gap_fraction=round(float(gap.sum() / lake.sum()), 3),
           sediment=dict(min=float(np.nanmin(sed[inl])), max=float(np.nanmax(sed[inl])), mean=float(np.nanmean(sed[inl]))),
           predam_in_lake=dict(min=float(np.nanmin(predam[lake])), max=float(np.nanmax(predam[lake]))),
           present_in_lake=dict(min=float(np.nanmin(present[lake])), max=float(np.nanmax(present[lake]))),
           near_hoover_1km=dict(lake_cells=int(near.sum()), with_isopach=int((near & has).sum()),
                                sed_max=float(np.nanmax(sed[near & has])) if (near & has).any() else None),
           basins=stats)
json.dump(out, open(f"{D}/lakemead_predam_stats.json", "w"), indent=1)
np.save(f"{S}/_lake_mask.npy", lake); np.save(f"{S}/_gap_mask.npy", gap)
print(json.dumps(out, indent=1))

# ---- diagnostic only (not an input to the DEM): split the coverage gap using the report's own sediment-limit polygons
# (data/bounds/sedlimit.shp: "extent of postimpoundment sediment ... mapped by seismic-reflection and sidescan-sonar").
with fiona.open(f"{S}/sedlimit/sedlimit.shp") as c:
    sl = unary_union([shp_transform(to_utm, shape(f["geometry"])) for f in c])
insl = rasterize([(mapping(sl), 1)], out_shape=(H, W), transform=tr, fill=0, dtype="uint8").astype(bool)
out["gap_split"] = dict(outside_sediment_limit_km2=round((gap & ~insl).sum() * 9e-4, 1),
                        inside_sediment_limit_km2=round((gap & insl).sum() * 9e-4, 1),
                        isopach_cells_outside_limit_km2=round((lake & has & ~insl).sum() * 9e-4, 1))
for n, m in basins.items():
    out["basins"][n]["gap_inside_sediment_limit_km2"] = round((gap & insl & m).sum() * 9e-4, 1)
# lake polygon beyond the east edge of the present30m grid (not representable on the master grid)
out["lake_off_grid_km2"] = round(lake_full_area_km2 - lake_in_grid_km2, 1)

# ---- pre-dam river profile along the report's pre-impoundment thalweg (NV-AZ state line on the DRGs, data/bounds/thalweg.shp)
with fiona.open(f"{S}/thalweg/thalweg.shp") as c:
    th = shp_transform(to_utm, shape(next(iter(c))["geometry"]))
L = th.length; ds = np.arange(0, L, 30.0)
pts = [th.interpolate(s) for s in ds]
ri = np.array([int((p.y - tr.f) / tr.e) for p in pts]); ci = np.array([int((p.x - tr.c) / tr.a) for p in pts])
ok = (ri >= 0) & (ri < H) & (ci >= 0) & (ci < W)
zpre = np.full(len(pts), np.nan); zpres = np.full(len(pts), np.nan); zsed = np.full(len(pts), np.nan)
zpre[ok] = predam[ri[ok], ci[ok]]; zpres[ok] = present[ri[ok], ci[ok]]; zsed[ok] = np.where(has[ri[ok], ci[ok]], sed[ri[ok], ci[ok]], np.nan)
to_ll = Transformer.from_crs("EPSG:26911", "EPSG:4326", always_xy=True).transform
ll = np.array([to_ll(p.x, p.y) for p in pts])
# orient downstream (east -> west, ending at Hoover Dam)
if ll[0, 0] < ll[-1, 0]:
    zpre, zpres, zsed, ll = zpre[::-1], zpres[::-1], zsed[::-1], ll[::-1]
np.savez(f"{D}/lakemead_predam_thalweg_profile.npz", dist_m=ds, lon=ll[:, 0], lat=ll[:, 1],
         z_predam=zpre, z_present=zpres, sediment=zsed)
out["thalweg"] = dict(length_km=round(L / 1000, 1), points_on_grid=int(ok.sum()), points=len(pts),
                      points_with_isopach=int(np.isfinite(zsed).sum()),
                      z_predam_upstream_end=round(float(zpre[np.isfinite(zpre)][0]), 1),
                      z_predam_hoover_end=round(float(zpre[np.isfinite(zpre)][-1]), 1),
                      z_predam_min=round(float(np.nanmin(zpre)), 1))
json.dump(out, open(f"{D}/lakemead_predam_stats.json", "w"), indent=1)
print(json.dumps({k: out[k] for k in ("gap_split", "lake_off_grid_km2", "thalweg")}, indent=1))
