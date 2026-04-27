"""
main.py
───────
ENTRY POINT — run this file to start the blog pipeline.

Usage:
    python main.py

What happens:
    1. Asks you to enter a topic
    2. Runs the full 3-agent pipeline (search → summarize → write)
    3. Prints the blog post to the terminal
    4. Saves the blog post to the output/ folder as a .md file
"""

from pipeline.blog_pipeline import blog_pipeline
from utils.file_helper import save_blog, save_full_report


def main():
    print("\n" + "="*55)
    print("   AI Blog Post Generator")
    print("   Powered by LangChain + Groq + Tavily")
    print("="*55 + "\n")

    # Get topic from user
    topic = input("Enter a topic for your blog post: ").strip()

    if not topic:
        print("No topic entered. Exiting.")
        return

    # Run the full pipeline
    result = blog_pipeline(topic)

    # Print the final blog post
    print("\n" + "="*55)
    print("  FINAL BLOG POST")
    print("="*55 + "\n")
    print(result["blog_post"])

    # Save blog post to output/
    filepath = save_blog(topic, result["blog_post"])

    # Optional: also save the full report (search + summary + blog)
    save_choice = input("\nSave full report (search + summary + blog)? (y/n): ").strip().lower()
    if save_choice == "y":
        save_full_report(topic, result)

    print(f"\nDone! Your blog post is saved to: {filepath}")


if __name__ == "__main__":
    main()
