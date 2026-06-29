from langchain_core.tools import tool
from typing import Optional
from .load_data_files import _load_transactions, _load_budget, _load_user_profile

@tool
def analyse_monthly_spending(month: Optional[str] = None) -> str:
    """
    Analyse spending by category for a given month (format: 'YYYY-MM') or
    the most recent month if not specified. Returns total spend per category,
    percentage of income, and comparison to budget limits.
    """
    df = _load_transactions()
    budget = _load_budget()
    profile = _load_user_profile()
    income = profile["monthly_income"]

    debits = df[df["type"] == "debit"].copy()
    if month:
        debits = debits[debits["date"].dt.to_period("M").astype(str) == month]
    else:
        latest = debits["date"].dt.to_period("M").max()
        debits = debits[debits["date"].dt.to_period("M") == latest]
        month = str(latest)

    summary = debits.groupby("category")["amount"].sum().sort_values(ascending=False)
    total_spend = summary.sum()

    lines = [f"📊 Spending Analysis — {month}",
             f"Total Spent: ₹{total_spend:,.0f}  |  Income: ₹{income:,}",
             f"Net Savings: ₹{income - total_spend:,.0f}",
             "",
             f"{'Category':<20} {'Spent':>10} {'Budget':>10} {'% Income':>10} {'Status':>10}"]
    lines.append("-" * 65)

    for cat, spent in summary.items():
        bgt = budget.get(cat, 0)
        pct = (spent / income) * 100
        if bgt > 0:
            status = "⚠️  OVER" if spent > bgt else "✅ OK"
        else:
            status = "—"
        lines.append(f"{cat:<20} ₹{spent:>8,.0f} ₹{bgt:>8,.0f} {pct:>9.1f}% {status:>10}")

    return "\n".join(lines)