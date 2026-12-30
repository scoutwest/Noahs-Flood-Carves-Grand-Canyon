# Would a muddy flow ease blocker 1? Rules and results

Ray's question (2026-12-26): could a high concentration of mud, flowing from the main reservoir to the outlet, hold back the flow while still cutting rock? This is a test of the one model, not a new version.

Code: `model/muddy.py`. Results: `data/dem/muddy.json`.

## Rules, fixed before running

Common setting: water at 3,000 m, no rain, no lakes on the route, helpful rock, full cut 290 miles. The mud share is by volume. Tested at 10, 20 and 40 percent; 40 stretches formulas made for clear water, so it cannot earn a "Help".

| Verdict | Needs |
|---|---|
| **Help** | The loose-walled outlet finishes within 4.5 years with 20 percent mud or less, with or without 30 m small dams (8.22) |
| **Weak** | Loose walls still fail, but an outlet held at 200 m or wider that fails in clear water finishes with 20 percent mud or less; or loose walls finish only at 40 percent |
| **Fail** | Neither |

- Anything that finishes is rerun at half the time step, and with the five bad cases: middle rock, half pace, 85 m/day, 74 slow basement miles, no limestone falls.
- A case where mud speeds the cutting but not the wear of the loose walls is run to show which effect matters. It is **granted** and cannot earn a verdict.
- Mud late: the mud lies below the outlet's starting floor (2,293 m) and comes out only once the pool has fallen to that level. It is judged by the same rules.

## How mud enters
The mud is fine, evenly mixed and carried freely, and does not damp the flow's turbulence. All of that is favourable.

| Part of the model | Change with mud |
|---|---|
| Flow through the outlet | None. Weight and inertia cancel |
| Boulders | Weigh less in mud, so more are carried: 1.4 times at 10 percent, 2.0 at 20, 3.6 at 40 (at one test slope) |
| Sand | More carried, from the canyon and from loose outlet walls |
| Breaking rock | Push and power rise with density: 1.17 times at 10 percent, 1.33 at 20 |

## Verdict: "Help" by the rule, but fragile. Blocker 1 is eased further, not solved

**Mud does not hold back the flow.** At the start the outlet flow is about 470 m deep and moves at about 68 m/s. To slow it 10 to 300 times, the mud would need a stickiness of about 400,000 to 50 million Pa s. That is lava, not mud. With loose walls half the water is still gone in about two weeks.

**Mud makes the water cut more.** That is the whole gain.

## Results: miles cut of 290, or years to finish

"Dams" are 30 m small dams, 5,490 km3, let go evenly over Years 2-4.

| Outlet | Clear water | Mud 10% | Mud 20% | Mud 40% |
|---|---:|---:|---:|---:|
| Loose walls | 141 mi | 168 mi | 220 mi | 251 mi |
| **Loose walls + dams** | 165 mi | 224 mi | **3.6 yr** | 2.7 yr |
| Held at 200 m | 285 mi | 0.9 yr | 0.6 yr | 0.4 yr |
| Held at 400 m | 282 mi | 286 mi | 0.6 yr | 0.3 yr |
| Held at 800 m | 227 mi | 279 mi | 285 mi | 0.3 yr |
| Held at 800 m + dams | 289 mi | 2.6 yr | 2.2 yr | 0.3 yr |
| Held at 1,600 m | 195 mi | 233 mi | 260 mi | 286 mi |
| Held at 1,600 m + dams | 222 mi | 3.6 yr | 2.7 yr | 2.1 yr |

## Why the loose-wall finish is fragile
The table gives the small dams' water as much mud as the reservoir's. That was not settled in the rules, and it decides the result.

| Loose walls, mud 20%, 30 m dams | Result |
|---|---|
| As in the table (half time step: 3.4 yr) | 3.6 yr |
| Mud 18 / 16 / 14 / 10 percent | 3.8 yr / stops just short / 278 / 224 mi |
| **Small dams hold clear water** | **250 mi** (40 percent mud: 3.8 yr) |
| **Dams let go over 1 year / 3 months, not 2 years** | **285 / 247 mi** |
| 15 m dams, over 1 year | 256 mi |
| Mud late | 3.7 yr; 230 mi if the dams hold clear water |

**The held outlets are sturdier.** With clear water in the dams, 10 percent mud finishes at 800 m (2.8 yr) and stops just short at 1,600 m. 20 percent finishes at both (2.4 and 3.2 yr). Clear water with dams managed 400 m (8.22).

## Bad cases

| Bad case | Loose, 20%, dams | Held 400 m, 20%, no dams | Held 200 m, dams, clear | Held 200 m, dams, 20% |
|---|---:|---:|---:|---:|
| Middle rock | 135 mi | 245 mi | 145 mi | **2.2 yr** |
| Half pace | 185 mi | 232 mi | 190 mi | 287 mi |
| 85 m/day | 55 mi | 69 mi | 69 mi | 86 mi |
| 74 slow basement miles | 258 mi | 289 mi | ledge left | ledge left |
| No limestone falls | 217 mi | **0.6 yr** | 275 mi | **0.7 yr** |

- **Blocker 3 (easily broken rock) is eased** if the outlet is held at 200 m: ordinary rock then finishes.
- **Blockers 4 and 5 are not solved.** The loose-wall case fails all five.
- **Blocker 2 is slightly worse.** Muddy water pushes on the dams 1.17 to 1.33 times as hard.

## What it asks for
- **Mud.** About 31,000 km3 of solid grains at 10 percent and 62,000 at 20. Spread over the basin, that is 85 m and 170 m of solid rock. Late mud needs about 18,000-22,000 km3, or 50-60 m. The Salton Trough and northern Gulf hold 220,000-340,000 km3, so there is room.
- **Mixing.** Mud settles in still water. Something must keep 10-20 percent in the flow for months, or years for the dams. **OUT-OF-RANGE:** flows this muddy are known for hours to days (notebook, 11E).
- **Grain size.** The mud must be fine. Sand would use up the flow's own carrying power.

## Checks and limits
- Clear water matches 8.22 and 8.23: 141, 285 and 282 miles.
- All eight cases rerun at half the time step give the same verdicts.
- Making loose walls wear as in clear water changes nothing: they reach the 5 km limit almost at once either way.
- The boulder and sand formulas were made for clear water. Real thick mud may carry less than they say. No gorge cut by muddy water has been checked against them.
- With loose walls the flow peaks at about 160-190 million m3/s, some 10 times Missoula, with or without mud.

## What would strengthen it
1. Evidence of how much mud stood in the reservoir and stayed mixed.
2. A real rock gorge cut by a muddy flood, to test the faster cutting.
3. A reason for the small dams to let go over two years, holding mud as thick as the reservoir's.

## Can blocker 3 (easily broken rock) become a concern?

**Rule, fixed before running.** Common setting as above, 20 percent mud, 30 m small dams holding clear water (the harder case).

| Outcome | Needs |
|---|---|
| **Concern** | Ordinary ("middle") rock finishes at every outlet where helpful rock does, up to 800 m wide. The kind of rock then no longer decides the result |
| **Stays a weakened blocker** | Ordinary rock finishes only at narrower outlets, or needs one or more helpful inputs |

**Result: it stays a weakened blocker.** Miles cut of 290, or years to finish, 20 percent mud:

| Rock | Held 200 m | Held 400 m | Held 800 m | Loose walls |
|---|---:|---:|---:|---:|
| Ordinary | 290, just short | 283 mi | 223 mi | 128 mi |
| Ordinary, small dams muddy too | 2.2 yr | 3.2 yr | 230 mi | 135 mi |
| Fast grinding only | 0.7 yr | 0.7 yr | 289 mi | 197 mi |
| Small blocks only | 2.4 yr | 286 mi | 222 mi | 127 mi |
| Few boulders only | 1.0 yr | 289 mi | 287 mi | 152 mi |
| All three | 0.6 yr | 0.6 yr | 2.4 yr | 250 mi |

Mud does ease it: in clear water ordinary rock stops at 145 miles even with the outlet held at 200 m. What would settle it: a measured grinding rate for metre-size limestone near 5 percent per km (main document, 8.10), with the outlet held at 400 m or less.

**Decision (Ray, 2026-12-26):** mud is now part of the one model. The overview's timeline was rerun with 10 percent (main document, 8.27).

## Is there a real rock gorge cut by a muddy flood? (searched 2026-12-26)

**One measured case in hard rock, but it only widened the gorge slightly. No case found of a muddy flood cutting a new gorge through hard rock.**

| Site | Rock? | Muddy? | Measured | Use to us |
|---|---|---|---|---|
| **Höllental gorge, Germany, 13 June 2020** (Stammberger et al. 2024) | Yes, hard limestone, 91 MPa | Yes, but sand, gravel and boulders, not fine mud. Concentration not given | Laser scans before and after. In 1 hour, 60,000 m3 took 3.4 mm off the walls on average, up to 1 m at one block. Bed not measured. A 20 m3 boulder moved 16 m | **Best match.** Supports the direction, not the pace |
| **Da'an River gorge, Taiwan, from 2004** (Cook et al. 2010) | Yes, but soft (0.5-25 MPa for the region) | Sediment-rich; concentration not found | 1 km long, up to 20 m deep; up to 10 m a year down, 100-200 m a year upstream | Shows a real gorge and fall in fast retreat. Cutting began when coarse gravel arrived; suspended load was "significantly less efficient" |
| **Toutle "Little Grand Canyon", 19 March 1982** | **No.** Loose debris | Yes, a mudflow | Up to about 43 m deep in a day | Analog for speed in loose material only (P8) |
| **Loowit and Step canyons, Mount St. Helens** | **Loowit: yes, lava.** Step: lava over loose layers | Mudflows did run through them | Rock walls confirmed. Depth cut by the flows is not (below) | Best lead for a new cut in rock, still unproven |
| **Hukou Falls, Yellow River** | Yes | Yes, among the muddiest large rivers | A fall backing up a rock gorge; no usable flood-by-flood rate found | Right shape. Its published long-term rate rests on dates excluded by P1 |

**Höllental against our model**
- **For the mud idea:** rock came off mostly by blocks breaking out, the way our model cuts, and boulders moved easily. The authors found more wall erosion in this one hour (3.4 mm) than in an average year of ordinary flows in another gorge (0.4 mm).
- **It broke rock far below our threshold.** The mean flow was about 17 m3/s in a gorge 2-11 m wide. By our measure that is about 15-80 kW/m2, against our 930. (Our estimate from their volume and time. The peak was higher and is not given.)
- **Against using it as proof:** millimetres in an hour is not a gorge. It does not test the 1.4-2 times faster cutting in 8.28.

**Loowit and Step canyons** (updated 2026-12-26 with the USGS geologic map, OFR 92-563 text and I-2463 map)
- **The claim.** Answers in Genesis: a mudflow on 19 May 1982 cut Loowit Canyon more than 100 feet deep through "hard basalt bedrock". A creationist visitor packet: both canyons were cut in the five months after the 1980 eruption, through 100 feet of solid rock. The two dates disagree.
- **Confirmed: Loowit Canyon has solid rock walls.** At Loowit Falls the map shows basalt and basaltic andesite lava (up to 60 m thick) over a dacite dome (115 m exposed). The base map is from 1986. The cliff at the falls is roughly 50 m or more (our reading of the contours by eye).
- **The rock is cracked, but much more finely than the canyon's limestone** (crack spacing looked up 2026-12-26, after Ray suggested "highly fractured" and "easily broken rock" are the same thing). Same kind of property, different size:

| Rock | Crack spacing | Source |
|---|---|---|
| Kaibab-Toroweap, Redwall and Muav, 19 outcrops | 15 at 0.3-1 m; 2 tighter (both Muav); 2 wider | Bursztyn 2015, Table 1C (spacing classes) |
| Redwall, western canyon, main crack sets | About 0.1-0.7 m where well developed; up to several meters where not | Roller 1987, 1989 |
| Mount St. Helens older domes | "typically shattered into sub-decimeter blocks": **under 0.1 m** | Reid et al. 2010, citing Hausback 2000 |
| Lava flows at Loowit Falls | **None found** | |

  - **For the model:** the canyon numbers fit our middle block size (0.65 m) best. The helpful 0.3 m is at the tight edge: possible in places, not typical. That input is not confirmed.
  - **For Loowit:** its dome rock is probably at least 3 times more finely broken than typical canyon limestone, so fast cutting there would say little about limestone. The lava flows are the better comparison, if their spacing is ever measured.
  - **Limits:** the "sub-decimeter" sentence covers the older domes as a group, "mostly of Pine Creek age". Loowit dome is mapped as older (Smith Creek?) and described only as "highly fractured". Much of the shattering came before 1980. Canyon outcrops are weathered, so buried rock may be less cracked.
- **Step Canyon is mixed.** Its lower walls are lava and breccia over old avalanche debris the report calls "unconsolidated".
- **Not shown: that mudflows cut the rock.** USGS gives two causes for the exposures: the 1980 landslide and blast, and later stream erosion. It does not say how much each did.
- **An older valley was there.** Old mudflow and stream deposits up to 30 m thick fill "paleovalleys incised into lavas" around Loowit Creek, so part of the canyon may be an old valley cleaned out.
- **Timing (USGS SIR 2020-5027, terrain compared between surveys).** Lower Step Canyon was already eroding between September 1980 and July 1981, and went on to September 1982. Lower Loowit Canyon shows little change from July 1981 to September 1982, which covers May 1982. Loowit Falls appears to lie outside the area compared, so the May 1982 claim is not ruled out there.
- **What would settle it:** ground heights at Loowit Falls just after May 1980, compared with the 1986 map. Try the summer 1980 USGS topographic map or air photos of the crater.

**Is 10-20 percent mud a real concentration? Yes. For years? No.**
- The main Yellow River has carried 911-933 kg/m3, about 34-35 percent by volume (Zeng & Zhou 1989). Our 10-20 percent is 265-530 kg/m3.
- Over its muddiest five days in a year it averages at most about 9 percent (our estimate from their yearly shares), and about 1.3 percent over the whole year. **The OUT-OF-RANGE flag stays, for duration only.**

## How fast do big limestone boulders grind? (2026-12-26)

**Rule, fixed before running.** Rock ordinary in every other way (0.65 m blocks, 36 percent making boulders), 20 percent mud, 30 m small dams holding clear water. Only the grinding rate changes.

| Outcome | Needs |
|---|---|
| **Blocker 3 becomes a concern** | The cut finishes at every outlet up to 800 m wide, at a grinding rate **measured** on limestone stones of 0.3 m or larger |
| **Eased, stays a weakened blocker** | It finishes at some or all of those widths, but only at a rate extended from smaller stones |
| **No change** | The evidence does not support more than 2 percent per km |

The model's middle rate stays 2 percent per km unless Ray decides otherwise.

**Result: eased, stays a weakened blocker.** No measured rate was found for limestone stones of 0.3 m or larger.

**How fast must it grind?** Miles cut of 290, or years to finish. The 2 percent row is the ordinary rock of the earlier test.

| Grinding per km | Held 200 m | Held 400 m | Held 800 m | Loose walls |
|---|---:|---:|---:|---:|
| 2% (middle) | 290, just short | 283 mi | 223 mi | 128 mi |
| 3% | 1.0 yr | 289 mi | 288 mi | 151 mi |
| 4% | 0.8 yr | 0.8 yr | 289 mi | 176 mi |
| 5% (helpful) | 0.7 yr | 0.7 yr | 289 mi | 197 mi |
| **7%** | 0.6 yr | 0.6 yr | **3.2 yr** | 223 mi |
| 9% | 0.6 yr | 0.5 yr | 2.7 yr | 247 mi |

With 10 percent mud, 7 percent finishes at 400 m (3.1 years) and 800 m (3.8 years); 5 percent stops just short at both. Two cases rerun at half the time step finish too. Run: `python -m model.muddy grind`.

**What the evidence says**

| Evidence | Stones | Rate per km | Weight |
|---|---|---|---|
| Bray et al. 2024, tumbling drum | Broken limestone gravel, turned gently at 0.23 m/s | 1.8-2.4%; 1.5-2.5% once rounded | Measured. Supports 2 percent as a low-energy rate |
| Attal & Lave 2009, flume | Limestone pebbles, 1-8 cm | 0.3-0.5% among limestone; 1.15% among harder stones; up to 4% worn to fines and 10% with breakage, extended to strong flow **and for limestone among harder stones** | Measured, except the strong-flow figures |
| Same law stretched to our flood | 0.65 m boulders | **Among limestone: about 1-15%, middle about 3-5%.** Among harder stones: about 4-30%, middle about 10% | **Our estimate.** 8 times larger than any stone tested, and faster |
| Bonneville flood (Malde 1968) | Basalt boulders over 1.5 m, "well rounded" within a few miles of their source | About 1-7% if rounding took 10-30 percent of the mass over 3-5 miles | **Our estimate** from a description. The best real case for big boulders |

**Why big boulders may grind faster.** In the flume, wear grew with the square of a stone's speed. At the same relative flow strength, Attal & Lave expect it to grow in step with stone size.

**Correction (2026-12-26, after Ray pointed back to the paper).** The first version gave only 4-30 percent. That used the paper's strong-flow rates, which are for limestone mixed with harder igneous stones. Limestone hitting limestone wears 2-3 times slower. Most of the canyon's boulder-forming rock is limestone, so the lower figures fit better, except where basement rock or chert is mixed in.

**Also for faster grinding, from the same paper:** with little sediment moving, a rough rock floor raised wear up to 3.5 times. Large limestone pebbles broke more, and the authors expect cracked rock to wear much faster as size grows.

**What stands against it**
- The size rule is untested above 8 cm. In mixed sizes, the larger stones wore more slowly than the small ones.
- Bray et al. found wear slowed as limestone became round. (Domokos et al. 2014 did not: see the last section.)
- Malde saw no steady shrinking of boulders downstream, only rounding.
- Mud softens impacts. The low end of our estimate falls by about 40 percent at 20 percent mud.
- Chert in the Kaibab and Redwall resists wear.

**What would settle it:** limestone blocks of 0.3 m or more, tumbled or followed down a flood and weighed.

## Blocker 3 narrowed to one question (Ray, 2026-12-26)

**The question is now: do large limestone boulders grind at about 4 percent per km or more?** Blocks (0.65 m) and boulder share (36 percent) stay ordinary.

**Rule for becoming a concern: either route is enough.**

| Route | Needs |
|---|---|
| **1. Measurement** | About 7 percent per km, measured on limestone blocks of 0.3 m or larger. Then outlets up to 800 m wide work |
| **2. Through blocker 1** (new, approved by Ray) | Something is found that holds the outlet to 400 m or less, **and** there is good evidence for about 4 percent per km, **and** 4 percent passes the test below |

**Test of 4 percent, fixed before running.** Outlets held at 200 and 400 m, small dams holding clear water.

| Outcome | Needs |
|---|---|
| **Passes** | Finishes at both widths with 10 percent mud, and, with 20 percent mud, in every bad case that fully helpful rock finishes |
| **Passes in part** | Finishes in some of those |
| **Fails** | Finishes in none |

A bad case that helpful rock also fails is not counted against blocker 3. It belongs to blocker 4 (pace) or 5 (bottom rock).

**Result: 4 percent passes in part. Blocker 3 stays a weakened blocker.** Seven percent passes everything the rule asks.

| Test, small dams holding clear water | 4% per km | 7% per km | Fully helpful rock |
|---|---:|---:|---:|
| 10% mud, held 200 m | **3.3 yr** | 1.0 yr | 0.9 yr |
| 10% mud, held 400 m | 289 mi | 3.1 yr | 2.3 yr |
| 20% mud, no limestone falls, held 200 m | 290, just short | 0.7 yr | 0.7 yr |
| 20% mud, no limestone falls, held 400 m | 280 mi | 2.1 yr | 0.6 yr |
| 20% mud, half pace, 200 / 400 m | 229 / 210 mi | 278 / 241 mi | 278 / 252 mi |
| 20% mud, at most 85 m a day, 200 / 400 m | 69 / 59 mi | 77 / 65 mi | 80 / 67 mi |
| 20% mud, 74 slow miles, 200 / 400 m | ledge left, 54 mi | ledge left, 54 mi | ledge left, 53 mi |

- **The last three rows are not blocker 3's fault.** Fully helpful rock fails them too. They belong to blockers 4 and 5.
- **With 10 percent mud,** 5 percent finishes at 200 m (1.2 years) and stops just short at 400 m. Three percent fails at both.
- **The overview's timeline** (even release granted, 10 percent mud) finishes with grinding as the only helpful input: 3.5 years at 4 percent, 3.2 at 5, 2.9 at 7. With ordinary 2 percent it stops at 162 miles.
- Three borderline cases rerun at half the time step give the same verdicts.

**What it means for route 2.** Four percent is the least that works in good conditions. About 7 percent is the safe number. Route 2 stays closed at 4 percent even if blocker 1 is solved, unless the outlet is held near 200 m and the limestone falls are real.

Run: `python -m model.muddy grind4`.

## More grinding evidence: Lavarini 2018 and Attal & Lave 2006 (2026-12-26)

**Limestone pebbles have been measured from about 0.1 to 10 percent per km. Boulders still have not. Blocker 3 does not change.**

- **Lavarini et al. 2018** (Ray's link) is a computer study of mineral ages in river sand. It measured no grinding. It uses 4.3 percent per km for the Tethyan Series, a mix of limestone, sandstone and shale, so that is not a limestone rate.
- **Attal & Lave 2006** (Marsyandi River, Nepal) is the source of its rates. **Not read:** no open copy was found, and the sites holding it refused. Its test results by rock type are redrawn in Attal & Lave 2009, Figure 11, which we have.

**From that figure, read by eye (log scale, so rough):**

| Test | Rock | Loss per km |
|---|---|---:|
| 2006 flume, pebbles among harder stones | Limestone | About 0.3-3% |
| Older flume tests | Limestone | About 0.1-1%; up to about 6% for angular pieces |
| Older tumbling barrels | Limestone | About 0.15-10% |
| Older tests, except Kodama's | Volcanic rock | About 0.06-0.6% |
| Kodama 1994, violent barrel, impacts up to 2 m/s | Volcanic rock | **About 2-50%** |
| Kodama 1994, same barrel | Quartzite group, which includes chert | **Up to about 20%** |

- **For faster grinding:** harder impacts raised wear about 10 times or more, even in rocks tougher than limestone. Freshly broken, angular limestone also wears faster. The flood would supply both.
- **Limits:** all pebbles or cobbles. The high limestone figures are the top of a range from several labs, not a typical value. No limestone was shown for the violent barrel.
- **Next:** Kodama 1994 (two papers, *Journal of Sedimentary Research*), for stone sizes and how wear changed with impact speed.

## How many hard knocks per km? (Domokos 2014, Ray's link, 2026-12-26)

**Blocker 3 does not change. Mud has a cost here: it softens the knocks, so boulders grind more slowly.**

**The paper.** Four limestone blocks, about 7 x 6 x 5 cm, each dropped once per turn in a 1 m steel drum. From its raw data, 0.27-0.34 percent was lost per turn. The share lost per turn did not fall as the blocks became round. No loss per km was measured.

**The estimate** (`python -m model.knocks`; not part of the model run). Published hop formulas give the number and speed of a boulder's hits.

**Check first, and the simple version failed.** Scaling the drum result by impact energy predicts about 12 percent per km for 6 cm pebbles. The flume measured 0.3-0.5. So loss per hit must rise much faster than impact energy, or the steel drum is far harsher than a riverbed.

**Second version, fitted through both the drum and the flume.** It matches both because it was made to, so it is not an independent test. For a 0.65 m limestone boulder:

| Mud | Hits per km | Speed of hit | Loss per km | Range |
|---|---:|---:|---:|---:|
| None | 30-300 | 2.4-3.8 m/s | About 5% | 4.5-14% |
| 10% | 30-300 | 2.1-3.3 m/s | **About 3%** | 2.6-9% |
| 20% | 30-300 | 1.8-2.9 m/s | **About 2%** | 1.5-5% |

- **Why mud matters:** boulders weigh less in mud and land more softly. (By travel speed the cost is far smaller: last section, 2026-12-27.) The blocker 3 tests held the grinding rate fixed as mud was added, so they do not include this cost.
- **Against the need:** about 4 percent is the minimum and 7 the safe number. Both are above the middle estimate with mud. 4 is inside the range for 10 and 20 percent mud; 7 is inside it only for 10 percent.
- **Limits:** the drop height (0.7-1 m) is assumed. The hop formulas come from small grains, and the fall-speed one is from memory. The range covers drop height, flow strength and limestone among limestone or harder stones. Left out: breakage along cracks, which would add loss, and any cushioning by thick mud, which would cut it.

## Is mud still a gain when grinding slows with mud? (approved by Ray, 2026-12-26)

**Rules, fixed before running.** Same setting as before: water at 3,000 m, 30 m small dams holding clear water. The grinding rate now depends on how muddy the flow is at that moment.

| Rock | Clear | 10% mud | 20% mud |
|---|---:|---:|---:|
| **A.** Helpful rock (0.3 m blocks, a quarter making boulders), rates for 0.65 m boulders | 5% | 3% | 2% |
| **B.** Same rock, rates for its own 0.3 m blocks | 2.3% | 1.3% | 0.8% |
| **C.** Ordinary rock (0.65 m, 36 percent), rates for 0.65 m boulders | 5% | 3% | 2% |

A is the easier case and B the stricter one. B is the consistent one, because block size and rate match.

| Question | Rule |
|---|---|
| **Is mud a net gain?** | Yes, if 10 or 20 percent mud beats clear water at three or more of the four outlets (200, 400, 800 m, loose) and loses at none. Beats: finishes where clear water does not, finishes at least 10 percent sooner, or gets 5 or more miles further. Mixed: beats at some, loses at others. Otherwise no |
| **Is that firm?** | Only if A and B agree |
| **Do the blocker 1 results stand?** | Yes, if the outlets that finished before (200, 400 and 800 m with 20 percent mud) still finish in both A and B |
| **Does the timeline stand?** | Yes, if it finishes within 4 years at 10 percent mud in both A and B |
| **Blocker 3** | Stays weakened whatever happens; C only shows how far it is from passing |

**Results.** Miles cut of 290, or years to finish. Run: `python -m model.muddy tied`.

| Outlet | Rock | Clear | 10% mud | 20% mud |
|---|---|---:|---:|---:|
| Held 200 m | A | 2.3 yr | 2.1 yr | 1.0 yr |
| | B | 223 mi | 217 mi | 215 mi |
| | C | 289 mi | 290, just short | 2.6 yr |
| Held 400 m | A | 2.5 yr | 2.4 yr | 2.2 yr |
| | B | 208 mi | 204 mi | 204 mi |
| | C | 237 mi | 285 mi | 290, just short |
| Held 800 m | A | 289 mi | 3.4 yr | 2.5 yr |
| | B | 184 mi | 182 mi | 184 mi |
| | C | 211 mi | 221 mi | 232 mi |
| Loose walls | A | 165 mi | 163 mi | 167 mi |
| | B | 101 mi | 101 mi | 105 mi |
| | C | 118 mi | 130 mi | 137 mi |

With the small dams muddy too, loose walls reach 164 and 169 miles in A (10 and 20 percent mud), 101 and 104 in B.

| Timeline (even release granted) | Clear | 10% mud | 20% mud |
|---|---:|---:|---:|
| A | 3.4 yr | **3.3 yr** | 3.2 yr |
| B | 184 mi | **165 mi** | 154 mi |

**Verdicts by the rules**

| Question | Answer |
|---|---|
| **Is mud a net gain?** | **A: yes, at 20 percent** (better at 200, 400 and 800 m, no worse with loose walls). At 10 percent it clearly helps only at 800 m. **B: no.** It makes almost no difference, and is up to 8 miles worse |
| **Is that firm?** | **No.** A and B disagree |
| **Do the blocker 1 results stand?** | **Not firmly.** Held outlets up to 800 m still finish in A. None finishes in B, with or without mud |
| **Does the timeline stand?** | **Not firmly.** 3.3 years in A; it stops at 165 miles in B |
| **Blocker 3** | Stays weakened. Mud helps ordinary rock (C) at all four outlets, but it finishes only at 200 m with 20 percent mud |

- **The loose-wall finish is lost.** It took 3.6 years with 20 percent mud and muddy small dams. It now stops at 169 miles, about what clear water does.
- **20 percent mud beats 10** nearly everywhere in A and C, even though it grinds more slowly.
- **The larger problem is not mud.** "Helpful rock" pairs small blocks with fast grinding, but small blocks land more softly. If wear follows size as in B, that pairing fails in clear water too. Ordinary 0.65 m blocks then do better than small ones.
- **B may be too strict.** Its muddy rates, 0.8-1.3 percent, are below the 1.8-2.4 measured on gently tumbled broken limestone gravel (Bray et al. 2024). Its size rule is our estimate, from two test points.
- **Checks.** Four cases at 400 m rerun at half the time step give the same results.
- **Limits.** At the main fall, grinding follows the mud of the moment. Along the route and downstream it stays at the muddy rate throughout, which is slightly strict.

**What would settle it:** how fast limestone blocks of 0.3 m and 0.65 m really wear, and whether wear rises with size.

## Do small blocks finish at the measured gravel rate? (approved by Ray, 2026-12-26)

**Rules, fixed before running.** Helpful rock (0.3 m blocks, a quarter making boulders), 30 m small dams holding clear water, water at 3,000 m. Grinding is fixed at 1.8 and 2.4 percent per km, the range Bray et al. (2024) measured on gently tumbled broken limestone gravel. It is not slowed for mud. Rates of 3 and 4 percent are run only to find what is needed.

| Outcome | Needs |
|---|---|
| **Survives on measured numbers** | At both 1.8 and 2.4 percent, with 10 or 20 percent mud: the outlet held at 400 m finishes, and so does the timeline (10 percent mud, within 4 years) |
| **Survives in part** | Some of those finish |
| **Does not survive** | None of those finish |

The rate was measured on gravel, not on 0.3 m blocks, so even a pass would not settle blocker 3.

**Result: survives in part.** One required case fails: the timeline at 1.8 percent with 10 percent mud. Run: `python -m model.muddy gravel`.

| 0.3 m blocks | Mud | Held 200 m | Held 400 m | Held 800 m | Loose | Timeline |
|---|---:|---:|---:|---:|---:|---:|
| 1.8% per km | none | 193 mi | 181 mi | 160 mi | 86 mi | not run |
| | 10% | 4.0 yr | 235 mi | 210 mi | 121 mi | **210 mi** |
| | 20% | 1.1 yr | 2.4 yr | 3.7 yr | 146 mi | 3.4 yr |
| 2.4% per km | none | 227 mi | 213 mi | 188 mi | 104 mi | not run |
| | 10% | 2.3 yr | 2.6 yr | 237 mi | 141 mi | 3.6 yr |
| | 20% | 0.9 yr | 0.8 yr | 2.8 yr | 172 mi | 3.0 yr |
| 3% per km | 10% | 2.1 yr | 2.5 yr | 3.8 yr | not run | 3.3 yr |
| | 20% | 0.8 yr | 0.7 yr | 2.7 yr | not run | 2.8 yr |
| 4% per km | 10% | 1.1 yr | 2.5 yr | 2.7 yr | not run | 3.0 yr |
| | 20% | 0.7 yr | 0.6 yr | 2.5 yr | not run | 2.5 yr |

- **Small blocks need less grinding than big ones.** With 20 percent mud, 1.8 percent per km is enough at every held outlet up to 800 m. With 10 percent mud, about 2.4 is enough at 400 m and 3 at 800 m. Ordinary rock needs about 4 to 7.
- **Mud is essential here.** At the measured rates, clear water fails at every outlet, even with the small dams.
- **Loose walls fail in every case tried.** That is blocker 1.
- **What is still assumed:** 0.3 m blocks (the tight edge of the canyon's usual 0.3-1 m), only a quarter of the rock making boulders, the gravel rate holding for 0.3 m blocks, and mud not slowing it. If mud slows it as our estimate says, the cut fails (previous section).
- **Checks.** 2.4 percent at 400 m, rerun at half the time step with 10 and 20 percent mud, gives the same finish times.

## Does mud thicken far from the outlet and leave slowly? (Ray, 2026-12-26)

**The idea.** Mud settles where water is slow. Far from the outlet it therefore gets thicker and stickier, and that could hold the flow back.

**Rule, fixed before running.** Help: 54,000 km3 (what loose walls need, main document 8.22) takes a year or more for half to leave, at a stickiness measured in real mud. Hand estimate: `python -m model.thick_mud`.

**Result: fail as a brake. The amount is right, the stickiness is not.**

| 20 percent mud, settled to | Layer above the crest, km3 | Stickiness needed for half to leave in 1-3 years, Pa s | Measured |
|---|---:|---:|---:|
| 30% solids | 107,000 | 9-27 million | up to about 5 |
| 40% solids | 54,000 | 1.5-4.4 million | up to about 5 |
| 50% solids | 22,000 | 120,000-350,000 | not measured in these sources |

- **What is right in the idea.** Mud does settle and thicken in still water. The settled layer would hold 64,000-150,000 km3 of water, in a layer of the size needed.
- **Why it fails.** The layer is hundreds of metres deep, so its own weight drives it. At measured stickiness, half is gone in about 1-2 weeks.
- **Very stiff mud does not help.** Mud has a strength below which it does not move at all. At 700 Pa, 30,000 km3 or more stays put for good. It goes from running to stuck, with little in between.
- **It needs 20 percent mud.** At 10 percent the settled layer lies below the crest.
- **It costs cutting power.** Mud that settles far away is not in the water at the falls. The first water out would be clearer.
- **Measured values.** Silt slurry at 40 percent: strength 8 Pa, stickiness 0.035 Pa s (Govier et al., in Julien & Lan 1991). Fine debris-flow mud at 30-42 percent: 1-150 Pa, 0.3-4.7 (Pellegrino & Schippa 2018). Clay-and-sand mixes: 70-700 Pa (Ancey & Jorrot, cited there).
- **Limits.** The clear water on top is taken as gone, the drain path (300 km) and front (200 km) are assumed, and shear-thinning is ignored.

**A gain found on the way: clay mud may stay mixed for long.** Clay settles more slowly the thicker it is: 0.13 mm/s at 35 kg/m3 but 0.028 at 100, in lab columns of kaolin (Dankers 2006). At that speed, 700 m takes about 9 months. By about 60-120 kg/m3 the flakes touch and lock into a weak gel, and it then only squeezes out water, slowly. Our 10-20 percent mud is 265-530 kg/m3, well past that. **So mud made mostly of clay might stay spread through the water for years without stirring.** Silt would not: 20-micron grains fall 700 m in about 2 months. This eases "a way to keep it mixed" but does not settle it. The tests used small columns, and the Flood mud's clay share is unknown.

## Four older grinding papers (Ray's list, 2026-12-26)

**Blocker 3 does not change.** All four papers are real and support faster wear for bigger, faster or more angular stones. None is known to have tested a limestone block of 0.3 m or more. **None was read in full:** their sites refused or are behind a paywall. Ray supplied Kuenen's full abstract. The rest comes from search summaries of abstracts, from Attal & Lave 2009, and from Parker's Chapter 3 of ASCE Manual 54, whose abrasion section was read.

| Paper | Claim in the list | What we could check |
|---|---|---|
| Kuenen 1956, circular flume | Angular limestone lost 3-6 percent per km or more at first | **Number not confirmed;** the abstract gives no limestone rate. Its findings are below |
| Lewin & Brewer 2002, tank and barrel | Limestone wears much faster than igneous rock | No rates per km found. Attal & Lave agree limestone is weaker than granite or quartzite |
| Kodama 1994, violent drum | Limestone and volcanic rock, 0.04-0.08 per km, "4-8 percent mass" | **Two problems.** The stones reported are andesite and chert; no limestone found. His figures are for stone **size**. Loss of mass is about 3 times that (Parker), so 0.04-0.08 would be about 11-21 percent. His full range is 0.002-0.2 per km |
| Mikos, ETH (dated 1993), mill and Alpine Rhine | Limestone wears down exponentially | Mixed Rhine gravel, 2-128 mm: about 0.5-1.8 percent of weight per km (search summary). No separate limestone figure found. Parker lists 0.003-0.02 per km for size, which would be about 1-6 percent of mass; the two do not fully agree |

- **For faster grinding:** Kuenen's size effect is the most useful (below). Kodama also held that gentle tests understate wear in severe floods.
- **Against:** freshly broken stones wear up to 5 times faster, but only at first: the first few km (Attal & Lave 2009), or 2-10 km (Kuenen). In mixed sizes, large stones wore more slowly than in even-sized gravel (Kodama, in the same paper). Mikos's rates are below the 4 percent needed.

### What Kuenen's abstract says (read 2026-12-26)

| Finding | For our boulders |
|---|---|
| On a pebbly floor, the percentage lost per km rises in step with stone diameter, at low speeds | **Supports our size rule.** Until now it rested on Attal & Lave's expectation. Still pebbles only |
| On a pebbly floor, loss rises with the square of speed | **Supports our speed rule.** Attal & Lave measured the same |
| Speed, size and floor together can raise loss 25 times | Supports a wide range, not a number |
| On a sandy floor, loss is up to 4-5 times less for medium pebbles, and size and speed hardly matter | **Against us, if sand covers the bed.** The size and speed rules would then not apply |
| Adding sand to a pebbly floor cuts loss by only 10-15 percent | Sand passing among boulders matters little |
| Loss on the pebbly floor was about 4 times that seen in natural streams | **Against us.** Kuenen blames sand on those stream beds |
| Sound rock rarely splits on impact; chipping, then surface cracking, do the work | Against counting on boulders breaking up |

- **Net effect: the size rule is better supported, and there is a new condition.** The 3-5 percent estimate needs boulders rolling on rock or other boulders, not on sand. That seems likely in steep rapids, less so on the gentler stretches. Not modelled.
- **Blocker 3 stays weakened.** No limestone rate is given, and no stone was near boulder size.
- **Still worth getting:** the paper's tables, for limestone loss by stone size. A library loan (*Journal of Geology* 64:336-368) would do.

## Kuenen 1959, "Fluviatile action on sand" (Ray's PDF, 2026-12-26)

**Useful, but mixed. Blocker 3 stays weakened.** The paper is part 3 of the series and mostly about sand. It also reprints some limestone results from the 1956 paper. The scan was read with text recognition; Figures 3, 4 and 6 and Tables 1 and 2 were read by eye.

**Limestone cubes, average loss over the first 16 km, percent per km** (graph readings, so rough)

| Floor | Cube | Slow (0.55-0.7 m/s) | Fast (about 1.5 m/s) |
|---|---|---:|---:|
| Pebbly | 10 mm | 0.3 | 0.7 |
| Pebbly | 20 mm | 0.5 | 0.9 |
| Fine concrete, like sand | 10-20 mm | 0.3 | 0.3 |

- **First Kuenen numbers for limestone.** They are close to Attal & Lave's 0.3-0.5 percent for limestone among limestone.
- **The claimed 3-6 percent per km is not seen at these sizes.** Even the worst first quarter-kilometre, on concrete, was 1.24. The 1956 tests went up to 6 cm, and those larger results are not here.
- **For us:** bigger still loses more, and a stony floor beats a fine one.
- **The size effect shrinks with speed.** On the pebbly floor, doubling the cube raised the loss about 1.7 times at 0.7-1 m/s but only about 1.2 times at 1.5 m/s. This matters less than it first looked: see the next section.
- **Against us: speed mattered less than its square here.** For the 20 mm cubes, 2.7 times the speed gave about 1.8 times the loss. The 1956 abstract says the square.
- **On the fine floor, size stops mattering** by about 10-20 mm (Figure 6).
- **Drums overstate wear, Kuenen says:** about 10 times for sand. If that holds for gravel, drum rates such as Bray's 1.8-2.4 percent may be high. Not shown for gravel here.
- **Limits:** two sizes on the pebbly floor, a few points each, 30 to 60 times smaller than our boulders. Stretching this to 0.65 m gives almost any answer, so it was not done.

**Still wanted:** the 1956 paper itself, for the 3-6 cm cubes on a pebbly floor.

## Size or speed? Attal & Lave 2009 reread (2026-12-26)

**Speed is what grinds. Size matters mainly because bigger stones need, and get, faster flow.**

- **At the same speed, size hardly matters.** Limestone pebbles of 10-80 mm at 2 m/s wore to fines at similar rates. That agrees with Kuenen's fast runs.
- **At the same relative flow strength, bigger stones move faster,** and wear rises with the square of speed. That is where Attal & Lave's rule "in step with size" comes from, and our 3-5 percent for boulders.
- **So the estimate does not need a size effect of its own.** It needs boulders *travelling* at about 5 m/s for 4 percent per km, or 7 m/s for 7 percent, and wear still rising with the square of speed there. (Corrected 2026-12-27: this said 2.4-3.8 m/s, which is our *landing* speed. See the last section.) Attal & Lave's data fit the square. Kuenen's 20 mm cubes rose more slowly, but only up to 1.5 m/s.
- **For us: breaking.** Stones over 40 mm shed fragments much faster, and more so at high speed or with cracks. The canyon's blocks are cracked.
- **Against us: mixed sizes.** Among smaller gravel, larger stones wore more slowly.

## Search for faster tests (2026-12-26)

**Question:** does limestone wear keep rising with the square of speed at 2.4-3.8 m/s? (That is our landing speed. Travel speeds are higher: last section.) **Not settled. No test found measured limestone wear per km at those speeds. Blocker 3 stays weakened.**

| Study | What was done | What it shows | Limit |
|---|---|---|---|
| Miller & Jerolmack 2021, *Earth Surface Dynamics* (accepted manuscript searched, key passages read) | Single hits between two stones under water, about 1 m/s | Loss is in proportion to impact energy, which supports the square rule | Energy was varied by stone mass, not speed. Brick, diorite, sandstone, schist, volcaniclastic; no limestone |
| Bodek & Jerolmack 2021, *Earth Surface Dynamics* 9:1531 (main sections read) | 6 cm concrete cubes dropped in a steel drum, about 3.35 m/s | The strongest cubes chipped steadily, about 0.03 percent per hit (our figure, from their fit over 4,400 drops). They did not shatter | One speed only. Concrete of 3-12 MPa, much weaker than most limestone, though the authors call the strongest "comparable to limestone" |
| Gili et al. 2016, rockfall tests (first part of paper read) | 56 limestone blocks of 0.2-4.8 m3 dropped 16.5-27.5 m | 43 percent broke, landing at 12.5-16.9 m/s | 3-7 times our speed, so 11-50 times the energy per kg. No weight loss by chipping given |
| Domokos et al. 2014 (parts read) | 5-7 cm limestone blocks in a 1 m drum | Steady loss with each turn | Porous limestone; no speed or distance found |

- **For us:** the energy rule has direct support from single hits, and 3.35 m/s still gives steady chipping in weak concrete. Nothing found shows wear levelling off at our speeds.
- **Against us:** nothing shows the limestone rate either. Turning loss per hit into loss per km needs the number of hits per km, which we do not know, so it was not done.
- **Blocks splitting:** more than half of the limestone blocks survived landings far harder than ours. Do not count on sound blocks splitting. Cracked ones may.
- **Could not be read:** the 4 m drum tests with boulders (Arabnia & Sklar 2016, *International Journal of Erosion Control Engineering* 9(3):122-129). By abstract, the closest to our sizes; the rock type was not confirmed.

**What would settle it:** the same limestone hit at 1, 2, 3 and 4 m/s under water, weighed before and after. A lab could do this with a pendulum like Miller & Jerolmack's.

## Does mud really slow grinding? Travel speed against landing speed (2026-12-27)

**Not settled. The model and blocker 3 do not change.** By travel speed, mud barely changes grinding in most cases. By landing speed, it cuts grinding by about two-thirds.

**Why it was checked.** The hard-knocks estimate uses the speed at which a boulder *lands*. Attal & Lave (2009) tied wear to the square of the speed at which a stone *travels*. It also compared clear and muddy water at the same flow strength, not in the same flood.

**Rule, fixed before running.** Same flood, 20 percent mud against clear water, wear by travel speed. **Too harsh:** every case keeps at least 0.8 of its clear-water rate. **Supported:** every case is at 0.6 or less. **Otherwise not settled.**

**Cases.** 36 for each mud share: flow of 100, 600 and 3,000 m2/s per metre of width; drop of 300 and 1,000 m; boulders of 0.3 and 0.65 m; and the same slope, the same boulder load, or the slope the model itself settles on. Run: `python -m model.travel`.

| Wear per km in mud, times clear water | 10% mud | 20% mud |
|---|---:|---:|
| Travel speed, same slope or the model's own | 0.77-1.10, middle 1.02 | 0.67-1.18, middle 1.03 |
| Travel speed, same boulder load | 0.77-0.91, middle 0.90 | 0.60-0.83, middle 0.81 |
| Landing speed, same flood | 0.56-0.58 | 0.32-0.34 |
| Used in 8.28 (5, 3 and 2 percent per km) | 0.6 | 0.4 |

- **Verdict: not settled.** With 20 percent mud, three of the 36 cases fall below 0.8. All three are 0.65 m boulders at the lowest flow and the smaller drop.
- **Why travel speed hardly changes.** Boulders are lighter in mud, but the same flood pushes them about 1.7 times harder for their weight. The two nearly cancel.
- **Mud does not speed grinding up** in any important way. Its real gain is that the same water carries about twice as many boulders.
- **Which rule fits?** Attal & Lave's stones mostly hit other moving stones, on a rubber floor. Landing speed matters more for boulders dropping onto a hard bed. Both happen in rapids.
- **Speed needed.** By their limestone fit (wear = 0.15 x speed squared), 4 percent per km needs about 5 m/s and 7 percent about 7 m/s. The model's boulders travel at 6 m/s or more at the top of the rapids. Farther down, where the slope is gentler, was not checked.
- **Limits.** Do not use the rule's own rates at flood speeds: it gives up to 100 percent per km in the biggest flows, far beyond the 2 m/s tests. The boulder speed formula comes from small grains. Its constant is from memory, though it hardly affects the ratios.

## Arabnia & Sklar 2016: the 4 m drum, read in full (2026-12-30)
Free at https://doi.org/10.13101/ijece.9.122. **The best support yet for blocker 3, but not on limestone and not on boulders.**

Fresh, angular granodiorite (tensile strength 7.6 MPa) with clear water, tumbled 1 km in three drums as a dense flow at least six stones deep.

| Drum | Middle stone | Speed | Power per m2 of bed | Average loss | Loss in the last 250 m (read off figure 4) |
|---|---:|---:|---:|---:|---:|
| 0.2 m | 6 mm | 0.23 m/s | not read | 0.029 per km | about 0.012 |
| 0.56 m | 17 mm | 0.37 m/s | 0.14 kW | 0.049 | about 0.042 |
| **4 m** | **110 mm** | **1 m/s** | **2.6 kW** | **0.11** | **about 0.084** |

- **For us:** 11 cm stones of hard rock lost about 11 percent in 1 km, and were still losing at about 8 percent per km at the end. We need 4. Loss rose with power, not speed alone.
- **Our flood compared (our estimate, not the paper's).** Taking the power our flood spends moving boulders (Bagnold's rule, friction 0.6), mostly 0.2-1.7 kW/m2 on the river's gentle slope and 5-27 on steep stretches, the drums' late rates give about 3-7 percent and 11-19 percent per km. Fresh stones would lose more.
- **Against us: the loss was still fading.** If it keeps fading as it did (power 0.34 of distance), the average stays at 4 percent or more for only about the first 27 km, and is about 2.6 percent over 100 km. That stretches a 1 km test a long way.
- **Against us: the setting.** Thick, crowded debris flow in a vaned drum. Our boulders move that way only near the falls. Kuenen warns that drums overstate wear.
- **Rock: limestone should wear 1-2 times as fast as granite.** In Attal & Lave's tests limestone shrank 0.2-0.4 percent per km and granite 0.1-0.2 (paragraph 45), so about twice as fast. That was mostly limestone among harder stones; limestone knocking on limestone wore 2-3 times slower, which would cancel the gain. Ours is mostly limestone on limestone.
- **Put together (our estimate):** the fading drum rate, times 1-2 for limestone, averages about 2.5-5 percent per km over 100 km. **That straddles the 4 we need.** It agrees with our older 3-5 percent, reached by a separate route. Attal & Lave also expect up to 10 percent per km for 4-8 cm limestone in very strong flow, and call that a minimum.
- **Blocker 3 stays "weakened".** Its rule asks for about 7 percent per km measured, and this is not limestone, not over 11 cm, and only 1 km long.
