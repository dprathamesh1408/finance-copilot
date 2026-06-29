# FinBot — Personal Finance Advisor

FinBot is an intelligent personal finance advisor built with LangChain, Ollama, Streamlit, and Pandas. It uses a modular agent architecture to analyse spending, investments, savings, tax opportunities, and generate actionable finance recommendations.

## What this project includes

- Streamlit chat UI with session support and finance-focused message flow
- A LangChain agent configured in `finbot_agent.py`
- 8 specialised finance tools in `tools/`
- Local data loaders and synthetic dataset generation
- DuckDuckGo-powered web search for live finance knowledge
- Sample `data/` files for transactions, budget, savings, portfolio, and user profile

## Prerequisites

- Python 3.11+ (Windows environment shown)
- `venv` available for virtual environment creation
- A running Ollama-compatible API endpoint accessible from `API_URL`

## Setup

1. Create and activate the virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. Configure the `.env` file in the project root:

```text
API_URL=http://localhost:11434
```

> If your Ollama server is remote, replace the URL with the reachable endpoint.

4. (Optional) Generate sample financial data:

```powershell
python generate_data.py
```

This creates or refreshes the `data/` directory with:
- `transactions.csv`
- `budget.json`
- `savings_history.csv`
- `portfolio.csv`
- `user_profile.json`

## Running the app

Launch the Streamlit interface from the project root:

```powershell
streamlit run app.py
```

Then open the local address shown in your browser.

## How the code is organised

- `app.py` — Streamlit-based chat UI, session management, and agent interaction
- `finbot_agent.py` — agent setup, system prompt, Ollama model configuration, and tool registration
- `generate_data.py` — synthetic data generator for sample personal finance datasets
- `requirements.txt` — Python package dependencies
- `data/` — sample input files used by finance tools
- `tools/` — focused LangChain tools for finance analysis and web search

## Tools included

- `get_user_profile.py` — loads and summarises the user profile
- `analyse_monthly_spending.py` — spending analysis by category and budget comparison
- `identify_overspending_categories.py` — finds categories where spending exceeds budget
- `calculate_savings_rate.py` — computes savings rate and cash flow health
- `analyse_investment_portfolio.py` — reviews portfolio allocation and returns
- `project_goal_feasibility.py` — checks goal feasibility against savings and investments
- `calculate_tax_saving_opportunities.py` — suggests tax-saving strategies using profile and portfolio data
- `generate_action_plan.py` — builds a prioritised 30-60-90 day finance action plan
- `web_search.py` — performs DuckDuckGo searches for live finance topics and market knowledge

## Notes

- `finbot_agent.py` is the agent module and is imported by `app.py`.
- The Streamlit app is the recommended entrypoint for running the assistant.
- Ensure the active Python interpreter is from `.venv` when running Streamlit or scripts.

## Project structure

```text
COP_Foundation_PrathameshDeshpande_C23/
├── .env
├── .gitignore
├── .venv/
├── app.py
├── data/
│   ├── budget.json
│   ├── portfolio.csv
│   ├── savings_history.csv
│   ├── transactions.csv
│   └── user_profile.json
├── finbot_agent.py
├── generate_data.py
├── README.md
├── requirements.txt
└── tools/
    ├── analyse_investment_portfolio.py
    ├── analyse_monthly_spending.py
    ├── calculate_savings_rate.py
    ├── calculate_tax_saving_opportunities.py
    ├── generate_action_plan.py
    ├── get_user_profile.py
    ├── identify_overspending_categories.py
    ├── load_data_files.py
    ├── project_goal_feasibility.py
    └── web_search.py
```

