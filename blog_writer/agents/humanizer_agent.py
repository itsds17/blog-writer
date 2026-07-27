"""
Humanizer Agent for rewriting the blog to sound more natural.

This agent takes the generated blog content and rewrites it to sound
like it was written by an experienced human writer, while preserving
all facts and SEO elements.
"""

import logging

from groq_client import GroqClient
from prompts.humanizer_prompt import HUMANIZER_PROMPT_TEMPLATE

logger = logging.getLogger(__name__)


class HumanizerAgent:
    """
    Rewrites blog content to sound more natural and human-like.

    Attributes:
        client (GroqClient): The Groq API client used for generation.
    """

    def __init__(self, client: GroqClient) -> None:
        """
        Initialize the Humanizer agent.

        Args:
            client: A shared GroqClient instance.
        """
        self.client: GroqClient = client

    def humanize(self, blog_content: str) -> str:
        """
        Rewrite the blog content to sound more human-like.

        Args:
            blog_content: The original blog post content as a Markdown string.

        Returns:
            The humanized blog post as a Markdown string.
        """
        prompt: str = HUMANIZER_PROMPT_TEMPLATE.format(
            blog_content=blog_content,
        )

        logger.info("Humanizing blog content...")
        humanized: str = self.client.generate(prompt, temperature=0.6)
        logger.info("Blog humanized successfully.")
        return humanized

