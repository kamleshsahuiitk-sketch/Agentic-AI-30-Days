from typing import Dict, TypedDict
from langgraph.graph import StateGraph
from IPython.display import Image, display

class AgentState(TypedDict):
    message: str

def greeting_node(state: AgentState) -> AgentState:
    """Simple node that adds a greeting message to the state"""
    state["message"] = "hey " + state["message"] + ", how is your day going bro?"
    return state

graph = StateGraph(AgentState)

graph.add_node("greeter", greeting_node)

graph.set_entry_point("greeter")
graph.set_finish_point("greeter")

app = graph.compile()

try:
    display(Image(app.get_graph().draw_mermaid_png()))
except Exception as e:
    print("Could not draw graph:", e)

result = app.invoke({"message": "bob"})
print(result["message"])