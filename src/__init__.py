"""Package initializer for src.

Adding this file makes `src` a regular package so absolute imports
like `from src.prompts import ...` work when running `python -m src.main`.
"""

__all__ = ["prompts", "schemas", "tools", "main"]
