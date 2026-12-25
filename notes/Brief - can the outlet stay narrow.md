# Brief: can the outlet stay narrow?

**For a new session. Written 2026-12-25. Delete this file when the work is done and recorded.**

Read first: the main document, [Noah's Flood Carves Grand Canyon](<../Noah's Flood Carves Grand Canyon.md>), Sections 0, 8.22, 8.15 and 8.11.

## The target

**Flood water only, held at 3,000 m behind plugged gaps, cuts both canyons in 3-4 years.** No rain is needed. It is a target, not a proven result.

## Ground rules from Ray

- High power over a short time: 3-4 years, or 1-2 if possible.
- The Flood supplies the water. Ordinary rain is a bonus, not a requirement.
- **Do not propose versions that take decades.** Earlier sessions drifted there by trading time for shorter plugs and less rain.
- Fix the pass/fail rules before running. Report failures plainly.

## The main question

The water must leave through an outlet about 100-200 m wide at first. If the outlet is 400 m or wider, the water is gone before the canyon is cut. **Would a flow some 700 m deep, at about 70 m/s, leave it that narrow?**

So far the width has always been typed in. Work it out instead: how fast does the outlet widen, compared with how fast it cuts down?

## What we know (helpful rock, no rain)

| Case at 3,000 m | 100 m outlet | 200 m outlet | 400 m outlet |
|---|---|---|---|
| Simple model: outlet cuts down; no limestone, no lakes | 3.2 years | 2.7 years | Stops in Marble Canyon |
| Full model: limestone and 20 lakes; outlet does not cut down | 4.3 years | Stops 3 miles short | Stops at mile 197 of 290 |
| Outlet free to be as wide as the river makes it, simple model | Stops at 87-95 miles, whatever width it starts at | | |

## Tasks

1. **Widening.** Give the outlet its own width that grows with time, using the project's own erosion laws on its walls. Cover the range of rock inputs. Look for real narrow outlets cut by great floods, and how wide they became for their flow. **Look for evidence against as well as for.**
2. **Everything in one model.** The limestone, the 20 lakes and an outlet that cuts down and widens. No run has had all of these together.
3. **Bad cases at 3,000 m**, none run yet: each helpful rock input taken away in turn, middle rock, half pace, falls never faster than 85 m/day, 74 slow basement miles, no falls in the limestone, no lakes.
4. **Stretch goal:** how close to 1-2 years can it get, and what water level and plugs would that take? An even outflow gives 1.7 years at 3,000 m and 0.6 at 3,500 (8.15).

## Suggested rules (settle them before running)

| Test | Pass | Weakened |
|---|---|---|
| Outlet width | Worked out, not typed in, and both canyons cut in 4 years or less, for starting widths over a factor of 2 | Same, in 5 years or less, or only with the most favorable wall rock |
| Rock | Works with one helpful input instead of three | Works with two |

If the outlet fails, say so, and say what would have to be true for it to work. Do not swap in a slower version.

## Code

- `model/coupled_notch.py`: lake level, outlet, route and main fall together. `gap` fixes the outlet width; `None` gives the river's own width, 3 x (flow)^0.5, up to 5 km.
- `model/flood_only.py`: the 8.22 runs. `go()` is the full model with the limestone, the lakes and a level pool. Run a part with `python -m model.flood_only full 3`.
- `model/ledge.py`: the full cutting model that `go()` calls.
- `model/brimful.py`, `model/plugged.py`: earlier versions, useful for checking that nothing has broken.

Checks that should still hold: the 3,000 m, 100 m outlet case gives 3.2 years in the simple model and 4.3 in the full one with 20 lakes.

## Cautions

- An earlier self-cutting outlet failed: 1 of 240 random runs reached the lake (8.11; notebook 11AB).
- The full model counts 50,000 km3 of the 83,000 or more stored below the Kaibab crest. If that is changed, say so, and give both results.
- The plugs would be up to about 1,250 m tall. That is a separate blocker; do not try to solve it here by lowering the water and adding time.

## When finished

Show Ray a short table of results and remaining blockers before changing the target or the plain-language overview. The overview still tells the older version, 2,700 m with 10 m of rain a year, and will need a rewrite if this target passes.
