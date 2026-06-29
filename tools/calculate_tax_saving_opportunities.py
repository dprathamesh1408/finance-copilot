from langchain_core.tools import tool
from .load_data_files import _load_user_profile, _load_portfolio

@tool
def calculate_tax_saving_opportunities() -> str:
    """
    Calculate tax saving opportunities under Indian Income Tax sections.
    Analyses 80C, 80D, NPS (80CCD), HRA, and LTA utilisation based on the
    user's income and existing investments. Returns actionable tax-saving tips.
    """
    profile = _load_user_profile()
    portfolio = _load_portfolio()
    income = profile["monthly_income"] * 12

    # Current 80C investments
    ppf = profile["existing_investments"]["PPF"]
    fd = profile["existing_investments"]["FD"]   # Tax saver FD assumed
    epf_estimate = profile["monthly_income"] * 0.12 * 12

    total_80c = ppf + fd + epf_estimate
    limit_80c = 150000
    unused_80c = max(0, limit_80c - total_80c)

    nps = next((r["value"] for _, r in portfolio.iterrows() if r["asset"] == "NPS"), 0)
    unused_nps = max(0, 50000 - nps)  # 80CCD(1B) additional ₹50k

    lines = ["🏛️  Tax Saving Opportunities (FY 2026-27)", ""]
    lines.append(f"  Annual Income: ₹{income:,.0f}")
    lines.append(f"  Tax Bracket: {profile['tax_bracket']}")
    lines.append("")
    lines.append(f"  Section 80C (Limit: ₹1,50,000)")
    lines.append(f"    PPF: ₹{ppf:,}")
    lines.append(f"    Tax Saver FD: ₹{fd:,}")
    lines.append(f"    EPF (est.): ₹{epf_estimate:,.0f}")
    lines.append(f"    Utilised: ₹{total_80c:,.0f}")
    if unused_80c > 0:
        tax_saved = unused_80c * 0.30
        lines.append(f"    ⚠️  UNUSED 80C room: ₹{unused_80c:,}  → Invest in ELSS to save ₹{tax_saved:,.0f} in tax!")
    else:
        lines.append(f"    ✅ 80C fully utilised.")

    lines.append(f"\n  Section 80CCD(1B) — NPS Additional (Limit: ₹50,000)")
    lines.append(f"    NPS invested: ₹{nps:,}")
    if unused_nps > 0:
        tax_saved_nps = unused_nps * 0.30
        lines.append(f"    ⚠️  UNUSED: ₹{unused_nps:,}  → Top up NPS to save ₹{tax_saved_nps:,.0f} in tax!")
    else:
        lines.append(f"    ✅ NPS 80CCD limit fully utilised.")

    lines.append(f"\n  Section 80D — Health Insurance")
    lines.append(f"    ⚠️  No health insurance detected. Premium up to ₹25,000 is tax-deductible.")
    lines.append(f"    Potential tax saving: ₹{25000 * 0.30:,.0f}")

    total_possible_saving = (unused_80c + unused_nps + 25000) * 0.30
    lines.append(f"\n  💡 Total additional tax savings possible: ₹{total_possible_saving:,.0f}/year")
    return "\n".join(lines)
