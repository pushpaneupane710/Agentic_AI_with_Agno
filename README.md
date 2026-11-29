# Multi-Tool Agentic AI System with Agno & Groq

A lightweight, autonomous AI agent built using **Python**, the **Agno** framework, and **Groq** (`openai/gpt-oss-120b`). This project demonstrates the **"Brain + Hands"** agentic design pattern—dynamically routing incoming user queries between static LLM reasoning, real-time web search (`DuckDuckGoTools`), and live financial market data (`YFinanceTools`).

---

## 1. Problem Statement & Solution

Standard Large Language Models (LLMs) are constrained by static training cutoffs. When asked a static factual question like *"What is the capital of Denmark?"*, an LLM answers immediately from parametric memory. However, when asked for real-time market data such as *"What is the current price of Apple stock?"*, a standalone model hits a hard limitation.

**Solution:** By decoupling reasoning from execution, this agent equips an LLM (**the Brain**) with modular Python tools (**the Hands**). Rather than hallucinating or refusing live queries, the model inspects available tool schemas, emits structured tool-call requests, and relies on Agno to execute real-world Python functions before synthesizing a clean Markdown response.

---

## 2. System Architecture ("Brain + Hands")

```text
┌───────────────────┐
│    User Prompt    │
└─────────┬─────────┘
          │
          ▼
┌──────────────────────────────────────────────────────────┐
│                 Agno Agent Orchestrator                  │
│  • User prompt                                           │
│  • Intercepts structured tool-call requests from LLM     │
│  • Executes Python functions locally & returns results   │
└─────────┬──────────────────────────────────────┬─────────┘
          │                                      │
          ▼                                      ▼
┌───────────────────────────┐      ┌───────────────────────────┐
│      Brain (Model)        │      │      Hands (Tools)        │
│   Groq Inference Engine   │      │  • YFinanceTools (AAPL)   │
│  (openai/gpt-oss-120b)    │      │  • DuckDuckGoTools (Web)  │
└───────────────────────────┘      └───────────────────────────┘
