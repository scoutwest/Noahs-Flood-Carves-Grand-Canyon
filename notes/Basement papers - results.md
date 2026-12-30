# Three papers checked for blocker 5 (hard bottom rock), 2026-12-26

**Result: blocker 5 stays open.** No paper gives the missing number, the dip of the cracks at river miles 236-240.

| File in `refs/` | What it is | Use for blocker 5 |
|---|---|---|
| Proterozoic Tectonic Evolution of the Lower Granite Gorge | Bailey 2024, University of New Mexico thesis and 1:24,000 map | Layering, not cracks. Mixed |
| Bridge Canyon dam site geology Murdock 1943 joints | **Not Murdock.** One page (p. 120) about a Utah dam site near Hailstone Junction and the Mayflower mine | None |
| IR_IFT_Oroville | Independent Forensic Team report on the 2017 Oroville spillway failure | A caution, not a remedy |

## Bailey 2024
No joints are measured, and the map has no joint symbol. It does give the lower gorge's layering, which we did not have.

**Rule, fixed before computing** (same definitions as `model/basement.py`): helps if no more than 25 percent of readings lean upstream at 20-75 degrees and more lean downstream; hurts if more than 40 percent lean upstream; otherwise mixed.

| River miles | Readings within 1 km | Lean upstream, 20-75 | Lean downstream, 20-75 |
|---|---:|---:|---:|
| 217-250, all | 116 | 24% | 39% |
| 217-229 | 21 | 24% | 57% |
| 229-234 | 34 | 24% | 41% |
| 234-236 | 14 | 36% | 29% |
| 236-238 | 11 | 9% | 36% |
| **238-240.5 (Separation sites)** | 14 | **50%** | 7% |
| 240.5-246 | 11 | 9% | 45% |
| 246-250 | 11 | 9% | 45% |

- **Verdict: mixed.** 24 percent passes the rule by a hair, but within 0.5 km it is 26 percent, and the sampling error is about 6 points.
- **The Separation sites are the worst stretch.** This agrees with Reclamation's maps (layering 75-80 degrees upstream).
- Flat diabase sheets cut the rock at miles 237-240. They may give flat partings; nobody measured any.
- **Method.** Symbols read from the PDF map: direction from the symbol's rotation, dip from the number to its right. The average plane comes out 83 degrees toward 300; the thesis gives 71-75 toward 311. A few dip numbers may belong to a neighbour. The first matching rule put two numbers on the wrong symbols and was replaced. Only miles 217-250, where the map labels the river miles, were used. Scripts and readings: `refs/basement/bailey2024/` (not published).

## Oroville 2017
- **Similar rock:** steeply dipping, foliated amphibolite, three joint sets about 0.6 m apart on average (our middle block is 0.65 m).
- **What eroded was mostly weathered rock.** The team says strongly weathered rock and shear zones set the extent of the damage, and DWR's engineers expected the better rock upstream to stop the headcut. The gate structure was not reached.
- **Flow:** up to 100,000 cfs down a chute 179 feet wide, about 52 m2/s, for about 3.5 days. Ours is 320-760. So it does not show that fresh rock would hold in our flood. Concrete also covered much of the rock.
- **No retreat speed is given,** so it cannot set a pace for the ledge.
- **Against us, also for blocker 4:** a 1990 Army Corps report quoted there says scour at the foot of a waterfall can weaken as flow grows, because the water lands farther out.

## How much would good crack dips help? (`model/ledge_today.py`)
Slowest ledge pace, as a share of our law, that still finishes in today's model (water at 3,000 m, helpful rock). Ranges cover 20 percent mud with 5 and 2.4 percent grinding, and 10 percent mud with 5 percent.

| Basement that cuts slowly | Even release, 3 years | Outlet held at 400 m |
|---|---:|---:|
| All 74 miles | 0.09-0.12 (was 0.14-0.17) | 0.34-0.56 (was 0.37-0.56) |
| Upper gorge only, 34 miles (lower gorge cleared) | 0.09-0.12 | 0.34-0.75 |
| Lower gorge only, 40 miles | 0.09-0.11 | 0.29-0.42 |
| 24.5 upper miles with no crack dips | **0.03-0.04** | 0.07-0.09 (was 0.09-0.12) |

*Corrected 2026-12-30 for an error in `model/ledge.py` ([pothole test](<Pothole test - rules and results.md>)). The single-gorge rows are not affected.*

Best match for a stalled ledge is 0.04-0.08 (8.8). So today's model needs more than the old table said, because it has about half the water. **Good dips in the lower gorge alone are not enough.** Together with the 9.5 upper miles already measured, they pass for the even release, which is granted, but not for the held outlet. Not rerun at half the time step; one held-outlet case (0.75) is out of order with its neighbours, so treat that column as rough.
