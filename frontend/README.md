# MeshAI Frontend (Streamlit)

## Run

```bash
# 1. start the backend (from the repo root)
uvicorn app.main:app --reload            # http://localhost:8000

# 2. start the UI
cd frontend
pip install -r requirements.txt
streamlit run app.py                     # http://localhost:8501
```

Point the UI at a different backend with `MESHAI_API_URL=http://host:port` or in the
"Backend connection" panel on the sign-in screen.

## Pages

| Page | What it does |
|------|--------------|
| Chat (`app.py`) | Sign in, chat, see which provider and model MeshAI picked per reply, session routing log |
| API Keys | Add, list and delete per-provider keys (openai, google, anthropic, groq) |
| History | Browse saved conversations and resume one |

## Endpoints: what is confirmed and what is assumed

Confirmed from the repo: `GET /health` and `POST /api/v1/chat/`.

The `auth`, `identity`, `provider_management` and `conversation` modules are listed in
the repo's `.gitignore`, so their routes could not be read. These are **assumed** and live in
one place, `api_client.py` (`ENDPOINTS`). Override any with an environment variable:

| Purpose | Assumed route | Env var |
|---------|---------------|---------|
| Login (returns `access_token`) | `POST /api/v1/auth/login` | `MESHAI_EP_LOGIN` |
| Register | `POST /api/v1/auth/register` | `MESHAI_EP_REGISTER` |
| Current user | `GET /api/v1/users/me` | `MESHAI_EP_ME` |
| API keys (`GET`, `POST`, `DELETE /{id}`) | `/api/v1/api-keys` | `MESHAI_EP_API_KEYS` |
| Conversations (`GET`, `GET /{id}/messages`) | `/api/v1/conversations` | `MESHAI_EP_CONVERSATIONS` |

Chat works regardless: on the sign-in screen use the **Use token** tab to paste a JWT.

Also remove `frontend/` from the repo's `.gitignore` so this folder gets committed.
