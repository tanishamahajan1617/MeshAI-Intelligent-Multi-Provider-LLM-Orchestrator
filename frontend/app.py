"""MeshAI chat: the main page. Run with:  streamlit run app.py"""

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

setup_page("MeshAI · Chat")
require_login()
sidebar_account()

# ------------------------------------------------------------------ sidebar
with st.sidebar:
    if st.button("➕ New chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.conversation_id = None
        st.rerun()

    with st.expander("Generation settings"):
        use_temp = st.checkbox("Override temperature", value=False)
        temperature = st.slider("Temperature", 0.0, 2.0, 0.7, 0.05, disabled=not use_temp)
        use_max = st.checkbox("Limit max tokens", value=False)
        max_tokens = st.number_input(
            "Max tokens", min_value=16, max_value=32768, value=1024, step=64, disabled=not use_max
        )

    log = st.session_state.routing_log
    with st.expander(f"Routing log ({len(log)})", expanded=bool(log)):
        if not log:
            st.caption("Each reply shows which provider and model MeshAI picked.")
        else:
            counts: dict[str, int] = {}
            for entry in log:
                key = f"{entry['provider']} / {entry['model']}"
                counts[key] = counts.get(key, 0) + 1
            for key, n in sorted(counts.items(), key=lambda kv: -kv[1]):
                st.write(f"{PROVIDER_ICONS.get(key.split(' / ')[0], '⚪')} `{key}` × {n}")
            avg = sum(e["latency_s"] for e in log) / len(log)
            st.caption(f"Average latency: {avg:.1f}s")

# --------------------------------------------------------------------- body
st.markdown(
    '<div class="mesh-hero"><h1>Chat</h1>'
    "<p>MeshAI picks the smallest capable model for each message.</p></div>",
    unsafe_allow_html=True,
)


def render_message(msg: dict) -> None:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant" and msg.get("provider"):
            icon = PROVIDER_ICONS.get(msg["provider"], "⚪")
            line = badge(f"{icon} {msg['provider']}") + badge(msg["model"])
            if msg.get("latency_s") is not None:
                line += badge(f"{msg['latency_s']:.1f}s", muted=True)
            st.markdown(line, unsafe_allow_html=True)


if not st.session_state.messages:
    st.info(
        "Ask anything. Simple questions get routed to small, fast models; "
        "harder ones go to stronger models. You'll need at least one provider API key "
        "saved on the **API Keys** page."
    )

for m in st.session_state.messages:
    render_message(m)

prompt = st.chat_input("Message MeshAI…")
if prompt:
    user_msg = {"role": "user", "content": prompt}
    st.session_state.messages.append(user_msg)
    render_message(user_msg)

    with st.chat_message("assistant"):
        with st.spinner("Routing to the best model…"):
            try:
                result = client().chat(
                    message=prompt,
                    conversation_id=st.session_state.conversation_id,
                    temperature=temperature if use_temp else None,
                    max_tokens=int(max_tokens) if use_max else None,
                )
            except APIError as exc:
                # Roll back so the failed prompt isn't left dangling in history.
                st.session_state.messages.pop()
                handle_api_error(exc)
                st.stop()

    st.session_state.conversation_id = result.conversation_id
    assistant_msg = {
        "role": "assistant",
        "content": result.content,
        "provider": result.provider,
        "model": result.model,
        "latency_s": result.latency_s,
    }
    st.session_state.messages.append(assistant_msg)
    st.session_state.routing_log.append(
        {"provider": result.provider, "model": result.model, "latency_s": result.latency_s}
    )
    st.rerun()
