# Results — Ticket Refund Liability Tracker

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Open items:** 80
- **Total outstanding (AED):** 9854502.0
- **Overdue amount (AED):** 8007649.02
- **Overdue share %:** 81.26
- **90+ days amount (AED):** 2234260.36
- **Estimated provision (AED):** 1214168.56
- **Counterparties:** 6
- **Top priority counterparty:** Consolidator X
- **Top priority amount (AED):** 235755.27
- **Top priority days:** 132

## Interpretation

- Overdue exposure is AED 8,007,649 (81.3% of the ledger); 90+ days needs escalation first.
- Priority score = amount x days overdue, so large-and-old items surface above small-and-ancient ones.
- Provision rates by bucket (0/1/5/15/40%) are sample policy inputs — replace with IFRS 9 expected-credit-loss rates in live use.

Full detail: `outputs/summary.csv`.
