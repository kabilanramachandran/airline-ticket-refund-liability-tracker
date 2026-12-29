#!/usr/bin/env python3
"""Ticket Refund Liability Tracker

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python airline_ticket_refund_liability_tracker.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Ticket Refund Liability Tracker", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_airline_ticket_refund_liability_tracker():
    df = load_data()

    def bucket(d):
        return "Current" if d <= 0 else ("1-30 days" if d <= 30 else ("31-60 days" if d <= 60 else ("61-90 days" if d <= 90 else "90+ days")))
    df["ageing_bucket"] = df["days_overdue"].apply(bucket)
    order = ["Current", "1-30 days", "31-60 days", "61-90 days", "90+ days"]
    prov_rate = {"Current": 0.0, "1-30 days": 0.01, "31-60 days": 0.05, "61-90 days": 0.15, "90+ days": 0.40}
    df["provision_estimate"] = df.apply(lambda r: r["amount_aed"] * prov_rate[r["ageing_bucket"]], axis=1)
    df["priority_score"] = df["amount_aed"] * df["days_overdue"].clip(lower=0)
    summary = (df.groupby("ageing_bucket").agg(items=("counterparty", "count"), amount_aed=("amount_aed", "sum"),
               provision_aed=("provision_estimate", "sum")).reindex(order).fillna(0).reset_index().round(2))
    summary["share_pct"] = (summary["amount_aed"] / summary["amount_aed"].sum() * 100).round(2)
    top = df.sort_values("priority_score", ascending=False).iloc[0]
    metrics = {"Open items": int(len(df)), "Total outstanding (AED)": round(float(df["amount_aed"].sum()), 2),
               "Overdue amount (AED)": round(float(df.loc[df["days_overdue"] > 0, "amount_aed"].sum()), 2),
               "Overdue share %": round(float(df.loc[df["days_overdue"] > 0, "amount_aed"].sum() / df["amount_aed"].sum() * 100), 2),
               "90+ days amount (AED)": round(float(df.loc[df["days_overdue"] > 90, "amount_aed"].sum()), 2),
               "Estimated provision (AED)": round(float(df["provision_estimate"].sum()), 2),
               "Counterparties": int(df["counterparty"].nunique()),
               "Top priority counterparty": str(top["counterparty"]),
               "Top priority amount (AED)": round(float(top["amount_aed"]), 2),
               "Top priority days": int(top["days_overdue"])}
    notes = [f"Overdue exposure is AED {metrics['Overdue amount (AED)']:,.0f} ({metrics['Overdue share %']:.1f}% of the ledger); 90+ days needs escalation first.",
             "Priority score = amount x days overdue, so large-and-old items surface above small-and-ancient ones.",
             "Provision rates by bucket (0/1/5/15/40%) are sample policy inputs — replace with IFRS 9 expected-credit-loss rates in live use."]

    summary = summary.rename(columns={'amount_aed': 'refund_liability_aed', 'provision_aed': 'refund_provision_aed', 'share_pct': 'share_of_liability_pct', 'items': 'open_refunds'})
    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_airline_ticket_refund_liability_tracker()
    write_outputs(_metrics, _summary, _notes)
