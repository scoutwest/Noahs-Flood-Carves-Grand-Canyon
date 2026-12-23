"""Preview PNGs for the pre-1935 Lake Mead DEM (model/lakemead_predam.py must be run first)."""
import numpy as np, rasterio, fiona, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import LightSource
from shapely.geometry import shape
from shapely.ops import transform as shp_transform
from pyproj import Transformer

D = "data/dem/lakemead_predam"; S = f"{D}/src"
r = rasterio.open(f"{D}/lakemead_full_predam_1935_dem_utm11.tif"); z = r.read(1, masked=True).filled(np.nan)
sed = rasterio.open(f"{D}/lakemead_full_sediment_thickness_utm11.tif").read(1, masked=True).filled(np.nan)
gap = rasterio.open(f"{D}/lakemead_full_isopach_coverage_gap_utm11.tif").read(1)
b = r.bounds; ext = (b.left / 1e3, b.right / 1e3, b.bottom / 1e3, b.top / 1e3)
to_utm = Transformer.from_crs("EPSG:4269", "EPSG:26911", always_xy=True).transform

def outlines(ax, path, **kw):
    with fiona.open(path) as c:
        for f in c:
            g = shp_transform(to_utm, shape(f["geometry"]))
            for poly in getattr(g, "geoms", [g]):
                if hasattr(poly, "exterior"):
                    x, y = poly.exterior.xy
                else:
                    x, y = poly.xy
                ax.plot(np.array(x) / 1e3, np.array(y) / 1e3, **kw)

def shore(ax):
    outlines(ax, f"{S}/lakebnds/lakebnds.shp", color="k", lw=0.35)

# 1. hillshade of the pre-dam DEM with the shoreline
ls = LightSource(azdeg=315, altdeg=45)
fig, ax = plt.subplots(figsize=(11, 12))
rgb = ls.shade(np.nan_to_num(z, nan=np.nanmin(z)), cmap=plt.cm.terrain, vert_exag=2, blend_mode="soft",
               dx=30, dy=30, vmin=150, vmax=1800)
ax.imshow(rgb, extent=ext)
shore(ax)
outlines(ax, f"{S}/thalweg/thalweg.shp", color="red", lw=0.8)
ax.set_title("Lake Mead floor before 1935 (present-day floor minus post-1935 sediment), UTM 11N\n"
             "black: shoreline (375 m contour); red: pre-dam Colorado River thalweg (USGS OFR 03-320)")
ax.set_xlabel("easting (km)"); ax.set_ylabel("northing (km)")
fig.tight_layout(); fig.savefig(f"{D}/preview_predam_hillshade.png", dpi=110); plt.close(fig)

# 2. sediment thickness, with the coverage gap shaded grey
fig, ax = plt.subplots(figsize=(11, 12))
ax.imshow(np.where(gap == 1, 1.0, np.nan), extent=ext, cmap="Greys", vmin=0, vmax=3)
im = ax.imshow(np.where(sed > 0, sed, np.nan), extent=ext, cmap="viridis", vmin=0, vmax=60)
shore(ax)
outlines(ax, f"{S}/sedlimit/sedlimit.shp", color="orange", lw=0.6)
plt.colorbar(im, ax=ax, shrink=0.5, label="post-1935 sediment thickness (m)")
ax.set_title("Post-impoundment sediment removed (colour); lake cells with no isopach (grey)\n"
             "orange: USGS mapped sediment limit")
ax.set_xlabel("easting (km)"); ax.set_ylabel("northing (km)")
fig.tight_layout(); fig.savefig(f"{D}/preview_sediment_thickness.png", dpi=110); plt.close(fig)

# 3. long profile along the pre-dam thalweg
p = np.load(f"{D}/lakemead_predam_thalweg_profile.npz")
km = p["dist_m"] / 1e3
fig, ax = plt.subplots(figsize=(11, 4.5))
ax.plot(km, p["z_present"], color="tab:blue", lw=.8, label="present-day floor (1999-2001)")
ax.plot(km, p["z_predam"], color="tab:brown", lw=.8, label="pre-1935 floor (present - sediment)")
ax.axhline(154, color="grey", ls=":", lw=.8); ax.text(1, 156, "Hoover Dam foundation bedrock ~154 m (USBR: crest 1,232 ft, 726.4 ft above bedrock)", fontsize=7)
ax.set_xlabel("km along pre-dam thalweg, upstream end to Hoover Dam"); ax.set_ylabel("elevation (m)")
ax.set_title("Pre-dam Colorado River bed along the USGS thalweg (NV-AZ state line), Lake Mead"); ax.legend(fontsize=8)
fig.tight_layout(); fig.savefig(f"{D}/preview_thalweg_profile.png", dpi=110); plt.close(fig)
print("saved 3 previews")
