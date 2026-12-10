# Agentic AI – 30 Days

A collection of Python scripts built with the Groq API (`openai/gpt-oss-120b` / `openai/gpt-oss-20b`) and LangGraph as part of a 30-day Agentic AI learning sprint.

## Projects

* **Day 1 – Groq CLI Chatbot (`chatbot.py`):** A multi-turn command-line chatbot built with Python and the Groq API.
* **Day 2 – Structured Data Extraction (`extract.py`):** Extracts structured JSON data from raw text using the Groq SDK (`json_schema` response format), validates it with Pydantic, and saves the output to `profile.json`.
* **Day 3 – Tool Calling (`tool_calling.py`):** Demonstrates function/tool calling in Python—defining tools, dispatching tool calls from the model, and feeding tool outputs back into the conversation.
* **Day 4 – Order Assistant (`order_status.py`):** An interactive CLI assistant that checks order status and handles order cancellations using tool calling over mock order data.
* **Day 5 – FastAPI CRUD & Order Management Agent (`FASTAPI.py`, `fastapi_with_pydantic.py`, `signup.py`, `get_order_update_chatbot.py`):** Built REST endpoints (`GET`, `POST`, `PUT`, `DELETE`) with FastAPI and Pydantic v2 validation, and wired full order CRUD tool calling into an interactive assistant.
* **Day 6 – LangGraph Fundamentals & Stateful Agents (`langgraph1.py`, `langgraph2.py`, `langgraph3.py`, `langgraph4_loop.py`, `langgraph5.py`, `AIAgent0.py`, `AIAgent1.py`):** Built stateful workflows in LangGraph covering `TypedDict` state management, multi-input nodes, sequential chains, conditional routing, cyclical loops (high/low number-guessing agent), and Groq-powered LangGraph chat agents.
* **Day 7 – ReAct Agent, SQLite Persistence & Employee DB (`ReAct.py`, `SQLite.py`, `employee.py`, `employee.db`):** Implemented reasoning-and-acting (`ReAct`) loops, persistent memory/checkpointing with SQLite, and database-backed employee workflows.
* **Day 8 – RAG Agent & Drafter (`RAG_Agent.py`, `Drafter.py`):** Built retrieval-augmented generation (`RAG`) and drafting workflows for grounded responses and content creation.
* **Day 9 – Rest / Buffer Day:** Took a break with no new sprint entries.
* **Day 10 – Databases & SQL (`database.db`, `orders.sql`, `sqlnotes.sql`):** Practiced database concepts, SQL queries, and local database storage (`database.db`).
* **Day 11 – Chatbot & Agent Integration (`flagship.py`, `robot.png`, `user.png`, and updates to `Drafter.py`):** Integrated database persistence/workflows into the chatbot/flagship agent along with supporting assets and drafting updates.
* **Day 12 – React Foundations & Practice Scripts (`REACT/p.html`, `REACT/p.jsx`, `p.py`, `practice.py`):** Started learning React (`p.html`, `p.jsx`) alongside additional Python practice experiments (`p.py`, `practice.py`).
* **Day 13 – Extended React Learning & Repo Sync (`README.md`):** Continued diving deeper into React concepts due to its scope and synced sprint progress and documentation to GitHub.

> Also in workspace: `chroma_pyqs/` and `temp/` (local vector/temporary directories).

## Setup

1. Install dependencies:

```bash
pip install groq openai fastapi uvicorn pydantic python-dotenv langgraph langchain-groq langchain-core
