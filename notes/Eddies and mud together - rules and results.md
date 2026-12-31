# Eddies and mud working together (Ray's idea, 2026-12-31)

Blockers 1, 3, 4 and 5. A test of the one model, not a new version.

## The idea
Eddies and mud together cut rock faster than either alone. Ray added that floods do most of the wall cutting, and that in narrow slots eddies spend their force on the walls.

**Two gaps found in our code**
1. **Lift.** Blocks weigh less in mud. The model counted this for *carrying* boulders, but not for *pulling blocks loose*. It counted only mud's harder push (1.17 times at 10 percent mud, 1.33 at 20). The missing gain is **1.11 times at 10 percent and 1.25 at 20**.
2. **Slots.** The energy budget for drilling holes spread the river's energy over its full width, about 4.8 km. The ledge is about 450 m wide, and a slot cut into it gathers the flow.

**The assumption.** Cutting pace is taken to rise in step with the lift gain. This follows if the flood's carrying power sets the pace, as Lamb & Fonstad suspect (8.8). **It is not measured.**

## Rules
No new rules. The marks are those already fixed in the slowest-pace, Swiss cheese and fall-pool tests. **A rough scratch run was done before this test, so its results were not a surprise.** That scratch run first counted mud's push twice; the figures here do not.

## Result
**Everything tested moves in the model's favour.** Every gain in the tables rests on the assumption above. Blocker 3 became a concern (Ray); the other labels stay. Code: `model/lift.py`; the switch `LIFT` in `model/muddy.py` is **off** unless asked for, so older tables can be repeated. Results: `data/dem/lift.json`, `lift_check.json`, `scour_depth.json`.

All use an even 3-year release or an outlet held at 400 m, both **granted**.

### Blocker 4: share of our cutting law needed

| Mud | Grinding per km | Even release, before / with lift | Held at 400 m, before / with lift |
|---|---:|---:|---:|
| 10% | 5% | 0.70 / 0.62 | 0.72 / 0.66 |
| 10% | 2.4% | 1.0 / 0.90 | 0.94 / 0.84 |
| 20% | 5% | 0.56 / **0.46** | 0.64 / **0.54** |
| 20% | 2.4% | 0.72 / 0.58 | 0.72 / 0.60 |

**Mark missed.** "Eased" needs both below 0.49 at 20 percent mud. The held outlet stops at 0.54.

### Blocker 5: ledge pace needed (our estimate is 0.04-0.08)
Holes take up a fifth of the rock, in 100 m benches.

| Drilling | 10% mud, before / with lift | 20% mud, before / with lift |
|---|---:|---:|
| No holes | 0.115 / 0.098 | 0.09 / 0.065 |
| 0.24 m/day (measured over a season) | 0.09 / 0.078 | 0.068 / 0.048 |
| 2 m/day (measured over 10 days) | 0.045 / **0.040** | 0.035 / **0.025** |

- **"Eased further" is met, only just:** it needs 0.04 at 2 m a day with both muds.
- **"Weakened" is missed:** it needs 0.04 at 0.24 m a day with both. At 20 percent mud it is close.
- These are full-model runs with no depth limit, plus the penalty for 100 m benches from the timing sum (0.0025-0.0225).

### Blocker 3: grinding needed, ordinary rock, percent per km

| Mud | Even release, before / with lift | Held at 400 m, before / with lift |
|---|---:|---:|
| 10% | 3.75 / 3.25 | not firm / 4.5 |
| 20% | 2.5 / **2.0** | 3.5 / **2.0** |

- **The "concern" mark is met, if the assumption holds.** It asks that 2.5 percent finish in both set-ups at 20 percent mud. It does, at full, half and quarter step, and with ground rock counted as sand.
- **Decided 2026-12-31 (Ray): blocker 3 is now a concern** (main document, 8.9).
- **Two cautions.** Mud may slow grinding by up to two-thirds, which is not in this test. And 2.5 percent is the bottom of our own estimate, not a measurement on boulders.
- "Not firm": 5.25 finished at full step and failed at half step.

### Blocker 1: loose outlet walls, miles cut of 290

| Mud | Grinding | No small dams, before / with lift | 30 m small dams, clear water |
|---|---:|---:|---:|
| 10% | 5% | 168 / 192 | 199 / 219 |
| 10% | 2.4% | 129 / 138 | 141 / 146 |
| 20% | 5% | 220 / 228 | 250 / **281** |
| 20% | 2.4% | 160 / 182 | 172 / 194 |

**Still open.** Every case goes further and none finishes.

## Slots and the energy budget
As a 450 m slot deepens to 100 m it gathers about half of the flow. Energy per square metre rises from 1 to 5 times, 2.9 on average (flow 530 m2/s; at the largest flow, 3.5 times at 100 m).

**Share of the river's energy needed to drill at 2 m a day**

| Holes, share of the ledge | Like Canyon Lake's limestone, before / corrected | Like Ricobayo's granite, before / corrected |
|---|---:|---:|
| 6% | 5-6% / 2% | 80-310% / 28-106% |
| 13% | 12-14% / 4-5% | 170-670% / 60-229% |
| 20% | 18-21% / **6-7%** | 270-1,020% / **92-353%** |

- **Tough granite is now borderline at best,** not impossible. In its ordinary seasons it is still out of reach.
- **The gain comes only as the slot forms.** Before that the old figures apply.
- **Walls.** They are about 2 percent of the wetted surface of the wide river, 31 percent in a slot 450 m wide and 100 m deep, and 69 percent in one 90 m wide. So Ray is right about slots. This mostly widens them. Canyon studies report plunging currents that scour the floor and undercut the walls (search summaries only).

## What works against it
- **Mud cushions small grains.** Impacts are damped below a Stokes number of about 30-100 (Lamb et al. 2008; Scheingross et al. 2014). By our estimate, mud ten times as sticky as water stops 0.3 mm sand from wearing rock. Cobbles still work. So mud helps plucking and hurts sandblasting.
- **Stiff mud kills eddies.** By a rule of thumb (from memory), flow at 12 m/s stays turbulent up to a mud strength of about 300 Pa. Measured muds run from 1 to 700.
- **Stiff mud may plug narrow cracks,** so pressure cannot get under the blocks.
- The breaking threshold was left as it was, though lighter blocks should lower it. That is on the strict side.

## What would settle it
1. **A measured plucking rate in muddy against clear water,** in a flume with loose blocks. This is the assumption everything here rests on.
2. The strength of the Flood mud, in Pa.
3. The energy needed to pluck cracked schist or granite, as before.

## Sources
- Lamb, Dietrich & Sklar 2008 and Scheingross et al. 2014 (both in `refs/abrasion`). **Key passages read.** Neither covers plucking.
- Hurson et al. 2022, "Amplification of Plunging Flows in Bedrock Canyons", *Geophysical Research Letters*. **Search summary only.** https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2022GL098487
