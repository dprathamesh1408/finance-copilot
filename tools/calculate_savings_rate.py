from langchain_core.tools import tool
from .load_data_files import _load_savings, _load_user_profile

@tool
def calculate_savings_rate() -> str:
    """
    Calculate the user's actual savings rate over the past 6 months.
    Returns month-by-month savings, average savings rate, and comparison
    to the recommended 20% savings rule.
    """
    savings_df = _load_savings()
    profile = _load_user_profile()
    income = profile["monthly_income"]

    savings_df["rate_pct"] = (savings_df["savings"] / income) * 100
    avg_savings = savings_df["savings"].mean()
    avg_rate = savings_df["rate_pct"].mean()

    lines = ["💰 Savings Rate Analysis (Jan–Jun 2026)", ""]
    for _, row in savings_df.iterrows():
        bar = "█" * int(row["rate_pct"] / 2)
        lines.append(f"  {row['month']:>4}: ₹{row['savings']:>7,} ({row['rate_pct']:>5.1f}%) {bar}")

    lines.append(f"\n  Average Monthly Savings: ₹{avg_savings:,.0f}")
    lines.append(f"  Average Savings Rate:    {avg_rate:.1f}%")
    lines.append(f"  Recommended Rate (20%):  ₹{income * 0.20:,.0f}")
    gap = income * 0.20 - avg_savings
    if gap > 0:
        lines.append(f"\n  ⚠️  You are ₹{gap:,.0f}/month BELOW the 20% savings target.")
        lines.append(f"  📅  Annual shortfall: ₹{gap * 12:,.0f}")
    else:
        lines.append(f"\n  ✅ You are ABOVE the 20% savings target. Well done!")
    return "\n".join(lines)
