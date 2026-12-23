Compute a pre-1935 (pre-Hoover Dam) riverbed / canyon-floor DEM for ALL of Lake Mead,
using USGS Open-File Report 03-320 data. Do not crop to a sub-area.

BACKGROUND
USGS OFR 03-320 (Twichell, Cross & Belew, 2003, "Mapping the floor of Lake Mead
(Nevada and Arizona)", https://pubs.usgs.gov/of/2003/of03-320/) surveyed the lake floor
in 1999-2001 with sonar and seismic profiling. It publishes:
  - a present-day lake floor + surrounding land DEM, and
  - an isopach grid of post-impoundment (post-1935) sediment thickness.
Pre-dam surface = present-day floor − post-1935 sediment thickness.

INPUTS (download these; do not substitute other data)
  1. Present-day floor + land, 30 m, UTM zone 11:
     https://pubs.usgs.gov/of/2003/of03-320/data/surfaces/utm11/present30m.zip  (present30m.asc)
  2. Post-1935 sediment isopach, 25 m:
     https://pubs.usgs.gov/of/2003/of03-320/data/isopach/isogrid.zip  (isogrid.asc)
  3. Lake shoreline polygons:
     https://pubs.usgs.gov/of/2003/of03-320/data/bounds/lakebnds.zip  (lakebnds.shp)
If any download fails, stop and tell me. Do not fabricate or approximate a substitute.

STEP 1 — Inspect before computing
  - Read each file's header, .prj (if present), and the USGS metadata pages for CRS,
    horizontal datum, vertical units, and NoData values. ASCII grids often ship without a
    .prj; if so, determine the CRS from the report metadata and state what you assumed.
  - Confirm both grids are in METERS vertically (and that the isopach is thickness in
    meters, not two-way travel time or feet). If they aren't, convert and say so.
  - Report each grid's extent, resolution, value range, and NoData count.

STEP 2 — Align
  - Use the present-day 30 m grid as the master grid (its CRS, extent, pixel size).
  - Reproject/resample the isopach onto that grid with bilinear resampling (rasterio or
    GDAL). Keep NoData as NoData; do not let it become 0 during resampling.

STEP 3 — Lake mask
  - From lakebnds.shp, build the lake mask from features with BNDTYPE == "water", minus
    features with BNDTYPE == "island". Rasterize onto the master grid.
  - Do NOT use an elevation threshold as the lake mask (the current lake level is far
    below historical full pool, so a threshold is wrong both ways).

STEP 4 — Compute
  - sediment = isopach, clipped at >= 0.
  - Inside the lake mask where the isopach has data: predam = present − sediment.
  - Inside the lake mask where the isopach has NO data: predam = present (no sediment
    removed), and record those cells in a coverage-gap mask. Do not silently hide this;
    report how many km² of the lake fall in the gap and where (which basins/arms).
  - Outside the lake mask: predam = present (land is unchanged).
  - Sanity checks: predam <= present everywhere; sediment is ~0 m right at Hoover Dam
    and thickest along the old river channel (tens of meters). Report min/max/mean
    sediment and predam elevation per major basin if possible.

STEP 5 — Outputs (GeoTIFF, Float32, NoData = -9999, tiled, DEFLATE with predictor=3)
  - lakemead_full_predam_1935_dem_utm11.tif   (native UTM 11N grid, no reprojection loss)
  - lakemead_full_predam_1935_dem_utm12.tif   (reprojected to EPSG:32612, 30 m, bilinear;
    for compatibility with an existing project that uses UTM 12N)
  - lakemead_full_sediment_thickness_utm11.tif
  - lakemead_full_isopach_coverage_gap_utm11.tif  (uint8: 1 = lake cell with no isopach data)
  - A hillshade PNG preview of the predam DEM with the shoreline outline overlaid, and a
    second PNG of the sediment thickness. Look at them yourself and confirm they show a
    continuous river canyon along the lake, not blank patches or seams.
  - README.txt: sources with citation, CRS/units/NoData, method, any assumptions,
    coverage-gap summary, and value ranges.

Tell me the file sizes and anything that didn't go as expected.
