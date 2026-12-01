# Agentic AI — 30 Days

A collection of Python scripts built with the Groq API (`openai/gpt-oss-120b` / `openai/gpt-oss-20b`).

## Projects

### 1. Groq CLI Chatbot
A multi-turn command-line chatbot built with Python and the Groq API.

### 2. Structured Data Extraction (`extract.py`)
Extracts structured JSON data from raw text using the official Groq SDK (`json_schema` response format), validates it with Pydantic, and saves the output to `profile.json`.

## Setup

1. Install dependencies:
   ```bash
   pip install groq pydantic python-dotenv
