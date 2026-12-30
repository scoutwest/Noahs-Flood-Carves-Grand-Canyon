# Pothole test: can whirlpool drilling clear the basement ledge? (Ray's idea, 2026-12-30)

**Result: blocker 5 is eased, not downgraded.** Most of the gain comes from an error found in `model/ledge.py`, not from potholes.

## Rules, fixed before running
- Setting: today's model, water at 3,000 m, helpful rock, all 74 basement miles slow, an even 3-year release (granted). Runs may last 4 years.
- **Blocker 5 becomes "weakened"** if the ledge finishes at 0.04 of our law (the low end of our 0.04-0.08 estimate), at full and half time step, using holes no deeper than measured in similar rock, whether the ledge is treated as broken into pieces or as one piece.
- **Blocker 1 improves** only if loose outlet walls finish with no granted release.
- Soft layers must be able to stand as cliffs, so grinding of 20 percent per km (about 35 percent of today's strength) is the limit.

## The error found
In `ledge.py` a step on the ledge was charged for boulders shed by steps **downstream** of it, scaled up as if they had come from upstream. The upper gorge's step therefore stood still while the lower gorge's was working, about 240 km below it. Corrected in a temporary copy. Control: with only one gorge slow, old and corrected code agree to 0.01 year.

| Mud / grinding per km | Ledge pace needed before | Corrected |
|---|---|---|
| 20% / 5% | 0.14-0.15 | 0.08-0.10 |
| 20% / 2.4% | 0.14-0.17 | 0.10-0.12 |
| 10% / 5% | 0.16-0.18 | 0.10-0.12 |

## Potholes
| Idea | Result |
|---|---|
| The passing main fall digs a trench 20-100 m deep (run before the correction) | Little or no help: 0.11-0.12 at best with 20 percent mud, no change if the ledge stays in one piece. The limit is time, not depth |
| Holes wear down the ledge's whole top | Fails at 0.2 and 0.4 m a day. The Da'an gorge, the fastest in our notes, cut about 0.04 |
| 2 open starting points per gorge, ledge at 0.04 | Fails |
| **3 open starting points per gorge, ledge at 0.04** | **Finishes in 3.4-3.95 years** in all three mud and grinding cases. 3.42 years at both full and half step (20% mud, 5% grinding) |

**Why this is not a downgrade.** A closed pothole fills with water, so no waterfall forms in it. A starting point must be open at its downstream end, and no evidence of such openings was found.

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
2. Potholes high on the basement walls, well above any flood of today's river. This would show the flood drilled there, but not how fast.
