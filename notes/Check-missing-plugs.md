# Check: are the plugs really missing?

> **Done 2026-12-24.** Claims 1, 3, 4 and 6 confirmed; 2 confirmed with a detail corrected; 5 corrected: a late break-out flood could carry off sand plugs. Results: Section 8.18 of the main document. **Still open:** flood scars outside the gaps, and finer maps. The text below is the original brief.

**For a new session.** Test the findings in Sections 8.16 and 8.17 of the [main document](<../Noah's Flood Carves Grand Canyon.md>). Try to overturn them; do not assume they are right.

## The issue in brief
The plugged-reservoir scenario (8.15) holds Flood water at 2,700 m by blocking every low gap in the rim with sand and gravel, tied with logs and sealed with brush and mud. Wood would have rotted. Banks of sand and gravel should remain. The first search found none, and the map of the lowest gap, Telegraph Flat, counts against one there.

## Start here (about a minute)
1. `python -m model.check_plugs` recomputes gap heights by a second method and lists all 34 low gaps.
2. `python -m model.check_plugs map` downloads the USGS map and draws the gap on it: `outputs/plug_check/telegraph_flat.png`. Look at it yourself. Needs `pymupdf`.
3. `python -m model.gap_wear` repeats the wear test.

On a fresh clone, run `python -m model.fetch_dem_continent` first (large terrain file, not in the repo).

## Claims to check

| # | Claim | How to check | Would overturn it |
|---|---|---|---|
| 1 | The lowest gap is Telegraph Flat, 1,714 m on fine terrain (1,751 m on the 2 km grid), so its plug is 949-986 m tall | Script, step 1 | A lower gap elsewhere, or a wrong route |
| 2 | That gap shows bedrock (Moenkopi, "Trmm") and thin stream deposits ("Qah"), with no thick sand or gravel | Map, step 2, and its unit descriptions | A finer map, well log or field report with thick sand or gravel there |
| 3 | Foreign gravels near the gaps have ordinary sources | Read the papers behind 8.16 | Stones that can only have come from inside the reservoir |
| 4 | No shorelines near 2,700 m have been reported | New searches, state by state | One published shoreline or beach gravel near that height |
| 5 | Wear cannot explain the missing plug: 949 m or more must go, and the fastest measured wear is about 12 times too slow for the rock alone | Step 3, and the two rate sources | Wear near 100 mm a year over a whole landscape |
| 6 | The gap near Show Low (2,009 m fine, 2,037 m coarse) needs a 663-691 m plug whatever happened at Telegraph Flat | Script, step 1 | A higher true gap there |

## Known weak spots
- **32 of 34 gaps were never checked.** Only Telegraph Flat was checked on a map; Thoreau was checked from a legend, not confirmed to cover the gap itself.
- **"No reports" is not "nothing there".** Most searches gave summaries, not full papers. Read as summaries only: the Mogollon Rim gravels.
- **The Telegraph Flat map is 1:100,000** and was read by eye. The gap's place on it is good to about 1 km. Deposit thickness there is not measured.
- **Wear rates are today's.** Heavier rain on soft ground was not tested.
- **Fine heights come from 12-arc-second terrain** (about 370 m cells), which can miss a narrow notch.
- **One error was already found here:** a tree-ring date was given to the wrong site (corrected in 8.17). Check the other citations as hard.

## Rules, fixed before the first search (do not loosen them after seeing results)
Wood counts as gone. Loose sand may wear away at up to 10 cm a year: 437 m in 4,370 years. Radiometric ages are not used either way.
- **Support:** foreign gravel, sand banks, shorelines near 2,700 m (or stepped below it), or lake mud on the reservoir floor, in two places or of two kinds, not tied by its authors to a local stream, glacier, wind or older rock unit.
- **Lead:** one such deposit, or one whose origin is disputed.
- **Neutral:** nothing reported, not mapped, or erosion could have removed it.
- **Against:** a plug over 437 m tall left nothing in a gap mapped in detail; or loose material older than the reservoir lies undisturbed there.

## Suggested order
1. Steps 1-3 above, then claims 1, 2, 5 and 6.
2. Claim 2 again on finer maps of Telegraph Flat (Utah Geological Survey, 1:24,000).
3. The unchecked gaps needing plugs over 437 m, tallest first: Show Low; the three in New Mexico; Flagstaff and the Mogollon Rim; the Wyoming gaps.

## Report back
For each claim: **confirmed, corrected or overturned**, with the source and whether it was read in full or as a summary. Update 8.16 and 8.17, keep any replaced text in the lab notebook, and say plainly if the plain-language overview must change. Ask Ray before committing or pushing.

**Next question after this:** can the model work with Telegraph Flat left open? Not tested.
