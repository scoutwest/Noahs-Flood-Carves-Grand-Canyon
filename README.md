# Noah's Flood Carves Grand Canyon

*A scenario tested against measured data. The title is the hypothesis, not a proven result.*

A data-grounded test of one young-earth model: Noah's Flood supplied the water, dams of logs, brush, sand and mud
held it on the high plateau, the water ran muddy, and a waterfall working upstream cut the Grand Canyon in about 2-3 years.
**Main open question:** what let the water out slowly enough? A narrow outlet failed.
Mud in the flow eases the question but does not settle it. The young-earth timeline is a stated premise, not a finding.
Terrain, water, rock and sediment are checked against measured data, and failures are reported as failures.

- **[Non-scientific overview](<Non-scientific overview.md>)** tells the whole story in plain language.
- **[Noah's Flood Carves Grand Canyon](<Noah's Flood Carves Grand Canyon.md>)** is the current model. Start at **Section 0**, then **Section 8**.
- **[Set-aside ideas and lab notebook](<notes/Set-aside ideas and lab notebook.md>)** keeps every earlier path, with what would bring each one back.
- `notes/` also holds `ComputeLakeMeadPre1935Dem.md` (how the pre-dam Lake Mead floor was worked out), and the
  rules and results of the outlet, rock outlet, mud and other tests.
- `model/`: Python code (numpy, scipy, rasterio). Run from this folder, for example `python -m model.one_drop`.
- `data/dem/`: USGS elevation data and derived results. `outputs/`: figures.

Not included: third-party papers (`refs/README.md` lists them) and large rasters that `model/fetch_dem.py`,
`model/fetch_dem_basin.py`, the merge scripts and `model/lakemead_predam.py` rebuild from USGS sources.
