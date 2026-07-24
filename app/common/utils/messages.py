"""
Application messages.

Human-readable success messages used across the API.
"""


class SuccessMessage:

    CREATED = "Resource created successfully."

    UPDATED = "Resource updated successfully."

    DELETED = "Resource deleted successfully."

    FETCHED = "Resource fetched successfully."

    LIST_FETCHED = "Resources fetched successfully."


class ProviderMessage:

    CONNECTION_CREATED = (
        "Provider connection created successfully."
    )

    CONNECTION_UPDATED = (
        "Provider connection updated successfully."
    )

    CONNECTION_DELETED = (
        "Provider connection deleted successfully."
    )

    CONNECTION_FETCHED = (
        "Provider connection fetched successfully."
    )

    CONNECTIONS_FETCHED = (
        "Provider connections fetched successfully."
    )