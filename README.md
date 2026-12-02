# Agentic AI — 30 Days

A collection of Python scripts built with the Groq API (`openai/gpt-oss-120b` / `openai/gpt-oss-20b`) as part of a 30-day Agentic AI learning sprint.

## Projects

1. **Groq CLI Chatbot (`chatbot.py`)**
   A multi-turn command-line chatbot built with Python and the Groq API.

2. **Structured Data Extraction (`extract.py`)**
   Extracts structured JSON data from raw text using the Groq SDK (`json_schema` response format), validates it with Pydantic, and saves the output to `profile.json`.

3. **Tool Calling (`tool_calling.py`)**
   Demonstrates function/tool calling in Python—defining tools, dispatching tool calls from the model, and feeding tool outputs back into the conversation.

4. **Order Assistant (`order_status.py`)**
   An interactive CLI assistant that checks order status and handles order cancellations using tool calling over mock order data.

## Setup

1. Install dependencies:
   ```bash
   pip install groq pydantic python-dotenv
