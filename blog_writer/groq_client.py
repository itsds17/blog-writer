"""
Reusable Groq API client for the AI SEO Blog Writer.

All agents should use this client to interact with the Groq API
instead of duplicating API call logic.
"""

import logging
import time
from typing import Optional

from groq import Groq

from config import Config

logger = logging.getLogger(__name__)


class GroqClient:
    """
    A reusable client for interacting with the Groq API.

    This class provides a single method to generate content from a prompt,
    which all agents can use consistently. Implements retries for temporary
    API failures.

    Attributes:
        model_name (str): The Groq model identifier to use.
        api_key (str): The API key for authentication.
        client (Groq): The underlying Groq client instance.
        max_retries (int): Maximum number of retry attempts on failure.
    """

    def __init__(
        self,
        model_name: Optional[str] = None,
        api_key: Optional[str] = None,
        max_retries: int = 3,
    ) -> None:
        """
        Initialize the Groq client.

        Args:
            model_name: The Groq model to use. If None, reads from Config.
            api_key: The API key. If None, reads from Config.
            max_retries: Maximum retry attempts for temporary API failures.
        """
        self.model_name: str = model_name or Config.GROQ_MODEL
        self.api_key: str = api_key or Config.GROQ_API_KEY
        self.max_retries: int = max_retries
        self.client: Groq = Groq(api_key=self.api_key)

    def generate(
        self,
        prompt: str,
        temperature: float = 0.7,
        max_output_tokens: Optional[int] = None,
    ) -> str:
        """
        Send a prompt to the Groq API and return the generated text.

        Implements retries with exponential backoff for temporary failures.

        Args:
            prompt: The prompt text to send to the model.
            temperature: Controls randomness (0.0 = deterministic, 1.0 = creative).
            max_output_tokens: Maximum number of tokens in the response.

        Returns:
            The generated text content as a string.

        Raises:
            Exception: If the API call fails after all retries.
        """
        last_exception: Optional[Exception] = None

        for attempt in range(1, self.max_retries + 1):
            try:
                response = self.client.chat.completions.create(
                    model=self.model_name,
                    messages=[
                        {
                            "role": "user",
                            "content": prompt,
                        }
                    ],
                    temperature=temperature,
                    max_tokens=max_output_tokens,
                )
                return response.choices[0].message.content

            except Exception as e:
                last_exception = e
                logger.warning(
                    f"Groq API call failed (attempt {attempt}/{self.max_retries}): {e}"
                )
                if attempt < self.max_retries:
                    time.sleep(2 ** attempt)

        logger.error(f"Groq API call failed after {self.max_retries} retries: {last_exception}")
        raise last_exception  # type: ignore[misc]


