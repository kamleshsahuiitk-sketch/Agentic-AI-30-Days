import math
import os
from typing import List, TypedDict
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", api_key=os.getenv("GROQ_API_KEY"))


class MultiAgentState(TypedDict):
    values: List[int]
    name: str
    operation: str
    result: str


def process_values(state: MultiAgentState) -> MultiAgentState:
    """This function handles multiple different inputs"""
    print("Input state:", state)
    if state["operation"] == "*":
        state["result"] = (
            f"Hi there {state['name']}! Your product = {math.prod(state['values'])}"
        )
    elif state["operation"] == "+":
        state["result"] = (
            f"Hi there {state['name']}! Your sum = {sum(state['values'])}"
        )

    print("Output state:", state)
    return state


graph = StateGraph(MultiAgentState)

graph.add_node("processor", process_values)
graph.set_entry_point("processor")
graph.set_finish_point("processor")

app = graph.compile()

answers = app.invoke({"values": [1, 2, 3, 4], "name": "Steve", "operation": "*"})
print(answers["result"])