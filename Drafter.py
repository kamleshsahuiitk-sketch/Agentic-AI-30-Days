import os
from typing import Annotated, Sequence, TypedDict
from dotenv import load_dotenv
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langgraph.graph import END, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode

load_dotenv()

document_content = ""


class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]


@tool
def update_document(content: str) -> str:
    """This tool updates the document content with the provided content."""
    global document_content
    document_content = content
    return f"Document has been updated. The new updated document is:\n{document_content}"


@tool
def save_document(filename: str) -> str:
    """This tool saves the text file document and also name it while saving.

    Args:
        filename: The name of the text file to save the document as.
    """
    if not filename.endswith(".txt"):
        filename += ".txt"

    global document_content
    with open(filename, "w", encoding="utf-8") as f:
        f.write(document_content)
    return f"Document has been saved as {filename}"


tools = [update_document, save_document]

client = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
).bind_tools(tools)


def our_agent(state: AgentState) -> AgentState:
    system_prompt = SystemMessage(
        content=f"""You are Drafter, a helpful writing assistant. You are going to help the user update and modify documents.

- If the user wants to update or modify content, use the 'update_document' tool with the complete updated content.
- If the user wants to save and finish, you need to use the 'save_document' tool.
- Make sure to always show the current document state after modifications.

The current document content is:
{document_content}"""
    )

    if not state["messages"]:
        user_message = HumanMessage(
            content="I am ready to help you update the document. What would you like to create?"
        )
    else:
        user_input = input("\nWhat would you like to do with the document? (type 'exit' to quit): ").strip()
        print(f"User: {user_input}")
        if user_input.lower() in {"exit", "quit"}:
            return {"messages": [HumanMessage(content=user_input)]}
        user_message = HumanMessage(content=user_input)

    all_messages = [system_prompt] + list(state["messages"]) + [user_message]
    response = client.invoke(all_messages)

    print(f"\n🤖 AI: {response.content}")
    if getattr(response, "tool_calls", None):
        print(f"🔧 USING TOOLS: {[tc['name'] for tc in response.tool_calls]}")

    return {"messages": [user_message, response]}


def should_continue(state: AgentState) -> str:
    """Keep looping back to our_agent unless the user exits or saves and finishes."""
    messages = state["messages"]
    if not messages:
        return "continue"

    last_message = messages[-1]
    if isinstance(last_message, HumanMessage) and last_message.content.strip().lower() in {"exit", "quit"}:
        return "end"

    if isinstance(last_message, ToolMessage) and "has been saved as" in last_message.content:
        return "end"

    return "continue"


def print_messages(messages):
    """Function I made to print the messages in a more readable format."""
    if not messages:
        return

    for message in messages[-3:]:
        if isinstance(message, ToolMessage):
            print(f"\n🛠️ TOOL RESULT: {message.content}")


graph = StateGraph(AgentState)

graph.add_node("our_agent", our_agent)
graph.add_node("tools", ToolNode(tools=tools))

graph.set_entry_point("our_agent")
graph.add_edge("our_agent", "tools")
graph.add_conditional_edges(
    "tools",
    should_continue,
    {
        "continue": "our_agent",
        "end": END,
    },
)

app = graph.compile()


def run_document_agent():
    print("\n ===== DRAFTER =====")

    state = {"messages": []}

    for step in app.stream(state, stream_mode="values"):
        if "messages" in step:
            print_messages(step["messages"])

    print("\n ===== DRAFTER FINISHED =====")


if __name__ == "__main__":
    run_document_agent()