# Drill holes and mud working together on the basement ledge (Ray's idea, 2026-12-30)

Blocker 5. A test of the one model, not a new version.

## Rules, fixed before running
**The idea.** Eddies reach the basement early and drill holes. The holes weaken the ledge. Muddy water then wears and breaks up the weakened rock faster than it could sound rock.

**How it is put in** (`model/holes_mud.py`)
- *Holes:* drilling starts at each mile when the main fall has passed it, at *d* metres a day. Holes take up a fifth of the river's length on the ledge (assumed).
- *Weakening:* the ledge's step speeds up by 1/(1 - 0.2 x depth share)^3. One power for rock already gone, two for the weaker rock left between holes (wear goes as 1/strength squared, Sklar & Dietrich). With full-depth holes that is 1.95 times. **An assumption, on the kind side:** the holes are treated as thinning the rock everywhere.
- *Mud wear:* the ledge's whole top is lowered at *w* metres a day behind the main fall.
- *Base pace of the ledge's step:* our estimate, 0.04-0.08 of our law.

| Rates | w, m/day | d, m/day | Source |
|---|---:|---:|---|
| **Long** | 0.04 | 0.04 | Da'an gorge, Taiwan: the fastest in our notes held for years, in weak rock |
| **One hour** | 0.08 | 1.0 | Höllental gorge 2020: muddy flood, hard limestone. Average of the walls, 3.4 mm in an hour; best 10 m section, 43 mm in an hour |

**Test:** all 74 miles slow, helpful rock, water at 3,000 m, even 3-year release (granted), 4 years at most, 10 and 20 percent mud.

| Blocker 5 | Needs |
|---|---|
| **Weakened** | Finishes from a base pace of 0.04 with the **long** rates, at 10 and 20 percent mud, full and half step |
| **Eased further** | The same with the **one-hour** rates |
| **No change** | Otherwise |

"Working together" is shown if both forces need a slower base pace than either alone.

## Result
**No change by the rule, but this is the best result yet for blocker 5.** If eddies drill at the one-hour Höllental rate, the ledge pace needed falls inside our own estimate (0.04-0.08). It does not reach the 0.04 the rule asks for. Results: `data/dem/holes_mud_*.json`.

**Ray is right on timing.** In the model the main fall uncovers the basement early, leaving years of flow over it:

| | Lower gorge uncovered | Upper gorge uncovered |
|---|---|---|
| 20% mud | month 2 to 6 | month 17 to 20 |
| 10% mud | month 3 to 8 | month 20 to 24 |

**Slowest base pace that finishes** (share of our law, even 3-year release granted)

| | 10% mud | 20% mud |
|---|---:|---:|
| Neither force | 0.12 | 0.09 |
| **Long rates** (0.04 m/day): holes / mud wear / both | 0.11 / 0.12 / 0.11 | 0.09 / 0.09 / 0.09 |
| **One-hour rates** (holes 1 m/day, wear 0.08): holes / mud wear / both | 0.07 / 0.12 / **0.06** | 0.05 / 0.09 / **0.05** |

**Do they work together?** Yes, but not mainly by mud wearing the weakened ledge; that adds 0.01 at most. Thicker mud helps by finishing the main cut sooner, which leaves more time for the ledge. Holes then make better use of that time. From 0.12 with neither, thicker mud alone gives 0.09, holes alone 0.07, and both 0.05.

**How much rests on the assumptions** (both forces, wear 0.08 m/day)

| Changed | 10% mud | 20% mud |
|---|---:|---:|
| As above: 1 m/day, a fifth of the length, power 3 | 0.06 | 0.05 |
| Drilling 0.3 m/day | 0.09 | 0.07 |
| Holes a tenth of the length | 0.09 | 0.07 |
| No weakening of the rock between holes (power 1) | 0.10 | 0.08 |
| Holes three tenths of the length | 0.05 | **0.04** |

- **Most of the gain is the weakening,** not the rock the holes remove. That part is assumed, not measured.
- **Mud wear alone cannot do it:** at a base pace of 0.04 it fails even at 0.3 m a day, with or without holes. The deepest part of the ledge is 375 m.
- **Checks.** All four "both" cases finish at half step (3.8-4.0 years). With neither force the results match the fall-pool test.

**Could eddies drill 1 m a day?** By the wear law in `model/grind.py`, stones at 1 percent by volume hitting mean-strength schist at 10 m/s drill about 1.1 m a day with the laboratory constant, but 0.08 with the one fitted to granite in a tunnel. At 6 m/s it is 0.25 and 0.02. **Possible, not shown.**

**How many holes?** A fifth of 74 miles is about 950 holes 25 m wide, in single file. To weaken the whole ledge across its 450 m width would take about 17,000.

**Limits**
- The Höllental rate lasted one hour, in limestone, and part of it was loosened blocks coming away. We hold it for 1.5 to 3 years in schist and granite.
- That paper measured walls, not the bed, and its flow carried sand, gravel and boulders, not fine mud.
- Chemical dissolving was not counted.
- With the outlet held at 400 m instead of an even release: not run.

**Small fix to `model/ledge.py`:** where the ledge's top is worn down ("down"), its step now crosses rock already at river level at full speed. Results without that option are unchanged.

*Update, same day: a drilling speed of about 2 m a day was found in granite, but measured holes stop at about 100 m. See the [drilling speed search](<Drilling speed search - Kariba and Ricobayo.md>).*

## What would downgrade blocker 5
1. **A drilling speed of about 1 m a day, measured over days or longer, in hard rock.** Best leads: scour holes below dams, such as Kariba, with depth surveys between floods.
2. **A field count of potholes in the Granite Gorges:** how many per mile, how wide, how deep, how high. About 30 percent of the river's length would be enough at 20 percent mud.
3. **A test of how fast holed rock wears** against sound rock.
