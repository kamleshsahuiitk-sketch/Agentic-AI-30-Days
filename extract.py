import json
import os
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

text = "Felix is a 25-year-old software engineer who builds AI systems."


class info(BaseModel):
    name: str
    age: int
    occupation: str


completion = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "user", "content": f"extract structured output from the text according to schema. text: {text}"}
    ],
    response_format={
        "type": "json_schema",
        "json_schema": {
            "name": "info",
            "schema": info.model_json_schema(),
        },
    },
)

result = info.model_validate_json(completion.choices[0].message.content)

data = result.model_dump()

with open("profile.json", "w") as f:
  json.dump(data, f)

with open("profile.json", "r") as f:
  result = json.load(f)

print(result["name"])