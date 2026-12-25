# Gate G1 Fail, Part 2: Outlet Ladder and the Tradeoff Frontier

> **UPDATE 2026-12-23:** superseded by `Noah's Flood Carves Grand Canyon.md` Section 8. Older section numbers below refer to `Set-aside ideas and lab notebook.md`. Hopi Lake is contained up to about 1,798 m on today's terrain, so G1 passes conditionally if the Kaibab crossing was already a valley at or below that level. The "north" outlets lead to Canyonlands and exit at Telegraph Flat.

> **CORRECTION.** The differentials, rates and "no point on the frontier passes" conclusions in this file assumed the raw South Rim maximum (2,296 m) as the barrier. On a consistent pre-canyon surface the requirement is about 22-210 m (up to about 500 m at the raw crest value). **G1 is INCONCLUSIVE.** The outlet ladder and the wall-volume arithmetic stand, but the horizontal axis of the tradeoff table shifts (X = 0 should be the saddle, about 2,010-2,050 m), and the combination and cover-route conclusions are conditional on the true saddle. See `Noah's Flood Carves Grand Canyon.md`, Section 14, "CORRECTION".

Follows `Gate-G1-Fail.md`. Full record: `Noah's Flood Carves Grand Canyon.md`, Section 14 ("Outlet ladder and wall-volume analysis").

## Method (the seven steps, implemented)

1. **Complete outlet calculation.** Basin-wide 3DEP DEM (6 arc-second, lat 34.0-37.6 N, lon -113.5 to -107.5 W), canyons filled by a rim-to-rim closing surface. For each outlet, the minimax saddle `H_i` (lowest possible highest point on any path leaving the basin). Each outlet is blocked in turn to find the next.
2. **Required differential** `D_i = z_Grandview - H_i`.
3. **One equation.** With erosion `dE`, deposition `dS` and uplift `dU` all measured since the breach:
   `z_breach = z_modern + dE - dS - dU`.
   (The pasted version had the `dE` and `dU` signs reversed. Uplift at the crest reduces the erosion needed, and deposition at an outlet after the breach increases it.)
4. **Missing term** `R_i = D_i - (U_G - U_i) + (S_i - S_G)`, taking the maximum documented uplift (34 mm/yr for 4,594 yr = 156 m) all at the crest.
5. **Volume.** Minimum vertical-wall cut that closes every outlet at level `L` (max-flow on the grid). A lower bound: the wall is about 0.65 km thick.
6. **Rate** `= raise / 4,594 yr`, compared with the documented maximum for the process.
7. **Event evidence.** What an event of that size must have left behind.

## Result 1: the outlet ladder

| Rank | H_i (m) | Location | Region |
|-----:|--------:|----------|--------|
| 1 | 1,797.8 | 36.328 N, -111.705 W | Marble Platform / Cedar Ridge rim, drains north |
| 2 | 1,827.5 | 36.365 N, -111.518 W | Marble Platform |
| 3 | 1,828.1 | 36.298 N, -111.768 W | Nankoweap / Cedar Ridge |
| 4 | 1,831.7 | 36.612 N, -111.418 W | Marble Platform |
| 5 | 1,841.6 | 36.175 N, -111.798 W | Colorado / LCR confluence |
| 6-13 | 1,857-1,913 | 36.1-36.5 N | Marble Platform / Echo Cliffs rim |
| 14 | 1,949.5 | 35.745 N, -109.642 W | Eastern rim |

- The lowest outlets are a **long, broad rim on the Marble Platform (36.1-36.6 N) draining north at 1,798-1,950 m.**
- Telegraph Flat (1,713 m) is downstream of that rim, so it is not an independent outlet. Water has to cross the Marble Platform first.
- The Grandview crest (2,296 m) is above every outlet in the ladder.

## Result 2: the missing term (Steps 2-4)

| Outlet | H_i (m) | D_i (m) | R_i after 156 m of uplift at the crest (m) |
|--------|--------:|--------:|--------------------------------------------:|
| Marble Platform (rank 1) | 1,798 | 498 | 342 |
| Telegraph Flat point | 1,713 | 583 | 427 |
| Confluence rim (rank 5) | 1,842 | 454 | 298 |
| Coconino col | 1,887-1,975 | 321-409 | 165-253 |

## Result 3: the tradeoff frontier (Steps 5-6)

`X` is the uplift of the crest since the breach, so the paleo crest is `L = 2,296 - X`.

| X (m) | Average rate (mm/yr) | Blocking material, lower bound (km3) | Largest raise (m) | Segments of at least 0.05 km3 | Largest segment (km3) |
|------:|---------------------:|-------------------------------------:|------------------:|------------------------------:|----------------------:|
| 0 | 0 | 88.1 | 628 | 19 | 41.9 |
| 100 | 22 | 48.5 | 655 | 19 | 8.8 |
| **156** | **34 (documented maximum)** | **32.2** | 599 | 17 | 7.2 |
| 200 | 44 | 22.6 | 555 | 15 | 5.9 |
| 300 | 65 | 9.2 | 409 | 6 | 4.1 |
| 400 | 87 | 2.0 | 98 | 4 | 1.3 |
| 436 | 95 | 0.7 | 62 | 2 | 0.6 |

**Reading it:** every row breaks a documented limit.
- **Below X = 156 m** the uplift rate is legal, but at least 32 km3 of blocking material, up to about 600 m high in 17 separate stretches, must have stood and then vanished. For reference, the tallest natural dam I recall is about 560 m and about 2 km3 (Usoi, unverified).
- **Above X = 156 m** the wall shrinks (0.7 km3 at 436 m) but the uplift rate is up to 2.8 times the documented maximum.
- **No point on the frontier satisfies both.**

## Result 4: option 3, the Marble Platform cover route

The Marble Platform rim holds the lowest outlets, and it is where Douglass-style scarp-retreat restoration applies.

- **Geometry is supported (measured).** Remnant cliff relief above the platform is 222-429 m at 36.45-36.65 N. The rank-1 raise needed is 342 m. No remnant stands within 36 km of the saddle itself (36.33 N), so cover thickness at the saddle is unknown.
- **Volume.** Lifting the platform region to the crest level needs 797-1,696 km3 of cover (1,227 km3 at L = 2,140). That is 15-40 times the wall volume.
- **Rates fail.**

| Quantity | Required over 4,594 yr | Documented | Factor |
|----------|------------------------|------------|-------:|
| Scarp retreat of 5-36 km | 1.1-7.9 m/yr | 0.5-6.7 mm/yr | about 160-16,000 times |
| Sediment removed | 0.17-0.37 km3/yr | Pre-dam Colorado River at Lees Ferry: 65.4 Mt/yr, about 0.026 km3/yr | about 7-14 times |
| Catastrophic analog | 1,227 km3 | Canyon Lake Gorge (2002): about 0.0005 km3 in 3 days | about 2.6 million gorges |

At documented retreat rates the cliffs need 0.75 to 72 million years to move 5-36 km. This is the Douglass-style geometry, with the millions of years the premise rejects.

**Gate status:** unchanged, FAIL inside documented ranges. The cover route now has a measured shape and two quantified failures (rate and volume).

## Result 5: option 3 again, the dam route

Documented comparison: Usoi Dam (Tajikistan, 1911) is 567 m high, about 2 km3, about 1.4 km long. Grand Canyon lava dams are 60-600 m high, at least 13 of them, in the narrow inner canyon.

| X (m) | Rate (mm/yr) | Dam segments | Tallest | Largest volume | Widest | Versus documented dams |
|------:|-------------:|-------------:|--------:|---------------:|-------:|------------------------|
| 156 | 34 | 17 | 599 m | 7.2 km3 | 39 km | volume up to 3.6 times, width up to 28 times |
| 300 | 65 | 6 | 409 m | 4.1 km3 | 18 km | volume 2.1 times, width up to 13 times |
| 400 | 87 | 4 | 98 m | 1.3 km3 | 25 km | height and volume within the record, width 18 times |
| 436 | 95 | 2 | 62 m | 0.6 km3 | 16 km | height and volume within the record, width 12 times |

- Every large segment sits on sedimentary rock (Kaibab Limestone, Glen Canyon sandstones, Cretaceous shale). Only the smallest segment (26 m, 0.05 km3) is on basalt, so lava dams are plausible for almost none of the requirement.
- **At legal uplift the dams are too big. At dam sizes inside the record the uplift is 2.6-2.8 times too fast.** At X = 400-436 the remaining "dams" are low sheets on the Marble Platform rim, which is the cover route again.

**Gate status:** unchanged, FAIL inside documented ranges. All three main routes (uplift, cover, dams) now have measured shapes and quantified failures.

## Result 6: option 3 a third time, the combination test

Each mechanism at its documented maximum, then the dam residual. Caps: uplift at the crest 156 m (34 mm/yr for the full window; only about 65 m if limited by the physical size of the rebound), cover removal 138 m (30 mm/yr for the full window), dams no bigger than Usoi (567 m, 2 km3, 1.4 km).

| Case | Wall volume (km3) | Dam segments | Tallest | Largest | Widest | Over volume cap | Over width cap |
|------|------------------:|-------------:|--------:|--------:|-------:|----------------:|---------------:|
| Uplift 156 m only | 32.2 | 17 | 599 m | 7.2 km3 | 39 km | 5 | 17 |
| **Uplift 156 m + cover 138 m** | **9.7** | **6** | 415 m | 4.2 km3 | 23 km | **2** | **6** |
| Uplift 65 m + cover 138 m | 22.0 | 14 | 552 m | 5.8 km3 | 36 km | 3 | 14 |
| Uplift 65 m only | 61.2 | 17 | 690 m | 11.7 km3 | 67 km | 10 | 17 |

- With everything at its cap, six dam segments remain. Two are 1.4 and 2.1 times Usoi's volume, and all six are 4-16 times too wide.
- Without dams, the Marble Platform needs 342 m of cover against a 138 m cap (2.5 times short); Telegraph Flat needs 427 m (3.1 times short).
- The 138 m of cover alone, off the Marble Platform sheet, is about 415 km3, or about 3.5 times the pre-dam Colorado sediment load at Lees Ferry.

**Result:** the shortfalls do not add up to a pass, even at the most generous combination.

**Gate status:** unchanged, FAIL inside documented ranges.

## Caveats

- Volumes are lower bounds from a 720 m grid. A 1:3 embankment is about 1-3 times larger.
- At the 3 km closing radius, the widest reaches of the Grand Canyon are not fully filled, so a few wall segments (for example near 36.09 N, -112.15 W) may cross unfilled canyon. Treat locations as candidates to inspect.
- Only routes inside the DEM window were considered.

## Gate status

G1 is unchanged: **FAIL inside documented ranges.** Any proposed mechanism can now be placed on the frontier, and its physical evidence (Step 7) sought.

Code: `model/fetch_dem_basin.py`, `model/g1_outlets.py`, `model/g1_mincut.py`, `model/g1_tradeoff.py`. Data: `data/dem/g1_outlet_ladder.json`, `g1_mincut_results.json`, `g1_tradeoff.json`.
