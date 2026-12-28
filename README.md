# Ticket Refund Liability Tracker

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** Industry Finance · **Tools:** Python, pandas

## Problem
Unprocessed ticket refunds sit in suspense while customers chase and liabilities are understated.

## What this project does
Refund ageing by airline/consolidator with provision estimate and escalation priority.

## Method
1. Bucket open items by days overdue.
2. Estimate provision by bucket policy rates.
3. Prioritise by amount x days so effort goes where cash is.

## How to run
```bash
pip install -r requirements.txt
python airline_ticket_refund_liability_tracker.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (80 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `airline_ticket_refund_liability_tracker.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail

## Skills shown
Industry KPIs, Margin analysis, Commercial finance · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Open items: 80
- Total outstanding (AED): 9854502.0
- Overdue amount (AED): 8007649.02
- Overdue share %: 81.26
- 90+ days amount (AED): 2234260.36
- Estimated provision (AED): 1214168.56

Full results: `outputs/results.md`.
