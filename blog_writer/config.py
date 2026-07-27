"""
Configuration module for the AI SEO Blog Writer.

This module handles loading configuration settings including the API key
for the Groq API. The API key is set here and imported by other
modules across the project.
"""

import os
import logging

logger = logging.getLogger(__name__)


class Config:
    """
    Central configuration class for the Blog Writer application.

    Attributes:
        GROQ_API_KEY (str): The Groq API key used for authentication.
        GROQ_MODEL (str): The default Groq model to use for generation.
    """

    # Paste your Groq API key below.
    # To get an API key, visit: https://console.groq.com/keys
    GROQ_API_KEY: str = ""

    # Default model for chat completions.
    GROQ_MODEL: str = "llama-3.3-70b-versatile"

    @classmethod
    def validate(cls) -> bool:
        """
        Validate that the required configuration values are set.

        Returns:
            bool: True if configuration is valid, False otherwise.
        """
        if not cls.GROQ_API_KEY:
            logger.error(
                "Groq API key is not set. "
                "Please add your API key in config.py"
            )
            return False
        return True


