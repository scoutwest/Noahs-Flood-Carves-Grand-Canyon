# Rising basin test: could the land push the water out slowly?

A test of one possible answer to blocker 1 in the one model, approved by Ray 2026-12-26. **Not a new version.** Code: `python -m model.rising_basin`.

## The idea
The reservoir's floor starts lower than today and rises over a few years, while the Kaibab outlet and the route to the cliffs stay put. The rising floor pushes the water out. The speed of the rise then sets the flow, however wide the outlet washes open.

## Rules, fixed before running
Loose outlet walls throughout. The pool starts 20 m above the 2,293 m crest, and the outlet starts already washed open to 5 km, the river's own cap. The basin ends at today's height. The rise is even unless stated. The standard rise is 707 m, which holds the same water as a pool at 3,000 m today.

| Verdict | Needs |
|---|---|
| **Works if the rise is granted** | Helpful rock (5 percent grinding) finishes both canyons within 4 years, for rises lasting anywhere across a factor of 2 in time |
| **Sturdy** | Also finishes at 1.8 and 2.4 percent grinding with 0.3 m blocks (10 or 20 percent mud), and when the rise is uneven |
| **Fail** | Helpful rock finishes at no duration, or at one only |

Whatever the result, **blocker 1 is not solved unless there is evidence for the rise.** Its speed is hundreds of metres a year. The fastest documented rate in our notes is 34 mm a year, so it is **OUT-OF-RANGE**.

**Setup changed once, before any usable result.** The first try started with a 100 m outlet under 10 m of water. That is too little flow to cut, so all runs stopped on day one. The verdict rules were not changed.

## Result: works if the rise is granted. Not quite sturdy

This is the first idea that finishes with loose walls washed open to 5 km and no small dams. Results: `data/dem/rising_basin.json`.

**Years to finish, or miles cut of 290.** Even rise of 707 m, helpful rock.

| Rise lasts | Clear water | 10% mud | 20% mud |
|---|---:|---:|---:|
| 1 year | 247 mi | 284 mi | 0.6 yr |
| 2 years | 284 mi | 1.1 yr | 0.8 yr |
| 3 years | 290, just short | 1.2 yr | 0.9 yr |
| 4 years | 2.1 yr | 1.4 yr | 1.0 yr |
| 6 years | not run | 1.6 yr | 1.1 yr |
| 10 years | not run | 1.9 yr | 1.2 yr |
| 30 years | not run | 2.4 yr | 1.4 yr |

**Other rock**

| Rock | Mud | 2 years | 3 years | 4 years | 6 years | 10 years | 30 years |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.3 m blocks, 1.8% | 10% | 279 mi | 286 mi | just short | 3.4 yr | - | - |
| | 20% | 1.2 yr | 1.5 yr | - | - | - | - |
| 0.3 m blocks, 2.4% | 10% | 286 mi | 1.8 yr | - | 2.6 yr | 3.3 yr | 5.8 yr |
| | 20% | 1.0 yr | 1.2 yr | - | 1.7 yr | 2.0 yr | 2.7 yr |
| 0.3 m blocks, slowed by mud, 1.3% | 10% | 223 mi | 239 mi | 278 mi | - | - | - |
| 0.3 m blocks, slowed by mud, 0.8% | 20% | 225 mi | 241 mi | 278 mi | - | - | - |
| Ordinary, 2% | 10% | 216 mi | 226 mi | - | - | - | - |
| | 20% | 287 mi | 2.0 yr | - | - | - | - |
| Ordinary, 4% | 10% | 288 mi | 1.8 yr | - | - | - | - |
| | 20% | 1.0 yr | 1.2 yr | - | - | - | - |

**Verdicts by the rules**
- **Works if the rise is granted: yes, with mud.** It finishes over a factor of 2 in time at 10 and at 20 percent. In clear water it finishes at one duration only.
- **Sturdy: not quite.** At 20 percent mud both measured gravel rates pass. Uneven rises (10 percent mud) pass 5 of 6: a 2-year rise that is fastest at the start stops at 289 miles. Slow-then-fast rises and 12 sudden jerks all finish.

**What does the work? Control: no rise during the cutting, basin simply 707 m lower**

| Rock | Clear | 10% mud | 20% mud |
|---|---:|---:|---:|
| Helpful, 5% | 75 mi | 3.3 yr | 1.6 yr |
| 0.3 m blocks, 2.4% | 52 mi | 72 mi | 223 mi |
| Ordinary, 2% | 25 mi | 42 mi | 61 mi |

- **Two things help, not one.** Most of the water starts below the outlet's floor, so it can leave only as the floor is cut or the basin rises. The rise then keeps the flow going while the floor is being cut.
- **The rise is needed** except with the kindest rock and mud together.
- **It need not finish during the cutting.** Runs end with much of the rise still to come. A 30-year rise, 24 m a year, still works with 20 percent mud. That is about ten times slower than first thought.
- **Smaller rises fail** at 10 percent mud over 2 years: 238 miles with 300 m, 283 with 500 m.

**Other blockers**
- **Blocker 2 (the dams): helped only if the rim stays put and just the floor rises.** The tallest dam is then about 550 m along 640 km of rim, instead of 1,250 m along 2,080 km. That is within the tallest natural dam known, about 600 m. The floor must then rise about 830 m to move the same water. The runs moved the whole basin evenly, so this case was not run by itself.
- **If the rim rises too, the dams are as tall as before.**
- **Blocker 3:** eased, not solved. Ordinary 2 percent grinding finishes once, with 20 percent mud and a 3-year rise.
- **Blockers 4 and 5:** not helped. Half pace, 85 m/day and slow basement all fail. No limestone falls passes.

**What it asks for**
- **The rise itself.** 24-700 m a year, against a fastest documented 34 mm a year. **OUT-OF-RANGE** by at least about 700 times.
- **The Kaibab must stay behind** while land beside it rises. A sharp bend or fault along its east side would be needed. The East Kaibab Monocline is there, but it steps **down** to the east by today's shape, so the basin would have had to start lower still.
- **Evidence** for a basin 700 m or more lower while the canyon was being cut. None has been looked for yet.

**Checks and limits**
- Half the time step gives the same verdicts (10 percent mud, 2 and 3 years; 1.8 percent with 20 percent mud, 3 years).
- Flow peaks at about 60-110 million m3/s when the main fall breaks through the crest, several times Missoula.
- The basin rises as one block. Real uplift would tilt and bend.

## Could the reservoir's own weight supply the rise? (2026-12-26)

**Ray's decision, 2026-12-26:** rapid uplift after the Flood belongs in the model. Plates and geological zones were still moving after the Flood.

**The idea.** Land sinks under a heavy lake and springs back when the water leaves. The pool averages 966 m deep, so full balance is about 300 m of sinking in clear water, 345 m with 10 percent mud and 400 m with 20 percent.

**Rule, fixed before running.** Loose walls, no other uplift. The basin rises in step with the water lost, after a lag. **Enough by itself:** helpful rock finishes within 4 years at the full sinking for its mud, at lags across a factor of 3. **Part of the answer:** it finishes only at one lag, or only with extra uplift added. Half the sinking is also run, because the Kaibab would sink partway too.

**Result: enough by itself only at 20 percent mud and full sinking. More likely part of the answer.** Run: `python -m model.rising_basin rebound`.

| Rebound only, helpful rock | Lag 0.3 yr | 1 yr | 3 yr | 10 yr |
|---|---:|---:|---:|---:|
| 20% mud, full 400 m | 283 mi | 1.4 yr | 1.7 yr | 1.9 yr |
| 20% mud, half (200 m) | 279 mi | 282 mi | 285 mi | 288 mi |
| 10% mud, full 345 m | 279 mi | 284 mi | 290, just short | 3.9 yr |
| 10% mud, half (172 m) | 205 mi | 229 mi | 281 mi | 84 mi |

| Half rebound (200 m, 3-year lag) + other uplift over 10 years, 20% mud | Helpful rock | 0.3 m blocks, 2.4% |
|---|---:|---:|
| + 200 m (20 m a year) | 1.7 yr | 3.0 yr |
| + 350 m | 1.4 yr | 2.4 yr |
| + 500 m | 1.3 yr | 2.0 yr |

- **Half is the fairer case.** The Kaibab is at the pool's edge and would sink partway too. Half is a guess, not worked out.
- **So about 200 m of other uplift is still needed,** instead of 700 m.
- **It has a real example.** Lake Bonneville's shorelines are bowed up by about 75 m since the water left.
- **Speed is the gap.** Bonneville studies give a mantle stickiness of about 1e19 to 1.2e20 Pa s. For a pool this wide that is a lag of roughly 95 to 1,100 years. A 10-year lag needs about 1e18, some 10 times softer than the softest of those; 3 years needs about 30 times softer. **OUT-OF-RANGE**, but by far less than the 700 times of plain uplift. A mantle still hot and weak from fast plate movement might supply it; that is not shown.
- **An open problem.** The basin must sink before it can rebound. With a 10-year lag, the pool would have to stand about that long before the cutting starts.
- Only about 35-60 m comes back at once, without any flow in the mantle.

## Evidence checked for the uplift (2026-12-26)

| Evidence | What it shows | Use here |
|---|---|---|
| **Paleomagnetic discordance** (Ray) | The Colorado Plateau is turned clockwise against the rest of North America: about 5 degrees (Bryan & Gordon), or 13.5 +/- 3.5 (Kent & Witte 1993) | **Supports plate-driven movement of the plateau as a block. Does not show the rise.** It records turning and north-south shift, not height. The Kaibab is on the same block, so it would have turned with the basin |
| **East Kaibab Monocline** | The Kaibab side stands up to about 3,500 feet (1,070 m) higher (USGS Bulletin 1081-D) | **Mixed.** The two sides did move separately. But the basin side went **down**, or the Kaibab up. The idea needs the opposite, at least in part, afterwards |
| **Creationist plate model** (Petersen & Baumgardner 2023) | Says the plateau rose to several km right after the inland sea formed | **Supports fast uplift in general,** not a basin rising against the Kaibab. **Search summary only** |
| **Lake Bonneville rebound** | A lake basin did rise when its water left | **The best real example** of the mechanism |

**What would count as real evidence:** old lake beds or shorelines inside the basin that are bowed up in the middle or tilted away from the Kaibab. The Bidahochi and Uinta Basin lake beds are the first places to look.

Sources: Kent & Witte 1993, https://www.ldeo.columbia.edu/~polsen/cpcp/kent_witte_93.pdf (abstract read); Bryan & Gordon, https://www.osti.gov/biblio/5980840 (search summary); USGS Bulletin 1081-D, https://pubs.usgs.gov/bul/1081d/report.pdf (key passages read); Bills & May 1987, https://ui.adsabs.harvard.edu/abs/1987JGR....9211493B/abstract , and 2017 EGU abstract, https://meetingorganizer.copernicus.org/EGU2017/EGU2017-13459-1.pdf (search summaries); Petersen & Baumgardner 2023, https://digitalcommons.cedarville.edu/icc_proceedings/vol9/iss1/33 (search summary).
