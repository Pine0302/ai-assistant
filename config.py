import os

MINIMAX_API_KEY = os.getenv("MINIMAX_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "abab6.5s-chat")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

if not MINIMAX_API_KEY:
    raise ValueError("MINIMAX_API_KEY environment variable is required")
