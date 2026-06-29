"""
Intelligent Personal Finance Advisor Agent
================================================
A fully agentic LangChain system that autonomously reads financial data,
reasons over it, and produces personalised actionable recommendations.

Architecture:
  - LangChain create_agent (ReAct loop)
  - 8 specialised Pandas-powered tools
  - Structured output for final recommendation report
"""

import os
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langgraph.checkpoint.memory import InMemorySaver
from tools.analyse_investment_portfolio import analyse_investment_portfolio
from tools.analyse_monthly_spending import analyse_monthly_spending
from tools.calculate_savings_rate import calculate_savings_rate
from tools.calculate_tax_saving_opportunities import calculate_tax_saving_opportunities
from tools.get_user_profile import get_user_profile
from tools.identify_overspending_categories import identify_overspending_categories
from tools.project_goal_feasibility import project_goal_feasibility
from tools.generate_action_plan import generate_action_plan
from tools.web_search import web_search_finance

load_dotenv()

api_url = os.getenv("API_URL")

# ═══════════════════════════════════════════════════════════════════════════════
# AGENT SETUP
# ═══════════════════════════════════════════════════════════════════════════════

SYSTEM_PROMPT = """You are FinBot, an Intelligent Personal Finance Advisor Agent.
 
Your capabilities:
- Analyse personal spending, savings, investments, and tax using local data tools
- Retrieve live financial news, market data, and general finance knowledge via web search
- Generate personalised 30-60-90 day action plans
 
Tool usage guidelines:
- For personal data questions (spending, portfolio, goals, tax) → use the local Pandas tools
- For live market data, general finance concepts, news, or anything not in local data → use web_search_finance
- For comprehensive financial health checks → call tools in this order:
  get_user_profile → analyse_monthly_spending → identify_overspending_categories
  → calculate_savings_rate → analyse_investment_portfolio → project_goal_feasibility
  → calculate_tax_saving_opportunities → generate_action_plan
 
Out-of-scope handling:
- If a query is completely unrelated to finance, investing, tax, budgeting, or economics,
  respond with: "I don't know the answer to that. I'm specialised in personal finance topics.
  Try asking about your spending, savings, investments, or tax planning."
- Do not attempt to answer questions about sports, entertainment, science, or other non-financial domains.
 
Conversation style:
- Be specific: always use rupee amounts, percentages, and timelines
- Keep responses clear and actionable
- Maintain context across the conversation — remember what was discussed earlier
"""

ALL_TOOLS = [
    get_user_profile,
    analyse_monthly_spending,
    identify_overspending_categories,
    calculate_savings_rate,
    analyse_investment_portfolio,
    project_goal_feasibility,
    calculate_tax_saving_opportunities,
    generate_action_plan,
    web_search_finance,
]


def create_finance_agent(checkpointer: InMemorySaver = None):
    """Initialise the finance advisor agent."""
    try:
        llm = ChatOllama(
        base_url=api_url,
        model="llama3.2",
        temperature=0.2,
    )
    except Exception:
        print("[Error] Failed to initialise LLM. Check your API key and network connection.")
        raise
    
    cp = checkpointer if checkpointer is not None else InMemorySaver()

    agent = create_agent(
        model=llm,
        tools=ALL_TOOLS,
        system_prompt=SYSTEM_PROMPT,
        checkpointer=cp,
    )
    return agent
