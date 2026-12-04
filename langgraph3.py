import os
from typing import List, TypedDict
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", api_key=os.getenv("GROQ_API_KEY"))


class ChainState(TypedDict):
    name: str
    age: int
    skills: List[str]
    final: str


def first_node(state: ChainState) -> ChainState:
    """This is the first node of our sequence"""
    state["final"] = f"Hi {state['name']}!"
    return state


def second_node(state: ChainState) -> ChainState:
    """This is the second node of our sequence"""
    state["final"] = state["final"] + f" You are {state['age']} years old!"
    return state


def third_node(state: ChainState) -> ChainState:
    """This is the third node of our sequence"""
    state["final"] = (
        state["final"] + f" You have the following skills: {state['skills']}"
    )
    return state


graph = StateGraph(ChainState)

graph.add_node("first_node", first_node)
graph.add_node("second_node", second_node)
graph.add_node("third_node", third_node)

graph.set_entry_point("first_node")
graph.add_edge("first_node", "second_node")
graph.add_edge("second_node", "third_node")
graph.set_finish_point("third_node")

app = graph.compile()

result = app.invoke(
    {"name": "Charlie", "age": 20, "skills": ["coding", "dsa", "python"]}
)
print(result)