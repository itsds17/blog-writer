"""
Blog Writer Agent for generating the full blog content.

This agent uses the outline, keywords, audience, and tone to write
a complete, SEO-friendly blog post in Markdown format.
"""

import json
import logging
from typing import Any, Dict

from groq_client import GroqClient
from prompts.writer_prompt import WRITER_PROMPT_TEMPLATE

logger = logging.getLogger(__name__)


class WriterAgent:
    """
    Writes a complete SEO-friendly blog post based on the outline and keywords.

    Attributes:
        client (GroqClient): The Groq API client used for generation.
    """

    def __init__(self, client: GroqClient) -> None:
        """
        Initialize the Writer agent.

        Args:
            client: A shared GroqClient instance.
        """
        self.client: GroqClient = client

    def generate(
        self,
        outline: Dict[str, Any],
        seo_data: Dict[str, Any],
        audience: str,
        tone: str,
    ) -> str:
        """
        Generate the full blog post content.

        Args:
            outline: A dictionary containing the blog outline.
            seo_data: A dictionary containing SEO metadata (keywords).
            audience: The target audience.
            tone: The writing tone.

        Returns:
            The complete blog post as a Markdown string.
        """
        keywords: str = ", ".join(
            [seo_data.get("primary_keyword", "")]
            + seo_data.get("secondary_keywords", [])
            + seo_data.get("long_tail_keywords", [])
        )

        prompt: str = WRITER_PROMPT_TEMPLATE.format(
            outline=json.dumps(outline, indent=2),
            keywords=keywords,
            audience=audience,
            tone=tone,
        )

        logger.info("Writing blog post...")
        blog_content: str = self.client.generate(prompt, temperature=0.7)
        logger.info("Blog written successfully.")
        return blog_content

