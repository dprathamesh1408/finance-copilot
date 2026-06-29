# ═══════════════════════════════════════════════════════════════════════════════
# TOOLS — Each tool is a focused Pandas analysis function
# ═══════════════════════════════════════════════════════════════════════════════
from tools.analyse_investment_portfolio import analyse_investment_portfolio
from tools.analyse_monthly_spending import analyse_monthly_spending
from tools.calculate_savings_rate import calculate_savings_rate
from tools.calculate_tax_saving_opportunities import calculate_tax_saving_opportunities
from tools.get_user_profile import get_user_profile
from tools.identify_overspending_categories import identify_overspending_categories
from tools.project_goal_feasibility import project_goal_feasibility
from tools.generate_action_plan import generate_action_plan
from tools.load_data_files import _load_user_profile, _load_savings, _load_portfolio, _load_transactions, _load_budget
from tools.web_search import web_search_finance