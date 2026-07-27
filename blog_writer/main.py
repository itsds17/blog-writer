"""
AI SEO Blog Writer - Main Entry Point.

A terminal-based application that uses the Groq API to generate
SEO-optimized blog posts through a multi-agent pipeline.

Usage:
    python main.py
"""

import logging
import sys
from typing import Any, Dict

from config import Config
from groq_client import GroqClient
from agents.seo_agent import SEOAgent
from agents.outline_agent import OutlineAgent
from agents.writer_agent import WriterAgent
from agents.humanizer_agent import HumanizerAgent
from agents.seo_checker_agent import SEOCheckerAgent

# ---------------------------------------------------------------------------
# Logging Configuration
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s - %(name)s - %(message)s",
    stream=sys.stdout,
)
logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# User Input
# ---------------------------------------------------------------------------
def get_user_input() -> Dict[str, str]:
    """
    Prompt the user for blog details in the terminal.

    Returns:
        A dictionary with keys: topic, audience, length, tone.
    """
    print("\n" + "=" * 50)
    print("         AI SEO Blog Writer")
    print("=" * 50)

    topic: str = input("\nEnter Blog Topic:\n> ").strip()
    audience: str = input("\nTarget Audience:\n> ").strip()
    length: str = input("\nBlog Length (Short / Medium / Long):\n> ").strip()
    tone: str = input("\nTone (Professional / Casual / Technical):\n> ").strip()

    return {
        "topic": topic,
        "audience": audience,
        "length": length,
        "tone": tone,
    }


# ---------------------------------------------------------------------------
# Save Output
# ---------------------------------------------------------------------------
def save_blog(
    seo_data: Dict[str, Any],
    final_blog: str,
    filepath: str = "output/blog.md",
) -> None:
    """
    Save the final blog with SEO metadata to a Markdown file.

    Args:
        seo_data: The SEO metadata dictionary.
        final_blog: The final blog content as a Markdown string.
        filepath: The output file path (default: output/blog.md).
    """
    content: str = f"""---
title: {seo_data.get('seo_title', 'Blog Post')}
meta_title: {seo_data.get('meta_title', '')}
meta_description: {seo_data.get('meta_description', '')}
primary_keyword: {seo_data.get('primary_keyword', '')}
secondary_keywords: {', '.join(seo_data.get('secondary_keywords', []))}
url_slug: {seo_data.get('url_slug', '')}
---

{final_blog}
"""
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    logger.info(f"Blog saved to {filepath}")


# ---------------------------------------------------------------------------
# Main Pipeline
# ---------------------------------------------------------------------------
def main() -> None:
    """
    Run the full AI SEO Blog Writer pipeline.

    Steps:
        1. User Input
        2. SEO Agent
        3. Outline Agent
        4. Writer Agent
        5. Humanizer Agent
        6. SEO Checker Agent
        7. Save Output
    """
    # Validate configuration
    if not Config.validate():
        sys.exit(1)

    # Get user input
    user_input: Dict[str, str] = get_user_input()

    # Initialize shared Groq client and agents
    client: GroqClient = GroqClient()
    seo_agent: SEOAgent = SEOAgent(client)
    outline_agent: OutlineAgent = OutlineAgent(client)
    writer_agent: WriterAgent = WriterAgent(client)
    humanizer_agent: HumanizerAgent = HumanizerAgent(client)
    seo_checker_agent: SEOCheckerAgent = SEOCheckerAgent(client)

    try:
        # Step 2 - SEO Agent
        print("\nGenerating SEO...")
        seo_data: Dict[str, Any] = seo_agent.generate(
            topic=user_input["topic"],
            audience=user_input["audience"],
            length=user_input["length"],
            tone=user_input["tone"],
        )

        # Step 3 - Outline Agent
        print("Generating Outline...")
        outline: Dict[str, Any] = outline_agent.generate(seo_data)

        # Step 4 - Writer Agent
        print("Writing Blog...")
        blog_content: str = writer_agent.generate(
            outline=outline,
            seo_data=seo_data,
            audience=user_input["audience"],
            tone=user_input["tone"],
        )

        # Step 5 - Humanizer Agent
        print("Humanizing...")
        humanized_blog: str = humanizer_agent.humanize(blog_content)

        # Step 6 - SEO Checker Agent
        print("Checking SEO...")
        final_blog: str = seo_checker_agent.check_and_improve(
            blog_content=humanized_blog,
            seo_data=seo_data,
        )

        # Step 7 - Save Output
        print("Saving...")
        save_blog(seo_data, final_blog)

        print("\nDone. Blog saved to output/blog.md\n")

    except Exception as e:
        logger.error(f"Blog generation failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

