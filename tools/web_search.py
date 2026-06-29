from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun

_ddg = DuckDuckGoSearchRun()

@tool
def web_search_finance(query: str) -> str:
    """
    Search the web for current financial information, market news, stock prices,
    mutual fund NAV, RBI policy updates, tax rule changes, or any financial topic
    not covered by the local data tools. Use this for live or general knowledge
    questions about finance, economics, investing, or Indian tax law.
    Do NOT use for personal data analysis — use the other tools for that.
    """
    try:
        results = _ddg.run(query)
        return f"🌐 Web Search Results for '{query}':\n\n{results}"
    except Exception as e:
        return f"Web search unavailable: {str(e)}. Please try rephrasing the question."