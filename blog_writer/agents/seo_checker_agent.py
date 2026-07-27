"""
SEO Checker Agent for reviewing and improving blog SEO.

This agent reviews the final blog for SEO compliance and automatically
improves it if any issues are found before returning the final version.
"""

import logging
from typing import Any, Dict

from groq_client import GroqClient
from prompts.seo_checker_prompt import SEO_CHECKER_PROMPT_TEMPLATE

logger = logging.getLogger(__name__)


class SEOCheckerAgent:
    """
    Reviews and improves blog content for SEO compliance.

    Attributes:
        client (GroqClient): The Groq API client used for generation.
    """

    def __init__(self, client: GroqClient) -> None:
        """
        Initialize the SEO Checker agent.

        Args:
            client: A shared GroqClient instance.
        """
        self.client: GroqClient = client

    def check_and_improve(
        self,
        blog_content: str,
        seo_data: Dict[str, Any],
    ) -> str:
        """
        Review the blog for SEO compliance and improve if needed.

        Args:
            blog_content: The blog content to review.
            seo_data: SEO metadata containing keywords and titles.

        Returns:
            The improved blog content as a Markdown string.
        """
        secondary_keywords: str = ", ".join(
            seo_data.get("secondary_keywords", [])
        )

        prompt: str = SEO_CHECKER_PROMPT_TEMPLATE.format(
            primary_keyword=seo_data.get("primary_keyword", ""),
            secondary_keywords=secondary_keywords,
            meta_title=seo_data.get("meta_title", ""),
            meta_description=seo_data.get("meta_description", ""),
            blog_content=blog_content,
        )

        logger.info("Checking and improving SEO...")
        improved: str = self.client.generate(prompt, temperature=0.4)
        logger.info("SEO check complete.")
        return improved

