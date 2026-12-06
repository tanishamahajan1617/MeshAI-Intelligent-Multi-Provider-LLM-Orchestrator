"""Manage per-provider API keys (stored encrypted by the backend)."""

from __future__ import annotations

import streamlit as st

from api_client import PROVIDERS, APIError
from common import (
    PROVIDER_ICONS,
    client,
    handle_api_error,
    require_login,
    setup_page,
    sidebar_account,
)

setup_page("MeshAI · API Keys", "🔑")
require_login()
sidebar_account()

st.markdown(
    '<div class="mesh-hero"><h1>API Keys</h1>'
    "<p>Add a key for each provider you want MeshAI to route between. "
    "Keys are encrypted by the backend and never shown again.</p></div>",
    unsafe_allow_html=True,
)

st.subheader("Add a key")
with st.form("add_key", clear_on_submit=True):
    provider = st.selectbox(
        "Provider", PROVIDERS, format_func=lambda p: f"{PROVIDER_ICONS.get(p, '⚪')} {p}"
    )
    api_key = st.text_input("API key", type="password")
    label = st.text_input("Label (optional)", placeholder="e.g. personal, work")
    if st.form_submit_button("Save key", type="primary"):
        if not api_key.strip():
            st.warning("Enter an API key first.")
        else:
            try:
                client().add_api_key(provider, api_key.strip(), label.strip() or None)
                st.success(f"Saved {provider} key.")
            except APIError as exc:
                handle_api_error(exc)

st.divider()
st.subheader("Your keys")
try:
    keys = client().list_api_keys()
except APIError as exc:
    handle_api_error(exc)
    st.stop()

if not keys:
    st.caption("No keys yet. Add at least one above to start chatting.")

for k in keys:
    key_id = str(k.get("id", ""))
    prov = str(k.get("provider", "?"))
    active = k.get("is_active", True)
    cols = st.columns([4, 2, 1, 1])
    status = "" if active else "  ·  _inactive_"
    cols[0].markdown(
        f"{PROVIDER_ICONS.get(prov, '⚪')} **{prov}**{status}  \n{k.get('label') or ''}"
    )
    cols[1].caption(str(k.get("created_at", ""))[:19].replace("T", " "))
    if key_id:
        if cols[2].button(
            "⏸️" if active else "▶️",
            key=f"tog_{key_id}",
            help="Deactivate this key" if active else "Activate this key",
        ):
            try:
                client().set_api_key_active(key_id, not active)
                st.rerun()
            except APIError as exc:
                handle_api_error(exc)
        if cols[3].button("🗑️", key=f"del_{key_id}", help="Delete this key"):
            try:
                client().delete_api_key(key_id)
                st.rerun()
            except APIError as exc:
                handle_api_error(exc)
