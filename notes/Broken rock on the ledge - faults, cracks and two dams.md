# How much of the basement ledge is broken like Copeton's slot? (2026-12-31)

Blocker 5. Follows [Copeton](<Copeton Dam - energy to break granite.md>). Code: `model/basement_faults.py`. Results: `data/dem/basement_faults.json`. No pass/fail rule was fixed first; this is a survey.

## Result
**No label change.** Mapped faults touch about an eighth of the ledge. Its cracks are as close as Copeton's or closer. In a slot our flood is as strong, per square metre, as Copeton's floods. **But at Dartmouth Dam similar rock took similar power for months and lost only a metre or two.** So power and crack spacing alone do not decide it.

## 1. Faults (USGS digital maps)

| Share of the river's length | Upper gorge, 34 mi | Lower gorge, 40 mi | Both |
|---|---:|---:|---:|
| Within 50 m of a fault (rough) | 3% | 10% | 7% |
| **Within 100 m** | 7% | 18% | **13%** |
| Within 225 m, half the ledge's width | 16% | 38% | 28% |
| Fault running along the river, within 100 m | 1% | 10% | 5% |
| Crossings | 13 | 21 | 34 |
| Longest stretch with no crossing | 8.8 mi | 5.3 mi | |

- **Too little length:** earlier runs need about two-thirds of the ledge to cut fast (8.8).
- **Enough places:** the pothole test needed a starting point open downstream about every 11-13 miles. Crossings are closer than that. **Whether any is open downstream is not shown.**
- **Most like Copeton's slot:** Three Springs fault (miles 224-226) and Meriwhitica fault (about 258), which run along the river.
- Many of these faults are mapped as hidden. Bands of shattered rock too small for the maps are not counted.

## 2. Cracks

| Rock | Spacing |
|---|---|
| Copeton, beside and in the slot (as left in 2014) | mostly 0.6 to over 2 m; RQD 25-50 percent in the slot |
| Dartmouth, granitic gneiss | mostly 0.1-1 m |
| **Our basement, 23 outcrops** (Bursztyn 2015) | **1 m or less in 22; under about 0.3 m in 8** |

## 3. Power on the rock, kW per square metre

| Place | Power | Rock lost |
|---|---:|---|
| Dartmouth, flat benches | about 1-2 | under 0.5 m, except in shears |
| **Dartmouth, steep faces** | **about 20-60** | **"extensive": wedges 1-2 m deep, over about 197 days of spills** |
| Copeton slot, average of each 1976 flood | 17-33 | 20-30 m in 18 days |
| Our flood, wide river over the ledge | 8-9 | |
| **Our flood, in a 450 m slot** | **23-26 on average, 39-45 at 100 m deep** | |
| Our flood, at a 54 m fall (spent over 100 m) | about 3,300-3,700 | |

**For us**
- In a slot our flood matches Copeton's.
- At any fall standing on the ledge it is about 100 times stronger than either dam. No measurement exists at that power.
- Dartmouth's flows were at most 227 m3/s, and loose blocks shielded its benches.

**Against us**
- **Dartmouth's faces had Copeton's power for some ten times as long and lost about a tenth of the depth.** Its rock is the closest match to ours.
- The thesis's flow model spreads the water evenly; in fact it ran in channels, so parts of the faces saw less.
- What Copeton had and Dartmouth lacked: a fault running *with* the flow, long flat sheet cracks, and high natural stress.

## What decides it now
Whether the basement's blocks can slide out: long, flat or downstream-leaning cracks, or shattered bands running along the river. **Mile 246, Spencer Canyon, has both flat and downstream-leaning cracks** (Water-Supply Paper 556), and sheeting is reported at miles 104-107. The dips at miles 236-240 are still missing.

## Sources
- Pells 2016 (see Copeton), Appendix B.6 and the engineering geology report, section 6. **Dartmouth sections read.** Powers read by eye from Figures B.122 and B.128.
- USGS maps I-2688, I-2766 and SIM 2900; Bursztyn 2015 (`model/joints.py`).
