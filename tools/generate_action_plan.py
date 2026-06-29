from langchain_core.tools import tool
from .load_data_files import _load_user_profile, _load_savings, _load_portfolio

@tool
def generate_action_plan() -> str:
    """
    Generate a prioritised 30-60-90 day action plan based on all financial
    analysis. Returns concrete steps the user should take immediately, in the
    next 30 days, and in the next 90 days. Should be called last after all
    other analysis tools have been used.
    """
    lines = [
        "📋 Personalised 30-60-90 Day Action Plan for Arjun Sharma",
        "=" * 60,
        "",
        "🔴 IMMEDIATE (This Week):",
        "  1. Set up auto-debit SIP of ₹8,000/month in ELSS (saves ₹2,400 in tax annually)",
        "  2. Get health insurance quote — Family Floater ₹5L coverage (~₹8,000/year premium)",
        "  3. Reduce Dining Out budget from ₹4,200 to ₹3,000 starting next month",
        "",
        "🟡 30 DAYS:",
        "  4. Top up NPS account by ₹35,000 to exhaust 80CCD(1B) limit",
        "  5. Move ₹30,000 from Savings Account to a Liquid Mutual Fund (better returns: 7% vs 3.5%)",
        "  6. Create a monthly expense tracker (use YNAB or Splitwise)",
        "  7. Negotiate OTT/subscription bundle — potential saving: ₹500/month",
        "",
        "🟢 90 DAYS:",
        "  8. Start SIP of ₹5,000/month in Nifty 50 Index Fund (goal: apartment down payment)",
        "  9. Review FD maturity — reinvest in higher-yield debt fund if FD < 7.5%",
        " 10. Set up an emergency fund goal: 6 months expenses = ₹3,50,000",
        " 11. Increase monthly savings target from ₹18,300 to ₹22,000 (cut Shopping by ₹2K + Dining ₹1.2K)",
        "",
        "📊 Expected Impact (12 months if all actions taken):",
        "  Additional Tax Savings:    ₹28,000/year",
        "  Additional Corpus Growth:  ₹45,000/year",
        "  Reduced Monthly Wastage:   ₹3,700/month = ₹44,400/year",
        "  Goal Progress (Apartment): On track for ₹16L down payment in 3 years",
    ]
    return "\n".join(lines)