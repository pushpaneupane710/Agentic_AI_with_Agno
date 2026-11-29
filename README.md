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

```

## 3. How the Agno Orchestration Loop Works:

**1. Schema Injection:** When agent.print_response(...) runs, Agno translates YFinanceTools and DuckDuckGoTools into structured JSON tool definitions and sends them with the user prompt to Groq.

**2. Intent Evaluation & Routing:** The model (openai/gpt-oss-120b) never executes Python directly. It acts purely as a reasoning engine—evaluating the prompt and deciding whether to answer from memory or emit a structured tool-call request (e.g., calling Yahoo Finance for ticker AAPL).

**3. Local Execution:** Agno intercepts the model's tool-call payload, runs the corresponding Python function locally on the host machine, and captures the live API response.

**4. Response Synthesis:** Agno feeds the live tool output back into the model's context window, allowing the LLM to format and stream the final Markdown answer to the terminal.



## 4. Tech Stack & Engineering Choices

| **Component** | **Technology** | **Role in Architecture** |
|---|---|---|
| **Agent Framework** | [Agno](https://github.com/agno-agi/agno) | Manages the agent lifecycle, JSON tool-schema generation, and tool-call execution loop. |
| **LLM Inference** | [Groq](https://groq.com/) (`openai/gpt-oss-120b`) | High-speed reasoning engine responsible for autonomous tool selection and Markdown synthesis. |
| **Financial Data Tool** | `YFinanceTools` | Fetches real-time stock quotes, market metrics, and company fundamentals. |
| **Web Search Tool** | `DuckDuckGoTools` | Retrieves live web search results for general, real-time, and non-financial queries. |
| **Package & Environment Manager** | `uv` & `python-dotenv` | Ensures fast, deterministic dependency resolution and secure isolation of API keys. |



## 5. Evolution of the Agent (Iterative Design)

This codebase reflects a three-stage progression in building reliable tool-using agents:

1. **Stage 1 — General Search (`tools=[DuckDuckGoTools()]`):** Answered general knowledge and web queries (e.g., *"What is the capital of Denmark?"* → **Copenhagen**), but lacked structured financial market precision.

2. **Stage 2 — Domain-Specific Tooling (`tools=[YFinanceTools()]`):** Enabled live retrieval of Apple (`AAPL`) stock quotes directly in the terminal.

3. **Stage 3 — Autonomous Multi-Tool Routing (`tools=[YFinanceTools(), DuckDuckGoTools()]`):** Combined both tools into a single agent, allowing the LLM to autonomously switch tools based on prompt intent without manual `if/else` routing logic.


## 6. Project structure

```text
Agentic_AI_with_Agno/
├── main.py            # Core Agno agent definition and multi-tool setup
├── pyproject.toml     # Project metadata and dependencies managed by uv
├── uv.lock            # Deterministic lockfile for reproducible builds
├── .env               # Local API credentials (excluded from Git)
├── .gitignore         # Prevents .env and .venv from being committed
└── README.md          # Project documentation
```

## 7. Setup & Installation

### Prerequisites

- Python 3.10+
- [`uv`](https://docs.astral.sh/uv/) installed:
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```
- A valid [Groq API Key](https://console.groq.com/)

Step 1: Clone the Repository

`git clone https://github.com/pushpaneupane710/Agentic_AI_with_Agno.git`

`cd Agentic_AI_with_Agno`

Step 2: Install Dependencies

`uv sync`

Step 3: Configure Environment Variables
Create a .env file in the root directory and add your API key:

`GROQ_API_KEY="your_groq_api_key_here" `

Step 4: Run the Agent

`uv run main.py`
















