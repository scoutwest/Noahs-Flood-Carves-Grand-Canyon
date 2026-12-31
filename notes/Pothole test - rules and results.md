# Pothole test: can whirlpool drilling clear the basement ledge? (Ray's idea, 2026-12-30)

**Result: blocker 5 is eased, not downgraded.** Most of the gain comes from an error found in `model/ledge.py`, not from potholes.

## Rules, fixed before running
- Setting: today's model, water at 3,000 m, helpful rock, all 74 basement miles slow, an even 3-year release (granted). Runs may last 4 years.
- **Blocker 5 becomes "weakened"** if the ledge finishes at 0.04 of our law (the low end of our 0.04-0.08 estimate), at full and half time step, using holes no deeper than measured in similar rock, whether the ledge is treated as broken into pieces or as one piece.
- **Blocker 1 improves** only if loose outlet walls finish with no granted release.
- Soft layers must be able to stand as cliffs, so grinding of 20 percent per km (about 35 percent of today's strength) is the limit.

## The error found
In `ledge.py` a step on the ledge was charged for boulders shed by steps **downstream** of it, scaled up as if they had come from upstream. The upper gorge's step therefore stood still while the lower gorge's was working, about 240 km below it. Tested in a temporary copy, then corrected in the project the same day. Control: with only one gorge slow, old and corrected code agree to 0.01 year.

| Mud / grinding per km | Ledge pace needed before | Corrected |
|---|---|---|
| 20% / 5% | 0.14-0.15 | 0.08-0.10 |
| 20% / 2.4% | 0.14-0.17 | 0.10-0.12 |
| 10% / 5% | 0.16-0.18 | 0.10-0.12 |

**Final reruns with the corrected project code** (`model/ledge_today.py`, slowest pace that finishes):

| | Even release, 3 years | Outlet held at 400 m |
|---|---|---|
| All 74 miles slow | 0.09-0.12 | 0.34-0.56 |
| Only the 24.5 unmeasured upper miles slow | 0.03-0.04 | 0.07-0.09 |

The yardstick tables (main document 8.3 and 8.8) were rerun too. Every changed figure moved in the model's favour. Slow-basement cases in the mud, rising basin and older tests were **not** rerun.

## Potholes
| Idea | Result |
|---|---|
| The passing main fall digs a trench 20-100 m deep (run before the correction) | Little or no help: 0.11-0.12 at best with 20 percent mud, no change if the ledge stays in one piece. The limit is time, not depth |
| Holes wear down the ledge's whole top | Fails at 0.2 and 0.4 m a day. The Da'an gorge, the fastest in our notes, cut about 0.04 |
| 2 open starting points per gorge, ledge at 0.04 | Fails |
| **3 open starting points per gorge, ledge at 0.04** | **Finishes in 3.4-3.95 years** in all three mud and grinding cases. 3.42 years at both full and half step (20% mud, 5% grinding) |

**Why this is not a downgrade.** A closed pothole fills with water, so no waterfall forms in it. A starting point must be open at its downstream end, and no evidence of such openings was found.

## Hundreds of holes, weakening the whole ledge (Ray, 2026-12-30)
*This counts holes across the full width of the ledge. A kinder count, holes in single file, is in the [fall-pool notes](<Fall pool mill test - rules and results.md>).*

A hand estimate, not a model run. It assumes pace rises in step with the rock removed, and that every hole goes the ledge's full depth. The ledge averages 160 m deep and about 450 m wide over 74 miles. Holes can cut the rock's strength by more than this count suggests, by opening free faces; nothing measured was found on that.

| Hole width | Rock removed by 300 holes | Holes needed to remove 20 percent |
|---|---|---|
| 10 m | 0.04% | 135,000 |
| 30 m | 0.4% | 15,000 |
| 100 m | 4% | 1,350 |
| 160 m | 11% | about 530 |

- **Blocker 5** needs up to 3 times our estimated pace, so up to 67 percent of the rock removed. Hundreds of holes can matter only as giant scour pits, such as Kariba's.
- **Blocker 4** needs 6-10 times the pace seen at sites watched for weeks (83-90 percent removed), in the whole wall, not just the basement. *Corrected 2026-12-30:* this said our law already includes Canyon Lake's potholes. It does not; the reach that set the law has none ([fall-pool notes](<Fall pool mill test - rules and results.md>)). Not helped.

## Softer layers above the basement (Ray)
They clear sooner, which leaves more time for the basement. Half-hardened rock is granted, not shown.

| Rock, 20 percent mud | One front per gorge, slowest tested pace that finishes | 2 open starts, ledge at 0.04 |
|---|---|---|
| Small blocks, 10% per km | 0.08 (0.06 fails) | 3.9 years |
| Ordinary blocks, 20% per km | 0.08 (0.06 fails) | 3.8 years |
| Ordinary blocks, 10% per km | fails at 0.08 | fails |
| Ordinary blocks, only 10 percent of rock making boulders | fails at 0.08 | fails |

**Blocker 1: no help.** With loose outlet walls, 20 percent mud and small dams, the cut stops at 223 miles (helpful rock), 262 (small blocks, 10%) and 251 (ordinary blocks, 20%) of 290. A karst tunnel through the Kaibab would have to be about 260-310 m wide (rough hand estimate, 20 km long), and the flow would probably tear it wider.

## Real examples
| Example | What it shows |
|---|---|
| Ricobayo, Spain (Anton et al. 2015) | 30-40 m of downward cutting in sound granite in one flood event, by plucking. The authors call abrasion minimal |
| Kariba Dam, Zambezi (Bollaert et al. 2012, abstract only) | An 80 m deep hole in hard gneiss, 1962-1981. No year-by-year figures found |
| Grand Canyon potholes (Hamblin & Rigby 1968) | Numerous at river miles 81-83 in the Vishnu Schist, and excellent cut-open ones near 84.6 in the Zoroaster Granite. No heights given, so today's river could have made them. Fluting suggests rock worn slowly, not torn out |
| Lake Peigneur, 1980 | Weak match: fresh water dissolved salt above an empty mine |
| Giant's kettles; stream potholes | No measured drilling speed found |

## What would downgrade blocker 5
1. Slots or fault zones cut through the basement and open downstream, about every 11-13 miles.
2. Giant pits: deep closed rock basins under the river in the Granite Gorges, or large curved alcoves. Riverbed depth surveys are the place to look.
3. Potholes high on the basement walls, well above any flood of today's river. This would show the flood drilled there, but not how fast.

## Riverbed surveys: are there giant pits? (2026-12-30)
| Reach | Deepest pool | Source |
|---|---:|---|
| Upper Granite Gorge, miles 78-118 | 26.1 m | USGS SIR 2026-5010, table 2 (2021 sonar) |
| Middle Granite Gorge, miles 126-140 | **28.4 m**, the deepest in the park | Same |
| Lower Granite Gorge, miles 214-240 | 24.2 m | Same |
| All reaches | 12-28 m | Same |

- **No open pit near 160 m deep.** Pools of similar depth occur in limestone and sandstone reaches, so the basement does not stand out. The pools are tied to side-canyon debris fans (Kaplinski).
- **Rock under the gravel:** at miles 236-240 it lies 14-27 m down. The deepest reading anywhere is 45 m, at mile 47, not in the basement (Hanks & Webb 2006, table 2). None is listed for the Upper Granite Gorge.
- **Reading: against giant pits, weakly.** Pits that ended above today's riverbed would have been cut away with the ledge, and buried ones could be missed where nobody has drilled. The raw profile (doi 10.5066/P135FNFM) was not analysed.

## Could eddies grind the limestone boulders? (Ray, 2026-12-30, blocker 3)
Our grinding rate comes from stones that knock together as they travel. Wear on boulders while they **rest** was missing, so it was estimated (`model/eddy_wear.py`, a hand estimate). *Corrected 2026-12-30: the table below used the river's average flow, with no eddy in it. With an eddy the answer is about the same, but grinding in the pool under the falls had been left out: [fall-pool notes](<Fall pool mill test - rules and results.md>).*

| What wears the resting boulder | Added loss per km |
|---|---|
| Sand and passing stones, laboratory wear constant | 0.02-0.4 percent in 11 of 12 cases; 0.95 in the slowest-moving |
| Same, constant measured on granite in a tunnel | under 0.1 percent |
| Dissolving, at an assumed 1 mm a year | about 0.002 percent |

- **Why so little:** in our flood a boulder rests from minutes to about 10 hours per km (one case, 28 days). Potholes form where the rock stays put.
- **Drilling the basement and grinding boulders are the same process,** so one supports the other in kind. Neither has a measured speed that is fast enough.
- **Blocker 3 stays "weakened".** It would help if a boulder's own knocks were measured at 4 percent per km or more.
