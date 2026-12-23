"""Merge the south-west extension (Lake Mohave / Laughlin, lat 34.5-35.7, lon -114.8 to -113.4) into the
full 6 arc-second DEM. Writes a NEW file (dem_6as_full_v2.tif) so earlier runs on dem_6as_full.tif stay reproducible (R9)."""
import numpy as np, rasterio
full = rasterio.open("data/dem/dem_6as_full.tif"); Z = full.read(1); prof = full.profile
ext = rasterio.open("data/dem/dem_6as_southwestext.tif"); E = ext.read(1)
r0 = round((full.bounds.top - ext.bounds.top) / full.res[1]); c0 = round((ext.bounds.left - full.bounds.left) / full.res[0])
sub = Z[r0:r0+E.shape[0], c0:c0+E.shape[1]]
fill = np.isnan(sub); sub[fill] = E[fill]
print("filled", int(fill.sum()), "px; remaining nodata", int(np.isnan(Z).sum()))
with rasterio.open("data/dem/dem_6as_full_v2.tif", "w", **prof) as d: d.write(Z, 1)
