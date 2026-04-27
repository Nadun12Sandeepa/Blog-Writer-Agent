"""
summary_agent.py
────────────────
WHAT IT DOES:
    Takes the raw web search results and uses Groq LLM to extract
    the most important facts, themes, and details into a clean summary.

HOW IT WORKS:
    1. Uses the summary_prompt (from prompts/summary_prompt.py)
    2. Sends it to Groq's LLaMA model via ChatGroq
    3. StrOutputParser extracts plain text from the LLM response
    4. Returns a structured summary string

WHY LOW TEMPERATURE (0.3):
    We want factual, accurate extraction here — not creativity.
    Low temperature means the LLM sticks close to what it reads.
    High temperature here would cause hallucinations or invented facts.

LCEL CHAIN:
    summary_prompt | llm | StrOutputParser()
    This is LangChain Expression Language (the pipe | operator).
    Data flows left to right: prompt → LLM → parse to string
"""

from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from prompts.summary_prompt import summary_prompt
from config.settings import LLM_MODEL, SUMMARY_TEMP


# Build the summary chain once (reused across calls)
# prompt → LLM → plain string output
_llm = ChatGroq(model=LLM_MODEL, temperature=SUMMARY_TEMP)
summary_chain = summary_prompt | _llm | StrOutputParser()


def summary_agent(topic: str, search_results: str) -> str:
    """
    Summarize raw web search results into structured key points.

    Args:
        topic (str):          The original search topic.
        search_results (str): Raw combined text from search_agent.

    Returns:
        str: Structured summary with Key Facts, Main Themes,
             and Interesting Details sections.
    """
    print(f"[Summary Agent] Summarizing search results...")

    summary = summary_chain.invoke({
        "topic": topic,
        "search_results": search_results,
    })

    print(f"[Summary Agent] Summary complete")
    return summary
