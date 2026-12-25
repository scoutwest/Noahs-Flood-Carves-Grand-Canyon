# Noah's Flood Carves Grand Canyon

*A scenario tested against measured data. The title is the hypothesis, not a proven result.*

A data-grounded test of a young-earth scenario in which a lake east of the Kaibab Uplift (Hopi Lake) overtops
its rim and carves the Grand Canyon quickly. The young-earth timeline is a stated premise, not a finding.
Terrain, water, rock and sediment are checked against measured data, and failures are reported as failures.

- **[Non-scientific overview](<Non-scientific overview.md>)** tells the whole story in plain language.
- **[Noah's Flood Carves Grand Canyon](<Noah's Flood Carves Grand Canyon.md>)** is the current model. Start at **Section 0**, then **Section 8**.
- **[Set-aside ideas and lab notebook](<notes/Set-aside ideas and lab notebook.md>)** keeps every earlier path, with what would bring each one back.
- **[Check-missing-plugs](notes/Check-missing-plugs.md)**: a finished check of the missing plugs; results are in Section 8.18.
- `notes/` also holds `Gate-G1-Fail.md` and `Gate-G1-Fail2.md` (short briefs on the lake-level problem) and `ComputeLakeMeadPre1935Dem.md` (how the pre-dam Lake Mead floor was worked out).
- `model/`: Python code (numpy, scipy, rasterio). Run from this folder, for example `python -m model.one_drop`.
- `data/dem/`: USGS elevation data and derived results. `outputs/`: figures.

Not included: third-party papers (`refs/README.md` lists them) and large rasters that `model/fetch_dem.py`,
`model/fetch_dem_basin.py`, the merge scripts and `model/lakemead_predam.py` rebuild from USGS sources.
