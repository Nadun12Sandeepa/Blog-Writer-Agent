"""
file_helper.py
──────────────
WHAT IT DOES:
    Saves the generated blog post to the output/ folder as a .md file.
    Automatically creates a unique filename based on the topic + timestamp
    so old blog posts are never overwritten.

HOW FILENAMES ARE GENERATED:
    Topic:     "AI agents in 2026"
    Cleaned:   "ai_agents_in_2026"
    Timestamp: "20260424_1430"
    Final:     output/ai_agents_in_2026_20260424_1430.md

WHY MARKDOWN (.md):
    Markdown is the standard format for blog posts — it works directly
    with platforms like Ghost, Notion, Dev.to, Hashnode, and GitHub Pages.
    You can copy-paste the output straight into any of these.
"""

import os
from datetime import datetime


def save_blog(topic: str, blog_post: str) -> str:
    """
    Save a blog post to the output/ folder as a Markdown file.

    Args:
        topic (str):     The blog topic (used for the filename).
        blog_post (str): The full blog post content in Markdown.

    Returns:
        str: The full file path of the saved file.
    """
    # Ensure output folder exists
    os.makedirs("output", exist_ok=True)

    # Build a clean filename from the topic
    # E.g. "AI Agents in 2026!" → "ai_agents_in_2026"
    clean_name = (
        topic.lower()
             .replace(" ", "_")
             .replace("/", "_")
             .replace("\\", "_")
             .replace("?", "")
             .replace("!", "")
             .replace(":", "")
    )[:50]  # cap at 50 chars to avoid overly long filenames

    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    filepath = f"output/{clean_name}_{timestamp}.md"

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(blog_post)

    print(f"[File Helper] Blog post saved to: {filepath}")
    return filepath


def save_full_report(topic: str, result: dict) -> str:
    """
    Save the full pipeline report (search + summary + blog) to a file.
    Useful for debugging or reviewing the full pipeline output.

    Args:
        topic (str):   The blog topic.
        result (dict): The full result dict from blog_pipeline().

    Returns:
        str: The full file path of the saved report file.
    """
    os.makedirs("output", exist_ok=True)

    clean_name = topic.lower().replace(" ", "_")[:40]
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    filepath = f"output/{clean_name}_{timestamp}_full_report.md"

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"# Full Pipeline Report\n\n")
        f.write(f"**Topic:** {topic}\n\n")
        f.write(f"---\n\n")
        f.write(f"## Raw Search Results\n\n{result['search_results']}\n\n")
        f.write(f"---\n\n")
        f.write(f"## Summary\n\n{result['summary']}\n\n")
        f.write(f"---\n\n")
        f.write(f"## Final Blog Post\n\n{result['blog_post']}\n")

    print(f"[File Helper] Full report saved to: {filepath}")
    return filepath
