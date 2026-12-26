# How long must the water take to leave? Rules and results

Ray's question (2026-12-26): the cut finishes in about 3 years, so should the water leave over 2-3 years, not 3-4? This checks the one model. It is not a new version.

Code: `python -m model.release_time`. Results: `data/dem/release_time.json`.

## Rule, fixed before running
The overview's timeline run, with its even release (granted) spread over 1.5 to 4 years.

| Outcome | Needs |
|---|---|
| **"2-3 years" is right** | With 10 percent mud and 5 percent grinding, releases over 2, 2.5 and 3 years all finish, also at half the time step |
| **Right in part** | Some of those finish |
| **Wrong** | None finish |

Slower grinding (4, 3 and 2.4 percent per km) and 20 percent mud are run to show how firm the answer is.

## Result: "2-3 years" is right
Years to finish both canyons, or miles cut of 290. Helpful rock, six lakes, even release granted.

| Release over | 5%, mud 10 / 20% | 4%, mud 10 / 20% | 3%, mud 10 / 20% | 2.4%, mud 10 / 20% |
|---|---:|---:|---:|---:|
| 1.5 years | 1.41 / 1.21 yr | 1.47 / 1.26 yr | 207 mi / 1.34 yr | 192 mi / 1.43 yr |
| 2 years | 1.75 / 1.50 yr | 1.84 / 1.58 yr | 223 mi / 1.69 yr | 203 mi / 1.79 yr |
| 2.5 years | 2.08 / 1.78 yr | 2.19 / 1.87 yr | 2.37 / 2.01 yr | 212 mi / 2.14 yr |
| 3 years | 2.37 / 2.01 yr | 2.50 / 2.12 yr | 2.71 / 2.29 yr | 2.92 / 2.45 yr |
| 3.5 years | 2.61 / 2.20 yr | 2.76 / 2.33 yr | 3.01 / 2.53 yr | 3.27 / 2.72 yr |
| 4 years | 2.83 / 2.38 yr | 3.01 / 2.53 yr | 3.30 / 2.75 yr | 3.58 / 2.98 yr |

- **Half the time step** gives the same finish times for 2, 2.5 and 3 years (5 percent grinding, 10 percent mud).
- **A shorter release cuts sooner,** because more water passes each day. Too short, and slow-grinding boulders are left behind when the water is gone.
- **How long the plugs must hold:** until the crest is cut, 1.5-2.0 years for releases of 2-3 years at 5 percent grinding, and up to 2.7 at 2.4 percent.
- **Not tested here:** ordinary rock, which already fails with a 4-year release, the strictest grinding estimate (1.3 percent), and what could provide an even release. Blocker 1 stays open.
