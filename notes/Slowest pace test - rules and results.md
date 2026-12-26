# How slowly could the falls move and still finish? Rules and results

Approved by Ray, 2026-12-26. A test of the one model, for blocker 4. The old figure, 0.49 of our cutting law, came from clear water and 600,000 km3 over 5 years.

Code: `model/slowest_pace.py`. Results: `data/dem/slowest_pace*.json`.

## Rules, fixed before running
Water at 3,000 m, helpful rock, 10 and 20 percent mud, grinding 5 and 2.4 percent per km. Two set-ups: a steady release over 3 years (granted), and an outlet held at 400 m (granted) with 30 m small dams holding clear water. The slowest share of our law that finishes is found by halving between 0.2 and 1, to within 0.05. The same is done for a top speed, in m/day.

| Blocker 4 | Needs |
|---|---|
| **Becomes a concern** | Both set-ups finish at 0.24 of our law, the lowest reading of upper Grand Coulee, the only site with flow like ours |
| **Eased** | Both finish below 0.49, the old figure, with 20 percent mud or less |
| **No change** | Otherwise |

Known before writing this: at half pace, 20 percent mud and 5 percent grinding, the 400 m outlet already stopped at 252 miles. So a downgrade was not possible in that set-up. The test measures how far off it is.

## Result: no change by the rule, and less room than we thought
Slowest share of our cutting law that finishes (the next step down, 0.05 slower, fails).

| Mud | Grinding per km | Steady release, 3 years | Outlet held at 400 m |
|---|---:|---:|---:|
| 20% | 5% | **0.60** (2.9 yr) | **0.65** (3.8 yr) |
| 20% | 2.4% | 0.75 (2.9 yr) | 0.75 (3.0 yr) |
| 10% | 5% | 0.70 (3.0 yr) | 0.75 (3.5 yr) |
| 10% | 2.4% | **1.0: no room at all** | 0.95 (3.5 yr) |

**Top speed** (steady release, 5 percent grinding): the falls must be free to reach somewhere between 427 and 511 m a day, with 10 or 20 percent mud. Held to 427, the cut stops at 199-212 miles.

- **Why the old 0.49 was too kind.** That run had 600,000 km3 of water; this one has about 310,000. With less water there is less time to spare.
- **Against the evidence:** upper Grand Coulee gives 1.4-1.7 of our law at 750-940 m a day, if its timing is right. That would be enough. On its lowest reading, 0.24, the cut fails everywhere.
- **More mud and faster grinding both help,** but neither gets the need near 0.24.
- **Half the time step** (steady release, 20 percent mud) gives the same limits.
- **Not tested:** releases over 4 years, ordinary rock, other water levels.
