# Inner gates test: could rock gorges inside the reservoir let the water out slowly?

A test of one possible answer to blocker 1 in the one model. **Not a new version.** 2026-12-26. Code: `python -m model.inner_gates`.

## The idea
The high country is several bowls joined by gorges in solid rock, such as the Green River's gorge through the Uinta Mountains. The Kaibab outlet's loose walls wash open, but these gorges would not. If they held back enough water, they could feed the canyon for years after the main pool was gone.

## Rules, fixed before running
Water at 3,000 m. The main pool is taken as gone at once, so each bowl drains freely through its narrowest place. Two terrains: **today's**, and **gorges not yet cut** (every valley narrower than 10 km and deeper than 100 m filled to its rims).

| Verdict | Needs |
|---|---|
| **Help** | Bowls hold at least 54,000 km3 above the 2,293 m crest, and take a year or more to let out half of it. This is what loose walls need (8.22) |
| **Weak** | At least 5,490 km3 (the 30 m small dams), and a year or more for half. This helps only an outlet already held to 400 m |
| **Fail** | Less water, or it leaves faster |

If a bowl is shut by an uncut rock sill, its water waits until the sill is cut. That is the rock sill problem again (8.25), so it passes only if the sill lasts a year or more by the same cutting law.

## Result: fail, by a factor of hundreds

| Bowl | Water above the crest, km3 | Time to let out half: today's gorges | Gorges not yet cut |
|---|---:|---:|---:|
| Uinta Basin, with the Green River Basin behind it | about 60,000 | under 1 day | under 1 day; 90 percent in 4 days |
| Green River Basin, Wyoming | about 24,000-39,000 | under 1 day | under 1 day; 90 percent in 6 days |
| Grand Valley | about 9,000 | under 1 day | under 1 day |
| Gunnison and Uncompahgre | about 5,000-6,000 | under 1 day | under 1 day |
| Middle Park | about 700-1,300 | under 1 day | under 1 day; 90 percent in 15 days |
| San Juan Basin, Little Colorado | no narrow place found | - | - |

- **Why it fails.** There is enough water, but the gorges are not the way out. At 2,500 m and higher the water stands far over their rims, and even the narrowest places are tens to hundreds of km wide.
- **Uncut gorges trap little.** At most about 7,000 km3 above the crest stays behind a sill, at about 2,300-2,400 m. That is an eighth of what loose walls need, and a rock sill gives way in months (8.25).
- **The times are the fastest possible.** They use free critical flow with no friction and nothing standing below. Even 50 times slower, half would be gone in about three weeks.
- **Limits.** Floors come from a grid of about 370 m, with narrows measured on 2 km cells, so slots narrower than that are only averaged. Water below the 2,293 m crest was not counted. The volumes come from whichever bowls lie behind the narrowest place, so they overlap and must not be added.
