# How low could the water start and still finish the canyon? Rules and results

Approved by Ray, 2026-12-26. A test of the one model, not a new version. Lower water needs shorter dams (blocker 2) and pushes less on the outlet (blocker 1), but there is less of it to do the cutting.

Code: `model/lower_water.py`. Results: `data/dem/lower_water_*.json`.

## Rules, fixed before running
Water starts at 2,510, 2,700 or 2,850 m, with 10 or 20 percent mud. Helpful rock (0.3 m blocks, a quarter making boulders). Grinding 5 percent per km, and 2.4, the top of the range measured on limestone gravel. Two set-ups:
- **Steady:** the overview's run, six lakes, even release (granted) over 2, 3 or 4 years.
- **Outlet:** held at 200, 400 or 800 m (granted), or loose walls, with 30 m small dams holding clear water.

| Outcome, for each water level | Needs, with 10 or 20 percent mud |
|---|---|
| **Works** | At both grinding rates: a steady release over 3 years or less finishes, **and** the outlet held at 400 m finishes |
| **Works in part** | Some of those four finish |
| **Fails** | None finish |

| Blocker 2 (dam height) | Needs |
|---|---|
| **Becomes a concern** | A level that works needs no dam taller than about 600 m, the tallest natural dam known |
| **Weakened** | 2,510 m works. Its dams pass the material limit (1 m over the basin) but stand 759 m tall |
| **Eased** | 2,700 or 2,850 m works, but 2,510 m does not |
| **Stays open** | None works |

Close cases are rerun at half the time step.

## Result: 2,850 m works. Blocker 2 is eased, not solved

| Water starts at | Tallest dam | Rim to plug | Sand and gravel over the basin | Verdict |
|---|---:|---:|---:|---|
| 2,510 m | 759 m | 1,266 km | 0.5 m | Works in part: 1 of the 4 needed |
| 2,700 m | 949 m | 1,630 km | 1.4 m | Works in part: 3 of 4. A steady release at 2.4 percent grinding fails |
| **2,850 m** | **1,099 m** | 1,861 km | 2.5 m | **Works, with 20 percent mud** |
| 3,000 m, for comparison | 1,249 m | 2,077 km | 4.2 m | |

The rim lengths leave out some ground near the outlet (main document, 8.15).

**All runs.** Years to finish, or miles cut of 290.

| Water | Mud | Grinding per km | Steady, 2 yr | Steady, 3 yr | Steady, 4 yr | Held 200 m | Held 400 m | Held 800 m | Loose walls |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2,510 m | 10% | 5.0% | 106 mi | 130 mi | 146 mi | 3.6 yr | 287 mi | 223 mi | 113 mi |
| 2,510 m | 10% | 2.4% | 71 mi | 80 mi | 83 mi | 175 mi | 160 mi | 144 mi | 82 mi |
| 2,510 m | 20% | 5.0% | 140 mi | 171 mi | 197 mi | 2.2 yr | 2.6 yr | 3.3 yr | 215 mi |
| 2,510 m | 20% | 2.4% | 91 mi | 100 mi | 107 mi | 233 mi | 215 mi | 187 mi | 118 mi |
| 2,700 m | 10% | 5.0% | 173 mi | 210 mi | 3.7 yr | 2.3 yr | 2.7 yr | 3.9 yr | 193 mi |
| 2,700 m | 10% | 2.4% | 118 mi | 138 mi | 154 mi | 223 mi | 206 mi | 182 mi | 110 mi |
| 2,700 m | 20% | 5.0% | 213 mi | 2.6 yr | 3.1 yr | 1.3 yr | 2.3 yr | 2.7 yr | 218 mi |
| 2,700 m | 20% | 2.4% | 156 mi | 183 mi | 205 mi | 2.5 yr | 3.7 yr | 229 mi | 147 mi |
| 2,850 m | 10% | 5.0% | 215 mi | 2.6 yr | 3.2 yr | 2.1 yr | 2.5 yr | 3.2 yr | 188 mi |
| 2,850 m | 10% | 2.4% | 158 mi | 184 mi | 206 mi | 3.7 yr | 239 mi | 214 mi | 132 mi |
| 2,850 m | 20% | 5.0% | 1.8 yr | 2.3 yr | 2.7 yr | 0.9 yr | 0.8 yr | 2.6 yr | 250 mi |
| 2,850 m | 20% | 2.4% | 203 mi | 2.8 yr | 3.4 yr | 1.3 yr | 2.5 yr | 3.7 yr | 160 mi |

- **Loose walls fail at every level.** Lower water does not solve blocker 1.
- **20 percent mud is needed.** With 10 percent, no level passes all four.
- **Half the time step,** 20 percent mud, 3-year release and 400 m outlet: the same verdicts at all three levels.
- **Granted:** the even release, the held outlet, the mud, helpful rock and the small dams. Not tested: ordinary rock, the bad cases and grinding slowed below 2.4 percent.

## Would 15 percent mud do? Nearly (Ray, 2026-12-26)
Same rule. Years to finish, or miles cut of 290, for a steady release over 3 years / an outlet held at 400 m. Run: `python -m model.lower_water mud15`. Grinding of 3 percent was added to see where it starts to work; it is not part of the rule.

| Water starts at | Tallest dam | 5% per km | 3% | 2.4% | Verdict |
|---|---:|---:|---:|---:|---|
| 2,700 m | 949 m | 2.8 / 2.4 yr | 184 mi / 3.7 yr | 160 / 234 mi | Works in part: 2 of 4 |
| 2,850 m | 1,099 m | 2.5 / 2.3 yr | 2.8 / 2.5 yr | **210 mi** / 3.1 yr | Works in part: 3 of 4 |
| 3,000 m | 1,249 m | 2.2 / 0.7 yr | 2.5 / 2.4 yr | 2.7 / 2.4 yr | **Works** |

At 2,850 m, 15 percent mud needs boulders to lose about 3 percent per km; 20 percent mud needs 2.4 or less. The 2.4 percent cases at 2,850 and 3,000 m, rerun at half the time step, give the same verdicts.

## Faster grinding, lower water (Ray's question, 2026-12-30)
If boulders grind faster (blocker 3), how short could the dams be? 20 percent mud, helpful rock, and the 2,350 m level added because its tallest dam is 599 m, about the tallest natural dam known. **Rule, fixed first:** a level works at a grinding rate if an even 3-year release and an outlet held at 400 m both finish. Runs: `python -m model.lower_water grind` and `grindhalf`. Years to finish, or miles cut of 290, even release / held outlet:

| Water starts at | Tallest dam | Sand and gravel over the basin | 4% per km | 7% | 10% |
|---|---:|---:|---:|---:|---:|
| 2,350 m | 599 m | 0.1 m | 48 / 240 mi | 76 mi / 3.0 yr | 95 mi / 2.6 yr |
| 2,510 m | 759 m | 0.5 m | 148 mi / 3.0 yr | 202 mi / 2.4 yr | **2.9 / 2.3 yr** |
| **2,700 m** | **949 m** | 1.4 m | **2.8 / 2.4 yr** | **2.4 / 2.3 yr** | **2.3 / 2.3 yr** |

- **2,700 m works at 4 percent,** inside our 3-5 percent estimate. The tallest dam is then 949 m instead of 1,099. It still takes 1.4 m of sand and gravel, over our 1 m limit.
- **Blocker 2 stays "eased".** The rule for "weakened" needs 2,510 m to work at 5 and 2.4 percent.
- Half the time step gives the same verdict in all six deciding runs.
- **A slow basement is not counted here.** With all 74 miles at 0.08 of our law and 5 percent grinding, 2,850 m fails both ways, so blocker 5 pulls against lower water. The correction to `ledge.py` does not lower the water needed in this table, because none of these runs had a slow basement.
