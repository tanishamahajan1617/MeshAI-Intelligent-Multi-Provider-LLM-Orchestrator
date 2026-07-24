from __future__ import annotations


class KeySelectionException(Exception):
    """Base exception for key selection."""


class NoActiveAPIKeyException(KeySelectionException):
    """Raised when a user has no active API keys."""

    def __init__(self) -> None:
        super().__init__(
            "No active API keys found for the user."
        )


class ProviderKeyNotFoundException(KeySelectionException):
    """Raised when no active API key exists for a provider."""

    def __init__(
        self,
        provider: str,
    ) -> None:
        super().__init__(
            f"No active API key found for provider '{provider}'."
        )