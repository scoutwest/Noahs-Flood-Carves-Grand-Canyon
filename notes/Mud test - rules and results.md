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
