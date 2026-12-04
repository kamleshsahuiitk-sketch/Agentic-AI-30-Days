import os
from typing import TypedDict
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.graph import END, START, StateGraph

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", api_key=os.getenv("GROQ_API_KEY"))


class AgentState(TypedDict):
    number1: int
    operation1: str
    number2: int
    operation: int
    number3: int
    operation2: str
    number4: int
    finalNumber1: int
    finalnumber2: int


def adder(state: AgentState) -> AgentState:
    """This node adds the 2 numbers"""
    res = state["number1"] + state["number2"]
    if state["operation"] == 1:
        state["finalNumber1"] = res
    else:
        state["finalnumber2"] = res
    state["operation"] = state["operation"] + 1
    return state


def subtractor(state: AgentState) -> AgentState:
    """This node subtracts the 2 numbers"""
    res = state["number1"] - state["number2"]
    if state["operation"] == 1:
        state["finalNumber1"] = res
    else:
        state["finalnumber2"] = res
    state["operation"] = state["operation"] + 1
    return state


def change_operation(state: AgentState) -> AgentState:
    """This node changes the operation"""
    state["number1"] = state["number3"]
    state["operation1"] = state["operation2"]
    state["number2"] = state["number4"]
    return state


def decide_next_node(state: AgentState) -> str:
    """This node will select the next node of the graph"""
    if state["operation"] == 1:
        if state["operation1"] == "+":
            return "addition_operation"
        elif state["operation1"] == "-":
            return "subtraction_operation"
    elif state["operation"] == 2:
        if state["operation2"] == "+":
            return "addition_operation"
        elif state["operation2"] == "-":
            return "subtraction_operation"
    raise ValueError(f"Unsupported operation: {state['operation']}")


def decide_after_change(state: AgentState) -> str:
    """Route back for step 2 or end after both steps run"""
    if state["operation"] == 2:
        return "router"
    return "end"


graph = StateGraph(AgentState)

graph.add_node("router", lambda state: state)
graph.add_node("add_node", adder)
graph.add_node("subtract_node", subtractor)
graph.add_node("change_operation", change_operation)

graph.add_edge(START, "router")

graph.add_conditional_edges(
    "router",
    decide_next_node,
    {
        # Edge: Node
        "addition_operation": "add_node",
        "subtraction_operation": "subtract_node",
    },
)

graph.add_edge("add_node", "change_operation")
graph.add_edge("subtract_node", "change_operation")

graph.add_conditional_edges(
    "change_operation",
    decide_after_change,
    {
        "router": "router",
        "end": END,
    },
)

app = graph.compile()

output = app.invoke(
    {
        "number1": 10,
        "operation1": "+",
        "number2": 4,
        "operation": 1,
        "number3": 20,
        "operation2": "-",
        "number4": 5,
    }
)
print(output)