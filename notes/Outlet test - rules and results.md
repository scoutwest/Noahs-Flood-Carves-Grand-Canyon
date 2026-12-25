# Can the outlet stay narrow? Rules and results

## Rules (fixed 2026-12-25, before any run of `model/outlet.py`)

**Already known when these were written:** the 8.22 results; that no ground near the outlet reaches 3,000 m; that real flood outlets are at least about 0.4 x (flow)^0.5 wide. No run with a widening outlet had been made.

**Outlet width.** Width is worked out from the starting width; starting widths 50, 100 and 200 m.

| | Rule |
|---|---|
| Pass | Both canyons cut in 4 years or less at starting widths over a factor of 2 (50 and 100, or 100 and 200), with the walls made of what the terrain says is there, and at all three wall roughnesses |
| Weakened | Same in 5 years or less, or only if rock walls are granted where the terrain has none, or only at the kindest roughness or threshold |
| Fail | Anything else |

- Walls of plug sand: worn by the project's own sand law, then at 1/10, 1/100, 1/1,000 and 1/10,000 of it.
- Walls of rock (granted): the project's own law, dz/dt = K (shear - 50 Pa), only where stream power on the wall passes the rock threshold. Thresholds 270 / 930 / 1,720 kW/m2. Roughness (Manning) 0.03 / 0.04 / 0.05. Wall shear 0.75 of bed shear. Rock newly cut stands at the project's 50 degrees; rock above the starting floor is allowed to stand vertical (favourable).
- The outlet floor is cut by the outlet's own flow per metre, not the 5 km wide river's.
- Real outlets are used as a check, not as the rule: any run narrower than 0.4 x (flow)^0.5 is marked OUT-OF-RANGE.

**Rock.** Pass: works with one helpful input instead of three. Weakened: works with two.

**Bad cases,** each alone, helpful rock otherwise: half pace; never faster than 85 m/day; 74 slow basement miles at 0.05; no falls in the limestone; no lakes; middle rock. Count reported whatever it is.

**Stored water.** Both figures run: the 155,000 km3 above the crest that 8.22 used, and the 214,000 the main document states.

**If the outlet fails, the rock and bad-case tests are still run, with the width typed in, and labelled so.**

---

## Results (2026-12-25)

All runs: 3,000 m, helpful rock unless said, limestone, outlet cutting down, 214,000 km3 above the crest unless said. A distance means the cut stopped there; the full job is 290 miles. Files: `data/dem/outlet_*.json`.

**1. What the outlet's walls are made of.** No ground within 87 km reaches 3,000 m. The Kaibab tops out at about 2,790 m, and the land just south of the gap is at 2,000-2,290. So water at 3,000 m would stand between walls of plug, not rock.

| Walls | No lakes: 50 / 100 / 200 m start | 20 lakes: 50 / 100 / 200 m start | Width doubles in |
|---|---|---|---|
| **Plug sand, our own sand law** | 141 / 141 / 141 mi | 156 / 156 / 156 mi | minutes |
| Same, wearing 10,000 times slower | 148 / 148 / 147 mi | 167 / 166 / 166 mi | 4-5 days |
| Same, a million times slower | 287 / 285 / 283 mi | 1.2 yr / 288 / 284 mi | 4 months or more |
| *Rock granted,* threshold 270 kW/m2, roughness 0.03-0.05 | 189-281 mi | 220-281 mi | 1-14 days |
| *Rock granted,* threshold 930 or 1,720 | 1.8 yr / 289 / 285 mi | 1.3 yr / 1.3 yr / 287 mi | never wears |
| Same, 930, with friction along a 13 km slot | 1.8-1.9 yr / 1.8-1.9 yr / 288 mi-1.8 yr | 1.3-1.4 yr / 1.3-1.4 yr / 290 mi-1.3 yr | never wears |

With only the 155,000 km3 that 8.22 used, no rock-walled case finishes.

**2. Real flood outlets.** Width as a multiple of (flow)^0.5:

| Outlet | Multiple |
|---|---:|
| **Needed: 100-200 m at 3.2-6.4 million m3/s** | **0.06-0.08** |
| Wallula Gap, basalt, 1.6-2 km at 7.5-15 million m3/s | 0.4-0.7 |
| Red Rock Pass (Bonneville), about 700 m, our estimate from 1.1 million m3/s at critical flow, 95 m deep | 0.7 |
| Canyon Lake Gorge | 1.4 |

At even 0.1 the cut stops at 237 miles (280 with lakes); at 0.4, 141 (156). *For the idea:* Wallula shows that hard rock can hold a great flood to a fairly narrow gap. *Against:* it is still about 5 times too wide, and floods are thought to have enlarged it. Wallula figures are from search summaries.

**3. Rock, with the width typed in and held**

| Helpful inputs | No lakes: 50 / 100 / 200 m | 20 lakes |
|---|---|---|
| All three | 1.8 yr / 289 / 285 mi | 1.3 yr / 1.3 yr / 287 mi |
| Grinding only | 3.1 yr / 288 / 237 mi | 1.9 yr / 290 / 286 mi |
| Any one or two without grinding | 147-208 mi | 167-236 mi |
| None (middle rock) | 141-143 mi | 159-163 mi |

**4. Bad cases, width typed in: 0 of 4 finish,** at any width, with or without lakes (miles, no lakes / lakes): half pace 182-206 / 207-225; 85 m/day 67-81 / 69-83; 74 slow basement miles 284-289 / 284-290 with a ledge left; no limestone falls 238-281 / 278-286.

**5. Stretch goal, only if the outlet were held at 50-200 m, no lakes:** 1.0 year at 3,250 m, 0.6-0.7 at 3,500 m. Plugs about 1,500 and 1,750 m tall.

**Verdicts by the rules**

| Test | Verdict |
|---|---|
| Outlet, walls as the terrain has them | **Fail** |
| Outlet, rock walls granted | **Weakened,** and only with the lakes (which do not fit) or slot friction |
| Rock | **Weakened:** grinding alone does it, but only at 50 m |

**What would have to be true:** rock walls standing to 3,000 m on both sides, hard enough that some 480 kW/m2 on them wears nothing, in a slot 50-100 m wide and over 700 m deep.

**Notes**
- The wear factors below 1/10,000 were added after the first results.
- Several "289-290 mile" cases miss by a mile or less. Treat them as borderline. Half the time step gives the same answers.
- A bug in the first version let an empty pool keep flowing. It turned about 25 near-misses into finishes. Fixed; everything was run again. The 8.22 runs do not have this fault: they still held water when they finished.
- With the old settings the new model gives 8.22's figures back: 5.5 and 3.2 years at 100 m, 211 miles and 2.6 years at 200 m, 4.4 years in the full model.
- The width is capped at 5 km, which is kind to the scenario.
