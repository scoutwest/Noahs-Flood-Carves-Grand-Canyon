# Would our larger flow keep drilling? Published scour formulas (2026-12-30)

Blocker 5. Follows the [Swiss cheese test](<Swiss cheese test - rules and results.md>). A test of the one model, not a new version.

## Rules, fixed before running
**Question.** Would the flood over the ledge keep drilling at 2 m a day or more, down to 100 m, for months?

**Formulas** (US Bureau of Reclamation manual, chapter D-1): Veronese 1937 and Mason & Arumugam 1985 for how deep a pit gets. Drilling speed from energy: rock removed per joule at Ricobayo, best and ordinary seasons. Depth decay from the standard result that a jet keeps its strength for about six times its thickness.

**Checked first.** Each formula must give the known pits at Ricobayo (about 50-100 m) and Kariba (70-85 m) to within a factor of 1.5. One that fails is shown but not relied on.

**Drops tried.** (a) none but the river's own speed (its velocity head); (b) 15 m; (c) 54 m, the model's main fall. The flow is the model's own over the ledge, 470-980 m2/s.

**Field check.** Pits left by the Scabland floods, the only rock floods with flow like ours.

| Answer | Needs |
|---|---|
| **Yes** | 100 m below the ledge's top and 2 m a day or more, with drop (a), by every formula that passes its check, and the Scabland pits do not contradict it |
| **Yes, if there are falls** | The same, but only with (b) or (c) |
| **No** | Neither |

**Blocker 5:** *eased further* if the answer is "yes" and the ledge then finishes from 0.04 at 10 and 20 percent mud. *Weakened* still needs rates measured over months; a formula is not a measurement.

## Result
**One pit at a time: probably yes. A fifth of the ledge at once: only if the basement breaks as easily as the limestone at Canyon Lake.** By the rule the answer is not a "yes", so blocker 5 does not change. Code: `model/scour_depth.py`. Results: `data/dem/scour_depth.json`.

**1. The formulas failed their check.** Both had to match both sites.

| Pit | Seen, m | Veronese, middle (range) | Mason & Arumugam, middle (range) |
|---|---:|---:|---:|
| Kariba | 70-85 | 57 (43-71), passes | 76 (62-88), passes |
| Ricobayo | 50-100 | 14 (0-31), fails | 32 (11-51), fails |

They come out too **shallow** at Ricobayo, so they err against us there. Flows, drops and water depths at both sites are partly our own readings, not published values.

**2. How deep and how fast one pit would go in our flood** (metres below the rock surface)

| Flow, m2/s | Drop | Veronese | Mason & Arumugam | Speed, m/day |
|---:|---|---:|---:|---:|
| 530 | None: the river's own speed, 12 m/s | 46 | 101 | 2-7 |
| 530 | 15 m | 60 | 96 | 4-14 |
| 530 | 54 m | 95 | 93 | 16-52 |
| 802 | None: own speed, 14 m/s | 64 | 130 | 5-15 |

- **Our flow keeps its strength with depth.** Ricobayo's sheet of water was about a metre thick or less, and faded within metres. Ours is some 40 m thick. If turned down into a pit it would still carry about 1,200 kW/m2 at 100 m, against a threshold of about 540-1,070 for basement with ordinary cracks (4,900 for the worst).
- **These treat the whole flow as turned down into the pit.** Real eddies turn only part of it. Favourable.

**3. Field check: the Scablands do not contradict it.** Floods with flow like ours left "deep potholes, 10 to 100 m in width", relief of 30-100 m, and Rock Lake, 30 m deep (Baker 2009). They are credited to standing whirlpools (kolks) plucking cracked basalt, with no waterfall needed. **This is real support for Ray's eddies,** and for the pit widths needed. The depths seen are nearer 30 m than 100, from floods lasting days, in rock that splits into columns.

**Shallower pits still work.** With 30 m benches instead of 100, the pace needed rises by only 0.005-0.015 (timing sum).

*Corrected 2026-12-31: the table below spreads the river's energy over its full width, about 4.8 km. The ledge is 450 m wide, and a slot gathers the flow (Ray). Divide the figures by about 3: 6-7 percent for easy rock and 92-353 percent for rock like Ricobayo's, at 20 percent holes. See [eddies and mud](<Eddies and mud together - rules and results.md>).*

**4. The catch: energy for all the holes at once.** Behind the main fall the river gains energy only from its slope, 1.3 m per km. Share of *all* that energy needed to drill at 2 m a day:

| Holes, share of the ledge | Rock as hard to remove as Ricobayo's granite | Rock as easy as Canyon Lake's limestone |
|---|---:|---:|
| 6% | 80-310% | 5-6% |
| 13% | 170-670% | 12-14% |
| 20% | 270-1,020% | 18-21% |

- **Over 100 percent is impossible.** At Ricobayo's energy cost, 2 m a day over a fifth of the ledge cannot be kept up. Even 6 percent would take nearly everything the river has.
- **At Canyon Lake's cost it is possible,** using a fifth of the river's energy.
- **Which is the basement?** Its cracks are 1 m apart or less in 22 or 23 of 23 outcrops (Bursztyn 2015, 8.4), like Canyon Lake's beds of about 0.7 m. Ricobayo's are 0.3-3 m. That leans toward easy. But it is schist and granite with steep cracks, not flat limestone beds with layers to slide on. **Not known.**

**So the Swiss cheese figures for 2 m a day hold only for easily broken basement.** The energy cost was not counted there.

**5. If it is easily broken:** at 5 m a day, 20 percent holes and 100 m benches, the pace needed is about 0.04 with 10 percent mud and 0.035 with 20 percent. Both meet the 0.04 mark. (Full model with no depth limit gives 0.04 and 0.03; the bench penalty is from the timing sum.) That speed would take about half the river's energy at Canyon Lake's cost.

## What would settle it
*Partly answered 2026-12-31: granite along a fault at Copeton Dam broke at about 1.5 billion joules per cubic metre. See [Copeton](<Copeton Dam - energy to break granite.md>).*

**How much energy it takes to pluck cracked schist or granite.** One number now decides blocker 5: near Canyon Lake's 0.35 billion joules per cubic metre, it is weakened; near Ricobayo's 5-17 billion, holes cannot be widespread. Best leads: unlined spillways in schist, gneiss or granite with cracks under 1 m, where rock lost, flow and days are all recorded. **Oroville 2017 is in our files.** It has the flows and dates day by day, in amphibolite. A quick search of the report found only a rough forecast of the material moved (2-3 million cubic yards, line quoted from the emergency), not a survey, so a measured volume is still needed. Much of what went was weathered rock (8.8), which would make it look easier than fresh basement.

## Sources
- US Bureau of Reclamation, *Best Practices*, chapter D-1, equations D-1-10 and D-1-12 (in our references).
- Baker 2009, "The Channeled Scabland: A Retrospective", *Annual Review of Earth and Planetary Sciences* 37. **Searched, key passages read.** https://fop.cascadiageo.org/pacific_northwest_cell/2018/Background_Literature/Baker2009TheChanneledScablandRetrospective_AnnualReview.pdf
- The six-times-thickness rule for jets is a standard textbook result, from memory.
