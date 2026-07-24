class LLMException(Exception):
    """Base exception for the LLM module."""

    pass


class UnsupportedProviderException(LLMException):
    """Raised when an unsupported provider is requested."""

    def __init__(self, provider: str):
        super().__init__(f"Unsupported provider: {provider}")