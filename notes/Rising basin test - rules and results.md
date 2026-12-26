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
| **Paleomagnetic discordance** (Ray) | The Colorado Plateau is turned clockwise against the rest of North America: about 5 degrees (Bryan & Gordon), or 13.5 +/- 3.5 (Kent & Witte 1993) | **Supports plate-driven movement of the plateau as a block. Does not measure the rise,** though turning this far implies some (Ray; see "Can a block turn without rising?" below). The Kaibab is on the same block, so it would have turned with the basin |
| **East Kaibab Monocline** | The Kaibab side stands up to about 3,500 feet (1,070 m) higher (USGS Bulletin 1081-D) | **Mixed.** The two sides did move separately. But the basin side went **down**, or the Kaibab up. The idea needs the opposite, at least in part, afterwards |
| **Creationist plate model** (Petersen & Baumgardner 2023) | Says the plateau rose to several km right after the inland sea formed | **Supports fast uplift in general,** not a basin rising against the Kaibab. **Search summary only** |
| **Lake Bonneville rebound** | A lake basin did rise when its water left | **The best real example** of the mechanism |

**What would count as real evidence:** old lake beds or shorelines inside the basin that are bowed up in the middle or tilted away from the Kaibab. The Bidahochi and Uinta Basin lake beds are the first places to look.

Sources: Kent & Witte 1993, https://www.ldeo.columbia.edu/~polsen/cpcp/kent_witte_93.pdf (abstract read); Bryan & Gordon, https://www.osti.gov/biblio/5980840 (search summary); USGS Bulletin 1081-D, https://pubs.usgs.gov/bul/1081d/report.pdf (key passages read); Bills & May 1987, https://ui.adsabs.harvard.edu/abs/1987JGR....9211493B/abstract , and 2017 EGU abstract, https://meetingorganizer.copernicus.org/EGU2017/EGU2017-13459-1.pdf (search summaries); Petersen & Baumgardner 2023, https://digitalcommons.cedarville.edu/icc_proceedings/vol9/iss1/33 (search summary).

## Can a block turn without rising? (Ray, 2026-12-26)

**Ray is right in practice.** Rock magnetism does not measure height. But the plateau did not turn in empty space. It pushed into the land on its north and east sides, and squeezed crust thickens and rises.

**Hand estimate.** Turning point at 36 N, 105 W (Kent & Witte). The Uinta Mountains are 680 km from it. The squeeze is spread over 600 km of crust 40 km thick, which then floats higher (densities 2.8 and 3.3). Those spreads and thicknesses are assumed.

| Turn | Uinta side moves | Average uplift |
|---:|---:|---:|
| 2 degrees | 24 km | 240 m |
| 5 degrees | 59 km | 600 m |
| 13.5 degrees | 160 km | 1,600 m |

- **So the turn that was measured could supply uplift of the size needed.**
- **Limits.** Much of the squeeze went into narrow ranges such as the Uintas, not the basin evenly. Part of the turn opened the Rio Grande Rift, which stretches crust and lowers it. The Kaibab is on the same block, so this does not explain why it would stay behind.

## Are old lake beds tilted or bowed? Yes, one in the right direction (2026-12-26)

| Lake beds | What was measured | Reading |
|---|---|---|
| **Bidahochi clays, Hopi Buttes, just east of the Kaibab** (Hack 1942, surveyed heights) | Lake or swamp clays now slope **down to the south** by about 20 feet a mile (3.8 m/km) near White Cone. A water-laid ash bed slopes south 10 feet a mile, though its source lay to the south. Hack: "tilted to the south at least 10 feet per mile" (1.9 m/km) **after** the beds were laid | **Supports the idea.** The basin's inner, northern side rose compared with its southern edge |
| **Mahogany bed, an ancient lake bed across the Uinta Basin** (USGS, Mercier 2010) | Now stands from about 1,000 feet **below** sea level to over 8,000 feet above it, some 3 km of relief | **Mixed.** It proves lake beds there moved up and down by km. But the bed sags in the middle and rises to the south, so it is not a simple rise to the north |

**What the Bidahochi tilt would do if it reached across the whole basin** (hand estimate; a stiff tilt hinged at the Kaibab outlet):

| Tilt | Average rise of the basin over the Kaibab |
|---|---:|
| 1.9 m/km (Hack's least), up to the north through northeast | **430-610 m** |
| 3.8 m/km | 870-1,220 m |

**The rising basin test needs about 700 m, or about 200-350 m on top of a half rebound. So the measured tilt is the right size and the right direction.** This is the first field evidence for the rise.

**Why it is not yet proof**
- **The tilt was measured over a small area** around Hopi Buttes. Stretching it over 600 km or more is a big step, and the Uinta Basin does not fit a simple tilt.
- **It has no speed.** The tilt could be fast or slow.
- **Its timing against the canyon is not shown.** It must have happened while the canyon was being cut.
- **The dams.** Before a tilt like this, the northern rim gaps stood lower, so dams there would have to be taller, not shorter.

**Next:** (1) other lake or river beds between Hopi Buttes and the Uinta Basin, to see whether the tilt carries on. (2) Run the model with a tilt instead of an even rise, dams included.

Sources: Hack 1942, *GSA Bulletin* 53:335-372, https://www.geo.vu.nl/~smit/georeis_USA_2025/files/BUL53_2-0335.pdf (deformation section read); Mercier 2010, USGS DDS-69-BB ch. 6, https://pubs.usgs.gov/dds/dds-069/dds-069-bb/REPORTS/69_BB_CH_6.pdf (key passages and map legend read).

## Tilt instead of an even rise (rules fixed 2026-12-26, before running)

The basin tilts like a stiff board hinged at the Kaibab outlet (36.2 N, 111.95 W). It ends at today's heights. Before the tilt the far side stood lower, and land south of the hinge stood higher. Loose walls, pool 20 m above the crest, outlet already 5 km wide, as before. Code: `python -m model.tilted_basin`.

- **Tilts:** 1.9 m/km (Hack's least) and 3.8 m/km, up toward the north, north-northeast (22 degrees) and northeast. Only the north is measured.
- **Shorter reach:** the 1.9 m/km tilt carried only 200 or 400 km from the hinge and level beyond, because the Uinta Basin does not fit a simple tilt.
- **Check:** the new code with an even 707 m rise must repeat the earlier 1.1 years (2-year rise, 10 percent mud).

| Verdict | Needs |
|---|---|
| **The measured tilt is enough** | 1.9 m/km up to the north, helpful rock, finishes within 4 years for tilts lasting anywhere across a factor of 2 in time, at 10 percent mud |
| **Enough with help** | The same, but only with 20 percent mud or with half rebound added |
| **Fail** | Neither |
| **Blocker 2 made harder** | The tallest dam needed is over 1,249 m, today's figure |

### Result: the measured tilt is enough if it reached across the basin, but the dams get taller

Results: `data/dem/tilted_basin.json`. The check passed (1.1 years). Years to finish, or miles cut of 290. Tilt of 1.9 m/km up to the north.

| Tilt lasts | Helpful, clear | Helpful, 10% mud | Helpful, 20% mud | 0.3 m blocks at 2.4%, 20% mud |
|---|---:|---:|---:|---:|
| 2 years | 222 mi | 279 mi | 287 mi | 281 mi |
| 4 years | 281 mi | 288 mi | 1.4 yr | 289 mi |
| 6 years | - | 2.4 yr | - | - |
| 10 years | 289 mi | 2.7 yr | 1.8 yr | 3.2 yr |
| 15 years | - | 3.1 yr | - | - |
| 20 years | - | 3.4 yr | - | 4.4 yr |
| 30 years | 7.7 yr | 3.9 yr | 2.1 yr | - |

**Verdict by the rules: the measured tilt is enough,** at 10 percent mud, for tilts lasting 6 to 30 years. The 6, 15 and 20 year runs were added after the first results, to fill the gap between 4 and 30.

- **Slower is better.** Tilts of 2-4 years push the water out too fast at 10 percent mud.
- **It needs the tilt, not just the low start.** With 10 percent mud and no tilt during the cutting it stops at 83 miles. With 20 percent it finishes without the tilt, in 2.4 years.
- **Up toward the northeast works a little better** (10 percent mud, 4 years: 1.5 yr; 10 years: 2.0 yr). That direction is not measured.
- **With half rebound added** it finishes in every case run, 1.1-3.9 years, including 2.4 percent grinding at 10 percent mud.
- **Weak rock grinding still sinks it.** At 1.8 percent with 20 percent mud it takes 4.4 years or more, over the limit. Grinding slowed by mud (0.8 percent) stops at 175 miles. 2.4 percent at 10 percent mud stops at 288 miles, or takes 8 years.

**How far must the tilt reach?** 200 km is not enough (283-288 miles, 20 percent mud). 400 km is: 1.6-1.9 years at 20 percent mud, 3.0-3.8 at 10 percent (tilts of 10-20 years). Reach is counted north from the outlet's latitude, so 400 km ends near 39.8 N, about the southern Uinta Basin. **Hopi Buttes, where the tilt was measured, lies about 80 km south of that latitude.** So the whole stretch the model relies on is unmeasured.

**The dams** (rim tilts with the basin, pool at 2,313 m)

| Tilt | Tallest dam | Rim needing dams |
|---|---:|---:|
| Today's shape, water at 3,000 m | 1,249 m | 2,077 km |
| 1.9 m/km north, whole basin | **1,394 m** | 1,464 km |
| 1.9 m/km north, reaching 400 km | **991 m** | 1,235 km |
| 1.9 m/km northeast | 1,515 m | 1,950 km |
| 3.8 m/km north | 2,843 m | 1,985 km |
| 1.9 m/km north + half rebound, rim sinking too | 1,594 m | 1,884 km |
| 400 km reach + half rebound, rim sinking too | 1,191 m | 1,674 km |

- **Blocker 2 is made harder if the tilt crossed the whole basin.** The tallest gaps are at the far north, in Wyoming.
- **A tilt reaching about 400 km is the best case found:** it finishes, and its tallest dam is about 990 m, shorter than today's 1,249 m. That is still well over the tallest natural dam known, about 600 m. The 400 km figure was picked as a test case, not measured.
- **The 3.8 m/km tilt is ruled out in practice** by dams of 2,800 m.

**Limits.** The land south of the hinge starts higher and sinks: granted. The basin tilts stiffly, with a sharp bend at the level edge. A 10-30 year tilt is still 16-48 m a year on average, **OUT-OF-RANGE** by about 500-1,400 times. Half the time step gave the same verdicts (three cases). The speed, timing and reach of the real tilt are still not shown.

**Next:** find out how far north the tilt goes. Beds from Black Mesa north through the Chuska Mountains, San Juan River country and Canyonlands to the southern Uinta Basin would decide it.

## Does the tilt carry on north? The evidence found says no (2026-12-26)

The model needs beds that slope **down to the south** by about 1.9 m/km, from the outlet's latitude to about 400 km north.

| Beds, south to north | What is reported | Fits? |
|---|---|---|
| **Bidahochi, Hopi Buttes** (about 80 km south of the outlet's latitude) | Down to the south, 1.9-3.8 m/km (Hack 1942) | **Yes** |
| **Black Mesa** | Base of the Bidahochi slopes southwest about 19 m/km on its southeast edge. Hack does not say how much of that is later tilt | **Unclear** |
| **Chuska Sandstone, Chuska Mountains** (about the outlet's latitude) | "Flat-lying and undeformed" apart from landslides. Its base stands at 2,380-2,470 m, uneven because it fills old valleys, with a slight dip to the **northeast** (Cather et al. 2003; Lucas & Cather 2003). An older USGS report says the dip is southwest (Circular 308) | **No.** Mostly flat, and sources disagree on the small dip |
| **San Juan River country, Canyonlands** | No young beds with measured slopes found | **Gap** |
| **Green River lake beds, southern Uinta Basin** (about 350-400 km north) | Dip gently **north** (Cashion 1967) | **No.** Opposite way |
| **Bishop Conglomerate, eastern Uinta Mountains** (about 500 km north) | Tilted **north** about 28 m/km after it was laid (Hansen 1986) | **No.** Opposite way, though this is a local sag |

- **A stiff tilt to 400 km north is not supported.** The Hopi Buttes tilt looks local.
- **What is not ruled out:** the northern land rising as one level block, with the bend between Hopi Buttes and the Chuskas. Flat beds stay flat if they rise evenly. That is the even rise again, which needs about 700 m, or about 200 m on top of half rebound. Nothing found shows it.
- **Limits.** The Chuska, Green River and Bishop beds are older than the Bidahochi in the usual order, so later local movements could hide a tilt. Slopes at the Chuskas were read from text, not from the maps.

Sources: Cather et al. 2003, https://nmgs.nmt.edu/publications/guidebooks/downloads/54/54_p0397_p0412.pdf ; Lucas & Cather 2003, https://nmgs.nmt.edu/publications/guidebooks/downloads/54/54_p0389_p0395.pdf ; USGS Circular 308, https://pubs.usgs.gov/circ/1954/0308/report.pdf ; Cashion 1967, https://pubs.usgs.gov/pp/0548/report.pdf ; Hansen 1986, https://pubs.usgs.gov/pp/1356/report.pdf (key passages read in each).

## Is there a fault or bend that let the basin rise beside the Kaibab? None found (2026-12-26)

**What is needed:** an edge between the Kaibab outlet and the basin, with the **east** side moving up by about 700 m (about 200 m with half rebound), after the Bidahochi beds were laid.

| Fault or bend | What is reported | Fits? |
|---|---|---|
| **East Kaibab Monocline and Butte Fault** (right place) | **West** side up: about 300 m on the Butte Fault (Arizona Geological Survey), up to 1,070 m on the fold (USGS Bulletin 1081-D). Usual age is before the Bidahochi. No later movement found | **No.** Wrong way |
| **Eminence fault,** Marble Platform | Under 90 m of offset. Young movement "likely" but not shown (USGS 992) | **No.** Far too small |
| **Bright Angel fault** | About 60 m near the canyon (USGS 991) | **No.** Too small |
| **Central Kaibab faults** | Drop to the west. No movement of young deposits shown (USGS 993) | **No** |
| **West Kaibab faults** | Drop to the west, up to 350 m on the Big Springs fault and 165 m on the Muav (USGS 994) | **No.** The Kaibab is on the raised side, so the outlet would rise with the basin |
| **Between Hopi Buttes and the Chuskas** | Nothing found. Not a full search | **Gap** |

**The tilt looks even more local.** The USGS map of the Winslow area (SIM 3247, 35.0-35.5 N), just south of Hack's clearest tilt (35.5-35.75 N), says the Bidahochi beds there are "basically flat lying and have not been tectonically altered" except around small volcanoes. The two areas touch but do not overlap, so this does not disprove Hack. It does limit how far his tilt reaches south. This was in a report already downloaded when Hack's tilt was first recorded, and was missed.

**Verdict: the rising basin is no longer the lead for blocker 1.** It works in the model only if the rise is granted, and no edge was found that moved the right way. Rapid uplift stays in the model as Ray decided, but it does not solve blocker 1. **What would bring it back:** east-side-up movement beside the Kaibab, or lake beds bowed up in the basin's middle.

Sources: USGS fault reports 991-994, https://earthquake.usgs.gov/static/lfs/nshm/qfaults/Reports/992.pdf and /993.pdf, /994.pdf (key passages read), /991.pdf (search summary); Arizona Geological Survey, https://www.azgs.arizona.edu/photo/butte-fault-grand-canyon-arizona (search summary); USGS SIM 3247, https://pubs.usgs.gov/sim/3247/sim3247_pamphlet.pdf (passage read).
