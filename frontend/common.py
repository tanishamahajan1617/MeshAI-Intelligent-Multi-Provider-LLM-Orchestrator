"""Shared UI helpers: page setup, session state, login gate, sidebar."""

from __future__ import annotations

import streamlit as st

from api_client import DEFAULT_BASE_URL, APIError, MeshAIClient

PROVIDER_ICONS = {"openai": "🟢", "google": "🔵", "anthropic": "🟠", "groq": "🟣"}

_CSS = """
<style>
.block-container {padding-top: 2rem; max-width: 900px;}
.mesh-badge {
    display: inline-block; padding: 2px 10px; margin: 0 6px 0 0;
    border-radius: 999px; font-size: 0.75rem; font-weight: 600;
    background: rgba(99,102,241,.12); color: #6366f1; border: 1px solid rgba(99,102,241,.35);
}
.mesh-badge.muted {background: rgba(128,128,128,.10); color: #888; border-color: rgba(128,128,128,.3);}
.mesh-hero h1 {margin-bottom: 0;}
.mesh-hero p {opacity: .7; margin-top: .25rem;}
</style>
"""


def setup_page(title: str = "MeshAI", icon: str = "🕸️") -> None:
    st.set_page_config(page_title=title, page_icon=icon, layout="centered")
    st.markdown(_CSS, unsafe_allow_html=True)
    st.session_state.setdefault("base_url", DEFAULT_BASE_URL)
    st.session_state.setdefault("token", None)
    st.session_state.setdefault("user", None)
    st.session_state.setdefault("messages", [])
    st.session_state.setdefault("conversation_id", None)
    st.session_state.setdefault("routing_log", [])


def client() -> MeshAIClient:
    return MeshAIClient(st.session_state.base_url, st.session_state.token)


def badge(text: str, muted: bool = False) -> str:
    cls = "mesh-badge muted" if muted else "mesh-badge"
    return f'<span class="{cls}">{text}</span>'


def logout() -> None:
    for key in ("token", "user", "messages", "conversation_id", "routing_log"):
        st.session_state.pop(key, None)
    st.rerun()


def _login_form() -> None:
    st.markdown(
        '<div class="mesh-hero"><h1>🕸️ MeshAI</h1>'
        "<p>Capability-aware LLM routing: the smallest capable model for every request.</p></div>",
        unsafe_allow_html=True,
    )

    with st.expander("Backend connection", expanded=False):
        st.session_state.base_url = st.text_input("API base URL", st.session_state.base_url)
        if client().health():
            st.success("Backend is healthy")
        else:
            st.error("Backend not reachable")

    tab_in, tab_up, tab_tok = st.tabs(["Sign in", "Create account", "Use token"])

    with tab_in:
        with st.form("login_form"):
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")
            if st.form_submit_button("Sign in", type="primary", use_container_width=True):
                try:
                    c = client()
                    st.session_state.token = c.login(email, password)
                    st.session_state.user = c.me() or {"email": email}
                    st.rerun()
                except APIError as exc:
                    st.error(exc.message)

    with tab_up:
        with st.form("register_form"):
            name = st.text_input("Name (optional)")
            email = st.text_input("Email", key="reg_email")
            password = st.text_input("Password", type="password", key="reg_pw")
            if st.form_submit_button("Create account", use_container_width=True):
                try:
                    client().register(email, password, name or None)
                    st.success("Account created. Switch to the Sign in tab.")
                except APIError as exc:
                    st.error(exc.message)

    with tab_tok:
        st.caption(
            "Already have a JWT (e.g. from Swagger at /docs, or Google OAuth)? Paste it here."
        )
        with st.form("token_form"):
            tok = st.text_input("Access token", type="password")
            if st.form_submit_button("Continue", use_container_width=True) and tok.strip():
                st.session_state.token = tok.strip()
                st.session_state.user = client().me() or {"email": "token user"}
                st.rerun()


def require_login() -> None:
    """Call at the top of every page. Stops rendering until signed in."""
    if not st.session_state.get("token"):
        _login_form()
        st.stop()


def sidebar_account() -> None:
    with st.sidebar:
        st.markdown("### 🕸️ MeshAI")
        user = st.session_state.get("user") or {}
        who = user.get("email") or user.get("name") or user.get("username") or "Signed in"
        st.caption(f"👤 {who}")
        if client().health():
            st.caption("🟢 Backend healthy")
        else:
            st.caption("🔴 Backend unreachable")
        if st.button("Sign out", use_container_width=True):
            logout()
        st.divider()


def handle_api_error(exc: APIError) -> None:
    if exc.status == 401:
        st.session_state.token = None
        st.warning(exc.message)
        st.rerun()
    st.error(exc.message)
    if exc.assumed and exc.status in (404, 405):
        st.info(
            "This route was assumed because that backend module isn't in the repo. "
            "Set the correct path with the matching `MESHAI_EP_*` environment variable "
            "(see `frontend/api_client.py`)."
        )
