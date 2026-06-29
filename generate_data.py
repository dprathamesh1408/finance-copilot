"""
Intelligent Personal Finance Advisor
Synthetic Financial Data Generator
"""
import pandas as pd
import numpy as np
import json
import os
from datetime import datetime, timedelta
import random
from pathlib import Path

random.seed(42)
np.random.seed(42)

# ── User Profile ────────────────────────────────────────────────────────────
USER_PROFILE = {
    "name": "XYZ",
    "age": 29,
    "monthly_income": 95000,       # INR
    "city": "Pune",
    "employment": "Software Engineer",
    "tax_bracket": "30%",
    "financial_goal": "Buy an apartment in 3 years",
    "risk_appetite": "Moderate",
    "existing_investments": {
        "PPF": 150000,
        "FD": 200000,
        "Mutual_Funds": 85000
    }
}

# ── Transaction Categories ──────────────────────────────────────────────────
EXPENSE_CATEGORIES = {
    "Rent":           {"mean": 18000, "std": 0,     "fixed": True},
    "Groceries":      {"mean": 6500,  "std": 800,   "fixed": False},
    "Dining Out":     {"mean": 4200,  "std": 1200,  "fixed": False},
    "Transportation": {"mean": 3500,  "std": 600,   "fixed": False},
    "Utilities":      {"mean": 2800,  "std": 300,   "fixed": False},
    "Entertainment":  {"mean": 2500,  "std": 900,   "fixed": False},
    "Shopping":       {"mean": 5800,  "std": 2500,  "fixed": False},
    "Healthcare":     {"mean": 1200,  "std": 800,   "fixed": False},
    "Subscriptions":  {"mean": 1800,  "std": 200,   "fixed": False},
    "EMI_LoanRepay":  {"mean": 12000, "std": 0,     "fixed": True},
}

def generate_transactions(months=6):
    """Generate 6 months of daily transaction data."""
    rows = []
    end_date = datetime(2026, 6, 1)
    start_date = end_date - timedelta(days=30 * months)

    current = start_date
    while current <= end_date:
        # Salary credit on 1st
        if current.day == 1:
            rows.append({
                "date": current.strftime("%Y-%m-%d"),
                "description": "Salary Credit - TechCorp Pvt Ltd",
                "category": "Income",
                "amount": USER_PROFILE["monthly_income"] + np.random.randint(-2000, 2000),
                "type": "credit"
            })

        # Random expenses 2–5 per day
        n_txns = np.random.randint(0, 4)
        for _ in range(n_txns):
            cat = random.choice(list(EXPENSE_CATEGORIES.keys()))
            cfg = EXPENSE_CATEGORIES[cat]
            if cfg["fixed"]:
                if current.day in [3, 4, 5]:  # fixed payments early month
                    amt = cfg["mean"]
                else:
                    continue
            else:
                amt = max(100, int(np.random.normal(cfg["mean"] / 20, cfg["std"] / 20)))

            rows.append({
                "date": current.strftime("%Y-%m-%d"),
                "description": f"{cat} expense",
                "category": cat,
                "amount": amt,
                "type": "debit"
            })

        current += timedelta(days=1)

    df = pd.DataFrame(rows)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").reset_index(drop=True)
    return df


def generate_budget():
    """Monthly budget allocations."""
    return {
        "Income":         95000,
        "Rent":           18000,
        "Groceries":      6000,
        "Dining Out":     3000,
        "Transportation": 3000,
        "Utilities":      3000,
        "Entertainment":  2000,
        "Shopping":       4000,
        "Healthcare":     1500,
        "Subscriptions":  1800,
        "EMI_LoanRepay":  12000,
        "Savings_Target": 20000,
    }


def generate_savings_history():
    """Month-wise savings trend."""
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    savings = [14200, 17800, 11500, 22400, 19100, 18600]
    return pd.DataFrame({"month": months, "savings": savings, "year": 2026})


def generate_investment_portfolio():
    """Current investment breakdown."""
    return pd.DataFrame([
        {"asset": "PPF",               "value": 150000, "type": "Fixed Income", "returns_pct": 7.1},
        {"asset": "Fixed Deposit",     "value": 200000, "type": "Fixed Income", "returns_pct": 6.8},
        {"asset": "Mutual Funds",      "value": 85000,  "type": "Equity",       "returns_pct": 12.4},
        {"asset": "Savings Account",   "value": 62000,  "type": "Liquid",       "returns_pct": 3.5},
        {"asset": "NPS",               "value": 45000,  "type": "Retirement",   "returns_pct": 9.2},
    ])


def save_all(output_dir=None):
    if output_dir is None:
        output_dir = Path(__file__).parent / "data"

    output_dir.mkdir(parents=True, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)

    txns = generate_transactions(6)
    txns.to_csv(f"{output_dir}/transactions.csv", index=False)

    budget = generate_budget()
    with open(f"{output_dir}/budget.json", "w") as f:
        json.dump(budget, f, indent=2)

    savings = generate_savings_history()
    savings.to_csv(f"{output_dir}/savings_history.csv", index=False)

    portfolio = generate_investment_portfolio()
    portfolio.to_csv(f"{output_dir}/portfolio.csv", index=False)

    with open(f"{output_dir}/user_profile.json", "w") as f:
        json.dump(USER_PROFILE, f, indent=2)

    print(f"✅ Synthetic data generated: {len(txns)} transactions across 6 months")
    print(f"   → {output_dir}/transactions.csv")
    print(f"   → {output_dir}/budget.json")
    print(f"   → {output_dir}/savings_history.csv")
    print(f"   → {output_dir}/portfolio.csv")
    print(f"   → {output_dir}/user_profile.json")
    return txns, budget, savings, portfolio


if __name__ == "__main__":
    save_all()
