from langchain_core.tools import tool
from .load_data_files import _load_user_profile

@tool
def get_user_profile() -> str:
    """
    Retrieve the user's personal and financial profile including name, age,
    income, employment, city, financial goals, and risk appetite.
    Call this first to understand who the user is.
    """
    profile = _load_user_profile()
    lines = [f"👤 Financial Profile for {profile['name']}",
             f"Age: {profile['age']}  |  City: {profile['city']}",
             f"Monthly Income: ₹{profile['monthly_income']:,}",
             f"Employment: {profile['employment']}",
             f"Tax Bracket: {profile['tax_bracket']}",
             f"Financial Goal: {profile['financial_goal']}",
             f"Risk Appetite: {profile['risk_appetite']}",
             "",
             "Existing Investments:"]
    for k, v in profile["existing_investments"].items():
        lines.append(f"  {k}: ₹{v:,}")
    return "\n".join(lines)