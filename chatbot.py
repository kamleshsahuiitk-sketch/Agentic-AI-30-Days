import base64
import os
import cv2
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)

messages=[{"role":"system","content":"you are a friendly chatbot who solves querry and talk nicely"}]

while True:
    user_input=input("You: ")

    if user_input.lower() in ("exit","quit"):
        break

    messages.append({"role":"user","content":user_input})


    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
        temperature=0.1,
        max_tokens=200,
    )

    reply=response.choices[0].message.content
    print(f"bot: {reply}\n")
    messages.append({"role":"assistant","content":reply})