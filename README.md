# Ticket Refund Liability Tracker

**Refund ageing by airline/consolidator with provision estimate and escalation priority.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: Industry Finance · Tools: Python, pandas

> Operations view: what needs attention, at a glance.

![Ticket Refund Liability Tracker — dashboard summary from sample data](outputs/dashboard.png)
*Operations view from synthetic sample data. Not real company results.*

![Ticket Refund Liability Tracker — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Results at a glance (synthetic sample)

| Metric | Sample value |
|---|---:|
| Open items | 80 |
| Total outstanding (AED) | 9,854,502 |
| Overdue amount (AED) | 8,007,649 |
| Overdue share % | 81.26% |
| 90+ days amount (AED) | 2,234,260 |
| Estimated provision (AED) | 1,214,169 |

> **Insight:** Overdue exposure is AED 8,007,649 (81.3% of the ledger); 90+ days needs escalation first.

## Why this matters
Unprocessed ticket refunds sit in suspense while customers chase and liabilities are understated.

## Method
1. Bucket open items by days overdue.
2. Estimate provision by bucket policy rates.
3. Prioritise by amount x days so effort goes where cash is.

## What this proves — work with me on
This project demonstrates RevPAR, food-cost and rental-yield analysis — and pricing and lease decisions backed by numbers. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

I build tools like this for finance teams and founders — start here: **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python airline_ticket_refund_liability_tracker.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (80 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `airline_ticket_refund_liability_tracker.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
Industry KPIs, Margin analysis, Commercial finance · Python, pandas

## Limitations
This is a method demonstration on invented data. Production use needs your chart of accounts, policies and controls wired in — that adaptation is exactly the consulting work.

---
Related projects: [travel-agency-margin-analysis](https://github.com/kabilanramachandran/travel-agency-margin-analysis) · [retail-store-profitability-analysis](https://github.com/kabilanramachandran/retail-store-profitability-analysis)
