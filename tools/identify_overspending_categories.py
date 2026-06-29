from langchain_core.tools import tool
from .load_data_files import _load_transactions, _load_budget

@tool
def identify_overspending_categories() -> str:
    """
    Identify categories where the user consistently overspends relative to
    their budget across multiple months. Returns ranked list of problem areas
    with average overspend amount and recommendations.
    """
    df = _load_transactions()
    budget = _load_budget()

    debits = df[df["type"] == "debit"]
    monthly = debits.groupby([debits["date"].dt.to_period("M"), "category"])["amount"].sum().reset_index()
    monthly.columns = ["month", "category", "spent"]

    avg_by_cat = monthly.groupby("category")["spent"].mean()
    overages = []
    for cat, avg_spent in avg_by_cat.items():
        bgt = budget.get(cat, 0)
        if bgt > 0 and avg_spent > bgt:
            overages.append({
                "category": cat,
                "avg_spent": avg_spent,
                "budget": bgt,
                "avg_overspend": avg_spent - bgt,
                "overspend_pct": ((avg_spent - bgt) / bgt) * 100
            })

    if not overages:
        return "✅ Great news! No consistent overspending detected across categories."

    overages.sort(key=lambda x: x["avg_overspend"], reverse=True)
    lines = ["🚨 Consistently Overspent Categories (avg over 6 months):", ""]
    for o in overages:
        lines.append(f"  {o['category']:<20}: avg ₹{o['avg_spent']:,.0f} vs budget ₹{o['budget']:,} "
                     f"(+{o['overspend_pct']:.0f}% over — ₹{o['avg_overspend']:,.0f}/month extra)")

    total_monthly_waste = sum(o["avg_overspend"] for o in overages)
    lines.append(f"\n  💸 Total monthly budget leakage: ₹{total_monthly_waste:,.0f}")
    lines.append(f"  📅 Annual impact: ₹{total_monthly_waste * 12:,.0f}")
    return "\n".join(lines)
