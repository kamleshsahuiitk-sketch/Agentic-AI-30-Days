
import os
import json
from groq import Groq
from openai import OpenAI
from datetime import datetime
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

tool = [
    {
        "type": "function",
        "function": {
            "name": "get_date_time",
            "description": "get current date and time",
            "parameters": {
                "type": "object",
                "properties": {},
            },
        },
        "strict":True,
    }
]

def get_date_time():
  return datetime.now().strftime("%A %D %B %Y, %H:%M")

def main() -> None:
  message=[{"role":"user","content":"what is the current time?"}]

  response=client.chat.completions.create(
      model="openai/gpt-oss-120b",
      messages=message,
      tools=tool,
  )
  print(response.choices[0].message)
  assistant_msg = response.choices[0].message
  message.append(assistant_msg)

  tool_calls = response.choices[0].message.tool_calls

  if assistant_msg.tool_calls:
    for item in tool_calls:
        if item.function.name == "get_date_time":
          print("tool_call", item.function.name, item.function.arguments)
          message.append({
                  "role": "tool",
                  "tool_call_id": item.id,
                  "content": get_date_time(),
                }
            )
          response=client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=message,
          )
          print(response.choices[0].message.content)
  
    
if __name__ == "__main__":
  main()