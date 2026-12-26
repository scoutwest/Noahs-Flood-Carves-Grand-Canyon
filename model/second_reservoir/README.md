Second reservoir above Lees Ferry. Rules and results: `notes/Second reservoir test - rules and results.md`.

Run from the project root. C is any folder for the working tables, such as `data/dem/_tiles/second`. Needs `data/dem/dem_z9_basin.tif` (`model/fetch_dem_z9.py`) and `python -m model.rock_outlet build linear`.

1. `lake_map.py C`: lake volumes and dam lengths. Run this first
2. `second.py C`: one dam. `loose_timing.py C`, `bad_cases.py C`, and `checks.py C PART PROCESSES` (parts c, d, e)
3. `small.py C "held 400" PROCESSES` (or `loose`, `held 100`) and `small2.py` the same way: small dams
4. `stair_map.py C`, then `stair.py C tab`, then `stair.py C PART PROCESSES` (parts x, y, z) and `stair2.py C`: the staircase

Each takes about 1 minute or less, except `second.py`, which took about 2 with 8 processes.
