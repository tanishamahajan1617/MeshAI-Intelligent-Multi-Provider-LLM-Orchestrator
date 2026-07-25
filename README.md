# 🚀 MeshAI

> **An Intelligent Multi-Provider LLM Orchestrator built with FastAPI and LangGraph to eliminate model overkill through capability-aware routing.**

---

# The Problem

Modern AI applications typically route every request to the same powerful Large Language Model regardless of task complexity.

For example, the following requests are often executed using the same flagship model:

- Translate "Hello" to French.
- Summarize an email.
- Explain Python decorators.
- Design a distributed event-driven microservice architecture.

Although this approach produces correct results, it introduces a major engineering problem:

## Model Overkill

Using the most capable model for every request results in:

- Higher operational cost
- Increased response latency
- Faster exhaustion of API quotas
- Inefficient utilization of premium reasoning models

Simple tasks do not require flagship models.

Complex tasks do.

The challenge is determining **which model is actually required** before execution.

---

# Solution

MeshAI solves this problem by introducing an intelligent orchestration layer between users and LLM providers.

Instead of asking:

> **"Which provider should execute this request?"**

MeshAI first asks:

> **"What is the minimum capability required to solve this task correctly?"**

Only after estimating the required capability does the system select the most appropriate provider and model.

The objective is **not to always choose the most powerful model**, but rather **the smallest capable model** that can produce a high-quality response.

This approach minimizes cost and latency while preserving premium models for problems that genuinely require advanced reasoning.

---

# How MeshAI Works

```
User Request
      │
      ▼
FastAPI Gateway
      │
      ▼
LangGraph Multi-Agent Workflow
      │
      ▼
Capability-Aware Routing
      │
      ▼
Selected Provider
      │
      ▼
LLM Response
```

---

# Multi-Agent Architecture

MeshAI is implemented as a **LangGraph-based Multi-Agent System**.

Instead of placing all decision-making inside one controller, the workflow is divided into specialized agents where each agent owns a single responsibility.
```mermaid
flowchart TD

    START([START])

    Intent["🧠 Intent Agent"]
    Capability["🔍 Capability Agent"]
    Provider["🎯 Provider Selection Agent"]
    Execution["⚡ Execution Agent"]
    Persistence["💾 Persistence Agent"]
    Fallback["🔄 Fallback Agent"]

    END([END])

    START --> Intent
    Intent --> Capability
    Capability --> Provider
    Provider --> Execution

    Execution -->|Success| Persistence
    Execution -->|Failure| Fallback

    Fallback -->|Retry with Another Provider| Provider

    Persistence --> END

    classDef startEnd fill:#90EE90,stroke:#2E8B57,color:#000,stroke-width:2px;
    classDef agent fill:#E3F2FD,stroke:#1E88E5,color:#000,stroke-width:2px;
    classDef fallback fill:#FFE0B2,stroke:#FB8C00,color:#000,stroke-width:2px;

    class START,END startEnd;
    class Intent,Capability,Provider,Execution,Persistence agent;
    class Fallback fallback;
```

---

# Agent Responsibilities

## 🧠 Intent Agent

The Intent Agent is responsible for understanding the user's request.

Responsibilities:

- Analyze user prompts
- Identify task intent
- Extract execution requirements
- Produce structured information for downstream agents

---

## 🔍 Capability Agent

The Capability Agent determines what resources are available to execute the request.

Responsibilities:

- Discover configured providers
- Discover available models
- Validate available API keys
- Generate candidate execution models

This agent answers:

> **"What can the system use?"**

---

## 📚 Model Registry

MeshAI maintains a Model Registry containing metadata about supported models.

Each entry stores information such as:

- Provider
- Model name
- Capability tier
- Supported features

Example:

| Model | Tier |
|--------|------|
| GPT-4.1 | Large |
| Gemini Flash | Small |
| DeepSeek R1 | Medium |
| Llama 3 8B | Small |

The registry allows routing decisions to be based on model capabilities instead of hardcoded model names.

---

## 🎯 Provider Selection Agent

This is the decision-making component of MeshAI.

It receives:

- User requirements
- Candidate models
- Capability information
- User configuration

and selects the most appropriate provider and model.

This routing strategy is isolated from execution, allowing it to evolve independently.

---

## 🔑 Multi-Provider API Key Management

MeshAI supports multiple providers per user.

Example:

- OpenAI
- Gemini
- Groq
- OpenRouter

Each provider can have its own encrypted API key.

This enables flexible routing without requiring users to manually switch providers.

---

## ⚡ Execution Agent

The Execution Agent performs the actual interaction with the selected provider.

Responsibilities:

- Retrieve encrypted API key
- Decrypt credentials securely
- Initialize provider client
- Execute the request
- Receive the response

Only this agent communicates with external LLM providers.

---

## 💾 Persistence Agent

After execution, the Persistence Agent stores:

- User message
- Assistant response
- Selected provider
- Selected model
- Conversation metadata

This enables conversation history and future analytics.

---

# Why LangGraph?

MeshAI uses LangGraph to orchestrate agent execution.

Each agent is represented as an independent graph node.

LangGraph manages:

- Workflow execution
- Shared graph state
- State transitions
- Agent orchestration

This architecture keeps business logic modular and easy to extend.

---

# Software Architecture

MeshAI follows Clean Architecture principles.

```
API Layer
      │
      ▼
Service Layer
      │
      ▼
Repository Layer
      │
      ▼
Database Layer

Graph Layer

Provider Layer
```

This separation improves maintainability, testability, and scalability.

---

# Security

MeshAI includes several security-focused components:

- JWT Authentication
- Password Hashing
- Fernet API Key Encryption
- Dependency Injection
- Repository Isolation

API keys are never stored in plaintext.

---

# Technology Stack

| Category | Technology |
|-----------|------------|
| Language | Python 3.12 |
| Backend | FastAPI |
| AI Workflow | LangGraph |
| LLM Framework | LangChain Core |
| Database | PostgreSQL |
| ORM | SQLAlchemy 2 |
| Validation | Pydantic v2 |
| Authentication | JWT |
| Encryption | Cryptography (Fernet) |
| Migrations | Alembic |

---

# Current Features

- LangGraph Multi-Agent Architecture
- Intelligent Capability-Aware Routing
- Prevention of Model Overkill
- Multi-Provider Support
- Multiple API Keys per User
- Model Registry
- Secure API Key Encryption
- Conversation Persistence
- RESTful FastAPI APIs
- PostgreSQL Integration
- Clean Architecture

---

# Future Roadmap

The architecture has been designed to support additional orchestration agents.

Planned enhancements include:

- Fallback Agent
- Response Quality Evaluation Agent
- Cost Optimization Agent
- Response Caching
- Streaming Responses
- Observability Dashboard
- Distributed Deployment

---

# Installation

```bash
git clone https://github.com/<username>/MeshAI.git

cd MeshAI

python -m venv env

source env/bin/activate
# Windows
env\Scripts\activate

pip install -r requirements.txt

cp .env.example .env

alembic upgrade head

uvicorn app.main:app --reload
```

---

# Vision

MeshAI is more than an API gateway.

It is an intelligent orchestration platform that prevents model overkill by matching task complexity with model capability.

Rather than treating every prompt as equally difficult, MeshAI allocates computational resources intelligently—much like an operating system scheduler allocates CPU resources.

The long-term vision is to build a production-grade orchestration layer capable of selecting the right model, from the right provider, for the right task while optimizing cost, latency, and overall resource utilization.
