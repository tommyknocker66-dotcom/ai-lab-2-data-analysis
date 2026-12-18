# MasterClass Executive AI Lab 2: Step 1 - EXPLORE

Thomas Ricks | Button & Bear | Case date: September 30, 2026

## 1. Business in plain English

Button & Bear is a fictional US direct-to-consumer online shop selling three plush bears in USD. The company must choose its fourth-quarter customer offer before committing cash to more inventory. Option A continues a 10% merchandise discount and free delivery. Option B restores list prices and charges $4.95 shipping for merchandise below $45, with free shipping at $45 or more. Option C uses B and adds a $49 Pocket + Classic bundle with a gift sleeve. These are proposed choices, not this analysis's recommendation. The case provides six months of completed orders, Q3 (July to September) approved budgets, inventory and supplier terms, and unvalidated planning assumptions. [README.txt; data_dictionary.csv; products.csv; planning_assumptions.csv]

Scope: Explore only. No Q4 forecasts, offer ranking, recommendation, dashboard or presentation changes were made. The original Downloads files were copied into a separate working folder. The prior Notion project page contained a completed analysis; its findings and referenced example transcript and instructor appendix were excluded from the calculations below. The learner PDF was located and copied, but text extraction was not available; all case definitions below are verified against the README, dictionary, CSVs and two workbooks, not attributed to the unread PDF.

## 2. File inventory

Counts exclude CSV header rows. For the two formatted workbooks the sheet row counts include formatted layout rows; the business record counts are separately identified. A date range is not invented for static reference files. All 17 case ZIP files were located, along with the separate PDF.

| File | Contents | Records / rows | Date range |
|---|---|---:|---|
| Button_Bear_Learner_Brief.pdf | Learner brief; located, not text-extracted | Not applicable; page count not verified | Not verified |
| README.txt | Case scope, accounting rules, file descriptions | Text document, not tabular | As of 2026-09-30; actual history Apr-Sep; planning Oct-Dec 2026 |
| data_dictionary.csv | Definitions and business rules | 18 | Static definitions as of 2026-09-30 |
| Company_Financials.xlsx | MonthlyActuals, Budget, Products, Definitions; inputs and editable formulas | Sheet XML rows 29 / 42 / 12 / 28; 6 actual months, 3 budget months, 3 products, 18 definitions; budget additionally has 9 month-SKU and 18 month-basket inputs | Apr-Sep 2026; budget Jul-Sep |
| Planning_Inputs.xlsx | Inventory, SupplierTerms, Assumptions | Sheet XML rows 13 / 15 / 40; 3 inventory, 3 supplier, 22 assumption records | Inventory Sep 30; planning Oct-Dec 2026; cost quote through Dec 31 |
| orders.csv | Completed, paid, fulfilled orders and order-level finances | 10,800 | Apr 1-Sep 30, 2026 |
| order_items.csv | Product-line quantities, prices, discounts and costs | 12,630 | Apr 1-Sep 30, 2026 |
| monthly_actuals.csv | Monthly financial results | 6 | Apr-Sep 2026 |
| budget.csv | Approved monthly financial plan | 3 | Jul-Sep 2026 |
| budget_baskets.csv | Planned orders by basket type and month | 18 | Jul-Sep 2026 |
| budget_product_units.csv | Planned quantities and cost by product and month | 9 | Jul-Sep 2026 |
| products.csv | Current product catalog, price, cost and description | 3 | Static catalog; prices/costs held constant in case |
| marketing_attribution.csv | Monthly checkout-source orders and paid spend | 12 | Apr-Sep 2026 |
| historical_policies.csv | Monthly price, delivery and cost policies | 6 | Apr-Sep 2026 |
| inventory.csv | Available stock, commitments and inbound stock | 3 | Sep 30, 2026 |
| supplier_terms.csv | Lead time, order minima, payment and unit cost | 3 | Quote valid through Dec 31, 2026 |
| planning_assumptions.csv | Management estimates, lower/upper exploration bounds, quoted costs and constraints | 22 | Oct-Dec 2026 and Q4; opening cash Oct 1 |
| competitor_snapshots.csv | Four observed product offers from three fictional competitors | 4 | Sep 30, 2026 |

## 3. Relationships and exact keys

Grain means what one row represents. A join key is the field, or combination of fields, used to match records across files.

| Relationship | Exact key | How to use it |
|---|---|---|
| orders to order_items | `order_id` = `order_id` | One order to one or more item lines. Item unique key is (`order_id`, `line_number`). |
| order_items to products | `sku` = `sku` | Many sale lines to one product catalog record. |
| budget_product_units to products | `sku` = `sku` | One catalog product can recur in many budget months; budget key (`month`, `sku`). |
| products to inventory / supplier_terms | `sku` = `sku` | One product to one snapshot or quote record in this packet. |
| orders to historical_policies | (`month`, `policy_id`) = (`month`, `policy_id`) | Policy Q3_PROMO repeats over July, August and September. Do not join on policy_id alone. |
| orders to marketing_attribution | (`month`, `attribution_channel`) = (`month`, `attribution_channel`) | Aggregate orders to month/channel first, then compare counts. Do not repeat monthly spend per order. |
| orders / item aggregates to monthly_actuals | `month` = `month` | Sum at the relevant grain and compare to each month. |
| monthly_actuals to budget | `month` = `month` | Compare July-September only; no Q2 budget in packet. |
| budget_baskets and budget_product_units to budget | `month` = `month` after separate aggregation | Basket grain (`month`, `basket_id`); SKU grain (`month`, `sku`). Do not join these raw tables on month. Basket descriptions can be parsed into SKU quantities; there is no shared raw basket-to-SKU key. |
| planning_assumptions | (`input`, `period`) | A named assumption and period; not a transaction join. Q4 and month periods differ. |
| competitor_snapshots | `product_id` within the snapshot | External benchmark; no shared Button & Bear SKU key. |

Company_Financials.xlsx and Planning_Inputs.xlsx reproduce the source tables in human-readable layouts. They are not additional transaction records. Their formula cells were inspected directly. The data dictionary has key `term`; its definitions are guidance, not transactional joins.

## 4. What one row means and where double counting happens

orders.csv contains one completed order, regardless of the number of bears in it. order_items.csv contains one product line per order; a quantity of two identical bears can appear on one line. A Pocket plus Classic order has two item lines. Joining orders to items will therefore expand 10,800 orders into 12,630 rows. If shipping, discounts or order revenue are summed after that join, orders with multiple lines are counted more than once. For example, a two-line order with $6 shipping expense will incorrectly contribute $12 when summed on joined rows. The safe approach is to aggregate items by order_id, compare them with the order record, then roll up by month. Count distinct orders or use the order table alone for order counts. Monthly marketing spend and fixed overhead must also be counted once per month, not once per order. [README.txt; data_dictionary.csv; orders.csv; order_items.csv]

## 5. Accounting terms and calculation definitions

| Term | Plain English / calculation |
|---|---|
| Gross merchandise sales | List price multiplied by quantity, before discount (`gross_product_sales`). |
| Discount | Money taken off merchandise, calculated to cents per item line. `net_product_sales = gross_product_sales - discount_amount`. It does not apply to shipping. |
| Customer shipping revenue | Shipping fees paid by the customer, not the company's delivery expense. |
| Revenue | Net product sales + customer shipping revenue - refunds. Sales tax excluded. |
| Shipping and fulfilment cost | What the business pays for delivery and preparing the order: `carrier_base_cost + carrier_surcharge + remote_zone_cost + fulfilment_cost`. |
| Product cost | Cost of the bears sold: quantity x unit cost. Inventory purchases are not immediately expenses; the cost is recognized upon sale. |
| Marketing | Paid marketing expense from marketing_attribution.csv, totaled once per month. |
| Fixed overhead | Staff, rent, systems and a fixed payment-processing allowance. Actual overhead is $6,000 each month. |
| Operating profit | Total revenue - product cost - shipping/fulfilment - marketing - fixed overhead. It excludes tax, interest, depreciation and returns in this simplified case. |

Sources: README.txt, data_dictionary.csv and Company_Financials.xlsx (MonthlyActuals formulas). Cash is money available to pay obligations; profit is an accounting result and cannot establish cash feasibility.

## 6. Data quality checks

- CSV data was profiled for rows, populated fields and date ranges. No blank CSV fields were observed except `inventory.csv.inbound_due_date` (3 of 3), expected because inbound units are zero. No imputation or source corrections were made.
- 10,800 orders have zero duplicate order IDs. 12,630 item lines have zero duplicate (`order_id`, `line_number`) keys.
- Zero orphan item rows (item order_id not found in orders); zero orders missing item lines.
- For every order, summed item quantity, gross sales, discounts, net sales and product cost reconcile within one cent to order-level values. Zero exceptions were found. The revenue and shipping expense formulas also reconcile to cents for every order (zero exceptions).
- Zero orders have nonzero refunds. The packet defines orders as completed, paid and fulfilled and explicitly excludes cancellations. There is no cancellation/status field or separate cancellation log, so this is a scope constraint, not a measured cancellation rate.
- Workbook actual inputs and formulas were inspected; the workbook is a layout of the CSVs, not independent source evidence. The actual formula totals match the rebuilt monthly figures below. The budget formulas use plan SKU quantities and basket totals.
- One classification nuance to clarify: planning assumptions describe the $0.50 gift sleeve as extra packaging to add to normal fulfilment, while the bundle description says $22 product cost plus $0.50 gift sleeve. Treat this as one $0.50 cost, not two; ask Thomas how to present the classification in the next step. Total operating profit would be the same either way.
- No unresolved mismatch in the specific order-to-month and item-to-order financial checks. The learner brief text was not independently read, so clarity of its exact wording remains a limitation.

## 7. Month-by-month reconciliation

I grouped the raw orders by `month`, counted order rows and summed each numeric field, then compared to monthly_actuals.csv. Product costs were independently checked by aggregating each item line. Marketing was taken from marketing_attribution.csv; overhead from monthly_actuals.csv. All monetary values are USD.

| Month | Rebuilt orders | Reported orders | Rebuilt revenue | Reported revenue | Revenue difference | Rebuilt profit | Reported profit | Profit difference |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Apr | 1,400 | 1,400 | 64,008.00 | 64,008.00 | 0.00 | 17,898.00 | 17,898.00 | 0.00 |
| May | 1,600 | 1,600 | 69,069.00 | 69,069.00 | 0.00 | 17,729.00 | 17,729.00 | 0.00 |
| Jun | 1,800 | 1,800 | 75,563.00 | 75,563.00 | 0.00 | 19,733.00 | 19,733.00 | 0.00 |
| Jul | 1,800 | 1,800 | 55,431.00 | 55,431.00 | 0.00 | 2,539.00 | 2,539.00 | 0.00 |
| Aug | 2,000 | 2,000 | 61,965.00 | 61,965.00 | 0.00 | 1,889.00 | 1,889.00 | 0.00 |
| Sep | 2,200 | 2,200 | 68,602.50 | 68,602.50 | 0.00 | 1,108.50 | 1,108.50 | 0.00 |

The underlying rebuilt totals are below, with zero differences from the corresponding monthly_actuals.csv columns for each of the six months (including refunds, which are all zero). This table makes the calculations inspectable rather than relying on an assertion of agreement.

| Month | Units | Gross sales | Discount | Net sales | Shipping revenue | Product cost | Shipping cost | Marketing | Overhead |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Apr | 1,890 | 59,850 | 0 | 59,850 | 4,158 | 24,480 | 7,630 | 8,000 | 6,000 |
| May | 2,190 | 67,650 | 3,382.50 | 64,267.50 | 4,801.50 | 27,620 | 8,720 | 9,000 | 6,000 |
| Jun | 2,420 | 73,600 | 3,680 | 69,920 | 5,643 | 30,020 | 9,810 | 10,000 | 6,000 |
| Jul | 2,160 | 61,590 | 6,159 | 55,431 | 0 | 25,182 | 10,710 | 11,000 | 6,000 |
| Aug | 2,415 | 68,850 | 6,885 | 61,965 | 0 | 28,126 | 12,950 | 13,000 | 6,000 |
| Sep | 2,627 | 76,225 | 7,622.50 | 68,602.50 | 0 | 31,154 | 15,340 | 15,000 | 6,000 |

April worked example: $59,850 gross - $0 discount + $4,158 customer shipping - $0 refunds = $64,008 revenue. $64,008 - $24,480 product cost - $7,630 shipping and fulfilment - $8,000 marketing - $6,000 overhead = $17,898 operating profit. Monthly reconciliation applied the same calculation to the other months.

## 8. Plain picture of the business

### Products and stock

| SKU (product identifier) | Bear | List price | Unit cost | Size | Available Sep 30 |
|---|---|---:|---:|---:|---:|
| POCKET | Pocket Bear | $20 | $8 | 15 cm | 2,500 |
| CLASSIC | Classic Bear | $35 | $14 | 28 cm | 1,800 |
| BEDTIME | Bedtime Bear | $50 | $22 | 40 cm | 650 |

The 4,950 units available have a recorded cost of $59,500: 2,500 x $8 + 1,800 x $14 + 650 x $22. No units are committed or inbound. Inventory value is not cash. [products.csv; inventory.csv; Planning_Inputs.xlsx]

### Orders, baskets and policies

A basket is the combination of products in one order. Orders grew from 1,400 in April to 2,200 in September, while operating profit fell from $17,898 to $1,108.50. The Q3 offer began in July. April had no discount; May and June had 5% off. April-June charged $4.95 beneath a $45 post-discount subtotal, while Q3 was free delivery for every order and 10% off. The carrier surcharge rose from zero April-June to $0.50 July, $1 August and $1.50 September. This is historical association, not proof that the offer caused the change. [orders.csv; monthly_actuals.csv; historical_policies.csv]

| Basket from item lines | Apr-Jun orders | Jul-Sep orders |
|---|---:|---:|
| Single Pocket | 1,050 | 2,621 |
| Single Classic | 1,530 | 1,479 |
| Single Bedtime | 520 | 698 |
| Pocket + Classic | 810 | 500 |
| Two Pocket | 370 | 402 |
| Two Classic | 200 | 100 |
| Classic + Bedtime | 320 | 200 |
| **Total** | **4,800** | **6,000** |

Single-unit orders increased from 3,100/4,800 (64.6%) to 4,798/6,000 (80.0%). The Pocket + Classic pair was already purchased before a bundle was offered. This gives a historical baseline, not proof of why people would buy a future bundle. [order_items.csv; orders.csv]

The approved Q3 budget was set June 15, before the blanket promotion. It assumed list prices, free shipping, $5 company shipping cost per order and $6 marketing per order. Planned order counts were 1,500, 1,650 and 1,850, compared with actual 1,800, 2,000 and 2,200. The budget assumes six basket types; actuals include a seventh, two Classic bears. These observations identify a difference in what was planned versus what occurred, not a complete variance attribution. [budget.csv; budget_baskets.csv; budget_product_units.csv; Company_Financials.xlsx]

### Marketing and delivery

| Month | Paid-attributed orders | Organic/direct orders | Paid spend | Spend per paid-attributed order |
|---|---:|---:|---:|---:|
| Apr | 700 | 700 | $8,000 | $11.43 |
| May | 800 | 800 | $9,000 | $11.25 |
| Jun | 1,000 | 800 | $10,000 | $10.00 |
| Jul | 1,100 | 700 | $11,000 | $10.00 |
| Aug | 1,300 | 700 | $13,000 | $10.00 |
| Sep | 1,500 | 700 | $15,000 | $10.00 |

Paid attribution means the most recent tagged paid click within seven days; otherwise the order is organic/direct. Spend divided by paid-attributed orders is descriptive, not true incremental customer acquisition cost. The dataset contains no traffic, visitor conversion, identity or repeat purchase history. [marketing_attribution.csv; data_dictionary.csv]

Historical remote-zone share can be inferred from total shipping expense minus the $4.50 carrier base, $0.70 fulfilment and monthly surcharge per order, divided by orders and the $1 remote increment. For example, September: ($15,340 - 2,200 x $6.70) / 2,200 = 27.27%. This historical value is distinct from the management estimate of 27%. [orders.csv; historical_policies.csv; planning_assumptions.csv]

### Supplier and cash constraints

Willow Workshop requires 45 calendar days from order placement to arrival, at least 500 units per SKU in increments of 100, and 50% at purchase-order placement plus 50% at dispatch. Quotes are valid through December 31. No volume discounts are identified. Opening cash on October 1 is supplied as $65,000 and the minimum reserve constraint is $15,000. The actual dates of future customer collections, supplier dispatch, and other cash payments are not supplied, so a full cash forecast cannot be verified yet. [supplier_terms.csv; inventory.csv; planning_assumptions.csv; Planning_Inputs.xlsx]

### Observed competitor offers

Delivered price is merchandise price plus the listed shipping charge when below the stated free-shipping threshold. It excludes unprovided tax.

| Competitor product | Size / content | Merchandise | Shipping alone | Free threshold | Delivered alone |
|---|---|---:|---:|---:|---:|
| Little Paws Tiny Pal | 14 cm, one bear | $16 | $5.95 | $60 | $21.95 |
| Little Paws Comfort Bear | 24 cm, one bear | $29 | $5.95 | $60 | $34.95 |
| Willow & Wool Heirloom Bear | 30 cm, one bear, cotton outer | $39 | $4.95 | $50 | $43.95 |
| Nightlight Goodnight Duo | 26 cm + 14 cm and sleeve | $48 | $0 | $0 | $48.00 |

These four synthetic offers were observed September 30. They are not equivalent products in every respect, and they offer no evidence of sales volume, demand, conversion or customer response. [competitor_snapshots.csv]

## 9. Records, assumptions and unknowns

**Records show:** Completed, paid, fulfilled orders with six months of reconciled financial records; the discounts and shipping policies in force; a shift toward single-bear orders during Q3; actual marketing spend and attribution; recorded September inventory; supplier quotes and stated terms; four observed competitor offers. Sources: orders.csv, order_items.csv, monthly_actuals.csv, historical_policies.csv, marketing_attribution.csv, inventory.csv, supplier_terms.csv, competitor_snapshots.csv.

**Management assumes or sets:** Current-offer demand estimates of 2,200, 2,400 and 2,600 for Oct-Dec, with exploration ranges 1,760-2,640, 1,920-2,880 and 2,080-3,120. The hypothesis for order change when the discount ends is -10%, with bounds -25% to +5%. Bundle share estimate is 15%, with bounds 0%-35%. Remote-zone share estimate 27% (20%-35%); surcharge estimate $1.50 ($1-$2). Marketing budget is fixed at $15,000/month and estimated overhead $6,000/month. Opening cash is a supplied planning input of $65,000 and the $15,000 reserve is a management constraint. These are inputs and ranges, not a calculated Q4 forecast. [planning_assumptions.csv; Planning_Inputs.xlsx]

**Nobody knows yet:** How buyers will change their demand or basket if prices/delivery change; how many bundle buyers are new versus would have bought the pair anyway; which marketing orders are incremental; whether competitors' offers attract the same customers; precise cash collection and supplier dispatch timing, and the actual Q4 surcharge. The historical records cannot establish these on their own.

## 10. Five most important things learned

1. The historical data is internally consistent in the checks performed. All six months reconcile from orders to reported financial totals.
2. More orders did not translate into more operating profit: April to September orders rose 1,400 to 2,200 while profit fell from $17,898 to $1,108.50.
3. Smaller baskets became much more frequent in Q3: single-unit orders were about 80%, versus 64.6% in April-June.
4. Delivery is a real business expense, even when the customer pays nothing. September's cost was $15,340 and shipping revenue was zero.
5. Buying stock requires cash up front and 45 days to arrive, so the offer decision must consider stock and liquidity as well as profit.

## 11. Five biggest unknowns

1. How sensitive customers are to the restored prices and shipping charge.
2. How many bundle purchases would replace rather than add to existing Pocket + Classic purchases.
3. Whether paid marketing is generating truly additional orders rather than receiving credit for existing demand.
4. Actual Q4 demand, basket mix, and carrier surcharge instead of the provisional assumptions.
5. Timing of cash receipts and payments, including supplier dispatch balances, and whether the reserve can be maintained throughout the quarter.

## 12. Questions for Thomas before Step 2: Frame

1. What is your primary success measure: operating profit, cash reserve, available inventory, order growth, or a hierarchy of these? Which is non-negotiable?
2. What do you think explains the move toward single-bear baskets in Q3? What evidence would you need before assigning a cause?
3. How would you define a fair customer response to ending the blanket discount and adding delivery charges? What decline or growth would you consider credible and why?
4. How should we distinguish bundle buyers who would normally purchase one bear from those who would already purchase two? Should the sleeve be recorded in product cost or fulfilment, once only?
5. What assumptions should we make about customer payment timing and supplier dispatch dates, and which must stay explicitly unknown? How strictly should we apply the $15,000 minimum reserve?

STOP. Step 2 is not started. No options have been ranked or recommended.
