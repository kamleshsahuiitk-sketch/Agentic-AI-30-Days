import os
import random
from typing import TypedDict
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.graph import END, START, StateGraph

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", api_key=os.getenv("GROQ_API_KEY"))


class AgentState(TypedDict):
    playername: str
    attempts: int
    guess: int
    value: int
    message: str
    lower_bound: int
    upper_bound: int


def greeting_node(state: AgentState) -> AgentState:
    """Simple node that adds a greeting message to the state"""
    state["message"] = f"hey {state['playername']}, start guessing!"
    print(state["message"])
    state["attempts"] = 0
    return state


def random_number_node(state: AgentState) -> AgentState:
    """simple node that generates random number"""
    if state["message"] == "higher":
        state["lower_bound"] = state["guess"] + 1
    elif state["message"] == "lower":
        state["upper_bound"] = state["guess"] - 1

    low = min(state["lower_bound"], state["upper_bound"])
    high = max(state["lower_bound"], state["upper_bound"])
    state["guess"] = random.randint(low, high)
    print(state)
    state["attempts"] += 1
    return state


def check(state: AgentState) -> AgentState:
    """simple node that check the guess and return higher or lower"""
    if state["guess"] < state["value"]:
        state["message"] = "higher"
    elif state["guess"] > state["value"]:
        state["message"] = "lower"
    else:
        state["message"] = "correct"
        return state

    if state["attempts"] >= 3:
        state["message"] = "game over"
    return state


graph = StateGraph(AgentState)

graph.add_node("greeter", greeting_node)
graph.add_node("random_number", random_number_node)
graph.add_node("check", check)

graph.add_edge(START, "greeter")
graph.add_edge("greeter", "random_number")
graph.add_edge("random_number", "check")

graph.add_conditional_edges(
    "check",
    lambda state: state["message"],
    {
        "higher": "random_number",
        "lower": "random_number",
        "correct": END,
        "game over": END,
    },
)

app = graph.compile()

result = app.invoke(
    {
        "playername": "Charlie",
        "attempts": 0,
        "guess": 0,
        "value": 7,
        "message": "",
        "lower_bound": 1,
        "upper_bound": 10,
    }
)
print(result)