# Gate G1 Fail: The Problem in Brief

> **UPDATE 2026-12-23:** superseded by `Noah's Flood Carves Grand Canyon.md` Section 8. Older section numbers below refer to `Set-aside ideas and lab notebook.md`. Hopi Lake is contained up to about 1,798 m on today's terrain, so G1 passes conditionally if the Kaibab crossing was already a valley at or below that level. The "north" outlets lead to Canyonlands and exit at Telegraph Flat.

> **CORRECTION.** This file says G1 fails. That conclusion used the highest point of the South Rim (2,296 m) as the Grandview barrier, which overstated the requirement. On a consistent pre-canyon surface the requirement is about 22-210 m (fill-based lower bound) up to about 500 m (raw crest, upper bound). **G1 is INCONCLUSIVE**: it fails if the true saddle is near the literature value (about 2,300 m) and can pass within documented ranges if it is nearer 2,010-2,050 m. The rates and differentials below are withdrawn as general requirements. See `Noah's Flood Carves Grand Canyon.md`, Section 14, "CORRECTION".

**Goal:** model a Hopi Lake breach at the Kaibab Uplift that carves the Grand Canyon in days to weeks, using only measured data and documented physics.

**Where it stops (Gate G1):** the terrain doesn't let the lake spill where the scenario needs it to.

| Measured (modern DEM) | Elevation |
|---|---|
| Grandview crest (the required spill point) | **2,296 m**, the *highest* of the three barriers |
| Lowest north outlet | 1,713-1,798 m |
| Lowest west/south outlet (Coconino col, on basalt) | 1,887-1,975 m |
| Lake evidence | 1,750 m (rising-lake terraces), 1,860 m (Austin's overflow level), 2,250 m (highest mapped deposit) |

**The requirement:** at breach time the crest must have been the *lowest* outlet, by at least 498-583 m against the north and at least 321-409 m against the west. So the crest must have risen about 500-580 m relative to the outlets after the breach, within 4,600 years or less. That needs at least 108-146 mm/yr. The documented maxima are 32-34 mm/yr (glacial rebound), 0.15-0.25 mm/yr (regional faults), and about 13-15 m per single earthquake.

## What has been tried, and why each fails

- **Uniform uplift:** keeps the crest highest, so it can't pass.
- **Austin's 300 m tilt:** fixes the north but drops the southern col, and needs about 133-153 mm/yr.
- **Rebound and earthquakes:** rebound gives tens of meters, and faults give centimeters to decimeters.
- **Snelling's soft-sediment folds:** these date the folding to the Flood year, not to the breach.
- **Natural dams:** the required heights are at or above the tallest known natural dam.
- **Removal of restored cover:** the only mechanism with the right sign and size, but it needs at least 121 mm/yr and adds thousands of km3 to the sediment budget.
- **Pangea regional field:** 0 of 15,000 runs pass inside documented rates.

## Ways forward to investigate

1. **Cover removal** with a cap from documented regional-scale catastrophic erosion, plus its sediment cost.
2. **Evidence for a blocking dam** at the north or west outlets (lava at the col, a rock dam at Lees Ferry).
3. **Measured isopach** of the missing cover (thickness map), which doesn't exist yet.
4. **Different geometry:** a lake capped at or below 1,975 m, or a different spill point.
5. **Relaxing a premise:** a different timeline or a different water source.
6. **Missing sources:** Douglass 2020 and Whitmore and Garner 2008.

## Update: the tradeoff frontier

A full outlet calculation (basin-wide DEM, every outlet blocked in turn, then a minimum-cut wall) shows that the lowest outlets are a broad rim on the Marble Platform draining north at 1,798-1,950 m. Let X be the uplift of the crest since the breach. The material that must have blocked every other outlet, and then disappeared, falls as X rises:

| X (m) | Average rate (mm/yr) | Blocking material, lower bound (km3) | Largest raise (m) |
|------:|---------------------:|-------------------------------------:|------------------:|
| 0 | 0 | 88 | 628 |
| 156 | 34 (documented maximum) | 32 | 599 |
| 300 | 65 | 9 | 409 |
| 436 | 95 | 0.7 | 62 |

Every row breaks a documented limit: either the uplift rate or the size of the blocking material. Details: `Noah's Flood Carves Grand Canyon.md`, Section 14, "Outlet ladder and wall-volume analysis".

## Ground rules

Nothing is tuned to pass, and a negative result is valid.

Full record: `Noah's Flood Carves Grand Canyon.md`, Section 14 (Gate Log).
