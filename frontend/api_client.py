"""HTTP client for the MeshAI FastAPI backend.

Everything the UI needs from the backend goes through this module, so if a
route or payload differs from what is assumed here, this is the only file to
change.

Confirmed from the repository source and the backend's /docs page (API keys):
    GET  /health
    POST /api/v1/chat/        body: {conversation_id?, message, temperature?, max_tokens?}
                              returns: {conversation_id, message_id, role, content,
                                        provider, model, created_at}

Assumed (the auth / identity / provider_management / conversation modules are
git-ignored in the repo, so their routes could not be read). Override any of
them with an environment variable, e.g. MESHAI_EP_LOGIN=/api/v1/auth/token.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any

import requests

DEFAULT_BASE_URL = os.getenv("MESHAI_API_URL", "http://localhost:8000")

ENDPOINTS: dict[str, str] = {
    "health": os.getenv("MESHAI_EP_HEALTH", "/health"),
    "chat": os.getenv("MESHAI_EP_CHAT", "/api/v1/chat/"),
    # --- assumed ---
    "login": os.getenv("MESHAI_EP_LOGIN", "/api/v1/auth/login"),
    "register": os.getenv("MESHAI_EP_REGISTER", "/api/v1/auth/register"),
    "me": os.getenv("MESHAI_EP_ME", "/api/v1/users/me"),
    "api_keys": os.getenv("MESHAI_EP_API_KEYS", "/api/v1/providers/api-keys"),
    "conversations": os.getenv("MESHAI_EP_CONVERSATIONS", "/api/v1/conversations"),
}

# Mirrors app/llm/types.py::Provider
PROVIDERS = ["openai", "google", "anthropic", "groq"]

REQUEST_TIMEOUT = float(os.getenv("MESHAI_TIMEOUT", "120"))


class APIError(Exception):
    """Raised for any non-2xx response or connection problem."""

    def __init__(self, message: str, status: int | None = None, assumed: bool = False):
        super().__init__(message)
        self.message = message
        self.status = status
        # True when the failing route is one of the unverified ones.
        self.assumed = assumed


@dataclass
class ChatResult:
    conversation_id: str
    message_id: str
    content: str
    provider: str
    model: str
    created_at: str
    latency_s: float


def _detail(resp: requests.Response) -> str:
    """Pull a readable message out of a FastAPI / custom error body."""
    try:
        body = resp.json()
    except ValueError:
        return resp.text[:300] or resp.reason

    if isinstance(body, dict):
        for key in ("detail", "message", "error"):
            val = body.get(key)
            if isinstance(val, str):
                return val
            if isinstance(val, list) and val:  # pydantic validation errors
                first = val[0]
                if isinstance(first, dict):
                    loc = ".".join(str(p) for p in first.get("loc", []) if p != "body")
                    return f"{loc}: {first.get('msg')}" if loc else str(first.get("msg"))
                return str(first)
            if isinstance(val, dict):
                return str(val.get("message") or val)
    return str(body)[:300]


class MeshAIClient:
    def __init__(self, base_url: str = DEFAULT_BASE_URL, token: str | None = None):
        self.base_url = base_url.rstrip("/")
        self.token = token

    # ------------------------------------------------------------------ core
    def _headers(self) -> dict[str, str]:
        h = {"Accept": "application/json"}
        if self.token:
            h["Authorization"] = f"Bearer {self.token}"
        return h

    def _request(self, method: str, endpoint: str, *, assumed: bool = False, **kwargs: Any) -> Any:
        url = self.base_url + ENDPOINTS.get(endpoint, endpoint)
        try:
            resp = requests.request(
                method, url, headers=self._headers(), timeout=REQUEST_TIMEOUT, **kwargs
            )
        except requests.ConnectionError:
            raise APIError(f"Cannot reach the backend at {self.base_url}. Is uvicorn running?")
        except requests.Timeout:
            raise APIError("The request timed out. The selected model may be slow; try again.")

        if resp.status_code == 401:
            raise APIError("Not authenticated or session expired. Please sign in again.", 401, assumed)
        if resp.status_code in (404, 405) and assumed:
            raise APIError(
                f"Route {method} {ENDPOINTS.get(endpoint, endpoint)} not found on the backend.",
                resp.status_code,
                assumed=True,
            )
        if not resp.ok:
            raise APIError(_detail(resp), resp.status_code, assumed)
        if resp.status_code == 204 or not resp.content:
            return None
        return resp.json()

    # ---------------------------------------------------------------- status
    def health(self) -> bool:
        try:
            return self._request("GET", "health").get("status") == "healthy"
        except APIError:
            return False

    # ------------------------------------------------------------------ auth
    def login(self, email: str, password: str) -> str:
        """Returns a JWT. Tries a JSON body first, then OAuth2 form encoding."""
        try:
            data = self._request(
                "POST", "login", assumed=True, json={"email": email, "password": password}
            )
        except APIError as exc:
            if exc.status not in (400, 415, 422):
                raise
            data = self._request(
                "POST", "login", assumed=True, data={"username": email, "password": password}
            )
        token = (data or {}).get("access_token") or (data or {}).get("token")
        if not token:
            raise APIError("Login succeeded but no access_token was in the response.", assumed=True)
        self.token = token
        return token

    def register(self, email: str, password: str, name: str | None = None) -> None:
        payload: dict[str, Any] = {"email": email, "password": password}
        if name:
            payload["name"] = name
        self._request("POST", "register", assumed=True, json=payload)

    def me(self) -> dict | None:
        try:
            return self._request("GET", "me", assumed=True)
        except APIError:
            return None

    # ------------------------------------------------------------------ chat
    def chat(
        self,
        message: str,
        conversation_id: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> ChatResult:
        import time

        payload: dict[str, Any] = {"message": message}
        if conversation_id:
            payload["conversation_id"] = conversation_id
        if temperature is not None:
            payload["temperature"] = temperature
        if max_tokens is not None:
            payload["max_tokens"] = max_tokens

        start = time.perf_counter()
        data = self._request("POST", "chat", json=payload)
        elapsed = time.perf_counter() - start

        return ChatResult(
            conversation_id=str(data["conversation_id"]),
            message_id=str(data["message_id"]),
            content=data["content"],
            provider=data["provider"],
            model=data["model"],
            created_at=str(data["created_at"]),
            latency_s=elapsed,
        )

    # -------------------------------------------------------------- API keys
    def list_api_keys(self) -> list[dict]:
        data = self._request("GET", "api_keys", assumed=True)
        return data if isinstance(data, list) else (data or {}).get("items", [])

    def add_api_key(self, provider: str, api_key: str, label: str | None = None) -> dict | None:
        payload: dict[str, Any] = {"provider": provider, "api_key": api_key}
        if label:
            payload["label"] = label
        return self._request("POST", "api_keys", assumed=True, json=payload)

    def delete_api_key(self, key_id: str) -> None:
        self._request("DELETE", f"{ENDPOINTS['api_keys']}/{key_id}", assumed=True)

    def set_api_key_active(self, key_id: str, active: bool) -> None:
        action = "activate" if active else "deactivate"
        self._request("PATCH", f"{ENDPOINTS['api_keys']}/{key_id}/{action}", assumed=True)

    # --------------------------------------------------------- conversations
    def list_conversations(self) -> list[dict]:
        data = self._request("GET", "conversations", assumed=True)
        return data if isinstance(data, list) else (data or {}).get("items", [])

    def get_messages(self, conversation_id: str) -> list[dict]:
        data = self._request(
            "GET", f"{ENDPOINTS['conversations']}/{conversation_id}/messages", assumed=True
        )
        return data if isinstance(data, list) else (data or {}).get("items", [])
