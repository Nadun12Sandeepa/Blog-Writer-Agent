"""
blog_writer_agent.py
────────────────────
WHAT IT DOES:
    Takes the structured research summary and uses Groq LLM to write
    a full, engaging, well-structured blog post in Markdown format.

HOW IT WORKS:
    1. Uses the blog_prompt (from prompts/blog_prompt.py)
    2. Sends it to Groq's LLaMA model via ChatGroq
    3. StrOutputParser extracts plain text from the LLM response
    4. Returns a complete blog post as a Markdown string

WHY HIGHER TEMPERATURE (0.7):
    We want creative, engaging prose here.
    Higher temperature = more varied vocabulary, better flow,
    and writing that doesn't sound robotic.
    We can afford this because the facts come from the summary — the
    blog writer just needs to present them well.

LCEL CHAIN:
    blog_prompt | llm | StrOutputParser()
    Same pattern as summary agent, just different prompt + temperature.
"""

from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from prompts.blog_prompt import blog_prompt
from config.settings import LLM_MODEL, BLOG_TEMP


# Build the blog chain once (reused across calls)
_llm = ChatGroq(model=LLM_MODEL, temperature=BLOG_TEMP)
blog_chain = blog_prompt | _llm | StrOutputParser()


def blog_writer_agent(topic: str, summary: str) -> str:
    """
    Write a complete blog post based on a research summary.

    Args:
        topic (str):   The blog topic / title hint.
        summary (str): Structured summary from summary_agent.

    Returns:
        str: A full blog post in Markdown format (400-600 words),
             with title, intro, sections, and conclusion.
    """
    print(f"[Blog Writer] Writing blog post...")

    blog_post = blog_chain.invoke({
        "topic": topic,
        "summary": summary,
    })

    print(f"[Blog Writer] Blog post complete")
    return blog_post
