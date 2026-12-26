# Can many outlets do what one cannot? Rules and results

Ray's question: could many small outlets have shared the work? Two forms are tested.
- **Idea 3, steps:** outlets that open one after another, each lower than the last, so the water leaves slowly.
- **Idea 2, side entrances:** water leaving by another gap reaches the canyon partway down.

## Rules (fixed 2026-12-25, before any run of `model/many_outlets.py`)

**Already known when these were written:** one outlet with plug walls stops at 141 of 290 miles (8.23). 1,000 outlets all open at once would have to be about 26 cm wide each. With the canyon filled, only 3-12 percent of the low rim drains into its route. The Kaibab crest climbs steadily north from about 2,294 m to 2,790 m. With the canyon filled, Telegraph Flat's water goes to the Virgin River side; on today's land it reaches the canyon near mile 82.

### Idea 3: steps

**Setup.** Water at 3,000 m, no rain, no lakes, helpful rock. N outlets with floors evenly spaced from 3,000 m down to the 2,293 m crest. Each starts closed by a plug reaching 3,000 m, opens 100 m wide, and its loose walls then wash back by 8.23's law, to 5 km at most. **Granted:** floors of rock that do not wear, all the water reaching the canyon, and every other plug on the rim holding. The lowest outlet is 8.23's outlet and is cut down as before.

**When they open**
- *On cue:* each opens only when the water has fallen nearly to the floor of the one above. The best case possible.
- *By the clock:* a plug's life is in proportion to its height, since water seeping through a plug with a base 4 times its height has farther to go. The lowest opens at 1, 2 or 3 years. Real plugs vary, so each life is multiplied by a random factor (spread 0, 0.1, 0.3 or 1 in natural-log units; 10 draws each).
- *Wrong order:* all at once, and tallest first.

| Rule 1: mechanism | |
|---|---|
| **Works** | By the clock, both canyons cut in 4 years or less in at least 8 of 10 draws at spread **1**, for two or more opening times and two or more values of N |
| **Partly** | The same at spread 0.3 |
| **Weak** | Only at spread 0.1 or less, or only on cue |
| **Fails** | None of these |

Why spread 1: known landslide dams last from days to a century, so real spread is at least that large.

| Rule 2: does the land provide it? | |
|---|---|
| **Yes** | If every rim plug follows the same clock, the share of the water that reaches the canyon is at least the least share that still finishes |
| **No** | It is less |

**Blocker 1:** *solved* only if Works and Yes. *Eased* if Works or Partly, even with No, but then only with the other plugs' holding named as a new grant. *Not helped* otherwise.

**Bad cases,** on the best setting that finishes at spread 0.3 (or 0 if none does): middle rock, half pace, 85 m/day, 74 slow basement miles, no limestone falls, grinding only.

### Idea 2: side entrances

| Part | Test | Pass |
|---|---|---|
| **A. Route** | Canyon filled above mile M and open below it, side canyons filled. Does Telegraph Flat's water reach the open part? | It does, for some M |
| **B. Main canyon** | Telegraph Flat (1,714 m) breaks at set times. While the main fall is below mile 82 its water is **granted** in full to the fall; after that it is lost to the fall | Turns a failed run into a finish. *Weak:* adds 20 miles or more |
| **C. Side canyon** | Can the water that leaves after the main cut is done carve Kanab Creek's canyon, and does the flow fit the canyon that is there? | Cut in the time the water lasts, **and** the flow's width is no more than twice the real canyon's |

**Checks.** With one outlet and no plug, 8.23's 141 miles must come back. Water used never exceeds water stored. Deciding runs are repeated at half the step.

---

## Results (2026-12-25)

**Verdicts by the rules**

| | Verdict |
|---|---|
| Idea 3, Rule 1, mechanism | **Fails, narrowly.** Nothing in the deciding set finishes, but steps on a clock usually reach 282-289 of 290 miles, against 141 for one outlet |
| Idea 3, Rule 2, land | **No** |
| Idea 2, A route / B main canyon / C side canyon | **Fails / Fails / Fails** |
| **Blocker 1** | **Not helped,** by the rules as fixed |

**But a combination not in the rules works: steps plus Ray's late small dams** (section 3). It was tried after seeing the results, so it is a lead, not a pass. It needs its own test with its own rules.

Code: `model/many_outlets.py`, `model/many_outlets_map.py`. Results: `data/dem/many_outlets_*.json`. About 620 canyon runs.

**1. Steps by the clock** (10 draws each; none finishes)

| Lowest opens at | Spread 0 | Spread 0.1, middle draw | Spread 0.3, middle draw | Spread 1, range |
|---|---|---|---|---|
| 1 year | 282 mi | 282 | 282 | 116-282 |
| 2 years | 282-283 | 282-283 | 282 | 129-282 |
| 3 years | 285-289 | 284-288 | 282-283 | 112-282 |

(Ranges cover 10, 30 and 100 outlets.) **Why it helps:** each step runs shallow and then goes dry, so the flow stays near 1-5 million m3/s while the fall works back to the Kaibab. **Why it stops:** once the lowest outlet opens, the rest leaves in weeks, just short of Lees Ferry.

**2. Other orders**
- *On cue:* 20-30 outlets finish, but in 5-17 years. 3-10 outlets stop at 187-289 miles. **300 or 1,000 outlets: 0 miles.** Each step is too shallow to break rock.
- *All at once:* 67-125 miles, worse than one outlet, and worse the more there are.
- *Tallest first:* 138-141 miles.
- *Extra opening times, 1.5-5 years:* 282-290 miles; one of 15 finishes (100 outlets, 5 years: 3.7 years).

**3. Added afterward: steps plus 30 m small dams** (5,490 km3 let go over a year, starting when the lowest step is due; 8.22)

| Spread | Finish in 4 years or less |
|---|---|
| 0 | 6 of 6, in 2.5-3.3 years |
| 0.1 | 57 of 60 |
| 0.3 | 45 of 60, in 2.3-4.0 years; at least 6 of 10 in every setting |
| 1 | 19 of 60 |

Loose walls throughout, nothing holding the width.

| Bad case, 30 outlets, spread 0 | Lowest opens at 2 yr | 3 yr |
|---|---|---|
| No limestone falls | 2.8 yr | 3.7 yr |
| Fast grinding only | stops within half a mile of the end | 4.0 yr |
| Outlet as wide as the river | 2.5 yr | 3.2 yr |
| Small dams a year late | 3.3 yr | 4.1 yr |
| Small dams 5 m tall, or let go from year 1 | 283 mi | 289 mi |
| Middle rock | 144 mi | 145 mi |
| Half pace | 184 mi | 201 mi |
| 85 m/day | 66 mi | 81 mi |
| 74 slow basement miles | ledge left | ledge left |

**4. What stands against it**
- **Most of the water would go elsewhere.** It needs 60-70 percent of the higher outlets' water. If every rim plug follows the same clock, the Kaibab has only 5-6 percent of the rim between 2,293 and 3,000 m. So the other plugs must outlast Kaibab plugs of the same height, with no reason known.
- **The route.** With the canyon filled, water from the Kaibab's crest does not enter the canyon's line until it is open to about mile 82. The single-outlet model carries the same assumption.
- **Floors that do not wear are granted.** Flow a few tens of metres deep is strong enough to cut them.
- **The spread must be small.** Plugs must keep time to within about 30 percent. Real natural dams vary far more.
- **Peak flow is 46-108 million m3/s,** 3-6 times Missoula, for a short time at the end.
- **Rim dams** of up to about 1,250 m are still needed.

**5. What stands for it**
- **The order has a physical reason.** Seeping water has farther to go through a taller, thicker plug, so short high plugs should fail first. This is a simple argument, not a tested law.
- **The Kaibab has the steps.** North of the outlet its crest climbs from about 2,294 m to about 2,790 m over some 70 km. Above that, the steps would have to be in plug.

**6. Idea 2, side entrances**
- **A.** Telegraph Flat's water never reaches the canyon, even with the main canyon fully open, unless Kanab Creek's canyon is already there. It goes to the Virgin River side.
- **B.** Granting that it does, it still never helps: opening it early takes 20-200 miles off the cut. The best case adds 1 mile. Water entering at mile 82 cannot cut anything upstream.
- **C.** In every run that finishes, the pool ends at 1,145 m, below Telegraph Flat's 1,714 m. No water is left to carve Kanab Creek's canyon (about 130-140 km3 of rock in its lower 31 km).

**Checks.** One outlet gives 8.23's 141 miles. Water adds up in every run. At half the step, the 20 spread-0.3 runs with 30 outlets and small dams give the same verdicts, within 0.01 year.

**Mistakes found on the way**
- In the first round the river cut the floor under the lowest plug while it was still closed, so every case turned into the single outlet (139-146 miles). Fixed, and all of it run again.
- Then the last outlet stayed 100 m wide after the main fall undermined it, which was too kind: 2 of 9 runs finished. It now widens. Kept as `many_outlets_frozen.json`.

**Added: how many outlets is best?** Steps plus 30 m small dams, spread 0.3, floors that do not wear. Runs finishing in 4 years, of 20:

| Outlets | 3 | 5 | 10 | 20 | 30 | 50 | 100 | 300 | 1,000 |
|---|---|---|---|---|---|---|---|---|---|
| Finish | 0 | 14 | 14 | 16 | 16 | 16 | 15 | 15 | 12 |

About 20-50, but anything from 5 to 300 is nearly as good; differences of a few runs are chance. Results: `many_outlets_count*.json`.

**Follow-up:** this lead was tested with floors that wear and **failed**: see [Steps and small dams test](<Steps and small dams test - rules and results.md>).
