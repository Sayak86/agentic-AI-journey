import os
from datetime import datetime

from langgraph.graph import START, END, StateGraph, MessagesState
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_openai import ChatOpenAI, tools

def  multiply(a: int, b: int) -> int:
    """Multiply a and b.

    Args:
        a: first int
        b: second int
    """
    return a * b
llm = ChatOpenAI(model="gpt-4o")
llm_with_tools = llm.bind_tools(
    [multiply]
)

# Save the diagram
def save_graph_diagram(graph):
    png_data = graph.get_graph().draw_mermaid_png()
    file_name = __name__ + "_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"
    output_dir = "../images"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, file_name)
    with open(output_path, "wb") as f:
        f.write(png_data)
    print(f"Saved graph diagram to {output_path}")

    # Also print ASCII
    print(graph.get_graph().draw_ascii())

# Node
def tool_calling_llm(state: MessagesState):
    return {"messages": [llm_with_tools.invoke(state["messages"])]}

# build a graph with a tool node
builder = StateGraph(MessagesState)
builder.add_node("tool_calling_llm", tool_calling_llm)
builder.add_node("tool_node", ToolNode([multiply])) # this node Must be named as tools  

builder.add_edge(START, "tool_calling_llm")
builder.add_conditional_edges("tool_calling_llm", 
            # If the last message has tool calls, go to the tool node
            # if the last message does not have tool calls, go to the end
                            tools_condition,{"tools": "tool_node", END: END})


# Reason back to LLM and continue the loop
builder.add_edge("tool_node", "tool_calling_llm")

graph = builder.compile()




if __name__ == "__main__":
    # Save the graph diagram when the script is run directly
    save_graph_diagram(graph)
    print("Chat started! Type 'quit' to exit.\n")
    while True:
        user_input = input("User: ")
        if user_input.lower() == "quit":
            print("Exiting...")
            break
        response = graph.invoke({"messages": [{"role": "user", "content": user_input}]})
        for msg in response["messages"]:
            msg_type = msg.__class__.__name__
            msg.pretty_print()
            """
            if hasattr(msg, 'tool_calls') and msg.tool_calls:
                print(f"🤖 {msg_type}: [Calling tool] {msg.tool_calls}")
            elif msg_type == "ToolMessage":
                print(f"🔧 {msg_type} ({msg.name}): {msg.content}")
            else:
                print(f"{msg_type}: {msg.content}")
            """
