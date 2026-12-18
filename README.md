# AI Lab 2 Data Analysis — Button & Bear

Thomas L. Ricks · MasterClass Executive AI Lab 2 · Data & Financial Analysis

## Recommendation

Pilot **Option B**, the price and shipping reset. Test **Option C**, the $49 bundle, against B at the same time. Do not continue Option A, the blanket 10% discount with free delivery. Do not roll the bundle out broadly until cannibalization, stock cover, and cash pass the readiness gate.

Planning case Q4 operating profit: A $8,660 · B $47,881 · C $50,232.
The bundle lead is $2,351 and disappears if more than about 27% of bundle buyers would have bought the Pocket + Classic pair at full price anyway.

## What is in this repository

| Path | What it is |
|---|---|
| `index.html` | Presentation dashboard. This is the page Thomas shows on screen in the video. |
| `script/index.html` | Large-text recording script page. |
| `SCRIPT.md` | Recording script with timing and screen cues. About 4.5 minutes at a calm pace. |
| `analysis/Button_Bear_Analysis_Model.xlsx` | Working model with editable formulas: README, Inputs, Checks, Q3_Bridge, Baskets, Forecast, Inventory_Cash, Competitors, Converge_Diverge. |
| `analysis/analyze.py` | Rebuild script. Unzip the case files into a `source/` folder beside it, or set `BUTTON_BEAR_SOURCE` to the unzipped folder, then run it. |
| `DEVELOPER_HANDOFF.md` | Full developer handoff: sources, method, numbers, assumptions, deployment, and open items. |
| `vercel.json` | Clean URLs with trailing slash, so `/script/` resolves. |

## Run locally

```bash
python3 -m http.server 8766 --bind 127.0.0.1
```

Then open `http://127.0.0.1:8766/`. Serve the folder; do not open `index.html` as a file, because the script and workbook links are relative paths.

## Deploy

Static site, no build step. Vercel project root is the repository root. Every push to the production branch redeploys.

## Data honesty

Button & Bear is a fictional, synthetic teaching case as of September 30, 2026. USD, US direct-to-consumer only, sales tax excluded. Actuals April to September 2026. Forecast October to December 2026. Planning assumptions are unvalidated management estimates. Competitor snapshots are context, not demand proof. Operating profit is not cash flow.
