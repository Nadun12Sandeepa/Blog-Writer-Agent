"""
blog_pipeline.py
────────────────
WHAT IT DOES:
    The orchestrator. Connects all three agents in sequence and
    returns a complete result dictionary with every intermediate output.

THE PIPELINE FLOW:
    User Topic
        │
        ▼
    search_agent(topic)
        │  returns: raw web search text
        ▼
    summary_agent(topic, raw_results)
        │  returns: structured key facts & themes
        ▼
    blog_writer_agent(topic, summary)
        │  returns: complete blog post in Markdown
        ▼
    Result dictionary

WHY A SEPARATE PIPELINE FILE:
    Keeping orchestration separate from agent logic means:
    - Easy to add a 4th agent (e.g. SEO optimizer, translator)
    - Easy to swap an agent (e.g. different search tool)
    - Easy to test each agent independently
    - main.py stays clean — it only calls blog_pipeline()
"""

from agents.search_agent import search_agent
from agents.summary_agent import summary_agent
from agents.blog_writer_agent import blog_writer_agent


def blog_pipeline(topic: str) -> dict:
    """
    Run the full multi-agent blog generation pipeline.

    Args:
        topic (str): The topic for the blog post.
                     E.g. "AI agents in 2026" or "Python tips for beginners"

    Returns:
        dict: {
            "topic":          str  — the original topic
            "search_results": str  — raw web search text
            "summary":        str  — structured research summary
            "blog_post":      str  — final blog post in Markdown
        }
    """
    print(f"\n{'='*55}")
    print(f"  Blog Pipeline Started")
    print(f"  Topic: '{topic}'")
    print(f"{'='*55}\n")

    # ── Step 1: Search the web ────────────────────────────
    raw_results = search_agent(topic)

    # ── Step 2: Summarize the results ─────────────────────
    summary = summary_agent(topic, raw_results)

    # ── Step 3: Write the blog post ───────────────────────
    blog_post = blog_writer_agent(topic, summary)

    print(f"\n{'='*55}")
    print(f"  Pipeline Complete!")
    print(f"{'='*55}\n")

    return {
        "topic":          topic,
        "search_results": raw_results,
        "summary":        summary,
        "blog_post":      blog_post,
    }
