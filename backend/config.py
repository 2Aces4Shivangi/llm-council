"""Configuration for the LLM Council."""

import os
from dotenv import load_dotenv

load_dotenv()

# OpenRouter API key
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# Council members - list of OpenRouter model identifiers
COUNCIL_MODELS = [
    "openai/gpt-5.1",
    "google/gemini-3-pro-preview",
    "anthropic/claude-sonnet-4.5",
    "x-ai/grok-4",
]

# Chairman model - synthesizes final response
CHAIRMAN_MODEL = "google/gemini-3-pro-preview"

# OpenRouter API endpoint
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"

# Ollama OpenAI-compatible endpoint (no API key needed).
# Models prefixed with "ollama/" are sent here, with the prefix removed.
# Example: "ollama/qwen2.5:14b" -> model "qwen2.5:14b" on this endpoint.
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1/chat/completions")
OLLAMA_PREFIX = "ollama/"

# Example mixed council (uncomment to use; requires `ollama pull qwen2.5:14b`):
# COUNCIL_MODELS = [
#     "openai/gpt-5.1",
#     "ollama/qwen2.5:14b",
# ]

# Data directory for conversation storage
DATA_DIR = "data/conversations"
