PRE-1935 (PRE-HOOVER DAM) FLOOR OF LAKE MEAD
=============================================
Produced 2026-09-24 by model/lakemead_predam.py (previews: model/lakemead_predam_previews.py),
following ComputeLakeMeadPre1935Dem.md in the project root. Whole lake, not cropped.

SOURCES
-------
Twichell, D.C., Cross, V.A., and Belew, S.D., 2003, Mapping the floor of Lake Mead (Nevada and Arizona):
Preliminary discussion and GIS data release. U.S. Geological Survey Open-File Report 03-320.
https://pubs.usgs.gov/of/2003/of03-320/
  1. data/surfaces/utm11/present30m.zip -> src/present30m/present30m.asc
     "Surface Representing the Floor of Lake Mead and the surrounding area: UTM Projection 30m cellsize".
     1998 NED land DEM plus fall-2001 swath bathymetry (Bureau of Reclamation), merged at 10 m, smoothed with
     repeated 4x4 focal means, resampled to 30 m. Stated nominal accuracy 50-100 m (horizontal).
  2. data/isopach/isogrid.zip -> src/isogrid/isogrid.asc
     "Isopach Map of Postimpoundment Sediment in Lake Mead - UTM Projection". Chirp seismic-reflection profiles
     (1999-2001) interpreted for the pre- and post-impoundment surfaces. Thickness = difference, converted with
     an assumed sound speed of 1,500 m/s, gridded with an EarthVision spline and clipped to the mapped sediment
     limit. Nominal vertical resolution 0.5 m.
  3. data/bounds/lakebnds.zip -> src/lakebnds/lakebnds.shp
     Lake Mead shoreline: the Bureau of Reclamation's approximate 375 m contour, simplified. 1 "water" polygon,
     146 "island" polygons, NAD83 geographic (EPSG:4269).
  Diagnostic only, NOT used to compute the DEM:
  4. data/bounds/sedlimit.zip  (mapped extent of post-impoundment sediment), used to classify the coverage gap.
  5. data/bounds/thalweg.zip   (pre-impoundment Colorado River thalweg, traced as the NV-AZ state line on DRGs),
     used to extract the pre-dam river profile.
All downloads succeeded. Note: the present30m and isogrid zips each contain a file named metadata.xml, so
each zip was extracted into its own folder under src/ so that one metadata.xml would not overwrite the other.

CRS, UNITS, NODATA
------------------
present30m.asc : .prj = UTM zone 11, NAD83, GRS1980, Zunits METERS -> EPSG:26911. 2885 x 3586 cells, 30 m.
                 Extent E 681,077.9-767,627.9, N 3,961,156.8-4,068,736.8. Values 193.0-2,458.1 m.
                 NoData -9999, count 0 (the focal-mean smoothing filled all holes).
isogrid.asc    : .prj = UTM zone 11, NAD83, units meters -> EPSG:26911. 3114 x 2178 cells, 25 m.
                 Extent E 690,305.0-768,155.0, N 3,987,409.5-4,041,859.5. Thickness 0.0003-91.64 m
                 (median 8.8 m, 99th percentile 85.0 m), no negative values. NoData -9999, count 6,605,251.
                 Units: metres of thickness (depth-converted at 1,500 m/s per the metadata), not two-way time or feet.
Vertical datum : NOT stated in either metadata file. NED is normally NAVD88; the datum of the 2001 bathymetry
                 is not given. Treated as metres above sea level with a possible datum offset of up to ~1 m (unverified).
Outputs        : Float32, NoData -9999, tiled 256x256, DEFLATE, predictor 3 (uint8 gap mask: NoData 255, predictor 2).

METHOD
------
Master grid = present30m (EPSG:26911, 30 m, its extent).
Isopach resampled bilinearly (rasterio.warp.reproject) onto the master grid, with NaN as both source and
destination NoData, so NoData stays NoData and never becomes 0.
Lake mask = union(BNDTYPE == "water") minus union(BNDTYPE == "island"), reprojected to UTM 11N and rasterized.
No elevation threshold is used.
sediment = isopach clipped at >= 0.
Inside lake, isopach present : predam = present - sediment.
Inside lake, isopach absent  : predam = present; cell flagged in the coverage-gap mask.
Outside lake                 : predam = present.
Check passed: predam <= present everywhere.
UTM 12N copy: reprojected to EPSG:32612 (WGS84), 30 m, bilinear. NAD83 -> WGS84 is treated as a null shift
by PROJ here (about 1 m difference, below the 30 m cell).

FILES
-----
lakemead_full_predam_1935_dem_utm11.tif         24.8 MB
lakemead_full_predam_1935_dem_utm12.tif         24.8 MB
lakemead_full_sediment_thickness_utm11.tif       0.65 MB  (0 outside the lake; NoData on lake cells in the gap)
lakemead_full_isopach_coverage_gap_utm11.tif     0.06 MB  (1 = lake cell with no isopach)
lakemead_predam_thalweg_profile.npz              pre-dam profile along the USGS thalweg (30 m spacing)
lakemead_predam_stats.json                       all numbers below
preview_predam_hillshade.png, preview_sediment_thickness.png, preview_thalweg_profile.png

COVERAGE GAP
------------
Lake polygon area 631.8 km2; 601.3 km2 of it lies on the master grid. The other 30.5 km2, the easternmost arm
(east of E 767.6 km, towards Pearce Ferry), is beyond the east edge of present30m, so the source DEM has no
data there and it is not in the outputs.
Lake cells on the grid with no isopach: 490.6 km2 (81.6 % of the lake on the grid).
  - 488.4 km2 lie OUTSIDE the USGS mapped sediment limit (sedlimit.shp). The report says the margins of the lake
    "appear to be devoid of post-impoundment sediment", so for these cells "no isopach" most likely means about
    0 m of sediment, and predam = present is the right value, not a missing correction.
  - 2.2 km2 lie INSIDE the sediment limit: edge cells lost in resampling from 25 m to 30 m.
By basin (easting boxes, approximate):
  Boulder Basin / Black Canyon (E < 715 km)      lake 147.3 km2, gap 119.4 km2, sediment 0-25.7 m (mean 10.7)
  Boulder Canyon, Virgin Basin, Overton Arm (715-745 km)  lake 379.6 km2, gap 319.3 km2, sediment 0-23.8 m (mean 6.1)
  Gregg Basin / eastern lake (E >= 745 km)        lake 74.4 km2, gap 51.9 km2, sediment 0-91.6 m (mean 30.7)
Pre-dam elevation inside the lake: 193.3-401.0 m (present floor 212.2-401.0 m).

SANITY CHECKS
-------------
- predam <= present everywhere: yes.
- Thickest along the old river channel: yes (see the sediment preview). The thickest fill, up to 92 m, is in the
  eastern basins, where the Colorado enters the lake.
- "Sediment about 0 m right at Hoover Dam": NOT met. Within 1 km of the dam, only 18 of 592 lake cells have
  isopach data, and they show up to 21 m of sediment. Across Boulder Basin the sediment along the old channel is
  10-25 m. This agrees with the report's own statement that sediment along the old river bed is continuous and
  typically more than 10 m thick. It is reported as found, not adjusted.
- Visual check: the hillshade shows a continuous drowned canyon from Black Canyon through Boulder, Virgin and
  Gregg basins, with no seams or blank patches except the off-grid strip at the east edge.

PRE-DAM RIVER PROFILE (USGS thalweg, 113.0 km, upstream end to Hoover Dam)
-------------------------------------------------------------------------
The pre-dam bed falls from about 265 m at the upstream end of the thalweg (near Gregg Basin) to about 197-200 m
just above Hoover Dam, a gradient of about 0.6 m/km. It lies 20-90 m below the present floor.
The raw profile has isolated spikes where the state-line trace sits off the channel or has no isopach; a 1 km
running median is applied where it is used in the model (model/apply_lakemead_predam.py).
Comparison: the bedrock foundation at Hoover Dam is about 154 m (USBR: crest 1,232 ft, 726.4 ft above bedrock),
so there are roughly 40-45 m of pre-dam river fill between bedrock and the pre-dam bed at the dam.
The thalweg follows the NV-AZ line only, so it stops near Gregg Basin. The river upstream of that point (Gregg
Basin to Pearce Ferry) has no thalweg trace in this dataset.
