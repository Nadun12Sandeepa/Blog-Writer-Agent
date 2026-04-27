"""
search_agent.py
───────────────
WHAT IT DOES:
    Takes a topic string and searches the web using Tavily.
    Returns a combined string of all search results (url + content).

HOW IT WORKS:
    1. TavilySearchResults tool is initialized with max_results from settings
    2. We call .invoke(topic) which hits the Tavily API
    3. Results come back as a list of dicts: [{"url": ..., "content": ...}]
    4. We join them into one big text block for the summary agent

WHY TAVILY:
    Tavily is built specifically for LLM pipelines — it returns clean,
    summarized snippets instead of raw HTML. Much better than Google scraping.
"""

from langchain_community.tools.tavily_search import TavilySearchResults
from config.settings import SEARCH_RESULTS


# Initialize the Tavily search tool once (reused across calls)
search_tool = TavilySearchResults(max_results=SEARCH_RESULTS)


def search_agent(topic: str) -> str:
    """
    Search the web for the given topic and return combined results.

    Args:
        topic (str): The topic to search for. E.g. "AI agents in 2026"

    Returns:
        str: All search results combined into one text block,
             each with its source URL.
    """
    print(f"[Search Agent] Searching for: '{topic}'")

    # Call Tavily — returns list of {"url": str, "content": str}
    results = search_tool.invoke(topic)

    # Combine into one block: "Source: url\ncontent\n\n..."
    combined = "\n\n".join([
        f"Source: {r['url']}\n{r['content']}"
        for r in results
    ])

    print(f"[Search Agent] Found {len(results)} results")
    return combined
