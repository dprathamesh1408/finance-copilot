from langchain_core.tools import tool
from .load_data_files import _load_user_profile, _load_savings, _load_portfolio

@tool
def project_goal_feasibility(goal_description: str = "Buy apartment") -> str:
    """
    Project whether the user's financial goal is feasible given their current
    savings rate and investment returns. Calculates how much they need to save
    monthly to reach the goal, and the projected corpus at current savings rate.
    goal_description: description of the goal to analyse (e.g. 'Buy apartment in 3 years')
    """
    profile = _load_user_profile()
    savings_df = _load_savings()
    portfolio = _load_portfolio()

    monthly_savings = savings_df["savings"].mean()
    total_invested = portfolio["value"].sum()

    # Apartment assumption: 3 BHK in Pune ~ ₹80L; 20% down payment = ₹16L
    goal_amount = 1600000   # ₹16 lakh (down payment)
    years = 3
    months = years * 12
    annual_return = 0.10    # 10% XIRR on aggressive SIP

    # FV of current corpus
    fv_corpus = total_invested * ((1 + annual_return) ** years)

    # FV of monthly savings (SIP formula)
    r = annual_return / 12
    fv_sip = monthly_savings * (((1 + r) ** months - 1) / r) * (1 + r)

    total_projected = fv_corpus + fv_sip
    gap = goal_amount - total_projected

    # Required monthly SIP to close gap
    if gap > 0:
        required_extra = gap / (((1 + r) ** months - 1) / r * (1 + r))
    else:
        required_extra = 0

    lines = [f"🎯 Goal Feasibility: {goal_description}", ""]
    lines.append(f"  Goal Amount (Down Payment): ₹{goal_amount:,.0f}")
    lines.append(f"  Timeline: {years} years ({months} months)")
    lines.append(f"  Current Monthly Savings: ₹{monthly_savings:,.0f}")
    lines.append("")
    lines.append(f"  Projected Corpus (3 yrs @ 10% returns):")
    lines.append(f"    From existing investments: ₹{fv_corpus:,.0f}")
    lines.append(f"    From monthly SIP: ₹{fv_sip:,.0f}")
    lines.append(f"    TOTAL PROJECTED: ₹{total_projected:,.0f}")
    lines.append("")

    if gap <= 0:
        lines.append(f"  ✅ GOAL ACHIEVABLE! You'll have ₹{abs(gap):,.0f} surplus.")
    else:
        lines.append(f"  ⚠️  SHORTFALL: ₹{gap:,.0f}")
        lines.append(f"  You need an additional SIP of ₹{required_extra:,.0f}/month")
        lines.append(f"  OR extend timeline by {int(gap / monthly_savings)} more months")

    return "\n".join(lines)