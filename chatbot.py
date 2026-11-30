import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

messages = [
    {"role": "system", "content": "You are a helpful programming assistant."}
]

print("Chatbot ready! Type 'exit' or 'quit' to stop.\n")

while True:
    user_input = input("You: ").strip()
    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break
    if not user_input:
        continue

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
        temperature=0.7,
        max_tokens=1024
    )

    reply = response.choices[0].message.content
    print(f"\nAI: {reply}\n")
    messages.append({"role": "assistant", "content": reply})
