"""
SEO Agent for generating SEO metadata from user input.

This agent takes the user-provided blog topic, audience, length,
and tone, and returns structured SEO metadata as a dictionary.
"""

import json
import logging
from typing import Any, Dict

from groq_client import GroqClient
from prompts.seo_prompt import SEO_PROMPT_TEMPLATE

logger = logging.getLogger(__name__)


class SEOAgent:
    """
    Generates SEO metadata (keywords, titles, description, etc.) for a blog topic.

    Attributes:
        client (GroqClient): The Groq API client used for generation.
    """

    def __init__(self, client: GroqClient) -> None:
        """
        Initialize the SEO agent.

        Args:
            client: A shared GroqClient instance.
        """
        self.client: GroqClient = client

    def generate(
        self,
        topic: str,
        audience: str,
        length: str,
        tone: str,
    ) -> Dict[str, Any]:
        """
        Generate SEO metadata for the given blog parameters.

        Args:
            topic: The blog topic.
            audience: The target audience.
            length: Blog length (Short / Medium / Long).
            tone: Writing tone (Professional / Casual / Technical).

        Returns:
            A dictionary containing SEO metadata.

        Raises:
            ValueError: If the API response cannot be parsed as JSON.
        """
        prompt: str = SEO_PROMPT_TEMPLATE.format(
            topic=topic,
            audience=audience,
            length=length,
            tone=tone,
        )

        logger.info("Generating SEO metadata...")
        response_text: str = self.client.generate(prompt, temperature=0.3)

        try:
            seo_data: Dict[str, Any] = json.loads(response_text.strip())
            logger.info("SEO metadata generated successfully.")
            return seo_data
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse SEO response as JSON: {e}")
            raise ValueError("SEO agent returned invalid JSON.") from e

