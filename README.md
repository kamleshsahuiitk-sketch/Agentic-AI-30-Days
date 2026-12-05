# Agentic AI – 30 Days

A collection of Python scripts built with the Groq API (`openai/gpt-oss-120b` / `openai/gpt-oss-20b`) and LangGraph as part of a 30-day Agentic AI learning sprint.

## Projects

* **Day 1 – Groq CLI Chatbot (`chatbot.py`):** A multi-turn command-line chatbot built with Python and the Groq API[cite: 4].
* **Day 2 – Structured Data Extraction (`extract.py`):** Extracts structured JSON data from raw text using the Groq SDK (`json_schema` response format), validates it with Pydantic, and saves the output to `profile.json`[cite: 4].
* **Day 3 – Tool Calling (`tool_calling.py`):** Demonstrates function/tool calling in Python—defining tools, dispatching tool calls from the model, and feeding tool outputs back into the conversation[cite: 4].
* **Day 4 – Order Assistant (`order_status.py`):** An interactive CLI assistant that checks order status and handles order cancellations using tool calling over mock order data[cite: 4].
* **Day 5 – FastAPI CRUD & Order Management Agent (`FASTAPI.py`, `fastapi_with_pydantic.py`, `signup.py`, `get_order_update_chatbot.py`):** Built REST endpoints (`GET`, `POST`, `PUT`, `DELETE`) with FastAPI and Pydantic v2 validation, and wired full order CRUD tool calling into an interactive assistant[cite: 4].
* **Day 6 – LangGraph Fundamentals & Stateful Agents (`langgraph1.py`, `langgraph2.py`, `langgraph3.py`, `langgraph4_loop.py`, `langgraph5.py`, `AIAgent0.py`, `AIAgent1.py`):** Built stateful workflows in LangGraph covering `TypedDict` state management, multi-input nodes, sequential chains, conditional routing, cyclical loops (high/low number-guessing agent), and Groq-powered LangGraph chat agents[cite: 4].
* **Day 7 – ReAct Agent, SQLite Persistence & Employee DB (`ReAct.py`, `SQLite.py`, `employee.py`, `employee.db`):** Implemented reasoning-and-acting (`ReAct`) loops, persistent memory/checkpointing with SQLite, and database-backed employee workflows[cite: 2].
* **Day 8 – RAG Agent & Drafter (`RAG_Agent.py`, `Drafter.py`):** Built retrieval-augmented generation (`RAG`) and drafting workflows for grounded responses and content creation[cite: 2].

## Setup

1. Install dependencies[cite: 4]:

```bash
pip install groq openai fastapi uvicorn pydantic python-dotenv langgraph langchain-groq langchain-core
```[cite: 4]

2. Add your API keys to a `.env` file (ignored via `.gitignore`), then run any script from your virtual environment[cite: 2, 4].
