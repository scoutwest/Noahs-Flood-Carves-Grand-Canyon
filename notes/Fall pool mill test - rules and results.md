# Fall-pool mill test: do boulders grind in the churning pool under the falls? (Ray's challenge, 2026-12-30)

One process for blockers 3, 4 and 5. A test of the one model, not a new version.

## Rules, fixed before running
**The process.** Boulders are charged for grinding only per km travelled. Time spent churning in the pool at the foot of the main fall is counted as zero. Here a share *m* of the boulder rock is ground to fines there, once, before it sets off.

**Size of m, from numbers fixed now:** m = 1 - exp(-wear rate x time in the pool).
- *Wear rate:* the 4 m drum (Arabnia & Sklar 2016), 1 km in 1,000 s: 0.084 (late), 0.11 (average) per 1,000 s; limestone 1-2 times that.
- *Time in the pool:* boulders the pool can hold / boulders arriving. Pool 100 x 10 m (low), 200 x 15 (middle), 300 x 25 (high), 65 percent solid. Arrivals from the model's own run.
- Low = 0.084 x 1; middle = 0.11 x 1.4; high = 0.11 x 2.

| Blocker | Moves if |
|---|---|
| **3** | **Concern:** ordinary rock at 2.5 percent per km (bottom of our 2.5-5 estimate) finishes with 20 percent mud, both with an even 3-year release and with the outlet held at 400 m, using the LOW m. **Eased further:** the grinding needed falls to 3.5 or less in both, using the MIDDLE m |
| **4** | **Eased:** both set-ups finish below 0.49 of our law with 20 percent mud, using the LOW m (the rule of the slowest-pace test, unchanged) |
| **5** | **Weakened:** all 74 slow miles clear at 0.04 of our law, even release, using the LOW m (the rule of the pothole test, unchanged) |

The even release and the held outlet are granted, as before (blocker 1). Deciding cases are rerun at half the time step, and once with the ground rock counted as sand instead of mud.

## Result
**Blocker 3 is eased further. Blockers 4 and 5 do not move.** Code: `model/fall_mill.py`. Results: `data/dem/fall_mill_*.json`.

**Share ground in the pool: 2 percent (low), 9-11 (middle), 28-34 (high).** The pool can hold boulders only 3-30 minutes, because so many arrive: about 3 m2/s per metre of width.

Least value that finishes (the next step down fails):

| 20% mud | Set-up | No mill | Low | Middle | High |
|---|---|---:|---:|---:|---:|
| **3.** Grinding needed, ordinary rock, % per km | Even release | 2.5 | 2.5 | 2.5 | 2.0 |
| | Held at 400 m | 3.5 | 3.5 | 3.5* | 2.5 |
| **4.** Share of our cutting law | Even release | 0.60 | 0.55 | 0.55 | 0.55 |
| | Held at 400 m | 0.65 | 0.65 | 0.65 | 0.65 |
| **5.** Ledge pace, 74 slow miles | Even release | 0.09 | 0.09 | 0.09 | 0.09 |
| | Held at 400 m | 0.35 | 0.35 | 0.35 | 0.30 |

| 10% mud | Set-up | No mill | Low | Middle | High |
|---|---|---:|---:|---:|---:|
| **3** | Even release / held | 4 / 6 | 4 / 6 | 3.5 / 5 | 3 / 4.5 |
| **4** | Even release / held | 0.70 / 0.75 | 0.70 / 0.75 | 0.70 / 0.70 | 0.65 / 0.70 |
| **5** | Even release / held | 0.12 / 0.35 | 0.12 / 0.35 | 0.12 / 0.35 | 0.11 / 0.30 |

\* 3.0 finished at full step but failed at half and quarter step, so it is not counted.

**Read this fairly**
- **Most of blocker 3's gain is not from the pool.** It comes from testing finer steps and the even release. Earlier tests tried only whole percents at held outlets. With 20 percent mud, 3.5 (held) and 2.5 (even release) already finish with no mill.
- **So the rule for "eased further" was too easy:** it would have passed with no mill. The lower need is still real.
- **Not a concern yet:** at 2.5 percent the held outlet needs the high m, not the low one.
- **Mud may slow grinding** by up to two-thirds (mud notes). That is still the main threat to blocker 3.

**Why 4 and 5 do not move: the three are less linked than they look.** Removing a third of the boulder rock hardly changes 4 or 5. They are limited by how fast rock breaks loose, not by carrying boulders away. Blocker 3 is about carrying.

**Checks.** The 20 percent mud cases, low and middle, were rerun at half step and with the ground rock counted as sand. All held except the starred one.

**Energy check (hand estimate).** The falling water delivers about 19-31 kJ per kg of boulder. The drum spent about 2 kJ per kg for each km. If a tenth of the fall's energy reached the stones, the loss would be about 10-15 percent, near our middle case. If all of it did, 60-80 percent. No measurement of that share was found.

**Limits**
- The pool sizes are assumed. The drum tumbled 11 cm granodiorite, not limestone boulders.
- Real pools do mill trapped rock: at Mason Dam, "violent turbulence continually 'ball mills' the rocks" (Bureau of Reclamation, PAP-1175, abstract). There, rocks stayed trapped when the gates were less than half open. At full flow they may wash out.
- Only the main fall is counted. Pools under smaller falls downstream could add more.

## What was wrong in the eddy notes
| Error | Correction |
|---|---|
| `model/eddy_wear.py` claimed to test eddies but used only the river's average flow | Eddy added (double the local speed). Sand then wears off under 0.13 percent per km in 11 of 12 cases, 1.6 in the slowest-moving. **Same answer: resting boulders gain little** |
| Churning in the pool under the falls was left out | This test |
| "Our law also already includes any potholes drilled at Canyon Lake" | **Wrong.** The reach that set our law has no flutes or potholes (Lamb & Fonstad 2010). The large ones, 10-25 m wide, are in the lower reach, in rock that "collapses under the blow of a rock hammer". Pothole drilling is therefore extra to our law |
| Holes were counted by volume, across the ledge's full 450 m width | Too strict if a slot is enough. See below |

**Holes in single file (hand estimate).** If holes only had to join into a slot along the 74 miles:

| Hole width | Holes needed, ledge pace 0.08 (top of our estimate) | At 0.04 (bottom) |
|---|---:|---:|
| 10 m | 1,300 | 6,600 |
| 25 m, the widest at Canyon Lake | **about 530** | 2,600 |
| 100 m | 130 | 660 |

With 20 percent mud and an even release. **So hundreds of holes could matter to blocker 5, but only at the kind end,** with every hole 160 m deep and a 25 m slot enough to drain the ledge. Neither is shown. With 10 percent mud about 1,600 are needed at 25 m.

**What the fluted walls say.** They prove that sand-laden water wore the rock. They also suggest that rock was *not* torn out there: at Canyon Lake the plucked, well-cracked reach has no flutes. So flutes support drilling, but not the fast plucking our model uses in the basement.

## What would move blockers 4 and 5
1. **Height of the flutes and potholes above the river** in the Granite Gorges. No figures found. Well above any known flood would show the great flood drilled there.
2. **A measured drilling speed** in hard rock at high flow. Blocker 5 needs a 160 m hole within about 2 years.
3. **How much of a waterfall's energy reaches the stones in its pool.** This would settle the size of m.
