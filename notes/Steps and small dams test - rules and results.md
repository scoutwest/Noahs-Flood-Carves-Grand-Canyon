# Steps plus small dams: does it still work on real ground? Rules and results

Ray approved this test on 2026-12-25. It follows a lead from the [many outlets test](<Many outlets test - rules and results.md>), found there after the results were seen.

## Rules (fixed 2026-12-25, before any run of `model/steps_dams.py`)

**The idea.** Plugs along the Kaibab's crest fail one after another, short ones first and the tallest last. Then 30 m small dams let go over a year, starting when the lowest plug is due.

**Already known when these were written:** with rock floors that do not wear, and steps all the way up to 3,000 m, 45 of 60 runs finish at spread 0.3 and 19 of 60 at spread 1. It needs 60-70 percent of the higher outlets' water. The Kaibab's rock crest tops out near 2,800 m. The ground behind the crest slopes 0.018 over 20 km (middle value), and 0.014 over 8 km against 0.015 for the rest of the rim. More runs on the number of outlets were under way and had not been read.

**What is made real this time**
1. **Floors wear.** Each higher outlet's floor is cut by its own flow, by the same law as the lowest: slope 0.018 over 20 km, limited by the boulders the flow can carry.
2. **Steps only where there is rock.** Floors are evenly spaced from 2,293 to 2,790 m. All plugs still reach 3,000 m, so the first to open has 210 m of water over it.
3. **The rest of the rim has plugs too.** 2,400 km of it lies below 3,000 m and above 2,000 m. In Rule 2 it follows the same clock.

**Setup.** Water at 3,000 m, helpful rock, loose walls, 5,490 km3 in the small dams. 10, 30 or 100 outlets. The lowest is due at 2 or 3 years. Spread 0, 0.1, 0.3, 1. New random draws, not used before: 10 at 0.1, 20 at 0.3 and 1.
**Granted:** the water leaving over the Kaibab reaches the canyon's line.

| Rule 1: mechanism, the rest of the rim holding | Both canyons cut in 4 years or less |
|---|---|
| **Works** | 16 of 20 draws at spread 1, for both opening times and two or more outlet counts |
| **Partly** | The same at spread 0.3 |
| **Weak** | 8 of 10 at spread 0.1, or only at spread 0 |
| **Fails** | None of these |

| Rule 2: the rest of the rim | |
|---|---|
| Test | 50 more plugs, at heights drawn from the measured rim, all their water lost. Each lasts k times as long as a Kaibab plug of the same height. Find the least k that finishes in 16 of 20 draws at spread 0.3 |
| **Yes** | Something measured gives the Kaibab plugs a life shorter by k |
| **Open** | A reason exists but has no number |
| **No** | No reason found |

**Blocker 1:** *solved* if Works and Yes. *Eased* if Works or Partly, and Rule 2 is Yes or Open. *Not helped* otherwise.

**Which part matters?** Each of the changes is also run alone. Slopes 0.005 and 0.05 and a 5 km flank are run too.
**Bad cases,** 30 outlets, 3 years, spread 0: as before. **Checks:** with the changes off, an earlier run comes back identical; water adds up; deciding runs at spread 0.3 with 30 outlets repeated at half step.

---

## Results (2026-12-25)

**Verdict: Rule 1 FAILS. Rule 2 No. Blocker 1: not helped.** None of the 306 deciding runs finishes. The lead from the many outlets test does not survive floors that wear.

Code: `model/steps_dams.py`. Results: `data/dem/steps_dams_*.json`. About 740 runs.

**1. Deciding runs** (miles of 290: lowest / middle / highest, both opening times)

| Outlets | Spread 0.1 | Spread 0.3 | Spread 1 |
|---|---|---|---|
| 10 | 115 / 118 / 118 | 113 / 118 / 118 | 104 / 114-115 / 118 |
| 30 | 98 / 118 / 118 | 114 / 117 / 118 | 101 / 114 / 118 |
| 100 | 92 / 118 / 118 | 94 / 117 / 118 | 92 / 114 / 118 |

**Why.** The first outlet to open has 210 m of water over it. Its floor is cut down, the flow grows, and it drains nearly the whole pool by itself (peak about 270 million m3/s). The later steps never get a turn. This is worse than the single outlet's 141 miles, and the number of outlets makes no difference.

**2. Which change does it?** (30 outlets, 6 runs for each opening time)

| Change | Finish in 4 years |
|---|---|
| Neither (as in the earlier test) | 11 of 12 |
| Steps only up to 2,790 m | 10 of 12 |
| **Floors wear** | **0 of 12**, 124-125 miles |
| Both, slope 0.005 / 0.05 / flank 5 km | 0 of 12 each; 147-196 / 104-106 / 113-117 miles |

**3. How slowly would the floors have to wear?** Added after the first results.

| Floor wear, as a share of our law | Finish in 4 years, spread 0.3 |
|---|---|
| 0.3 | 0 of 20 |
| **0.1** | **20 of 20**, in 2.3-3.2 years |
| 0.03 / 0.01 / 0.003 | 12 / 14 / 14 of 20 |

So the Kaibab's crest must be cut **about ten times slower than the canyon's rock.** The rock sill test ended at the same figure (8.25). Nothing found supports it. Slow wear at 0.1 beats no wear because it lets each outlet drain its share more fully before the next opens (my reading, not tested).

**4. The rest of the rim.** With wearing floors nothing finishes at any k, so k was measured with floors that do not wear, which is kinder than the rule.

| Other plugs last k times as long | 1 | 1.5 | 2 | 3 | 5 |
|---|---|---|---|---|---|
| Finish in 4 years, of 40 | 0 | 15 | 23 | 26 | 26 |

The rule's 16 of 20 is never reached. Most of the gain comes by k = 2. No reason was found for even that: the ground behind the Kaibab's crest is no steeper than elsewhere.

**5. Bad cases:** all fail, at 46-142 miles. 100 m small dams reach 142.

**Checks.** With the changes off, the earlier 2.53 and 3.07 years come back. Water adds up in every run. Half step moves the 40 deciding runs at spread 0.3 (30 outlets) by 1 mile at most.

**What would bring it back:** evidence that the Kaibab's crest resisted cutting about ten times better than the canyon's rock, **and** a reason why plugs elsewhere lasted at least twice as long.
