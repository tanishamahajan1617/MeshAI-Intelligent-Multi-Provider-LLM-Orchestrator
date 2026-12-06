"""Browse past conversations and resume one in the chat page."""

from __future__ import annotations

import streamlit as st

from api_client import APIError
from common import (
    PROVIDER_ICONS,
    badge,
    client,
    handle_api_error,
    require_login,
    setup_page,
    sidebar_account,
)

setup_page("MeshAI · History", "🕘")
require_login()
sidebar_account()

st.markdown(
    '<div class="mesh-hero"><h1>History</h1>'
    "<p>Conversations are stored by the Persistence Agent.</p></div>",
    unsafe_allow_html=True,
)

try:
    conversations = client().list_conversations()
except APIError as exc:
    handle_api_error(exc)
    st.stop()

if not conversations:
    st.caption("No conversations yet.")
    st.stop()


def _title(c: dict) -> str:
    when = str(c.get("updated_at") or c.get("created_at") or "")[:16].replace("T", " ")
    return f"{c.get('title') or 'Untitled'}  ·  {when}"


choice = st.selectbox(
    "Conversation", conversations, format_func=_title, index=0
)
conv_id = str(choice["id"])

try:
    messages = client().get_messages(conv_id)
except APIError as exc:
    handle_api_error(exc)
    st.stop()

for m in messages:
    role = m.get("role", "assistant")
    with st.chat_message("user" if role == "user" else "assistant"):
        st.markdown(m.get("content", ""))
        if role != "user" and m.get("provider"):
            icon = PROVIDER_ICONS.get(m["provider"], "⚪")
            st.markdown(
                badge(f"{icon} {m['provider']}") + badge(str(m.get("model", ""))),
                unsafe_allow_html=True,
            )

if st.button("Continue this conversation", type="primary"):
    st.session_state.conversation_id = conv_id
    st.session_state.messages = [
        {
            "role": "user" if m.get("role") == "user" else "assistant",
            "content": m.get("content", ""),
            "provider": m.get("provider"),
            "model": m.get("model"),
            "latency_s": None,
        }
        for m in messages
    ]
    st.switch_page("app.py")
