# Developer Handoff — AI Lab 2 Data Analysis

Project: **AI Lab 2 Data Analysis** (Button & Bear Q4 offer decision)
Owner: Thomas L. Ricks
Prepared: December 18, 2026
Status at handoff: site, workbook, and recording script built, pushed to GitHub, and deployed live on Vercel production. Deployment protection is set to preview deployments only, so the production presentation link opens publicly while preview links stay protected.

This file is the complete handoff. A developer who has only this repository and the original case files should be able to rebuild every number, change every assumption, redeploy the site, and know exactly what is proven, what is assumed, and what is still open.

---

## 1. What Thomas asked for

1. Start a GitHub repository so the site can be hosted on Vercel. Project name: AI Lab 2 Data Analysis.
2. Build the site as the presentation, and make Thomas look good.
3. Build the presentation script in Thomas's voice, plain and easy to read.
4. Converge and diverge all internal and external data, look outside the box, and name what Thomas may not be seeing.
5. Update Notion before, after, and as necessary.
6. Build a full markdown file for developer handoff (this file).
7. Use Composio MCP.

Lab requirements behind the request (MasterClass Executive, Data & Financial Analysis & Dashboards with AI):

- Workflow: Explore, Frame, Analyze, Verify, Visualize.
- Final output: a short leadership brief supported by a working analysis someone else can inspect.
- Submission: a 3 to 5 minute video, voiceover in Thomas's own voice (no AI-generated voice or video), finished deliverable visible on screen, uploaded as MOV or MP4, maximum 500 MB.
- Grading: Problem / Application Fit, Meaningful Use of AI, Artifact Quality, Presentation Quality.

## 2. Sources supplied

| Source | What it contains | How it was used |
|---|---|---|
| `1_START_HERE.docx` | Learner materials index, case site note, synthetic-data warning | Scope and starting point |
| `Button_Bear_Learner_Brief.pdf` | Decision, three options, what leadership needs | Framing the analysis |
| `Button_Bear_Case_Files.zip` | 2 Excel workbooks, 14 CSVs, README | All calculations. Source files unchanged; work done in copies |
| `11052026_-_MC_Executive_-_AI_Labs_-_Data_and_Financial_Analysis.pdf` | November 5, 2026 live lesson slides. 12 of 25 pages are pictures; appendix pages readable | External checkpoint for converge/diverge only |
| `MasterClass_Executive_AI_Lab2.txt` | Lab instructions, rubric, submission rules | Deliverable shape |
| `lab02-transcript-email-ready.txt` | Hamilton Pinto Jr. example project transcript | External reference only. Not Thomas's work. Not copied |

Case files inside the zip: `Company_Financials.xlsx`, `Planning_Inputs.xlsx`, `orders.csv`, `order_items.csv`, `monthly_actuals.csv`, `budget.csv`, `budget_baskets.csv`, `budget_product_units.csv`, `products.csv`, `marketing_attribution.csv`, `historical_policies.csv`, `inventory.csv`, `supplier_terms.csv`, `planning_assumptions.csv`, `competitor_snapshots.csv`, `data_dictionary.csv`, `README.txt`.

## 3. The decision

As of September 30, 2026. Button & Bear sells keepsake teddy bears online.
Products: Pocket $20 (cost $8, 15 cm), Classic $35 (cost $14, 28 cm), Bedtime $50 (cost $22, 40 cm).

- **A Continue:** 10% off merchandise and free delivery on every order.
- **B Reset:** regular prices. $4.95 delivery below a $45 merchandise subtotal; free at $45 or more.
- **C Reset + bundle:** B prices and delivery, plus a $49 Pocket + Classic bundle with gift sleeve. Sleeve adds $0.50 product cost. No additional discount on the bundle.

Leadership must choose before committing to inventory. Supplier lead time is 45 calendar days.

## 4. Method, in the order it was done

### Explore
Read the brief, README, and data dictionary before calculating. Key grain rules:
- `orders.csv`: one completed, paid, fulfilled order per row. 10,800 orders, all unique `order_id`.
- `order_items.csv`: one SKU line per order. 12,630 lines. Join on `order_id`.
- Never sum order-level shipping cost after the one-to-many join without aggregating first. Product lines were grouped by order before any shipping math.
- Revenue = gross product sales − discount + customer shipping revenue − refunds. Refunds are zero in this case. Sales tax excluded.
- Operating profit = revenue − product cost − shipping/fulfilment − marketing − fixed overhead. Excludes tax, interest, depreciation, returns.

### Frame
Decision: which Q4 offer, at what inventory commitment, with what test before broader rollout.
Audience: leadership choosing the offer, and lab reviewers grading problem fit, AI use, artifact quality, and presentation.
Success measure for the test: contribution per visitor (revenue − product cost − delivery cost, divided by visitors), because orders alone cannot separate traffic from conversion.

### Analyze
Rebuilt monthly actuals from `orders.csv` and checked every month against `monthly_actuals.csv`. All differences zero.
Built Q3 baskets from `order_items.csv` grouped by `order_id`. Forecast keeps the Q3 basket mix unless the bundle replaces part of it. That is an assumption, labeled everywhere it is used.

### Verify
Adversarial checks:
1. Reconciliation checks (workbook `Checks` sheet).
2. Bundle cannibalization break point (Section 8).
3. Basket-mix sensitivity: budget mix and April–June mix (Section 9).
4. Inventory timing against the 45-day lead time (Section 10).
5. Cash deposit against opening cash and reserve (Section 10).
6. Converge/diverge against slides appendix and example transcript (Section 11).

### Visualize
Static dashboard (`index.html`) in video order: recommendation first, Q3 truth, market context, scenario toggle, bundle slider, readiness gate, converge/diverge, recommendation and test. Navy and gold, large type, phone-friendly, no sideways scrolling by design, print stylesheet included.

## 5. Q3 results (rebuilt, exact)

| Q3 2026 | Budget | Actual | Change |
|---|---:|---:|---:|
| Orders | 5,000 | 6,000 | +20.0% |
| Units | 6,500 | 7,202 | +702 |
| Gross product sales | $175,000 | $206,665 | +$31,665 |
| Discounts | $0 | $20,667 | +$20,667 |
| Total revenue | $175,000 | $185,999 | +6.3% |
| Product cost | $70,600 | $84,462 | +$13,862 |
| Shipping / fulfilment | $25,000 | $39,000 | +$14,000 |
| Marketing | $30,000 | $39,000 | +$9,000 |
| Fixed overhead | $18,000 | $18,000 | $0 |
| Operating profit | $31,400 | $5,537 | −82.4% |

Budget basis: approved June 15, before the blanket promotion. No discount, free shipping, planned shipping cost $5 per order, marketing $6 per order, gross $35 per order, product cost $14.12 per order.

### Profit bridge, budget to actual

| Step | Effect | Running profit |
|---|---:|---:|
| Budget operating profit | — | $31,400 |
| Extra 1,000 orders at budget contribution ($35.00 − $14.12 − $5.00 − $6.00 = $9.88) | +$9,880 | $41,280 |
| Smaller / different basket mix (actual gross $206,665 vs $210,000 at $35 × 6,000) | −$3,335 | $37,945 |
| 10% discount | −$20,667 | $17,278 |
| Product-cost mix saving (actual $84,462 vs $84,720 at $14.12 × 6,000) | +$258 | $17,537 |
| Shipping cost per order $5.00 → $6.50 (6,000 × $1.50) | −$9,000 | $8,537 |
| Marketing per order $6.00 → $6.50 (6,000 × $0.50) | −$3,000 | $5,537 |
| Actual operating profit | — | $5,537 |

Shipping increase split: $5,000 volume (1,000 extra orders × $5) + $9,000 unit cost. Carrier surcharge rose July $0.50, August $1.00, September $1.50 per order.
Marketing increase split: $6,000 volume + $3,000 unit cost.

Caution: the bridge explains the money. It does not prove the promotion caused every behavior change. Marketing spend and carrier surcharge changed at the same time, and seasonality is not controlled.

### Basket and channel findings

Q3 baskets (share of 6,000 orders): 1 Pocket 43.7% (2,621), 1 Classic 24.7% (1,479), 1 Bedtime 11.6% (698), Pocket + Classic 8.3% (500), 2 Pocket 6.7% (402), Classic + Bedtime 3.3% (200), 2 Classic 1.7% (100).
Weighted average: gross $34.44 per order, product cost $14.08 per order, 1.20 units per order. 75.0% of baskets are below $45, so Option B shipping revenue averages $3.71 per order.

April–June comparison: 1 Pocket was 21.9% of orders, Pocket + Classic pair 16.9%, units per order 1.35, profit $55,360 on 4,800 orders ($11.53 per order). Q3 profit per order was $0.92. Seasonality prevents claiming the whole difference was the promotion.

Marketing attribution: paid-attributed orders July 1,100, August 1,300, September 1,500. Organic/direct flat at 700 each month. Q3 marketing $39,000 over 3,900 paid-attributed orders = $10 per paid-attributed order. Attribution rule is last tagged paid click within 7 days. It is descriptive, not incremental lift and not lifetime value.

Small-order warning: a single Pocket under A keeps about $3.50 before marketing and overhead at Q3 delivery cost ($18.00 − $8.00 − $6.50). At $10 acquisition cost, that order loses money before overhead.

## 6. Competitor delivered prices (context only)

September 30 synthetic snapshots. Similar products are imperfect matches. No demand or elasticity implied.

| Offer | Contents | Delivered |
|---|---|---:|
| Button & Bear Pocket, Option B | 1 bear · 15 cm · $20 + $4.95 | $24.95 |
| Little Paws Tiny Pal | 1 bear · 14 cm | $21.95 |
| Button & Bear Classic, Option B | 1 bear · 28 cm · $35 + $4.95 | $39.95 |
| Little Paws Comfort | 1 bear · 24 cm | $34.95 |
| Willow & Wool Heirloom | 1 bear · 30 cm · cotton outer | $43.95 |
| Nightlight Goodnight Duo | 2 bears · 26 + 14 cm · sleeve | $48.00 |
| Button & Bear bundle, Option C | Pocket 15 cm + Classic 28 cm · sleeve | $49.00 |

## 7. Q4 forecast

### Assumptions (all demand numbers unvalidated)

| Input | Planning | Downside | Upside | Source |
|---|---:|---:|---:|---|
| Q4 orders if A continues | 7,200 | 5,760 | 8,640 | Oct 2,200 + Nov 2,400 + Dec 2,600; bounds ±20% |
| Order change when discount ends | −10% | −25% | +5% | Management hypothesis |
| Bundle share of C orders | 15% | 0% | 35% | Management hypothesis |
| Carrier surcharge / order | $1.50 | $2.00 | $1.00 | September carried forward; no Q4 contract |
| Remote-zone share | 27% | 35% | 20% | Q3 actual about 27% |
| Carrier base / fulfilment / remote extra | $4.50 / $0.70 / $1.00 | same | same | Current contract |
| Delivery cost / order (derived) | $6.97 | $7.55 | $6.40 | Base + surcharge + fulfilment + remote share × $1 |
| Marketing Q4 | $45,000 | $45,000 | $45,000 | $15,000/month, every offer |
| Fixed overhead Q4 | $18,000 | $18,000 | $18,000 | $6,000/month |

Contribution = revenue − product cost − delivery cost, before marketing and overhead.
Option A revenue per order = $34.44 × 0.90 = $31.00. Option B = $34.44 + $3.71 shipping = $38.16. Option C blends B baskets with $49 bundles at 15% planning share; bundle product cost $22.50 including sleeve.

### Results (exact rebuild, rounded to dollars)

| Scenario | A Continue | B Reset | C Reset + bundle |
|---|---:|---:|---:|
| Planning orders | 7,200 | 6,480 | 6,480 (972 bundles) |
| Planning contribution / order | $9.95 | $17.11 | $17.47 |
| **Planning operating profit** | **$8,660** | **$47,881** | **$50,232** |
| Downside operating profit | −$9,013 | $8,415 | $8,415 |
| Upside operating profit | $27,917 | $97,405 | $105,085 |

Downside B and C match because downside bundle share is zero.
Break-even: Option B could lose about 42% of Option A orders and still match A planning profit; about 49% loss reaches zero profit. The model assumes a 10% loss. That cushion supports piloting B. It does not prove customers will stay.

## 8. Bundle cannibalization (the deciding test)

Contribution change when one bundle replaces:

| Replaced basket | Change per bundle |
|---|---:|
| One Pocket (Option B) | +$9.55 |
| One Classic (Option B) | +$0.55 |
| Full-price Pocket + Classic pair ($55) | −$6.50 |
| Proportional Q3 basket (planning assumption) | +$2.42 |

Planning bundles: 972. Planning C lead over B: $2,351.
If a share *x* of bundle buyers would have bought the full-price pair and the rest replace a proportional basket, break-even is *x* ≈ 27.1%.
At 100% pair cannibalization, C planning profit falls to about $41,563, below B at $47,881.
At 100% single-Pocket replacement, C rises to about $57,164. At 100% single-Classic replacement, C is about $48,416, barely above B.
The site slider implements exactly this formula. The workbook `Forecast` sheet holds the same math in formulas.

## 9. Basket-mix sensitivity (outside the box)

The forecast holds the promotion-shaped Q3 basket mix after the reset. If reset restores larger baskets, B improves:

| Basket mix held constant | A planning profit | B planning profit |
|---|---:|---:|
| Q3 actual mix (base model) | $8,660 | $47,881 |
| Approved budget mix | $11,952 | $50,873 |
| April–June actual mix | $35,121 | $72,171 |

Read this as direction, not prediction. April–June mix under Q4 volume and costs is an illustration of mix leverage. The pilot must measure post-reset basket mix.

Other outside-the-box items:
- $45 free-shipping cliff: 2 Pockets = $40 + $4.95 = $44.95 delivered. Customers will see the cliff. Consider whether the threshold message helps or hurts conversion; measure it.
- December concentration: 2,600 of 7,200 planning A orders. December stockout is the expensive failure and cannot be fixed inside 45 days.
- Carrier surcharge trend ($0 → $0.50 → $1.00 → $1.50) with no Q4 contract confirmation. Each $1 per order is $6,480 on B planning volume.
- Returns and refunds are zero in the case. Real gift-quarter returns, likely January, sit outside the forecast window.
- No visitor, conversion, repeat-customer, or lifetime-value data was supplied. Contribution per visitor cannot be calculated from history; the test must collect the denominator.

## 10. Inventory and cash readiness

Opening stock September 30: Pocket 2,500, Classic 1,800, Bedtime 650. No inbound orders.
Supplier: 45 calendar days, minimum 500 units per SKU, increments of 100, 50% deposit at order, 50% at dispatch, unit costs valid through December 31, 2026.

### Planning demand and purchase

| Planning | Pocket demand | Classic demand | Bedtime demand | Purchase P/C/B | Purchase cost | Deposit | Cash after deposit |
|---|---:|---:|---:|---|---:|---:|---:|
| A | 4,710 | 2,855 | 1,078 | 2,300 / 1,100 / 500 | $44,800 | $22,400 | $42,600 |
| B | 4,239 | 2,569 | 970 | 1,800 / 800 / 500 | $36,600 | $18,300 | $46,700 |
| C | 4,575 | 3,156 | 824 | 2,100 / 1,400 / 500 | $47,400 | $23,700 | $41,300 |

Opening cash October 1: $65,000. Minimum reserve: $15,000.
Ending planning stock: A 90/45/72, B 61/31/180, C 25/44/326. Thin. No safety stock is built into these purchases beyond rounding to supplier increments.
C costs $10,800 more stock money than B in planning, for a $2,351 profit lead.

Timing: order October 1, arrival about November 15. Planning cumulative demand to November 15 leaves stock in every offer (B: Pocket about 498, Classic 587, Bedtime 192). Delay the order two weeks and Pocket becomes the first stockout risk in late November. Set a reorder trigger by days of Pocket cover.

Upside cash warning: upside C purchase $101,000, deposit $50,500, cash after deposit $14,500, below the $15,000 reserve before October marketing ($15,000) and overhead ($6,000). Upside B deposit $35,400 leaves $29,600.
Cash feasibility cannot be proven from profit. Collection timing and dispatch-balance timing were not supplied and must be confirmed before launch.

Downside note: downside B/C demand needs only a 500-unit Pocket purchase ($4,000) to cover the quarter on paper, ending Bedtime at about 3 units. Ordering for planning while downside happens ties up cash in stock; ordering for downside while planning happens stocks out. That asymmetry is why the pilot needs a reorder trigger and a stated service-level choice.

## 11. Converge and diverge

Internal = raw case files rebuilt here. External = lesson slides appendix and Hamilton Pinto Jr. example transcript.

| Item | This rebuild | Lesson slides | Example transcript | Judgment |
|---|---|---|---|---|
| Q3 profit vs budget | $5,537 vs $31,400 | $5,537 vs $31,400 | About $5,500 vs $31,400 | Converge; rounding only |
| Planning profit A/B/C | $8,660 / $47,881 / $50,232 | Same | About $9,000 / $49,000 / $51,000 | Converge on order; transcript rounds up. Use exact rebuild on screen |
| Downside A/B/C | −$9,013 / $8,415 / $8,415 | Same | Not stated | Converge with slides |
| Upside A/B/C | $27,917 / $97,405 / $105,085 | Same | Not stated | Converge with slides |
| Planning purchase B/C | $36,600 / $47,400 | Same | $36,400 / $48,000 | Diverge by transcript rounding |
| Recommendation | Pilot B, test C vs B, readiness gate | Sensitivity points same way | Pilot B, then test bundle | Converge |
| What none proves | Elasticity, bundle source, conversion | Assumptions labeled exploratory | Cash timing needs confirmation | Test design, Section 12 |

Thomas's added judgment beyond the external sources: readiness gate from go-live practice (stock, cash, cannibalization, fallback, stop rules written before launch), basket-mix sensitivity, paid-versus-organic warning, and the $45 cliff.

## 12. Recommendation and test design

1. Pilot B. Order B planning stock now; the 45-day clock is the constraint.
2. Run B and C concurrently to comparable visitors. Sequential testing in Q4 confounds offer effect with December seasonality.
3. Primary metric: contribution per visitor. Secondary: conversion, average basket, pair-basket rate in B versus bundle rate in C, shipping revenue per order, units per order, stock cover days by SKU, cash low point.
4. Stop / rollout rules, written before launch: roll C out broadly only if contribution per visitor beats B, estimated pair cannibalization stays safely under 27%, Pocket and Classic cover stays above the reorder trigger, and projected cash stays above the $15,000 reserve. Any gate fails: B stays, bundle repriced or repositioned.
5. Confirm before launch: Q4 carrier surcharge contract, customer collection timing, dispatch balance timing, returns handling and January reserve, and who owns the reorder trigger.

## 13. Repository and site structure

```
index.html                              Presentation dashboard (video screen)
script/index.html                       Large-text recording script page
SCRIPT.md                               Recording script, timing, screen cues
README.md                               Repository front door
DEVELOPER_HANDOFF.md                    This file
vercel.json                             cleanUrls + trailingSlash
analysis/Button_Bear_Analysis_Model.xlsx  Working model, editable formulas
analysis/analyze.py                     Rebuild script for raw case files
```

Site behavior:
- Scenario toggle (Planning / Downside / Upside) updates chart and table from values in the page script. Values match workbook `Forecast`.
- Cannibalization slider implements Section 8 formula live.
- No build step, no external fonts, no tracking, no forms, nothing a visitor enters is saved.
- Workbook download is a relative link to `analysis/Button_Bear_Analysis_Model.xlsx`.

Workbook sheets: `README`, `Inputs` (blue cells are the only inputs to change), `Checks`, `Q3_Bridge`, `Baskets`, `Forecast`, `Inventory_Cash`, `Competitors`, `Converge_Diverge`. Formulas reference `Inputs` and `Baskets`; changing a blue input flows through forecast and break-evens. Inventory purchases are stated values rounded to supplier rules; demand behind them is in Section 10 of this file.

Rebuild script: unzip `Button_Bear_Case_Files.zip` into a `source/` folder beside `analysis/analyze.py`, or set `BUTTON_BEAR_SOURCE` to the unzipped folder. Requires Python 3 with pandas and numpy. It prints reconciliation, baskets, scenarios, cannibalization, inventory, timing, marketing, and competitors, and writes `q3_baskets.csv` and `results.json` in the working folder.

## 14. Deployment

- GitHub repository: see Links.
- Vercel: static deployment from repository root, no build command, no environment variables, no secrets.
- Push to the production branch, then confirm a new deployment starts in Vercel. The project was created through the Composio Vercel connection; if a push does not auto-deploy, create a production deployment from the GitHub repo in Vercel or through Composio `VERCEL_CREATE_NEW_DEPLOYMENT` with the repository ID and `main` ref. Verify after each deploy: home page, `/script/`, workbook download, scenario toggle, slider, phone width with no sideways scrolling.
- Local check: `python3 -m http.server 8766 --bind 127.0.0.1` from repository root, then open `http://127.0.0.1:8766/`.

## 15. Recording checklist for Thomas

1. Open the live site at the top. Open the script page on a second screen or printed.
2. Record a 10-second test. Play it back. Voice clear, site text readable.
3. Record in your own voice, 3 to 5 minutes, dashboard visible, scrolling as cued in `SCRIPT.md`.
4. Export MOV or MP4 under 500 MB and upload for review.
5. Do not use an AI voice. Being on camera is optional.

## 16. Open items and decisions still belonging to Thomas

1. Approve the recommendation wording (pilot B, test C) or change it before recording. The script follows this recommendation.
2. Repository visibility: public supports portfolio sharing under the rubric. Make it private in GitHub settings if preferred; Vercel deployment continues either way.
3. Confirm cash collection and dispatch timing assumptions with the case owner if leadership discussion requires a full cash forecast. This model proves deposit-versus-reserve only.
4. Decide safety-stock service level. Planning purchases end thin by design of the case arithmetic.
5. After recording, add the video file name and submission confirmation to Notion and to the Links section below.

## 17. Links

- GitHub repository: https://github.com/tommyknocker66-dotcom/ai-lab-2-data-analysis (public; repository already existed empty under Thomas's account on December 18, 2026 and was used instead of creating a duplicate)
- Live site (Vercel production): https://ai-lab-2-data-analysis-tommyknocker.vercel.app/
- Recording script page: https://ai-lab-2-data-analysis-tommyknocker.vercel.app/script/
- Notion page: https://app.notion.com/p/AI-Lab-2-Data-Analysis-Button-Bear-43a7dfea307481d9af45f44624c01764
- Case site (frozen, reviewer access not established): https://button-bear-growth-case.parthintelligence.chatgpt.site/case/

## 18. Change log

- December 18, 2026: Notion plan page created before building, via Composio. Analysis rebuilt from raw orders. Site, workbook, script, README, and this handoff built and pushed to GitHub (commit 87f7766). Vercel production deployment created from the GitHub repo via Composio; the direct Vercel connector could not create the project (403), so Composio was used as Thomas directed. Deployment protection set to preview only so the production link opens publicly. Notion updated after deployment.
