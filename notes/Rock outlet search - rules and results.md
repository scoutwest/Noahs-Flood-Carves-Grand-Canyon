# Is there an outlet with real rock on both sides? Rules and results

## Rules (fixed 2026-12-25, before any terrain search or model run for this test)

**Already known when these were written:** 8.22 and 8.23, including that 3,000 m fails between plug walls; that no ground within 87 km of the Kaibab outlet reaches 3,000 m; that the Kaibab tops out near 2,790 m and the land just south of the gap is 2,000-2,290 m. No search of the rim for rock-walled gaps had been made.

**Outlet.** A gap in the plateau's rim, measured at its narrowest section, not only on the divide line.
- *Floor width* = width of the gap 20 m above its lowest point, or a tenth of the way up to the water if that is higher. Reported for 200 m, 400 m and 1 km.
- *Opening* = width at the water line. Over 5 km (the model's river cap) it is not an outlet but a stretch of low rim. *Mean width* = area / depth.

**Rock wall height.** How far ground rises above the floor on the LOWER side, counting only ground that joins, without dropping below the water level, to a body of at least 100 km2 standing above that level. A smaller body is a lone hill. Repeated with 25 and 400 km2.

**Highest water level** = the highest level at which both sides still count and the opening is still 5 km or less.

**Screen.** Every gap with 100 m or more of rock on both sides is listed and checked on finer terrain (about 30 m or better).

| | Rule |
|---|---|
| **Pass** | Rock on both sides (terrain AND geologic map), water runs the whole Grand Canyon route, and the full model cuts both canyons in 4 years or less with **middle or helpful** rock, no lakes, at all three wall thresholds (270, 930, 1,720 kW/m2), with the width worked out |
| **Weakened** | The same in 5 years or less, or only at some thresholds, or only if one unproven step is granted (for example: the outlet or its water moved to the Grand Canyon route) |
| **Fail** | Anything else |

**Route.** *Whole route*: the water reaches today's Colorado at or above the Kaibab crest. *Part way*: it joins below the crest, so it cannot cut both canyons. *Elsewhere*: it never does. Only the first can pass.

**Terrain.** Raw terrain everywhere except the Grand Canyon, Marble Canyon, and their side canyons, which are filled three ways: closing at 10 km, closing at 15 km, and straight lines from rim to rim (`model/g1_reconstruct.py`). Filling the whole basin would hide narrow gaps, so it is not done; the raw canyon is run too, to show what the filling does.

**Geology.** Published mapping through Macrostrat, several points on each wall and the floor. Rock = mapped bedrock. Alluvium, landslide, glacial, dune or basin fill = loose. Mapped ages are not used.

**Model runs.** Full basin (about 360,000 km2); no lakes; the gap's own measured shape and width, widened by the model where power passes the threshold; water at the highest level that rock holds. An outlet away from the Grand Canyon route is run as if it stood on it, and labelled GRANTED. Checks: water used never exceeds water stored; key runs at half the step.

**Real outlets.** Any run narrower than 0.4 x (flow)^0.5 is marked OUT-OF-RANGE.

---

## Results (2026-12-25)

**Verdict: FAIL. No gap anywhere on the rim passes, and none is Weakened.** The deepest rock-walled gap holds 257 m of water. All 13 gaps with 60 m or more drain away from Grand Canyon. The Kaibab holds none.

Code: `model/fetch_dem_z9.py`, `rock_outlet.py`, `rock_outlet_list.py`, `rock_outlet_fine.py`, `rock_outlet_show.py`, `rock_outlet_place.py`, `rock_outlet_kaibab.py`, `rock_outlet_runs.py`. Results: `data/dem/rock_outlet*.json`.

**1. Best gaps, on terrain of about 30 m**

| Gap | Floor, m | Rock-walled depth, m | Highest water, m | Floor width / mean width, m | km3 above floor | Water goes to |
|---|---:|---:|---:|---:|---:|---|
| 39.40, -106.32 (Tennessee Pass) | 3,163 | 257 | 3,420 | 1,697 / 3,094 | 89,000 | Arkansas |
| 37.69, -107.31 (Weminuche Pass) | 3,219 | 201 | 3,420 | 805 / 1,246 | 70,000 | Rio Grande |
| 40.49, -105.81 (La Poudre Pass) | 3,103 | 197 | 3,300 | 532 / 915 | 67,000 | Platte |
| 37.99, -112.18 (Utah high plateaus) | 2,684 | 176 | 2,860 | **236** / 685 | 56,000 | Great Basin |
| 37.93, -107.19 (near Spring Creek Pass) | 3,325 | 175 | 3,500 | 2,087 / 3,609 | 61,000 | Rio Grande |
| 43.05, -110.58 (Wyoming) | 2,533 | 167 | 2,700 | 444 / 676 | 51,000 | Snake |
| 39.93, -111.11 (Soldier Summit) | 2,273 | 147 | 2,420 | 1,172 / 1,568 | 39,000 | Great Basin |
| 39.80, -105.78 (Berthoud Pass) | 3,440 | 120 | 3,560 | **323** / 512 | 42,000 | Platte |
| 36.21, -106.78 (New Mexico) | 2,399 | 101 | 2,500 | 1,540 / 1,779 | 29,000 | Rio Grande |
| **Kaibab outlet** | 2,283-2,293 | **0** | - | - | 0 | Grand Canyon |

Pass names are ours, from position and height. The list gives depth on the lower side.

- **By floor width, 100 m or more of rock:** 200 m or less, none. 400 m or less, two (37.99 and 39.80). 1 km or less, five.
- **Size of a "lone hill".** Counting hills of 25 km2 raises the best to 361 m, at Weminuche Pass. Needing 400 km2 leaves 257 m.

**2. The Kaibab.** South of the gap, ground joined into a body of 100 km2 or more reaches only 2,180 m. A body of 20 km2 reaches 2,260 and the last 3 km2 reaches 2,280. All are below the outlet floor. Farther south the plateau is at 2,000-2,140 m. The north side does have rock, to about 2,700 m, so it is the south side that fails. West of the Kaibab the lower side is lower still, 2,060 m or less past about mile 80.

**3. Does filling the canyon matter?**

| Canyon filled by | Deepest gap near the Kaibab, m | Rim within 100 km below 3,000 m |
|---|---:|---:|
| Closing at 10 km | 62 | 275 km, 610 m on average, 1,023 m at most |
| Closing at 15 km | 62 | 301 km, 628 m |
| Straight lines, rim to rim | 47 | 270 km, 621 m |
| Not filled | 938, but this is today's canyon itself | - |

The three fillings agree. The 62 m place has its floor at 2,478 m, above the Kaibab outlet, so it is not a way out. The gaps in table 1 lie far from the filled area and do not depend on it.

**4. Is it rock?** Yes, mostly. Detailed or statewide mapping shows bedrock on both sides of all nine: gneiss, schist, quartzite, granite, volcanic rock, limestone, sandstone. Exceptions: talus on part of one wall at La Poudre Pass, colluvium on part of one at Berthoud Pass, glacial deposits on part of one near Spring Creek Pass. Alluvium covers the floor at La Poudre Pass. The Utah plateau gap is volcanic mudflow breccia, which may be weak. Several have only statewide maps.

**5. Where the water goes.** Whole Grand Canyon route: only the Kaibab, which has no rock-walled depth. Part way: none. Elsewhere: all the others. Telegraph Flat has 47 m of rock and rejoins the Colorado below Grand Canyon (notebook).

**6. Plugs still needed elsewhere on the rim**

| Water at, m | Length, km | Average height, m | Tallest, m |
|---:|---:|---:|---:|
| 2,420 | 1,410 | 178 | 705 |
| 2,500 | 1,643 | 227 | 785 |
| 2,700 | 2,129 | 353 | 985 |
| 2,860 | 2,506 | 448 | 1,145 |
| 3,300 | 3,170 | 746 | 1,585 |
| 3,420 | 3,301 | 835 | 1,705 |
| 3,500 | 3,386 | 893 | 1,785 |
| 3,560 | 3,459 | 933 | 1,845 |

This grid is finer than the project's earlier one, so the rim comes out longer: 2,714 km below 3,000 m, against 2,077 plus up to 350.

**7. Full model, no lakes, thresholds 270 / 930 / 1,720.** What had to change in `model/outlet.py`: the starting floor, the measured cross-section, and the storage curve. A small change in `model/ledge.py` makes the canyon model start from the outlet's own floor. With these off, four earlier runs come back identical.

*(a) GRANTED: the gap stands at the Kaibab.* Miles cut of 290, or years if finished; the range is over the three thresholds.

| Gap | Kaibab's water, helpful rock | Kaibab's water, middle | The gap's own water too, helpful | Own water, middle |
|---|---|---|---|---|
| Tennessee Pass | 99-110 mi | 50-52 mi | 2.4 yr | 70-74 mi |
| Weminuche Pass | 138-158 | 43-45 | 3.0 yr | 62-67 |
| La Poudre Pass | 148-175 | 41-44 | 3.2 yr | 59-65 |
| Utah plateaus | 163-213 | 32-37 | 5.0 yr | 40-49 |
| Spring Creek Pass | 81-88 | 39-40 | 3.0 yr | 59-61 |
| Wyoming | 137-166 | 37-39 | 213 mi, 232 mi, 6.3 yr | 44-49 |
| Soldier Summit | 82-94 | 36-38 | 81-92 mi | 35-37 |

- **Why the finishes do not count.** They need two steps granted, not one: the gap moved up to about 700 km, **and** its water moved with it. That water is 275,000-493,000 km3, held by plugs 1,145-1,785 m tall. The rules allow one step. Read more loosely they would be Weakened, with helpful rock only.
- **What they do show.** Most of that water stood below the outlet's floor. It could leave only as fast as the rock was cut, so even outlets 0.4-1.8 km wide at the floor finished.
- The walls never wore: at most 91 kW/m2 on them, under the weakest threshold.

*(b) GRANTED: an older notch already cut through the Kaibab,* floor at 2,100, 1,900 or 1,715 m, 50-400 m wide, water at 2,180 or 2,280 m, sides standing straight up. **None of 78 runs finishes.** The best cuts 159 miles. There is too little water below 2,280 m: 104,000 km3 in all.

**Checks.** Water used never exceeds water stored, in all 174 runs. Half the time step changes nothing by more than 1 mile or 0.1 year (12 runs).

**Real outlets.** Width against 0.4 x (flow)^0.5: only Spring Creek Pass meets it (0.42-0.46). The others are at 0.05-0.35, so OUT-OF-RANGE. In (b), all but a few weak flows are out of range too.

**Mistakes found on the way**
- The first notch runs gave zero flow, because the canyon model still used the uncut crest. Fixed and all rerun.
- The first fine-terrain list measured some narrows whose floor lies below the pass behind them, giving up to 429 m. Depth is now counted from the pass.

**Limits**
- The first screen used cells of about 490 m and steps of 40 m, so gaps with less than about 100 m of rock can be missed. They would be too shallow to matter.
- Water levels are good to about 20-40 m and widths to about 30-60 m.
- Today's land is used. If the rim has worn or moved since the Flood, the gaps would differ.
