# Would a second reservoir at Lees Ferry help? Rules and results

Ray's question (2026-12-26): could a second reservoir, with its outlet at Lees Ferry, add cutting and ease the blockers? Three forms were tested: one dam, many small dams, and a staircase of tall dams.

**Verdict: set aside, not disproved.** It moves blocker 1 (slow release) to Lees Ferry and does not solve it. It is not a new version of the model.

Code: `model/second_reservoir/`. Results: `data/dem/second_reservoir.json`.

## Why it does not work
1. **Same problem.** Its own dam washes open and the lake empties in days.
2. **Not extra water.** Lees Ferry is inside the main reservoir's basin. At 3,000 m, about three quarters of the water already stands above Lees Ferry. All runs take the second lake's water out of the main reservoir, unless marked "extra".
3. **It cannot bypass the Kaibab.** Until the cut reaches the Little Colorado, its water must leave through the Kaibab outlet.
4. **Bursts waste water.** The same water cuts far more when spread over years.

## Rules, fixed before each set of runs

| Test | Help | Weak |
|---|---|---|
| One dam | The loose-walled Kaibab outlet finishes, with the Lees Ferry dam emptying by itself | Only with a held Kaibab outlet, or an even release granted |
| Small dams | A failed case finishes with dams of 30 m or less | Only with 30-100 m dams |
| Staircase | The loose Kaibab outlet finishes within 4.5 years, every dam 600 m or less | Only with a held outlet, taller dams, or an even release |

Common setting: water at 3,000 m, no rain, no lakes on the route, helpful rock. "Held" widths are granted. The full cut is 290 miles.

## The land
Up to about 1,800 m the only low gap between the two lakes is at Lees Ferry. The basin's other way out, Telegraph Flat (1,715 m), is already plugged by the main reservoir's dams.

| Lake at | Water, km3 | Dam length, km | Tallest, m |
|---|---:|---:|---:|
| 1,715 m | 11,000 | 18 | 585 |
| 1,800 m | 16,500 | 22 | 670 |
| 1,950 m | 30,000 | 129 | 820 |
| 2,293 m | 83,000 | 655 | 1,163 |

The gap is about 3 km wide at 1,130 m and 9 km at 1,500 m, so its rock walls do not hold the flow back. An even 2-year release must be about 1,000 times slower than the open gap for the 1,800 m lake.

## One dam

| Kaibab outlet | No second lake | Dam breaks | Even release, granted |
|---|---:|---:|---|
| Loose walls | 141 mi | 141-150 mi; 151-169 if the gap starts 100 m wide and washes open | 1,800-1,950 m over 2 years: 203-216 mi. **2,293 m over 4 years: finishes in 4.1 years** |
| Held at 400 m | 282 mi | 227-245 mi | 1,800 m over 2 years: finishes in 2.3 years |
| Held at 100 m | 289 mi | 230-277 mi | 1,800 m over 2 years: finishes in 2.0 years |

- **Extra water** not taken from the main reservoir does not rescue it either: a breaking dam stops at 168-226 miles with loose walls.
- **Other blockers,** Kaibab held at 100 m, 1,950 m lake, even release over 2 years: middle rock 143 to 162 miles, half pace 196 to 226, 85 m/day 77 to 151, no limestone falls 251 to 278. With 74 slow basement miles the wall is finished but a ledge is left.
- **Lower main reservoir,** same setting: 2,700 m finishes in 4.4 years and 2,510 m in 6.8.

## Many small dams inside the lake (the Lees Ferry dam breaks freely)
- **They do not slow the lake above them.** They only keep back their own share.
- **What they hold:** 300 dams of 30 m, 225-675 km3; 30 m dams over the whole floor of the 1,800 m lake, 1,100; over all the land above Lees Ferry, 4,300.
- **What is needed,** 1,800 m lake: about 3,700 km3 over 1.4 years with the Kaibab held at 100 m; between 4,300 and 8,000 with it held at 400 m; more than 70,000 with loose walls (2,293 m lake).
- **Least flow:** below about 81,500 m3/s the falls stop breaking rock, so each year of cutting takes at least 2,600 km3.

## Staircase of tall dams, failing from the bottom up
Sites: Lees Ferry, the San Juan junction, Hite, Cataract Canyon and near Moab. Five dams up to 600 m tall hold about 33,000 km3.

| Kaibab outlet | No second lake | 5 dams, every 3 months | 10 dams, every 2 months |
|---|---:|---:|---:|
| Held at 100 m | 289 mi | 276 mi | 279 mi |
| Held at 400 m | 282 mi | 266 mi | 274 mi |
| Loose walls | 141 mi | 186 mi | 188 mi |

- Each lake empties with an 11-day time constant, which is generous for gaps this wide.
- Dams up to 2,293 m, about 75,000 km3, stop at 178-187 miles with loose walls.
- **It finishes only if each lake drains slowly:** about 30 days with the outlet held at 100 m, 60 with it held at 400 m. With loose walls even 180 days stops at 277 miles.

## Checks and limits
- With no second lake, the runs match 8.22: 141, 282 and 289 miles.
- Half the time step confirms the 1,800 m (held at 400 m) and 2,293 m (4 years) finishes and the staircase's 266 miles. One case does not hold: 2,510 m over 3 years with loose walls finishes at the full step and stops just short at half.
- The 1,130 m starting ground level at Lees Ferry is the project's own estimate. Lake volumes at the staircase sites use a separate fill of today's canyons and come out about 10 percent lower.

## What would bring it back
Evidence that a natural dam or outlet at Lees Ferry could drain a lake over months or years. It would then be a helper for the last miles of Marble Canyon, if the Kaibab outlet is also held to about 400 m or less.
