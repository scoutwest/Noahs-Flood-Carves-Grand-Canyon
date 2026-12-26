# Can a high rock sill let the water out slowly enough? Rules and results

## Rules (fixed 2026-12-25, before any run of `model/rock_sill.py`)

**The question.** If the Kaibab crest was once higher, most of the stored water stood below the outlet's rock floor. It could then leave only as fast as that floor was cut. Does that solve blocker 1?

**Already known when these were written:** narrow outlets fail with plug walls (8.23); today's Kaibab has no rock wall on its south side (8.24); in 8.24's granted runs, gaps 0.4-1.8 km wide finished when most of the water stood below the floor; a high rim with a self-cutting notch failed in an earlier model with middle rock (notebook 11AB). No run with a raised Kaibab crest had been made in the present model.

**What is granted, and so is not proved by any result here:** a Kaibab crest higher than today's 2,293 m, in solid rock, on both sides of the outlet; rim dams as high as the water; Flood water filling the basin.

**Setup**
- Crest at 2,293 m (today, as the control), 2,500, 2,700, 2,850, 3,000, 3,250 and 3,500 m. Water starts 50 m above the crest; 20 and 100 m also run.
- Two shapes of land west of the crest. *Wall*: today's land with a high rim at the Kaibab, sloping 1 in 20. *Ramp*: a straight slope from the crest to the Grand Wash Cliffs.
- No lakes, no rain, no small dams. Full basin. The added rock must be cut and carried like any other.
- **Outlet width.** The deciding runs keep it at least 0.4 x (flow)^0.5, the narrowest real flood outlet. Also run: 0.7 x, and rock walls starting at 100, 400 and 1,600 m at wall thresholds 270, 930 and 1,720 kW/m2.
- **Sill pace.** The sill rock is cut at 1/10, 1/4, 1/2, 1, 2 and 4 times our law, with the rest of the canyon unchanged.

**Rule 1: does the mechanism work?**

| | Rule |
|---|---|
| **Works** | Helpful rock, real outlet width (0.4 x), both canyons cut in 4 years or less, at crest heights spanning 300 m or more, on **both** land shapes, and with the sill at half, one and two times our law |
| **Partly** | The same in 5 years or less, or on one land shape only, or at only some of those three sill paces, or only with an outlet narrower than real ones |
| **Fails** | Anything else |

**Rule 2: is there evidence for the higher crest?**

| | Rule |
|---|---|
| **Supported** | Evidence outside this model that solid rock stood at least that high on the Kaibab when the water drained |
| **Open** | The rock was once there, but its strength, or whether it was still there, is unknown |
| **Against** | Evidence that it was absent, or too weak |

**Blocker 1:** *solved* only if Works and Supported. *Eased* if Works or Partly, and Open. *Not helped* otherwise.

**Rule 3: the other blockers.** At the lowest crest that finishes in 4 years with real width: half pace; never faster than 85 m/day; all 74 basement miles at 0.05; no falls in the limestone; middle rock; grinding only. If that crest fails a case, the higher crests are tried and the lowest that finishes is reported. A blocker is *eased* only if its case finishes in 4 years or less. The tallest rim dam needed is reported with every result.

**Checks.** With the new parts turned off, an earlier 8.23 run must come back identical. Water used never exceeds water stored. Deciding runs are repeated at half the step. The width charged for the added rock is changed from 5 km to 1 km.

---

## Results (2026-12-25)

**Verdict: the mechanism FAILS by Rule 1. The higher crest is Open, leaning against, by Rule 2. Blocker 1: not helped.** No run in the deciding set finishes.

Code: `model/rock_sill.py`. Results: `data/dem/rock_sill_*.json`. 283 runs. A distance means the cut stopped there; the full job is 290 miles.

**1. Deciding runs: helpful rock, real outlet width (0.4 x), water 50 m above the crest**

| Crest, m | Wall, sill at 1/2 / 1 / 2 x law | Ramp, sill at 1/2 / 1 / 2 x law |
|---:|---|---|
| 2,293 (today) | - / 71 / - mi | - / 78 / - mi |
| 2,500 | 102 / 97 / 93 | 159 / 143 / 137 |
| 2,700 | 141 / 130 / 134 | 188 / 163 / 147 |
| 2,850 | 154 / 145 / 135 | 211 / 182 / 153 |
| 3,000 | 161 / 141 / 139 | 230 / 190 / 156 |
| 3,250 | 166 / 147 / 144 | 276 / 204 / 150 |
| 3,500 | 172 / 163 / 154 | 279 / 206 / 152 |

**Why.** The sill does not hold the water back. At our law's pace it is cut hundreds of metres in months, the flow grows, and the growing flow cuts it faster. Peaks reach 12-397 million m3/s. Most of the water is gone before the main fall arrives. Starting 20 or 100 m above the crest changes little.

**2. Other outlets, helpful rock, sill at our law**
- 0.7 x (flow)^0.5: 82-212 miles.
- Rock walls 100 m apart: finishes in 1.0 year in one setting only (wall, crest 3,250 m, thresholds 930 and 1,720). Several others stop at 285-290 miles. Width is 0.01-0.03 x (flow)^0.5, far narrower than any real outlet.
- Rock walls 400 m: 206-282 miles. 1,600 m: 157-229 miles.

**3. Middle rock:** 16-142 miles.

**4. Other blockers (Rule 3): none eased.** No crest finishes the base case with real width, so all were run at every crest. Half pace 63-170 miles; 85 m/day 40-170; 74 slow basement miles 88-192; no limestone falls 91-182; grinding only 82-189.

**5. A much slower sill (1/4 and 1/10 of our law, helpful rock).** These paces were in the rules' run list but not in Rule 1, so they do not change the verdict.

| Crest, m | Ramp, 1/4 | Ramp, 1/10 | Wall, 1/4 | Wall, 1/10 |
|---:|---|---|---|---|
| 2,500 | 191 mi | 284 mi | 114 mi | 132 mi |
| 2,700 | 279 mi | 4.2 yr (290 mi at half step) | 147 mi | 161 mi |
| 2,850 | 279 mi | 3.6 yr | 175 mi | 183 mi |
| 3,000 | 281 mi | 3.2 yr | 188 mi | 200 mi |
| 3,250 | 1.1 yr | 2.7 yr | 197 mi | 276 mi |
| 3,500 | 0.9 yr | 2.3 yr | 203 mi | 275 mi |

*Added after these results, 1/10 on the ramp, crests 3,000 / 3,500 m:* no limestone falls 3.8 / 2.5 yr; grinding only 4.3 / 2.7 yr; half pace 285 mi / 7.1 yr; middle rock 135 / 223 mi; 85 m/day 135 / 165 mi; 74 slow basement miles, wall cut but 55 miles of ledge left.

**So a sill can meter the water, if** the crest stood at about 2,850 m or more, the land sloped evenly from it to the cliffs, and the sill rock was cut about ten times slower than the canyon's rock.

**6. Is there evidence for the higher crest? Open, leaning against.**
- *For:* rock did once lie on top. Red Butte still stands about 300-320 m above the plateau around it (notebook, G1), and Cedar Mountain is another remnant.
- *Against:* that much added to today's crest gives about 2,600 m, not 2,850 or more. The remnants are Moenkopi and Shinarump beds, and search summaries call the Moenkopi less resistant than the Kaibab. The test needs a sill ten times *harder* to cut. And whatever stood there has since been stripped from the whole Kaibab, which would need explaining.
- Search summaries only; the source reports were not read.

**7. Rim dams needed.** Tallest about 1,000 m with water at 2,750 m, about 1,200 at 2,900 and about 1,300 at 3,050 (estimated from the rim's lowest point, 1,715 m). Blocker 2 is no easier.

**Checks.** With the new parts off, three 8.23 runs come back identical. Water used never exceeds water stored. Half step moves the deciding runs by 2 miles or less. Charging the added rock 1 km wide in place of 5 changes nothing.

**Mistake found on the way.** In the first round every run starting 50 m above the crest stopped on day 0 with the basin full, because the canyon model quits when the river is too weak to break rock at the main fall. The pool and sill now carry on alone until the flow recovers. Everything was run again. The rules were not changed.
