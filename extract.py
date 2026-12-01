import json
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from pydantic import BaseModel

load_dotenv()

os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
llm = ChatGroq(model="openai/gpt-oss-120b")

text = "Felix is a 25-year-old software engineer who builds AI systems."


from pydantic import BaseModel

class info(BaseModel):
    name: str
    age: int
    occupation: str

llm_info = llm.with_structured_output(info)

result= llm_info.invoke(f"extract structured output from the text according to schema. text: {text}")


import json

# Change data from a string to a dictionary
data = result.model_dump()

with open("profile.json", "w") as f:
  json.dump(data, f)

with open("profile.json", "r") as f:
  result = json.load(f)

print(result["name"])