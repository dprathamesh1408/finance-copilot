
from langchain_core.tools import tool
from .load_data_files import _load_portfolio, _load_user_profile

@tool
def analyse_investment_portfolio() -> str:
    """
    Analyse the user's current investment portfolio. Returns asset allocation,
    total invested value, weighted average returns, and assessment of whether
    the portfolio matches the user's risk appetite and financial goals.
    """
    portfolio = _load_portfolio()
    profile = _load_user_profile()

    total = portfolio["value"].sum()
    portfolio["allocation_pct"] = (portfolio["value"] / total) * 100
    portfolio["annual_return"] = portfolio["value"] * portfolio["returns_pct"] / 100

    weighted_return = (portfolio["returns_pct"] * portfolio["allocation_pct"]).sum() / 100
    total_annual_return = portfolio["annual_return"].sum()

    lines = ["📈 Investment Portfolio Analysis", ""]
    lines.append(f"  Total Invested: ₹{total:,.0f}")
    lines.append(f"  Weighted Avg Return: {weighted_return:.1f}% p.a.")
    lines.append(f"  Projected Annual Return: ₹{total_annual_return:,.0f}", )
    lines.append("")
    lines.append(f"  {'Asset':<22} {'Value':>10} {'Alloc%':>8} {'Return%':>9}")
    lines.append("  " + "-" * 52)

    for _, row in portfolio.iterrows():
        lines.append(f"  {row['asset']:<22} ₹{row['value']:>8,} {row['allocation_pct']:>7.1f}% {row['returns_pct']:>8.1f}%")

    # Allocation by type
    by_type = portfolio.groupby("type")["allocation_pct"].sum()
    lines.append("\n  Allocation by Type:")
    for t, pct in by_type.items():
        lines.append(f"    {t:<20}: {pct:.1f}%")

    equity_pct = by_type.get("Equity", 0)
    if profile["risk_appetite"] == "Moderate" and equity_pct < 40:
        lines.append(f"\n  ⚠️  Equity allocation ({equity_pct:.0f}%) is LOW for a Moderate risk profile.")
        lines.append(f"     Consider increasing equity exposure to 40–60% for better long-term returns.")

    return "\n".join(lines)