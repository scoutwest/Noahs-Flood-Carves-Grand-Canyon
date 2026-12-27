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

## How long did it take to cut upper Grand Coulee? (searched 2026-12-26)

**Blocker 4 does not change. The best published count is enough for us, but it is disputed.** No newer study than 2024 was found.

**What we need.** Lehnigk et al. (2024) assume 100 hours of cutting per flood. The ranges cover a cut of 40 km (the field guide and the 2022 paper) or 59 km (implied by the 2024 paper's rates), and a flow of 2.6 or 3.1 million m3/s.

| Floods that cut it | Falls, m/day | Share of our law |
|---|---:|---:|
| 6 (their sediment estimate) | 1,600-2,360 | 3.8-4.9 |
| **15-19 (their upper limit)** | **505-944** | **1.2-2.0** |
| 30 | 320-472 | 0.76-0.98 |
| 45 | 213-315 | 0.51-0.65 |
| All 108 on record | 89-131 | 0.21-0.27 |

**So the cut must have taken no more than about 20-30 floods.** That covers both the share (0.75) and the top speed (430-510 m/day) today's model needs.

| Evidence | Points to | Weight |
|---|---|---|
| 89 flood beds upstream were laid down **after** the coulee was cut, out of 104-108 floods on record | At most 15-19 floods | **Best for us.** It rests on the order of the beds, not on dates. It holds only if all the cutting floods are in that record |
| Sediment estimate, 6 floods (Lehnigk et al. 2024) | Very fast cutting | **Not independent of our model.** It assumes the flood's power to carry rock sets the pace, as we do. The authors say that if breaking the rock was slower, the count is too low |
| Falls could topple the basalt columns: about 876 Pa on the brink, against about 440-867 Pa needed for a typical column (Lehnigk & Larsen 2022) | Falls can back up at this flow | Supports the mechanism, not the speed, and **only just** (below) |
| Waitt et al. 2021 field guide | "More than a hundred great floods during two or more glaciations, perhaps hundreds"; cutting "protracted" | **Not used as it stands (Ray, 2026-12-26).** Several ice ages need the long timescale, which P1 excludes. What remains is that the record of floods may be incomplete |
| Exposure dates, 17-14 thousand years | A single late episode | Not used: excluded by premise P1 |

**One ice age, not several (Ray, 2026-12-26).** This model does not use an ice age, and Ray's CKDT allows only one. That is a premise, not a finding, but it matters here:
- **It helps us.** The guide's extra floods come from earlier ice ages. With only one, every flood belongs to one series. If the record of 104-108 is complete, the 89 beds laid down after the cut leave at most 15-19, inside our limit.
- **What premises do not settle:** Lehnigk et al. say the record is incomplete and there were "likely more" floods. The 100 hours per flood is assumed. Both can be checked in the field, whatever one's timescale.
- **A question for CKDT, not for this model:** the lake beds between those floods hold about 1,800-2,600 fine layers. If each is a year, one ice age lasted at least that long. If not, they need another cause.

**Ray's two sources**
- **Lehnigk & Larsen 2022** (doi 10.1029/2021JF006135). Ray supplied the PDF; **method, toppling and discussion sections read.**
  - **It gives no flood count, no retreat speed and no flood length.** So it cannot settle blocker 4.
  - **The coulee is 40 km long,** so the 40 km figures above are the ones to use: 15-19 floods means 505-640 m/day, or 1.2-1.7 of our law. That still passes, but 19 floods is close to our top-speed limit (430-510 m/day).
  - **The falls only just topple.** The flood gives a median 876 Pa. A typical column needs 867 Pa at the base of Steamboat Rock and 440 at the top, or about 1,600 if the columns grip each other as much as the strongest estimate. The field guide's figure of 205 Pa, used here before, left out that grip.
  - **It rests on weak grip.** With the usual lab values for joined rock, 10-100 kPa, the columns would not topple at all. The authors answer that the canyons were in fact cut that way.
  - **Closer to our case than we knew:** columns 0.68-0.91 m wide, near our 0.65 m blocks. But the fall was 192 m high, and our leading fall is 54 m.
- **Bretz 1923** (read by searching its text): cataracts backed up and cut the coulees, and the erosion happened in a "very brief time". He gives no days or flood count. It supports the mechanism. The one-flood idea was later replaced by many floods.

**What would settle it:** evidence, independent of rock-carrying formulas, of how many floods passed before the falls broke through to the Columbia valley. Flood gravels below the coulee, in the Hartline and Quincy basins, are the place to look.

## Blocker 4 reframed, and the Tuttle Creek paper (2026-12-26)

**Ray's decision:** Grand Coulee no longer decides blocker 4, because its flood count may never be known. It stays as disputed support. The sections above are kept as the record.

**New question:** in cracked rock, does a waterfall keep speeding up as the flow grows, up to flows like ours?

| Blocker 4 | Needs (fixed before the paper was read) |
|---|---|
| **Becomes a concern** | Published measurements, without Grand Coulee, support at least 0.75 of our law and about 510 m a day at our flows |
| **Gets worse** | They show the pace levelling off below about 430 m a day |
| **No change** | Otherwise |

**Mathews et al. 1998, read in full.** Tuttle Creek spillway, Kansas, 1993: 21 days, peak 60,000 cfs, limestone over shale. Code: `model/tuttle_rate.py`. Results: `data/dem/tuttle_rate.json`.

| Step | Height, m | Average retreat, m/day | Greatest, m/day |
|---|---:|---:|---:|
| 1 | 1.8 | 1.9 | 1.9 |
| 2 | 1.9 | 1.2 | 1.9 |
| 3 | 1.2 | 1.9 | 3.6 |
| 4 | 4.6 | 1.2 | 3.0 |
| 5 | 2.3 | 0.5 | 0.9 |
| 6+7 | 8.0 | 1.8 | 2.5 |
| 8 | 5.5 | 2.5 | 4.0 |

These are the paper's distances divided by all 21 days. They agree with our earlier 2.7 m/day, worked out from the rock volume. Our law gives 24-62.

**Their equation:** R = exp(3.77 - 0.57 ln K) x [(qH)^(1/3) - 1.19 K^(1/2.25)], in feet and days. K is the rock's resistance to erosion: about 30-60 for steps 6+7, about 1,700-9,000 for our Redwall and Muav by the same kind of index.

| At our flows, 54 m fall | 200 m2/s | 300 | 500 | 700 |
|---|---:|---:|---:|---:|
| Our law, m/day | 314 | 412 | 579 | 724 |
| Equation, rock like Tuttle Creek's (K 30) | 128 | 148 | 177 | 199 |
| Equation, Redwall and Muav (K 1,700-9,000) | 0-8 | 1-10 | 2-13 | 3-15 |

**Checks of the equation**
- **It fails at Canyon Lake:** zero, though 7 m of limestone went in three days (65-85 m/day of retreat by our law, worked out, not measured). The rock strength used there, 14-86 MPa, is an unverified lead.
- **It fails at Ricobayo in strong rock:** zero for K of 1,000 or more, against 1.4 m/day measured.
- **At Tuttle Creek it overpredicts,** as its authors intended: 4-22 m/day for steps 6+7, against 1.8 measured.
- **Range:** it is drawn to (qH)^(1/3) = 40 and K = 200. Ours are 73-110 and 1,700-9,000.

**Result by the rule: no change, leaning against us.** Nothing here supports 0.75 of our law. But the equation keeps rising with flow, so it shows no ceiling, and it misses the one fast cut we know was measured. It cannot settle the question either way.

### Second Tuttle Creek paper: the pace collapsed with time (2026-12-26)

**Perlea, Mathews & Walberg 2010, read in full.** The PDF is named "1997", but it is their later paper. The 1997 one (ICOLD, Florence) has not been seen.

| Step | Height, m | First pace, m/day | Between | Last pace, m/day |
|---|---:|---:|---:|---:|
| 2 | 1.9 | 9.45 | | 0.12 |
| 3 | 1.2 | 7.92 | 0.85 | 0.16 |
| 4 | 4.6 | 12.2 | 9.94, 1.22 | 0.37 |
| 5 | 2.3 | 4.72 | | 0.06 |
| 6+7 | 8.0 | | 3.05 | 1.58 |

**Step 3, the one with flows given (their Fig. 6)**

| Interval | Flow, m2/s | Measured, m/day | Our law | Share of our law |
|---|---:|---:|---:|---:|
| I | 3.37 | 7.92 | 21 | 0.39 |
| II | 7.16 | 0.85 | 34 | 0.03 |
| III | 5.30 | 0.16 | 28 | 0.01 |

- **More flow did not mean more speed.** Flow doubled from I to II and the pace fell tenfold.
- **Their explanation:** weathered rock went first, and fresh rock resisted. They set each rock value to go with each measured pace, so this is a reading, not an independent test. The speeds were judged from daily photographs, "somewhat inaccurate".
- **For us:** Ricobayo showed the same shape, a fast start and then a stall. If the canyon's rock was mostly fresh, this is the case that matters.
- **The highest step slowed least** (8 m, by half). Ours is 54 m. That is one step, so only a hint.
- **The equation is not general.** The authors tried it elsewhere and it failed: too fast for other rock spillways, too slow for Saylorville, Iowa. "The currently available data does not allow preparation of a suitably reliable general model."

**Result by the rule: still no change, leaning further against us.** All these flows are 3-7 m2/s, against our hundreds, so they show no ceiling at our flows. Nor do they support 0.75 of our law.

**Next:** U.S. Society on Dams 2006, "Erosion of Unlined Spillways", for Saylorville.

### Lamb & Fonstad 2010 reread: our law's own starting point is soft (2026-12-26)

Ray's PDF is the same file as `refs/review_dec2026/lamb_fonstad_2010.pdf`. It does not test blocker 4, because our law was set on it.

- **Measured:** 7.2 m of bed lowering on average in the narrow part of the upper reach, in about 3 days. Steps up to 9 m high. **No waterfall retreat speed is given.**
- **Our step:** retreat = lowering divided by slope. We assumed 3 percent (`S_ref` in `model/breach.py`, tagged `[F]`). The paper gives 2-8 percent for the upper reach.
- **Effect:** 128 m/day at 2 percent, 83 at 3, 49 at 5, 30 at 8. The law could be 1.5 times too slow or nearly 3 times too fast.
- **What does not change:** the speeds the canyon needs, 430-510 m/day at the top. Only our reason for expecting them does.

**Result by the rule: no change.**
