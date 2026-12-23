# Noah's Flood Carves Grand Canyon

**Author:** Ray White  
**Contact:** strdtime@outlook.com  
**Copyright 2026. All Rights Reserved.**

*A young-earth scenario tested against measured data. The title is the hypothesis, not a proven result; Section 8 gives what the model does and does not support.*

**Status:** Working model. **To resume, read Section 0, then Section 8.**
**Formerly:** `Outline.md`, "Hopi Lake Breach Model" (renamed 2026-12-23)
**Project folder:** `Global Flood Models\Grand Canyon`

---

## 0. Where things stand (2026-12-23, after the third review)

**Start here.** Section 8 is the current model. Everything it replaced is kept, word for word, in [Set-aside ideas and lab notebook](<Set-aside ideas and lab notebook.md>), with a table of what would bring each idea back. Section numbers 11A-11W and 14 refer to that file.

1. **The drop can only be spent once.** The canyon's 1 km of drop was being counted twice, as a 1 km waterfall and again as boulder rapids. Counted once, it is a **short waterfall above long, steep rapids**.
2. **That halves the water:** 250,000 km3 instead of 470,000 for the same inputs, and 320,000 with the valley itself included.
3. **Example: 300,000 km3 cuts the canyon in about 6 years.** Peak flow is 1.9 million m3/s, about a ninth of the largest Ice Age flood.
4. **The lake burst is now believable:** 1.4-2.7 million m3/s, not 92 million.
5. **Still unsolved:** what supplied that much water, the Gulf sediment timing, and a low crossing of the Kaibab. About 1 run in 10 succeeds.

| Gate | Status | Why |
|---|---|---|
| G1 lake level and route | **Conditional** | Needs a crossing of the Kaibab at or below about 1,715 m. None has been found |
| G2 water | **Fails for the lake; conditional for Flood water** | Almost no run works below 100,000 km3 |
| G3 erosion | **Passes for well-jointed rock; open for massive beds** | Fall height and bed-cutting rate are now near measured cases |
| G4 sediment sink | **Volume passes; timing conflict** | The Gulf deposit matches erosion of the whole plateau, not just the canyon |
| G5 dam failure | **Not needed** | A brim-full rock sill simply overflows |
| G6 source of the lake | **Conditional** | Water left behind by the Flood |

---

## 1. Purpose and Scope

Build a time-resolved model and a set of illustrations showing how the Grand Canyon could have been carved within a short time when a lake impounded east and northeast of the Kaibab Uplift (Hopi Lake, optionally with Grand Lake) breached the uplift.

The deliverables are:

1. A **simulation** of the breach and incision, run at fine time resolution at first and coarser later.
2. An **illustration set**: keyframe panels, animations, long profiles, cross-sections and hydrograph charts.
3. A **feasibility report** the model generates for itself: water budget, discharge, sediment budget and erosion rates, so the scenario can be checked against its own numbers.

This is a **data-grounded scenario model**. It takes only the premises in Section 2 as given and asks what the events would look like and what they would require. Everything else must come from measured geological, topographic and hydrological data, or from established physics (Section 2A). It does not try to prove the premises, and it does not adjust numbers to make the scenario succeed.

---

## 2. Premises (Model Assumptions)

| # | Premise | Notes |
|---|---------|-------|
| P1 | Young earth, using Biblical ages. Millions-of-years and billions-of-years timeframes from radiometric dating are rejected. | Applies to the whole timeline. |
| P2 | A global Flood occurred in Noah's lifetime, about **4,600 years before present**. | Anchors T-flood. |
| P3 | **Hopi Lake** (NE Arizona, associated with the Bidahochi Formation) held a large freshwater body. Optional second body: **Grand Lake / Canyonlands Lake** to the north. | Lake extents are hypothesized and must be parameterized. |
| P4 | Lake source is one of two scenarios. **A:** direct runoff of the Flood. **B:** accumulated glacial meltwater from the post-Flood Ice Age. | Selectable, see Section 6.1. |
| P5 | A natural dam or barrier at the **Kaibab Uplift** impounded the lake. | Dam geometry is an input. |
| P6 | The dam was overtopped or failed (overtopping or piping), and the breach set the canyon-carving event in motion. | Defines **T0**. |
| P7 | The bulk of the canyon was cut over **years to decades** of high-energy flow. (Changed 2026-12-23; was "a few intense weeks".) | Phase structure in Section 4. Tested in Section 8. |
| P8 | Analog: the 1982 Toutle River canyon at Mount St. Helens, cut in about one day by a mudflow breach. Scaled up conceptually. | Also see other analogs in Section 6.5. |
| P9 | **Untested assumption (user):** uplift and tilting were faster soon after the Flood and slowed afterward, and the sediment layers were still soft when uplifted. Cited support: bent rock in the Tonto Group (Snelling 2023, 2024: Carbon Canyon, Monument, Whitmore Helipad and Matkatamiba folds). | Tagged `[A]`, untested. Represented as an uplift-history function and a rock-strength-versus-time function, both swept as `[F]` (set-aside file, Section 14). **No longer needed by the model.** |

Proponents referenced: Dr. Steve Austin (Grand Canyon: Monument to Catastrophe, ICR, 1994). Citations must be verified before use, see Section 11.

Only the **timeline window** (P1, P2, P7) and the **existence of a lake behind the Kaibab Uplift** (P3, P5, P6) are premises. They are given, not derived from data, and are tagged `[A]` in the parameter register (Section 2A). Every other input must be measured, derived from measurement, or explicitly flagged as unknown.

---

## 2A. Evidence Standard (Governing Rule)

**The model uses measured data and established physics only.** No step may rest on an unexplained event, an unspecified mechanism, or a value chosen because it makes the canyon come out right. If a step needs something that measurement or physics does not support, the model reports that gap instead of filling it.

| Rule | Requirement |
|------|-------------|
| **R1. Physics only** | All processes use established hydraulics, sediment transport and rock mechanics (conservation of mass, momentum and energy). No process outside these is allowed. |
| **R2. Provenance tags** | Every parameter in `params.yaml` carries a tag, a citation, units and an uncertainty range. `[M]` measured, `[D]` derived from measurement by established physics, `[A]` premise (assumed by the project), `[F]` unknown and free (must be swept, never tuned). |
| **R3. Observed ranges only** | Values must fall inside ranges documented in the literature: rock strength from lab and field tests, sediment concentration from recorded floods and debris flows, roughness from published tables, flood discharges from paleoflood and dam-break records. A value outside its observed range is marked **OUT-OF-RANGE** and shown on every output that depends on it. |
| **R4. Gates before simulation** | The Gate 0 checks in Section 7 run first. A failed gate is reported as failed, not patched. |
| **R5. Honest results** | The model may conclude "not achievable inside the stated window with measured parameter ranges". It then reports the **minimum values that would have to be true** (for example, required peak discharge or sediment concentration versus the largest observed values). Results are never adjusted to pass. |
| **R6. Uncertainty** | Sweep all `[M]`, `[D]` and `[F]` parameters across their ranges (Latin hypercube or Monte Carlo). Report the share of runs that reach the modern canyon form, plus the sensitivity ranking. |
| **R7. Validate before extrapolating** | Hindcast the analog events (Section 6.5) with the same code and parameter ranges before any Grand Canyon run. Report the error, and the scale ratio to the Grand Canyon. |
| **R8. Dating data** | Radiometric ages are not used as inputs (P1). Non-dating field evidence is used in full: stratigraphic relationships, superposition, deposit geometry and elevation, lithology, structure. Where such evidence conflicts with the scenario, it goes in the **Evidence Conflict Log** (Section 12). It is not dropped. |
| **R9. Reproducibility** | Version all data, code and random seeds. Every figure records the run ID and parameter set that produced it. |

---

## 3. Timeline Anchoring (Absolute Chronology)

```
Creation (Biblical chronology)  ->  Flood (~4,600 yr BP)  ->  [lake forms]  ->  T0 breach  ->  modern day
                                     T_flood                  lake filling       T0 = T_flood + delta
```

- **T_flood** = about 4,600 years before present. Reference fixed by P2.
- **delta** = time from the Flood to the breach. It is a **scenario parameter**, not a fixed value:
  - Scenario A (direct Flood runoff): delta is short, months to decades. Placeholder range 1-10 yr.
  - Scenario B (Ice Age glacial runoff): delta is centuries. Placeholder range 500-700 yr, pending confirmation from the cited creationist sources.
- **Modern day** = today. Time since breach = (4,600 - delta) years, computed by the model, not hard-coded.
- All simulated times are stored as **elapsed time since T0**, with a separate mapping to calendar-BP for captions.

---

## 4. Simulation Phases

| Phase | Name | Elapsed time from T0 | Source stage | Time step / output cadence |
|-------|------|----------------------|--------------|----------------------------|
| 0 | Pre-breach setup | Before T0 | n/a | Static state |
| 1 | Lake breach, 24-hour days (**now happens when the headcut reaches the lake, inside Phase 2**) | Day 1 through Day N (default **N = 7**) | "Initial Breach (Days)" | Day 1: 15-min output. Days 2-N: hourly output. |
| 2 | Headcut retreat, lake drainage and canyon incision | **Year 0 through about Year 100** | One-drop water ledger (Section 8) | Adaptive steps, yearly output |
| 3 | Residual sifting | Decades after Phase 2 | Wall and channel adjustment | Yearly |
| 4 | Post-event to modern day | End of Phase 3 through present | Modern configuration | Century or millennium steps, endpoint at present |

### Phase 0: Pre-breach state
- Lake stage (elevation), extent and volume from the stage-storage curve.
- Dam geometry at the Kaibab Uplift: crest elevation, width, material (saturated or soft sediment versus bedrock), and any pre-existing low point or spillway notch.
- Downstream (west) topography before incision.
- Initial condition is an **input**, chosen by the user, not solved for.

### Phase 1: Initial breach (Days 1-N, 24-hour days)
Each day is modeled as 24 hours with explicit hour marks. Day 1 gets extra resolution.

Modeled processes:
- Initiation: overtopping or piping and seepage at the dam.
- Spillway formation and headcut development.
- Breach widening and deepening, raising discharge.
- Peak discharge and the rise in downstream inundation.
- Early sediment loading and transport.

Illustrated deliverable: a **Day-by-day panel sheet** with a 24-hour strip (hourly stage, discharge, breach width) for each of Days 1 through N.

Storyboard beats to check against simulation output (they are targets to test, not scripted outcomes):
- Day 1, hours 0-6: seepage or overtopping, first channel, headcut starts.
- Day 1, hours 6-24: rapid widening, discharge rising.
- Days 2-3: peak or near-peak flow, dominant erosion phase begins.
- Days 4-7: sustained high flow, canyon depth increasing.

### Phase 2: Headcut retreat and drainage (years to decades)
- Main-body incision by continuous high-energy flow, as the Toutle-scale analog, scaled up.
- Headcut migration **upstream** from the Grand Wash Cliffs to the lake, tributary and side-canyon capture and formation.
- Progressive lake draw-down and declining inflow versus outflow.
- Canyon widening (mass wasting of walls) versus deepening.
- Illustrated deliverable: yearly keyframes and an evolving long profile.

### Phase 3: Residual sifting (months to years)
- Wall stabilization and slumping, and clearing of heavy gravels.
- Establishment of an early Colorado River channel.
- Reduction to a modern-scale base flow regime.
- Deposition and re-deposition of sediment, terraces and fans.
- Illustrated deliverable: month and year keyframes converging on the modern configuration.

### Phase 4: Post-event to modern day
- Slow post-event modification: rockfall, side-canyon adjustment, terrace and fan evolution.
- Endpoint is compared to the **modern Grand Canyon** (present DEM, river, side canyons, terraces).
- Runs at coarse steps. This phase is mostly a "settling into the modern state" illustration.

---

## 5. Geographic Domain and Data

**Domain:** Colorado Plateau region from the Hopi Lake area (NE Arizona) west through the Kaibab Uplift and the Grand Canyon to the Lake Mead area, with optional extension north to Canyonlands (Grand Lake) and downstream to the Colorado River delta and Gulf of California.

Key features to include:
- Hopi Lake (Bidahochi Formation extent), Grand Lake / Canyonlands Lake (optional).
- Kaibab Uplift and Kaibab Plateau (dam).
- Marble Canyon, Little Colorado River confluence, Upper and Lower Granite Gorge, Diamond Creek, Lake Mead / Pearce Ferry.
- Grand Canyon length about **277 river miles** (given premise). Verify river-mile stations against the NPS river-mile log.

Data layers:

| Layer | Candidate source | Use |
|-------|------------------|-----|
| Modern DEM | USGS 3DEP (10 m or better) | Endpoint, volumes, base topography |
| Pre-canyon surface | **Reconstructed** by interpolating rim-to-rim | Initial condition, canyon volume by differencing |
| Geologic units and rock strength | USGS / Grand Canyon geologic maps, published rock-strength data | Erodibility by layer |
| Lake extents and shorelines | **Mapped** lake-deposit outcrops and their elevations (Bidahochi Formation, USGS and AZGS mapping). Creationist literature (Section 11) is used for the hypothesis but any stage above the mapped evidence is tagged `[F]` or OUT-OF-RANGE | Stage-storage curve |
| Dam structure | USGS geologic maps and structural data for the Kaibab Uplift (rock units, dip, faults, joints) | Dam geometry and breach mechanism (Gate G5) |
| Rock strength and joint spacing | Published lab and field measurements per formation (Redwall, Tapeats, Vishnu, Kaibab and others) | Erosion thresholds (Gate G3) |
| Flood and sediment analogs | USGS gauge and paleoflood records, published dam-break and debris-flow data | Discharge and concentration limits (R3) |
| River miles and gauges | NPS river-mile log, USGS gauges | Stationing, modern flow |
| Imagery | Landsat / Sentinel, NAIP | Illustration base |

---

## 6. Model Components

### 6.1 Lake source and hydrology
- **Scenario A:** Flood runoff fills the lake. Requires an inflow hydrograph and catchment assumptions.
- **Scenario B:** Ice Age glacial runoff fills the lake. Requires a meltwater volume and rate over delta years.
- Output: lake volume at T0 (from stage-storage), and a fill-time check.
- Optional: Hopi Lake plus Grand Lake as a cascade (upstream lake draining into the primary).

### 6.2 Dam and breach
- Candidate empirical methods for peak discharge and breach growth from natural and earthen dams: Walder & O'Connor (1997), Costa & Schuster (1988). Verify before use.
- Breach mechanisms selectable: overtopping, piping, headcut.
- Inputs: dam height and width, crest material, breach initiation trigger, breach location along the uplift (default: along the present canyon axis at the Kaibab crest, alternatives selectable).

### 6.3 Hydraulics
- 1D hydraulics for the long profile (fast), optional 2D shallow-water for critical reaches.
- Candidate tools: HEC-RAS 2D, ANUGA, TELEMAC, or a custom solver in Python.
- Output: stage, discharge, velocity, shear stress and stream power along the profile through time.

### 6.4 Erosion and sediment
- Erodibility per rock unit: detachment-limited and plucking incision, headcut migration, cavitation as an option.
- Wall failure and mass wasting for canyon widening.
- Sediment transport, deposition, and the fate of the excavated material (Lake Mead area, Colorado River delta, Gulf of California).
- Candidate frameworks: Landlab, or custom coupling with the hydraulic solver.
- **Mass balance is mandatory:** excavated volume must equal transported plus deposited volume.

### 6.5 Analog and calibration cases
Use documented rapid-incision events to calibrate rates and sanity-check parameters:
- **Toutle River canyon (Mount St. Helens, 1982):** mudflow breach, canyon cut in about one day (given premise P8).
- **Canyon Lake Gorge, Texas (2002):** bedrock gorge cut in days by a spillway flood (Lamb & Fonstad, 2010).
- **Burlingame Canyon, Washington (1926):** canyon cut in days by irrigation wastewater.
- Report scale ratios (analog versus Grand Canyon) so the extrapolation is explicit.

---

## 7. Feasibility Gates and Metrics (Model Self-Report)

### 7.1 Gate 0: checks run before any simulation
Each gate uses measured data only. A gate result is **PASS**, **FAIL** or **INCONCLUSIVE (data missing)**, and it is reported unchanged.

| Gate | Question | Data used |
|------|----------|-----------|
| G1. Lake level | Does the mapped elevation of lake deposits and shorelines reach the spill elevation needed at the Kaibab Uplift? If not, how far is the gap in meters? | DEM, mapped Bidahochi outcrops and elevations |
| G2. Water volume | At the highest lake stage the evidence supports, is there enough water to move the excavated volume, using the largest sediment concentrations ever recorded? | Stage-storage curve, canyon volume from DEM differencing, recorded flood and debris-flow concentrations |
| G3. Erosion thresholds | Can the computed shear stress and stream power exceed the thresholds for plucking or abrading each rock unit, based on its measured strength and joint spacing? Run for two states: lithified (measured strengths) and soft (P9, strength taken from measured unlithified analogs). **G3b, wall stability:** can a wall of that rock stand at the observed canyon slopes, or does it slump to a gentler angle? | Rock-strength and joint data per formation; strength of unlithified sand and mud; slope stability calculation |
| G4. Sediment sink | Is there a receiving basin for the excavated volume, and does its measured deposit volume match? | Delta and basin deposit data, Lake Mead area, Gulf of California |
| G5. Dam mechanics | The Kaibab Uplift is mapped as a structural uplift of layered rock, not as a debris or earthen dam. Does the mapped rock support the assumed breach mechanism (overtopping of a divide, piping, spillway erosion), and where? | Geologic maps, structure, joints, faults |
| G6. Water source | **A:** Does Flood-runoff catchment volume fill the lake to the required stage? **B:** Does the ice extent and melt volume documented for the region supply it? | Catchment area, mapped glacial extents, melt-rate data |

### 7.2 Metrics reported for every run

The model reports these regardless of outcome:

1. **Water budget:** lake volume at T0 versus the water needed to carry the excavated sediment (given achievable sediment concentrations).
2. **Canyon volume:** from DEM differencing against the reconstructed pre-canyon surface.
3. **Required sediment flux and average erosion rate** over the Phase 1-2 window (canyon volume / duration).
4. **Peak discharge, shear stress and stream power** compared with the values needed to erode each rock unit.
5. **Headcut migration speed** versus analog events.
6. **Sediment fate:** where the material ends up and whether the deposit volume is consistent with observed deposits.
7. **Match to modern topography:** RMS elevation error, long-profile comparison, cross-section comparison at chosen river miles.
8. **Required-versus-observed table:** for each key quantity (peak discharge, sediment concentration, erosion rate, lake stage), the value the scenario requires next to the largest documented real-world value.
9. **OUT-OF-RANGE list:** every parameter that had to leave its observed range for a run to succeed, and by how much.
10. **Ensemble summary:** share of sweep runs reaching the modern form, and the parameters that drive the outcome most.

---

## 8. The model today: a water ledger that spends the drop once

Code: `model/one_drop.py` (about 20 s). Results: `data/dem/one_drop.json`. Figure: `model/one_drop_figure.py`. It reuses the transport formulas and gorge checks in `model/water_ledger.py`.

![Worked example, and success against amount of water](outputs/phase2_years/one_drop.png)

*Thick bars: the waterfall, 54 m high. Dotted lines: the rapids below it, sketched, not computed point by point.*

### 8.1 The idea

At Canyon Lake Gorge the authors conclude that "bedrock strength did not limit the rate of erosion." They suggest the limit was the flood's ability to **carry** the plucked blocks (Lamb & Fonstad 2010, who word it cautiously). So:

| Step | Physics | Source |
|---|---|---|
| Start | Rock plucks only if stream power passes a threshold | Annandale; strength and joints matter **only here** |
| Pluck | Waterfall retreat, calibrated on Canyon Lake Gorge | Same law as 11T |
| Carry boulders | Boulder transport formula, with depth from slope and flow | The formula Lamb & Fonstad used |
| Grind | Boulders lose a fixed share of mass per km, shrink, and end as sand and mud | Sternberg's law |
| Carry sand | Engelund-Hansen | 1967 formula |
| **Spend the drop once** | **Total drop = waterfall + rapids + the river's own slope** | Geometry, from the elevation data |

The cut advances at the **slower** of plucking and carrying.

**What we should have seen before.** The drop from valley floor to riverbed is 890-1,160 m. The last version gave the rapids 600 m of it, then listed a waterfall "about 1 km high" as a conflict. By its own numbers the fall was only 305-554 m. It also charged the river's gentle slope separately, so **two thirds of its test runs used more drop than the canyon has**.

The fix removes two free inputs (rapids height and river slope) and adds one, the height of the waterfall. That is held to heights seen in the gorges used as checks, **9-54 m**. The rapids get what is left.

Setup: valley floor at 1,710 m at the lake; 1,979 km3 of rock below that floor and 1,306 km3 above it; lake volume 2,221 km3. "Boulder-forming" rock (Kaibab, Redwall, Muav, basement) is about 36 percent of the rock below the floor.

### 8.2 Checks against real canyons

| Case | Model | Reported |
|---|---|---|
| Canyon Lake Gorge, time to carry the rock | 1.7-2.3 days | about 3 days, observed |
| Box Canyon, Idaho, time to carry the rock | 35-166 days | 35-160 days (same formula, so this checks our code, not nature) |
| Box Canyon, waterfall retreat | 32-75 m/day | 17-77 m/day (from those durations) |
| Iceland (Dettifoss area), extreme flood | 159 m/day | about 48-480 m/day |
| **Bed lowering under the rapids, example** | **1.9-6.1 m/day, middle 3.8** | **Canyon Lake Gorge: 2.4 m/day** (7.2 m in 3 days) |
| Step size (1, 1/2, 1/4) | 6.15, 6.11, 6.12 yr | |

The bed-lowering row is new, and it was not tuned. The example needs about 1.6 times the average rate measured at Canyon Lake, but for years instead of days.

### 8.3 Results

| Run | Reaches the lake | Miles cut in 100 yr |
|---|---|---:|
| **Example: 300,000 km3 draining over about 5 yr** | **6.1 yr** | 223.5 |
| 600,000 km3 over 5 yr | 1.9 yr | 223.5 |
| 300,000 km3 over 1 yr | 1.4 yr | 223.5 |
| 200,000 km3 over 1 yr | no | 215 |
| 40,000 km3 | no | 12 |
| Lake alone | no | 0 |
| Example, waterfall 9 m | 5.5 yr | 223.5 |
| Example, waterfall 288 m | no | 201 |
| Example, plucking at 0.3 of Canyon Lake's rate | 11 yr | 223.5 |
| Example, plucking at 0.1 | no | 107 |

Example inputs: waterfall 54 m, boulders 1 m, grinding 2 percent of mass per km, channel width 3 x (flow)^0.5.

**Water needed to finish within 100 years, changing one input at a time (km3).** These are for the rock below the valley floor.

| Input | Values | Water needed |
|---|---|---|
| **Grinding, % per km** | 0.2 / 0.5 / 1 / 2 / 3 / 5 | 1.6 million / 890,000 / 500,000 / 250,000 / 180,000 / 100,000 |
| Drain time, yr | 0.2 / 0.5 / 1 / 2 / 5 / 15 / 30 | 710,000 / 280,000 / **210,000** / 220,000 / 250,000 / 330,000 / 420,000 |
| Waterfall height, m | 9 / 54 / 288 / 500 | 250,000 / 250,000 / 330,000 / 450,000 |
| Boulder size, m | 0.5 / 1 / 2 | 200,000 / 250,000 / 470,000 |
| Boulder-forming share | 0.25 / 0.36 / 0.6 | 200,000 / 250,000 / 400,000 |
| Plucking rate | 0.1 / 0.3 / 1 | 1.3 million / 280,000 / 250,000 |

**A cost never charged before.** Earlier versions left out the water that cut the valley above the 1,710 m floor. Cutting the whole canyon from the rim, all 3,285 km3, needs **320,000 km3** over 5 years, or 270,000 over 1 year. The increase is small because the extra height also steepens the rapids.

**Is 2 percent per km realistic?** Attal & Lave (2009) measured it in flumes:

| Limestone pebbles | Mass lost per km |
|---|---|
| Rolling among other limestone, moderate flow | about 0.5% |
| Among harder igneous pebbles | 1.15 +/- 0.4% |
| The authors' own typical value for limestone | **2%** |
| Extrapolated to very strong flow (10-15 times the force that just moves them) | up to 10%, including breakage |

**About 1-5 percent** is a fair range, or 100,000-500,000 km3 of water. **Limits:** the pebbles were 1-8 cm, not 1 m. Large stones break more, but in mixed sizes the largest wear slowest. Limestone hardened by silica resists wear, and the Kaibab and Redwall contain chert.

**Ensemble** (2,000 runs, four seeds): **10-11.5 percent** succeed, up from 4.4-5.4. That is 0-0.3 percent below 100,000 km3, 4-10 percent at 100,000-300,000, and 31-36 percent at 300,000-1,000,000. These are shares of the swept ranges, **not probabilities**.

### 8.4 Wrong paths corrected in this review

| # | Earlier path | Problem | Correction |
|---|---|---|---|
| 1 | A waterfall 1 km high | Same drop counted twice | Fall of 9-54 m, then rapids |
| 2 | Rapids height and river slope as free inputs | Two thirds of runs overspent the drop | Both now follow from the elevation data |
| 3 | 600,000 km3 example | Follows from 1 and 2 | 300,000 km3, **0.9 km** deep over the plateau instead of 1.8 |
| 4 | Lake burst of 92 million m3/s | The lake's edge was lowered as fast as the waterfall moves **sideways** | It drops by the height of the fall, then slowly as the rapids pass: **1.4-2.7 million m3/s**, 90 percent drained in 3-5 weeks. Bonneville was about 1 million |
| 5 | Flood water must drain for years | Never tested below 1 year | About **1 year is the cheapest** drain time. Years are allowed (Section 13), but not needed |
| 6 | Thirteen lava dams need a very long time | Used Niagara, then "centuries" | From the elevation data, the river fills **all 13 lakes in about 27 years**, 19 of them behind Prospect Dam. See 8.6 for what this leaves out |
| 7 | Bidahochi fossils and high shorelines count against this lake | Those beds are reported at about 1,920-2,250 m. Our lake stands at 1,710 m and never touched them | They record a different, higher body of water. See 8.6 for the cost |
| 8 | The valley was free | 1,306 km3 of rock was never charged | Charged: 320,000 km3 in all |

### 8.5 Simple answers, and what would confirm each

| Blocker | Simple answer | Test |
|---|---|---|
| Kilometre-high waterfall | A short fall above long rapids | Steps or benches in the canyon's long profile; joint spacing |
| Getting across the Kaibab | One low valley, at or below 1,715 m, collects everything | Old gravels or a bench below 1,715 m |
| Same, with no valley | The canyon **is** the valley, cut in one pass from the rim for 270,000-320,000 km3. But water must then stay above the 2,300 m crest until the cut is through, or it leaves by Telegraph Flat | How long water could stand that high |
| Same, by cave | Drainage under the arch through the Redwall and Muav limestones (Hill et al. 2008; Hill & Polyak 2014). Lake water only, not the main flow | Read the full papers; size of passages needed |
| Lava dams | Fill times are short | Erosion time for each dam |
| Rapids left behind at the lake | About 88,000 km3 of Flood water is still to come when the cut arrives, and it keeps pushing the rapids upstream | Run the model through Marble Canyon |

### 8.6 What still counts against the scenario
1. **The water supply. This is now the main blocker.** 300,000 km3 is about 0.9 km deep over the plateau, and nothing in the terrain could hold it. A valley 5 km wide would drain such a sheet to a depth of a few metres in about a year. That fits a 1-year drain better than a 5-year one, but a source is still missing.
2. **Sustained flow.** The example's peak is well inside the record (Missoula, about 17 million m3/s). Its **duration** is still **OUT-OF-RANGE**: those floods lasted days to months.
3. **Massive beds.** The rapids deliver 50-95 kW/m2 to the bed. That passes the threshold for jointed rock (22) but **not for massive rock (about 1,550)**. Thick Redwall and Muav beds would have to break as a staircase of small falls. That is not modeled, and it is a weaker position than the last version claimed.
4. **The Gulf sediment** must also arrive in the short timescale, nearly all of it during the Flood stage. No progress.
5. **The missing boulders.** At 2 percent per km, about **120 km3 of boulders passes the Grand Wash Cliffs**, 44 km3 of it gets 50 km farther, and 16 km3 gets 100 km. No such deposit is reported.
6. **Lava dams, the rest of the story.** The 27 years covers filling only. Building the dams, cooling them and cutting them away are not included. Three dam heights are unknown and set to 300 m. At least five dams failed catastrophically (Fenton et al. 2004); the others are not shown to have.
7. **A lake with no beds of its own.** If the Bidahochi beds belong to higher water, then no deposit is known for a 1,710 m lake, and P3 loses its direct evidence. The 1,920-2,012 m range is from a secondary source; only the 2,250 m shoreline is from a paper we hold.
8. **The rapids run past the cliffs** early on, for roughly 100 km. The model assumes a confined channel there at today's river slope.
9. Marble Canyon is not included, and the final bed is set to today's river profile.

### 8.7 Next steps
1. **Find the water.** One untested lead: water squeezed out of kilometres of fresh, wet Flood sediment. The amount could be the right size, but mud passes water very slowly, so the rate looks far too low.
2. **Look for the boulders** below the Grand Wash Cliffs. 120 km3 is a clear, checkable prediction.
3. **Look for the crossing** at or below 1,715 m.
4. **Joint spacing** in the Redwall and Muav cliffs (item 3 above).
5. **Bidahochi elevations** from the geologic maps, to confirm row 7 of 8.4.
6. Extend to Marble Canyon. Grinding rates for metre-size and cherty limestone are still needed.

---

## 11. References

**Used by the current model.** Read in part or full unless marked:
- Lamb & Fonstad 2010, *Nature Geoscience* 3:477-481. https://lamb.caltech.edu/documents/19606/ngeo894.pdf
- Lamb et al. 2008, Box Canyon, *Science* 320:1067-1070. https://lamb.caltech.edu/documents/19557/Lamb_et_al_Science_2008.pdf
- Baynes et al. 2015, Iceland canyon, *PNAS* 112:2355-2360. https://pmc.ncbi.nlm.nih.gov/articles/PMC4345614/
- Attal & Lave 2009, pebble abrasion, *J. Geophys. Res.* 114, F04023. https://doi.org/10.1029/2009JF001328
- Dorsey 2010, Gulf sediment volume, *Geology*. https://pages.uoregon.edu/rdorsey/Downloads/Dorsey_2010.pdf
- Dorsey & Lazear 2011 poster, plateau erosion volume (preliminary). https://csdms.colorado.edu/w/images/Dorsey-chapman-poster-2011.pdf
- Hill, Eberz & Buecher 2008, *Geomorphology* 95; Hill & Polyak 2014, *Geosphere* 10(4). **Abstracts and summaries only.**
- Dalrymple & Hamblin 1998, lava-dam heights, *PNAS* 95:9744-9749. https://pmc.ncbi.nlm.nih.gov/articles/PMC21407 The river flow used to fill the lakes, 18.5 km3/yr (about 15 million acre-feet), is **from memory, to verify.**
- Flood peaks: Missoula 17 +/- 3 million m3/s and Bonneville about 1 million (O'Connor et al. review, https://pubs.usgs.gov/publication/70217223). **Search summaries only for the Missoula figure.**
- Bidahochi elevations, 1,920-2,012 m: **secondary source** (https://en.wikipedia.org/wiki/Bidahochi_Formation).
- Fenton et al. 2004, lava-dam outburst floods, *Journal of Geology*. **Abstract only.**
- Engelund & Hansen 1967 (sand transport) and Sternberg's law: standard formulas, **used from memory, to verify.**

**Earlier list, to be verified before use:**

- Austin, S.A. (ed.), *Grand Canyon: Monument to Catastrophe*, Institute for Creation Research, 1994.
- Walder, J.S. and O'Connor, J.E., 1997, Methods for predicting peak discharge of floods caused by failure of natural and constructed earthen dams, *Water Resources Research*, 33(10).
- Costa, J.E. and Schuster, R.L., 1988, The formation and failure of natural dams, *GSA Bulletin*, 100.
- Lamb, M.P. and Fonstad, M.A., 2010, Rapid formation of a modern bedrock canyon by a single flood event, *Nature Geoscience*, 3.
- USGS Mount St. Helens 1980-82 data (Toutle River mudflow and canyon formation).
- Additional Hopi Lake / Grand Lake literature from creationist sources to be collected into `refs/references.md`.

---

## 12. Assumptions Register and Open Issues

**Context note for captions and any accompanying text:** mainstream geology dates the Bidahochi Formation to the Miocene-Pliocene and holds that the Colorado River integrated through the Grand Canyon over millions of years. This project rejects those timeframes by premise (P1). The timeline is therefore an input, not a finding. What the model tests is whether measured physical quantities allow the events to fit inside it. Illustrations should be labelled as scenario visualizations under stated premises, together with the gate results and any OUT-OF-RANGE flags.

**Evidence Conflict Log:** a running table in `report/evidence_conflicts.md`. Each row holds an observation from non-dating field evidence, the scenario element it bears on, how the model handles it, and its status (accommodated, unresolved, or contradicts the scenario). Candidate entries to investigate first: lake-deposit elevations versus required spill height, lava-flow and river-gravel relationships in the western canyon, cave and terrace deposits, and the structure and mapped rock type of the Kaibab Uplift.

Open issues the model will need to resolve or expose:

- **Lake volume and extent:** the size of Hopi Lake and Grand Lake is not directly measured beyond the mapped deposits. Any stage above the mapped evidence is `[F]` and gets swept, not tuned. The stage-storage curve is the largest uncertainty in the water budget.
- **Dam geometry and location:** the Kaibab Uplift is a large structural high, and the river currently crosses it. The dam crest elevation, the breach site and what held the water are required inputs and are tested by Gates G1 and G5.
- **Scale extrapolation:** Toutle River, Canyon Lake Gorge and Burlingame Canyon are small compared with a 277-mile canyon that is about a mile deep. The model should report the scale ratios rather than assume they carry over.
- **Rock strength:** matters only through the plucking threshold (Section 8). Whether the thick Redwall and Muav beds pass it under the rapids is open (Section 8.6).
- **Boulder grinding rate and amount of Flood water:** the two inputs that decide the result (Section 8.3).
- **Sediment fate:** the excavated volume must be placed somewhere. The model should track the deposits explicitly.
- **Delta (time from the Flood to the breach):** to be chosen by the user, see Section 3.

---

## 13. Decisions Needed From You

| Question | Default if unanswered |
|----------|-----------------------|
| May Flood water keep draining across the plateau for years after Day 371 (Genesis 8:14)? | **Decided 2026-12-23: yes** `[A]`. Genesis 8:14 is read as describing the land around Ararat, not the whole earth |
| Lake source: Scenario A (Flood runoff), B (Ice Age meltwater), or both as comparison runs? | Both, run separately |
| Include Grand Lake as a second, upstream lake? | Yes, optional toggle, off by default |
| Number of initial 24-hour days modeled hourly (N)? | 7 |
| Length of the intense-flow phase? | **Decided 2026-12-23: years to decades** (success measured at 100 years) |
| Physics fidelity: fast 1D long-profile model, or 2D hydraulics with erosion coupling? | Start 1D, upgrade to 2D for Phase 1 |
| If a Gate 0 check fails, should the model still run and illustrate the scenario, with the failure shown prominently on every output? | Yes, run it, with the FAIL and OUT-OF-RANGE labels on all outputs |
| Which sources should count as the "measured data" baseline (USGS, AZGS, NPS, peer-reviewed papers)? | USGS, AZGS, NPS and peer-reviewed literature; other sources are treated as hypotheses |

The early G1 decisions (Grandview crest, tilt model) are superseded and kept in the set-aside file.
