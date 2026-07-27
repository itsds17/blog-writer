"""
Outline Agent for generating a blog outline from SEO metadata.

This agent takes the SEO data and produces a structured blog outline
including headings, subheadings, FAQ, and conclusion.
"""

import json
import logging
from typing import Any, Dict

from groq_client import GroqClient
from prompts.outline_prompt import OUTLINE_PROMPT_TEMPLATE

logger = logging.getLogger(__name__)


class OutlineAgent:
    """
    Generates a structured blog outline based on SEO metadata.

    Attributes:
        client (GroqClient): The Groq API client used for generation.
    """

    def __init__(self, client: GroqClient) -> None:
        """
        Initialize the Outline agent.

        Args:
            client: A shared GroqClient instance.
        """
        self.client: GroqClient = client

    def generate(self, seo_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate a blog outline from SEO metadata.

        Args:
            seo_data: Dictionary containing SEO metadata.

        Returns:
            A dictionary containing the blog outline.

        Raises:
            ValueError: If the API response cannot be parsed as JSON.
        """
        prompt: str = OUTLINE_PROMPT_TEMPLATE.format(
            seo_data=json.dumps(seo_data, indent=2),
        )

        logger.info("Generating blog outline...")
        response_text: str = self.client.generate(prompt, temperature=0.4)

        try:
            outline: Dict[str, Any] = json.loads(response_text.strip())
            logger.info("Outline generated successfully.")
            return outline
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse outline response as JSON: {e}")
            raise ValueError("Outline agent returned invalid JSON.") from e

