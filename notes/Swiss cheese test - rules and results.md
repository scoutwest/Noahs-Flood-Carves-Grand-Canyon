# Swiss cheese: is a 100 m hole deep enough? (Ray's challenge, 2026-12-30)

Blocker 5. A test of the one model, not a new version.

## Rules, fixed before running
**Ray's point.** Holes need not go right through the ledge. A top 100 m full of holes is weak, other forces strip it, and drilling can start again below.

**What was unfair before.** The [drilling speed search](<Drilling speed search - Kariba and Ricobayo.md>) stopped every hole for good at 100 m below the ledge's *first* top.

**How it is put in** (`model/swiss_cheese.py`). The ledge is cut in benches at most 100 m high. The top bench is drilled as soon as the main fall has passed; each lower bench only once the bench above has been stripped there. Every bench moves at the base pace times the weakening. This is a simple timing sum using the model's own flow history, so it must first reproduce the full model's earlier results to within 0.01-0.02.

**Cases.** 10 and 20 percent mud, even 3-year release (granted), 4 years at most. Drilling 0.24 m a day (Ricobayo, a season) and 2 (Ricobayo, 10 days). Holes take up a fifth of the rock. Weakening: 1.95 times as before, and a second value from published tests of rock with holes, if found.

| Blocker 5 | Needs |
|---|---|
| **Weakened** | Finishes from a base pace of 0.04 at 0.24 m a day, at both 10 and 20 percent mud, with either weakening, provided that weakening is measured or no stronger than measured |
| **Eased further** | The same at 2 m a day, or at 20 percent mud only |
| **No change** | Otherwise |

## Result
*Added the same day: the energy to drill so many holes at once was not counted here. At 2 m a day it is available only if the basement breaks about as easily as Canyon Lake's limestone. See the [scour formula test](<Scour formula test - rules and results.md>).*

**Ray is right: 100 m is deep enough.** Depth is no longer the obstacle. **By the rule blocker 5 does not change label, but it misses "eased further" by a hair.** What is left open is how many holes there were, and whether fast drilling lasted.

**Holes weaken rock far more than we assumed.** Lab blocks of rock-like plaster with holes through them (UNLV for Yucca Mountain, report TR-07-001, tables 7-1 and 7-2):

| Share of rock taken by holes | Strength, MPa | Strength left |
|---:|---:|---:|
| 0 | 55 | 100% |
| 7% | 22.3 | 41% |
| 13% | 15.1 | 27% |
| 19% | 9.9 | 18% |

We had assumed 64 percent left at 20 percent holes.

**From strength to pace.** The retreat equation fitted at Tuttle Creek (Mathews et al. 1998) has pace rising as strength to the power -0.57. With 20 percent holes that makes the ledge cut about 3.1 times faster, against 1.95 before.

**Slowest base pace that finishes, 100 m benches** (our estimate of the ledge's pace is 0.04-0.08)

| Holes, share of the rock | 2 m/day, 10% mud | 2 m/day, 20% mud | 0.24 m/day, 10% mud | 0.24 m/day, 20% mud |
|---|---:|---:|---:|---:|
| None | 0.12 | 0.09 | 0.12 | 0.09 |
| 6% | about 0.085 | about 0.07 | about 0.11 | about 0.09 |
| 13% | about 0.055 | about 0.045 | about 0.11 | about 0.075 |
| **20%** | **about 0.045** | **about 0.035** | about 0.095 | about 0.07 |

*How these were made:* full-model runs with no depth limit (`python -m model.holes_mud strength`), plus the small penalty for 100 m benches from the timing sum (`model/swiss_cheese.py`). The sum alone runs 0.01-0.02 too kind, inside the margin allowed beforehand, so its own figures are not used directly. Benches 50 m high cost another 0.005-0.015.

**By the rule:** weakened needs 0.04 at 0.24 m a day: not met. Eased further needs 0.04 at 2 m a day with both mud shares: met with 20 percent mud, missed with 10 percent (0.045).

**How many holes is that?** Across the whole ledge, 74 miles by 450 m:

| Hole width | 6% of the rock | 13% | 20% |
|---|---:|---:|---:|
| 25 m (Canyon Lake) | 6,500 | 14,200 | 21,800 |
| 50 m | 1,600 | 3,500 | 5,500 |
| 90 m (about Ricobayo's pit) | **500** | 1,100 | 1,700 |

**So hundreds of holes are enough to matter only if they were as big as Ricobayo's.** Five hundred of them bring the need to 0.07-0.085, near the top of our estimate.

**Limits**
- Two metres a day was measured for 10 days. Here it must go on for months.
- Lab blocks a few inches across, in sound plaster, stand in for a ledge 160 m high. The Tuttle Creek equation comes from one site, and there the rock term covers more than strength.
- All benches are taken to move at once, each at full pace. Favourable.
- Possible double counting with Ricobayo stands, as noted in the drilling speed search.
- No holes of this kind are known today. That is not evidence against them: a cleared ledge takes its holes with it.

## What would weaken blocker 5 now
1. **Evidence for how many holes, and how big:** half-round alcoves or cut-open pits on the Granite Gorge walls, 25-90 m across.
2. **Fast drilling lasting months.** Our flow is far larger than Ricobayo's, so a published scour formula at our flow is the next test.

## Source
- University and Community College System of Nevada, TR-07-001, "Influence of Lithophysal Geometry on the Uniaxial Compression of Tuff-Like Rock" (OSTI 908818). **Summary and table 7-2 read.** https://www.osti.gov/servlets/purl/908818
