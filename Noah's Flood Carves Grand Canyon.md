# Noah's Flood Carves Grand Canyon

**Author:** Ray White  
**Contact:** strdtime@outlook.com  
**Copyright 2026. All Rights Reserved.**

*A young-earth scenario tested against measured data. The title is the hypothesis, not a proven result; Section 8 gives what the model does and does not support.*

**Status:** Working model. **To resume, read Section 0, then Section 8.**
**Formerly:** `Outline.md`, "Hopi Lake Breach Model" (renamed 2026-12-23)
**Project folder:** `Global Flood Models\Grand Canyon`

---

## 0. Where things stand (2026-12-23, after the limestone test)

**Start here.** Section 8 is the current model. Everything it replaced is kept, word for word, in [Set-aside ideas and lab notebook](<Set-aside ideas and lab notebook.md>), with a table of what would bring each idea back. Section numbers 11A-11AD and 14 refer to that file.

1. **The best lead on the water has failed.** The idea was a high rim whose outlet cuts its own way down and so meters the water. Solved together with the lake and the waterfall, the notch either never starts or cuts too fast (Section 8.10).
2. **The source of the water is still the main blocker, and we have no working lead for it.**
3. **The limestone below the cliffs: a price, not a wall, if small falls form in it.** A lake floor stood at about 840-930 m where the model had the water falling to 347 m. The flood can cut it down to about 430 m in five years while the canyon is being carved. That costs about 100,000 km3 more water. If no falls form in the limestone, the cost doubles the water instead (Section 8.11).
4. **Water needed for both canyons is now about 450,000 km3 with a valley already there, and 500,000 cut entirely from the rim.** It was 350,000 and 420,000 without the limestone.
5. **The new working example, if the water is granted, is 600,000 km3 over 5 years:** lake in 4.8 years, Lees Ferry in 6.2, limestone included. The old 400,000 km3 example now stops 53 miles up the 67 of Marble Canyon. The "1 run in 27" success rate was worked out without the limestone and is now too high.
6. **Still unsolved:** the water, whether a long flood keeps cutting fast (Section 8.6), the lava dams, the Gulf sediment timing, and a low crossing of the Kaibab.

| Gate | Status | Why |
|---|---|---|
| G1 lake level and route | **Conditional** | Needs a crossing of the Kaibab at or below about 1,715 m. None has been found |
| G2 water | **Fails for the lake; no source found for Flood water** | No run works below 100,000 km3; both canyons need about 450,000, or 500,000 from the rim |
| G3 erosion | **Conditional** | The rock breaks at falls. The speed holds only if a years-long flood keeps up the rate of a few-day flood, and only if the fall is high enough |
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

Code: `model/one_drop.py` (about 1 min) (as far as the lake), `model/marble.py` (Marble Canyon, about 2 min), `model/joints.py` and `model/lava_dams.py`. Results: files of the same names in `data/dem/`. Figure: `model/one_drop_figure.py`. Transport formulas and gorge checks come from `model/water_ledger.py`.

![Worked example, and success against amount of water](outputs/phase2_years/one_drop.png)

*Thick bars: the leading waterfall, 54 m high. Dotted lines: the rapids below it, sketched, not computed point by point. The small falls within the rapids are not drawn.*

### 8.1 The idea

At Canyon Lake Gorge the authors conclude that "bedrock strength did not limit the rate of erosion." They suggest the limit was the flood's ability to **carry** the plucked blocks (Lamb & Fonstad 2010, who word it cautiously). So:

| Step | Physics | Source |
|---|---|---|
| Start | Rock plucks only if stream power passes a threshold | Annandale; strength and joints matter **only here** |
| Pluck | Falls retreat, calibrated on Canyon Lake Gorge | Same law as 11T |
| Carry boulders | Boulder transport formula, with depth from slope and flow | The formula Lamb & Fonstad used |
| Grind | Boulders lose a fixed share of mass per km, shrink, and end as sand and mud | Sternberg's law |
| Carry sand | Engelund-Hansen | 1967 formula |
| **Spend the drop once** | **Total drop = leading waterfall + small falls + rapids + the river's own slope** | Geometry, from the elevation data |

The leading waterfall is held to heights seen in the gorges used as checks, **9-54 m**.

**The small falls add no free input.** The whole profile moves upstream at speed R, while each small fall retreats at the faster plucking speed Rp. To keep up, the falls must hold the share R/Rp of the drop. Only the rest carries boulders.

Setup: valley floor at 1,710 m at the lake; 1,979 km3 of rock below that floor and 1,306 km3 above it; lake volume 2,221 km3. "Boulder-forming" rock (Kaibab, Redwall, Muav, basement) is about 36 percent of the rock below the floor.

### 8.2 Checks against real canyons

| Case | Model | Reported |
|---|---|---|
| Canyon Lake Gorge, time to carry the rock | 1.7-2.3 days | about 3 days, observed |
| Box Canyon, Idaho, time to carry the rock | 35-166 days | 35-160 days (same formula, so this checks our code, not nature) |
| Box Canyon, waterfall retreat | 32-75 m/day | 17-77 m/day (from those durations) |
| Iceland (Dettifoss area), extreme flood | 159 m/day | about 48-480 m/day |
| **Bed lowering under the rapids, example** | **1.1-4.6 m/day, middle 2.8** | **Canyon Lake Gorge: 2.4 m/day** (7.2 m in 3 days) |
| Step size (1, 1/2, 1/4) | 9.87, 9.81, 9.84 yr | |

The example needs about the average rate measured at Canyon Lake, but for years instead of days.

### 8.3 Results, as far as the lake

The "example" in 8.1-8.4 is the 300,000 km3 run, which stops at the lake. For both canyons, use 400,000 km3 (Section 8.5).

| Run | Reaches the lake | Miles cut in 100 yr |
|---|---|---:|
| **Example: 300,000 km3 draining over about 5 yr** | **9.9 yr** | 223.5 |
| 400,000 km3 over 5 yr | 5.8 yr | 223.5 |
| 600,000 km3 over 5 yr | 3.6 yr | 223.5 |
| 600,000 km3 over 1 yr | 1.6 yr | 223.5 |
| 300,000 km3 over 1 yr | no | 195 |
| 200,000 km3 over 5 yr | no | 158 |
| 40,000 km3 | no | 20 |
| Lake alone | no | 0 |
| Example, boulders 1 m | no (7.3 yr with 400,000 km3) | 201 |
| Example, highest rock threshold | no, by 1 mile | 222.5 |
| Example, leading waterfall 288 m | no | 199 |
| Example, plucking at 0.3 of Canyon Lake's rate | no | 153 |

Example inputs: waterfall 54 m, boulders 0.65 m, threshold 930 kW/m2, grinding 2 percent of mass per km, channel width 3 x (flow)^0.5.

**Water needed to finish within 100 years, changing one input at a time (km3).** These are for the rock below the valley floor.

| Input | Values | Water needed |
|---|---|---|
| **Grinding, % per km** | 0.2 / 0.5 / 1 / 2 / 3 / 5 | 1.4 million / 790,000 / 470,000 / 280,000 / 200,000 / 130,000 |
| **Plucking rate** | 0.1 / 0.3 / 1 | 1.8 million / 470,000 / 280,000 |
| Boulder size, m | 0.3 / 0.5 / 0.65 / 1 / 2 | 240,000 / 270,000 / 280,000 / 330,000 / 600,000 |
| Drain time, yr | 0.2 / 0.5 / 1 / 2 / 5 / 15 / 30 | 1.1 million / 500,000 / 380,000 / 300,000 / **280,000** / 300,000 / 350,000 |
| Boulder-forming share | 0.25 / 0.36 / 0.6 | 210,000 / 280,000 / 420,000 |
| Leading waterfall, m | 54 / 288 / 500 | 280,000 / 350,000 / 450,000 |
| Rock threshold, kW/m2 | 270 / 930 / 1,720 | 270,000 / 280,000 / 320,000 |

Cutting the whole canyon from the rim, all 3,285 km3, needs **350,000 km3** over 5 years, or 450,000 over 1 year.

**Is 2 percent per km realistic?** Attal & Lave (2009) measured it in flumes:

| Limestone pebbles | Mass lost per km |
|---|---|
| Rolling among other limestone, moderate flow | about 0.5% |
| Among harder igneous pebbles | 1.15 +/- 0.4% |
| The authors' own typical value for limestone | **2%** |
| Extrapolated to very strong flow (10-15 times the force that just moves them) | up to 10%, including breakage |

**About 1-5 percent** is a fair range, or 130,000-470,000 km3 of water. **Limits:** the pebbles were 1-8 cm, not 0.65 m. Large stones break more, but in mixed sizes the largest wear slowest. Limestone hardened by silica resists wear, and the Kaibab and Redwall contain chert.

**Ensemble** (2,000 runs, four seeds): **6-7 percent** succeed, down from 10-11.5. None succeeds below 100,000 km3, 1.5-3 percent at 100,000-300,000, and 22-26 percent at 300,000-1,000,000. Threshold and boulder size are now swept over the measured joint range. These are shares of the swept ranges, **not probabilities**.

### 8.4 Blocker solved: the thick Redwall and Muav beds

**The problem was.** The rapids deliver 36-100 kW/m2 on their average slope. That does not reach the 1,550 set for "massive" rock, so the thick beds looked uncuttable.

**Wrong turn 1: the rock is not massive.** The joint spacing had been listed as "still needed", but it was in a paper we already held (Bursztyn 2015, Table 1C):

| Rock | Outcrops with joints 1 m apart or less | Threshold from joints and strength, kW/m2 (low / middle / high) |
|---|---|---|
| Redwall | 5 of 6 (the other 1-3 m) | 330 / 930 / 1,610 |
| Muav | 7 of 7 | 260 / 750 / 1,290 |
| Kaibab-Toroweap | 5 of 6 (one Kaibab site over 3 m) | |
| Supai, Tapeats, basement | 38 of 39 | |

The U.S. Geological Survey found the same on its own in the Redwall of the western canyon: joint sets average about 0.1-1 m apart, and several meters where poorly developed (Roller 1989).

**Wrong turn 2: the average slope is the wrong test.** Joints alone do not solve it, since 930 is still above 100. But Canyon Lake Gorge **fails the same test and was cut anyway**. Its flood broke rock at falls 7-9 m high, where the power is concentrated:

| | Power on the average slope | Power at a fall | Threshold |
|---|---:|---:|---:|
| Canyon Lake Gorge, 2002 | 2-7 | 70-275 | about 160-610 (rock strength is an unverified lead) |
| **Example, start** | 100 | **4,500** | 930 |
| **Example, reaching the lake** | 36 | **1,700** | 930 |

At a fall the example passes even the highest value in the table above.

**What it costs.** Each change on its own, for 300,000 km3:

| Change | Years to the lake |
|---|---:|
| Last version (recomputed on the new table) | 6.3 |
| Measured threshold | 6.3 |
| Drop used by the small falls | **never** (400,000 km3 needed instead) |
| Boulders 0.65 m, the middle of the 0.3-1 m joint class, instead of an assumed 1 m | 9.9 |

**No falls are left in today's river. Is that a conflict?** No. If each is 54 m high they stand about 11-23 km apart and retreat about 0.3 km a day, so they clear out in about three months. The Flood flow stays above the threshold for about 6 years after the lake is reached.

**Limits**
- Scores were taken at accessible outcrops, where weathering opens joints. Buried rock may be tighter.
- One Kaibab site and one Redwall site are more widely jointed and would resist longer.
- Canyon Lake's power at a fall reaches only the lower part of its own threshold range, so the threshold method is good to a factor of a few.
- A small fall must stand taller than the water's critical depth, 14-28 m here, or it drowns. The falls at Canyon Lake were about twice that depth, as 54 m is here. That similarity is encouraging, not proof.
- The retreat speed still comes from one gorge. A second one was tested in Section 8.6.

### 8.5 Blocker solved: Marble Canyon

**The problem was.** The model ended at the lake, at the Little Colorado. Marble Canyon, the 67 miles from there up to Lees Ferry, was not in it. It was listed as open, with a stated test: run the model through it.

**Method.** `model/marble.py` uses the physics of 8.1 unchanged. It starts on the day the cut reaches the lake, with only the Flood water still to come. About 80 percent of that passes Lees Ferry, going by drainage area.

| Rock to remove, from the rim | km3 |
|---|---:|
| Best estimate | **199** |
| Range over four other ways of rebuilding the old surface | 168-228 |

**One error caught.** The first run rebuilt the old surface with one wide setting. It put the rim beside Navajo Bridge at about 1,650 m. The real rim is about 1,090 m. The setting now grows with the canyon's width and gives the right height.

| Run | Reaches the lake | Reaches Lees Ferry | Marble miles cut |
|---|---:|---:|---:|
| 300,000 km3 over 5 yr (old example) | 9.9 yr | **no** | 22 of 67 |
| **400,000 km3 over 5 yr (new example)** | **5.8 yr** | **8.4 yr** | 67 |
| 600,000 km3 over 1 yr | 1.6 yr | 2.4 yr | 67 |
| 600,000 km3, grinding 1 percent | 7.1 yr | 11.9 yr | 67 |
| 600,000 km3, plucking 0.3 | 10.1 yr | no | 54 |
| 400,000 km3, boulders 1 m | 7.3 yr | no | 51 |

At the finish the new example still has 380,000 m3/s, and 2,000 kW/m2 at a fall, above the highest rock threshold (1,610).

**Least water, km3**

| Case | To the lake | Both canyons |
|---|---:|---:|
| **Base inputs, 5 yr** | 280,000 | **350,000** |
| Drain in 1 / 2 / 15 yr | 380,000 / 300,000 / 300,000 | 500,000 / 400,000 / 400,000 |
| Grinding 1 / 5 percent per km | 470,000 / 130,000 | 600,000 / 180,000 |
| Plucking 0.3 | 470,000 | 670,000 |
| Boulders 1 m | 330,000 | 500,000 |

**Ensemble** (same 2,000 runs, four seeds): 6-7 percent reach the lake and **3-4 percent finish both canyons**.

**Limits**
- The old land surface **rises southward**, from about 1,130 m at Lees Ferry to 1,900 m at the confluence. The water must have a way through that rise at or below 1,715 m, or it leaves by Telegraph Flat. This is the missing Kaibab crossing again (G1), made longer. The model charges for the rock but does not explain the route.
- The rock mix and boulder share are those of the main canyon, not measured for Marble Canyon.
- The run stops at Lees Ferry. Glen Canyon is not included.

### 8.6 A second gorge, and the lava dams

**Ricobayo, Spain, 1934-39** (Anton et al. 2015). Dam overflow of about 80-1,500 m3/s cut a gorge 270 m long and 100 m deep in fresh, jointed granite. The paper gives dated steps.

| Test | Seen | Our law | Verdict |
|---|---|---|---|
| Can a flood break strong jointed rock at a fall? | Yes, at 9-109 kW/m2 | Needs several hundred | **Supports 8.4.** Our threshold looks too strict |
| Does it need sand and boulders as tools? | No, the lake trapped them | Not needed | Supports |
| Retreat on the two flood days in March 1934 | 75 and 100 m/day | 25 m/day | Law too slow by 3-4 times |
| **Retreat over the first flood season** | **1.4 m/day** | **13-25 m/day** | **Law too fast by 9-18 times** |
| All overflow days, 1934-39 | 0.4 m/day | 13-25 m/day | Too fast by 35-70 times, but engineers were adding concrete |

The season-mean flow is not tabulated, so 150-400 m3/s was used.

**What it means.** Ricobayo moved in jumps with long pauses. Canyon Lake Gorge, our calibration, was one short flood. If a years-long flood also pauses, the plucking rate falls to about 0.06, and **no amount of water up to 3 million km3 finishes the canyon.** The hopeful reading is that Ricobayo's flow was near its threshold while ours is about 100 times larger per metre of width, so the pauses may vanish. That is a guess, not a measurement. Widening the ensemble to Ricobayo's full range (0.015-4) still gives 6-7.5 percent to the lake and 4-5 percent for both canyons.

**Lava dams: tried, not solved.** Ricobayo is a close match for the Colorado cutting a lava dam: similar water per metre of width, a tall face, jointed igneous rock. The 13 dams hold 22 km3 of lava (Dalrymple & Hamblin 1998) and, by our estimate, about 540 km of combined length. About 4,590 years are available.

| Step, all 13 dams in turn | Years |
|---|---|
| Fill the lakes | 27 |
| Waterfall retreat at Ricobayo's first-season pace, all year round | 1,100 |
| Same, at its all-overflow-days pace | 4,100 |
| Same, at its calendar pace, pauses included | **12,000, too long** |
| **Carry the lava away**, blocks 0.1 m, grinding 1 percent per km | 2,600 |
| Same, blocks 0.15 m | 3,900 |
| **Same, blocks 0.3 m** | **never** |

So the dams fit only if the lava broke into pieces of about 0.15 m or less. Lava chilled by water can have closely spaced cracks, but outburst deposits there hold basalt boulders over 10 m across. Outburst floods could carry larger blocks; that is not modelled. **Cooling** by conduction alone would add up to about 4,300 years; contact with the river would shorten it, by an amount we have not worked out.

### 8.7 Simple answers, and what would confirm each

| Blocker | Simple answer | Test |
|---|---|---|
| Kilometre-high waterfall | A short fall above long rapids | Steps or benches in the canyon's long profile |
| **Thick beds (solved, 8.4)** | **Jointed rock, broken at small falls** | Joint spacing in fresh rock, from drill cores |
| Getting across the Kaibab | One low valley, at or below 1,715 m, collects everything | Old gravels or a bench below 1,715 m |
| Same, with no valley | The canyon **is** the valley, cut in one pass from the rim for 350,000-450,000 km3. But water must then stay above the 2,300 m crest until the cut is through, or it leaves by Telegraph Flat | How long water could stand that high |
| Same, by cave | Drainage under the arch through the Redwall and Muav limestones (Hill et al. 2008; Hill & Polyak 2014). Lake water only, not the main flow | Read the full papers; size of passages needed |
| Lava dams (**not solved**, 8.6) | Waterfalls cut back through them, and the lava broke small | Block size in the dam remnants: 0.15 m or less |
| **Marble Canyon (solved, 8.5)** | **The same cut carries on to Lees Ferry**, if about 400,000 km3 is available | A way through the rise south of Lees Ferry at or below 1,715 m |

### 8.8 What still counts against the scenario
1. **The water supply. This is the main blocker.** 400,000 km3 is about 1.2 km deep over the plateau, and nothing in the terrain could hold it. A valley 5 km wide would drain most of such a sheet in weeks, and the last few metres in about a year (set-aside file, 11Z), but the model works best when the water takes 2-15 years. **The best lead, a self-cutting notch in a high rim, was tested and fails (Section 8.10).** Cut from the rim, the need rises to about 420,000 km3.
2. **Sustained flow.** The new example's peak, 2.5 million m3/s, is well inside the record (Missoula, about 17 million). Its **duration** is still **OUT-OF-RANGE**: those floods lasted days to months.
3. **The Gulf sediment** must also arrive in the short timescale, nearly all of it during the Flood stage. No progress.
4. **The missing boulders.** At 2 percent per km, about **120 km3 of boulders passes the Grand Wash Cliffs**, 44 km3 of it gets 50 km farther, and 16 km3 gets 100 km. No such deposit is reported.
5. **Lava dams.** The river cannot clear them in time unless the lava broke into blocks of about 0.15 m or less (Section 8.6). Building and cooling time are extra. Three dam heights are unknown and set to 300 m. At least five dams failed catastrophically (Fenton et al. 2004); the others are not shown to have.
6. **A lake with no beds of its own.** The Bidahochi beds are reported at about 1,920-2,250 m, above our 1,710 m lake, so they belong to other, higher water. Then no deposit is known for our lake, and P3 loses its direct evidence. The 1,920-2,012 m range is from a secondary source; only the 2,250 m shoreline is from a paper we hold.
7. **The rapids run past the cliffs** early on, for roughly 100 km. The model assumes a confined channel there at today's river slope.
8. **The plucking rate may not last.** Ricobayo averaged 9-18 times slower than our law over a season (Section 8.6).
9. The final bed is set to today's river profile, and Glen Canyon is not included.
10. **The landing level.** The flood must first cut through the lake floor below the cliffs. That adds about 100,000 km3 to the water needed, and more if small falls did not form there (Section 8.11).
11. **Quiet river beds on the limestone.** Siltstone with early Colorado River gravel lies on top of the limestone without a break. That looks like a modest river arriving, not a flood of millions of m3/s. Not resolved.

### 8.9 Next steps
1. **Look for signs of falls in the limestone**: dry waterfalls, plunge pools or stepped channels on Grapevine Mesa and at the edges of the trough. Section 8.11 depends on them.
   **Then the water.** There is no working lead. The cheapest direction left is to **need less of it**: before the limestone was counted, boulders at 10 percent of the rock instead of 36 cut the need from 420,000 to 180,000 km3. That takes evidence that the thick limestones broke to sand and mud, not blocks. We have none; the measured joints point to blocks.
2. **Look for the boulders** below the Grand Wash Cliffs. 120 km3, mostly starting at 0.3-1 m, is a clear, checkable prediction.
3. **Look for the crossing** at or below 1,715 m.
4. **A long flood far above the threshold.** Does retreat stay fast for months, or pause as at Ricobayo? The scenario now depends on this as much as on grinding.
5. **Bidahochi elevations** from the geologic maps, to confirm item 6 of 8.8.
6. **Block sizes in the lava-dam remnants**, and what the outburst floods could carry.
7. Grinding rates for metre-size and cherty limestone are still needed.

### 8.10 The self-cutting notch: tested, and it fails

Code: `model/coupled_notch.py` (about 1 min; add `sweep` for the random runs). Results: `data/dem/coupled_notch.json`. Details: set-aside file, Section 11AB.

**The test.** One model now solves the lake level, the notch, the route and the main waterfall together, from Lees Ferry to the cliffs. The notch's speed is calculated, not typed in. All rock is cut from the rim and all water is counted once. Given the old inputs, it repeats the old answers: 5.8 and 8.3 years (documents: 5.8 and 8.4).

**Question 1: can the notch cut?** Only if small falls line the route from the first day, and then it cuts too fast.

| Rim at 3,650 m (406,000 km3) | Notch speed | Peak flow, million m3/s | Miles cut, of 223.5 to the lake |
|---|---:|---:|---:|
| No falls above the main one | **0, stalls** | 0.2 | 0.5 |
| Falls only where the water runs fast enough to form them | 4.1 m/day | 42 | 152 |
| Falls everywhere | 4.2 m/day | 42 | 163 |
| High rim at the notch only, today's land beyond | 8.0 m/day | 385 | 83 |
| Today's land, no added rim | 0, stalls | 0.2 | 0.3 |
| Falls everywhere, plucking 0.3 | 0.5 m/day | 3.8 | 131 |
| Falls everywhere, plucking 0.06 (Ricobayo) | 0.05 m/day | 0.25 | 27 |

For scale, the largest flood on record, Missoula, was about 17 million m3/s.

**Why no setting fixes it.** The notch's speed is simply *slope of the land x speed of the falls*. The small falls and the main waterfall obey the same law, so slowing one slows the other. The small falls carry little rock and the main one carries the whole canyon, so the lake is empty, or the notch has stalled, before the main waterfall arrives.

**Attempts to rescue it.** Finer time steps, other widths, boulder sizes and grinding rates, other rim shapes, and even letting the rock above the main fall vanish for free: none reached the lake. In 240 random runs with falls allowed everywhere, **1 reached the lake and none finished Marble Canyon**.

**Question 2: does the total work with a perfect notch?** With the speed typed in at its best value, and all rock charged:

| Rim height | Reaches the lake | Reaches Lees Ferry |
|---|---|---|
| 3,000 m | no | no |
| 3,100 m | yes, at 0.2-0.3 m/day | no |
| 3,300 m | yes, at 0.6 m/day or slower | no, at most 48 of 67 miles |
| 3,650 m | yes, at every speed tried | no, at most 52 miles |
| 3,950 m | yes, at every speed tried | no, at most 56 miles |

The earlier result, both canyons in 6.8 years, does not survive. Once the cut reaches the lake nothing meters the water, and the rest leaves in a rush.

**Question 3: how high must the rim have been?** At least about **3,100 m**, even with a perfect notch, and then only as far as the lake. No height tried up to 3,950 m finishes both canyons.

| Side | Lowest pass would have to rise | Length of rim below 3,100 m | Evidence it was higher |
|---|---:|---:|---|
| West | 1,340 m | 990 km | Land beyond dropped along faults |
| South | 1,100 m | 625 km | Yes: gravels came from highlands to the south and west. No height found |
| East | 1,040 m | 780 km | None found |
| Northeast | 570 m | 265 km | None found |
| North | 520 m | 20 km | Partial: old closed basins |

A review of ancient-elevation studies (Heitmann et al. 2021) puts the plateau's lake beds at **about today's height or lower**: 1.9 km for the Bidahochi, 1.5 km for the Baca Formation in New Mexico, each good to about 0.5 km. That supports using today's basin floor. It gives no support for a rim 1 km higher.

**Question 4: the order of events.** The order itself is possible: the land west of the cliffs dropped, a quiet lake laid down limestone there, and then the river came. **The heights are the problem.** The limestone cap of Grapevine Mesa "essentially marks the floor of a lake that immediately predates arrival of the Colorado River" (Faulds et al.). In our elevation data it stands at about 840-930 m. So the first drop at the cliffs was about 400 m, not 950. Section 8.11 tests whether the flood could cut that floor down in time.

**Question 5: is there a simpler source?** Not found.
- **Rain or inflow:** 350,000 km3 in 15 years is about 23,000 km3 a year, or 70 m of rain a year over the plateau.
- **Water squeezed from fresh sediment:** even a 1 km thickness of clean, coarse sand along 1,000 km of outlets passes about 50-500 km3 a year. That is 50-500 times too slow.

**Limits.** The notch needs at least 15 m of water over it to start. The land between the rim and the cliffs is assumed, not known. Flow width is limited to 5 km (2 and 20 km were also tried). The highest flows are far outside the range the cutting law was calibrated on, and peak flows shift by about 20 percent with finer time steps. Boulders dropped on the flat parts of the route were not charged for, which favours the idea.

### 8.11 Can the flood cut through the limestone? Yes, if falls form in it

Code: `model/limestone.py` (about 1 min; add `least` for the water needed). Results: `data/dem/limestone.json`.

**The test.** The route now runs 135 miles past the cliffs, to Laughlin. The flood has to cut its own way down from 900 m, using the same cutting and boulder rules as the canyon. It also has to carry the canyon's boulders through. A drop at the cliffs takes time to travel up the canyon to the waterfall, and that delay is charged. With no limestone the model repeats the earlier answer, 5.8 and 8.3 years.

**How fast the floor drops** (400,000 km3, small falls everywhere; range over three guesses at the old surface):

| | Start | Year 1 | Year 2 | Year 5 |
|---|---:|---:|---:|---:|
| Height of the floor at the cliffs, m | 900 | 665-900 | 565-710 | 405-455 |

**What it does to the canyon** (rock below the old valley floor, 5-year drain):

| Case | 400,000 km3 | 600,000 km3 |
|---|---|---|
| No limestone (old assumption) | both canyons, 8.3 yr | both, 4.7 yr |
| Soft enough to erode without falls (favourable) | both, 9.2 yr | both, 5.0 yr |
| **300 m of limestone over soft beds, falls everywhere** | **lake only**, 60 of 67 Marble miles | **both, 6.0 yr** |
| Hard rock all the way, falls everywhere | lake only, 53 miles | both, 6.2 yr |
| Lake at 550 m still standing at Laughlin | neither | both, 9.7 yr |
| Plucking 0.3 | neither | lake only |
| **No falls in the limestone** | **neither** | lake only, 36 miles |
| Layered, plucking 0.06 (Ricobayo) | neither, 55 miles in all | neither, 72 miles in all |

**Least water for both canyons, km3**

| Case | Water |
|---|---:|
| No limestone | 350,000 |
| Soft rock | 400,000 |
| **Hard or layered, falls everywhere, any of the three surfaces tried** | **450,000** |
| Same, all rock from the rim | 500,000 |
| Lake standing at 550 m at Laughlin | 560,000 |
| No falls in the limestone | 710,000 |

**What decides it is whether small falls form.** On the bare slope the water's power is about 15 kW/m2. The threshold for hard limestone is hundreds. This is the same weak point as the notch, but here there is a reason for falls: hard limestone lying on soft sandstone and siltstone is the classic setting for a waterfall, as at Niagara. That is a reason, not proof. If falls form only where the water runs fast enough by itself, the result depends on the old surface: the floor stays at 900 m on two of the three, and stops at about 660 m on the third.

**What is known and what is not**

| Input | Label |
|---|---|
| Limestone surface 840-930 m at the cliffs (900 used; 840 gives 61 Marble miles instead of 53) | Measured today; assumed not to have moved |
| Limestone up to 300 m, over 120 m or more of sandstone and siltstone, over 250 m or more of gravelly rock | Reported (Faulds et al.) |
| Lake level of about 560 m in Mohave Valley when the river arrived | Reported (Pearthree & House 2014, search summary only) |
| Surface farther downstream; where falls form | **Unknown**, three cases each |
| Strength of the limestone and of the beds below | **Assumed**: like the canyon's own limestone, and soft |

**Correction.** The earlier rough bound, a floor fixed at 900 m, used a straight-line riverbed. With the real one, 400,000 km3 cuts 169 miles, not 153. The verdict is the same.

---

## 11. References

**Used by the current model.** Read in part or full unless marked:
- Lamb & Fonstad 2010, *Nature Geoscience* 3:477-481. https://lamb.caltech.edu/documents/19606/ngeo894.pdf
- Lamb et al. 2008, Box Canyon, *Science* 320:1067-1070. https://lamb.caltech.edu/documents/19557/Lamb_et_al_Science_2008.pdf
- Baynes et al. 2015, Iceland canyon, *PNAS* 112:2355-2360. https://pmc.ncbi.nlm.nih.gov/articles/PMC4345614/
- Bursztyn 2015, Utah State University dissertation, Appendix D: rock strength (Tables 1A, 1B) and joint spacing scores (Table 1C). https://digitalcommons.usu.edu/etd/4449/
- Selby 1980 scoring key for Table 1C, as reproduced in Simon et al. 2015, Table 2. https://jssm.umt.edu.my/wp-content/uploads/sites/51/2015/12/3w.pdf
- Roller 1989, Redwall joints, USGS Open-File Report 89-463 (preliminary report). https://pubs.usgs.gov/of/1989/0463/report.pdf
- Rock-quality formula from joint spacing (Priest & Hudson 1976): **used from memory, to verify.**
- Anton et al. 2015, Ricobayo gorge, *Nature Communications* 6:7963. https://www.nature.com/articles/ncomms8963
- Drainage areas above Lees Ferry and of the Little Colorado (80 to 20 percent), the rim height beside Navajo Bridge, the pre-dam seasonal flow and the lava cooling rule: **from memory, to verify.**
- Attal & Lave 2009, pebble abrasion, *J. Geophys. Res.* 114, F04023. https://doi.org/10.1029/2009JF001328
- Dorsey 2010, Gulf sediment volume, *Geology*. https://pages.uoregon.edu/rdorsey/Downloads/Dorsey_2010.pdf
- Dorsey & Lazear 2011 poster, plateau erosion volume (preliminary). https://csdms.colorado.edu/w/images/Dorsey-chapman-poster-2011.pdf
- Hill, Eberz & Buecher 2008, *Geomorphology* 95; Hill & Polyak 2014, *Geosphere* 10(4). **Abstracts and summaries only.**
- Dalrymple & Hamblin 1998, lava-dam heights, *PNAS* 95:9744-9749. https://pmc.ncbi.nlm.nih.gov/articles/PMC21407 The river flow used to fill the lakes, 18.5 km3/yr (about 15 million acre-feet), is **from memory, to verify.**
- Flood peaks: Missoula 17 +/- 3 million m3/s and Bonneville about 1 million (O'Connor et al. review, https://pubs.usgs.gov/publication/70217223). **Search summaries only for the Missoula figure.**
- Bidahochi elevations, 1,920-2,012 m: **secondary source** (https://en.wikipedia.org/wiki/Bidahochi_Formation).
- Fenton et al. 2004, lava-dam outburst floods, *Journal of Geology*. **Abstract only.**
- Faulds et al., Colorado Plateau-Basin and Range boundary, field guide (Hualapai Limestone, Grapevine Mesa). **Searched, key passages read.** https://nbmg.unr.edu/staff/faulds/Faulds_et_al-final-i978-0-8137-0011-3-11-0-119.pdf
- USGS Professional Paper 1111, Hualapai Limestone. **Searched, key passages read.** https://pubs.usgs.gov/pp/1111/report.pdf
- Pearthree & House 2014, lake levels in Mohave and Cottonwood valleys. **Search summary only.** https://pubs.usgs.gov/publication/70189809
- Heitmann et al. 2021, plateau elevation review, *Frontiers in Earth Science* 9:648605. **Key passages read.** https://www.frontiersin.org/articles/10.3389/feart.2021.648605/full
- Rim gravels (Elston & Young 1991). **Abstract only.** https://pubs.usgs.gov/publication/70016531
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
- **Rock strength:** matters only through the plucking threshold. The thick Redwall and Muav beds pass it at small falls (Section 8.4).
- **Amount of Flood water, boulder grinding rate and plucking rate:** the inputs that decide the result (Sections 8.3, 8.5 and 8.6).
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
