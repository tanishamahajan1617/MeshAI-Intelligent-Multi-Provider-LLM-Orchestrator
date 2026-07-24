class GatewayException(Exception):
    """
    Base exception for the gateway module.
    """

    def __init__(self, detail: str):
        self.detail = detail
        super().__init__(detail)


class ProviderNotSupportedException(GatewayException):
    """
    Raised when the requested provider is not supported.
    """

    def __init__(self, provider: str):
        super().__init__(f"Provider '{provider}' is not supported.")


class ModelNotSupportedException(GatewayException):
    """
    Raised when the requested model is not supported.
    """

    def __init__(self, model: str):
        super().__init__(f"Model '{model}' is not supported.")


class NoActiveAPIKeyException(GatewayException):
    """
    Raised when no active API key is available.
    """

    def __init__(self):
        super().__init__("No active API key found.")


class LLMInvocationException(GatewayException):
    """
    Raised when an LLM request fails.
    """

    def __init__(self):
        super().__init__("Failed to generate response from the language model.")