---
topic: ReAct Pattern
category: LangGraph
phase: 2
confidence: 🟡
date-learned: 2026-07-13
related: [[ToolNode-and-tools_condition]], [[State-and-Reducers]]
tags: [langgraph, agent-pattern, tool-calling]
---

# ReAct Pattern

## 🎯 What It Is (my words)

ReAct stands for reasoning and action loop. In this pattern, the agent once get a task then first reasons about the action to be taken. The LLM is given tool schema and based on the context and the user query, LLM decides whether to emit a tool call or produce the final action's and then find the right tool to actionize. Once the action is performed the result is added in to the conversation list and the entire conversation history is feed to LLM for further reasoning. With this we create a loop of action and reasoning until the LLM decides the loop needs to break as the output is rightly served or a custom break condition needs to be implemented.


## 🤔 Why It Exists (problem it solves)

Why not the LLM gives the answer directly - because LLM does not have access to real world tools like - query a database, hit an API...They can generate text only. ReAct helps us to bridge the gap - it reasons about what it needs -> perform tool -> LLM reasons about the result


## 🔑 Mental Model (one line)
Reasons before action AND reasons after action

## 🏗️ Architecture
```mermaid
graph LR
    START --> LLM
    LLM -->|tool_calls?| Tools
    LLM -->|done| END
    Tools --> LLM
```

## 💻 Minimal Code
See: [[code/01-tool-calling-agent.py]]

Key snippet:
```python
# Node

def tool_calling_llm(state: MessagesState):

    return {"messages": [llm_with_tools.invoke(state["messages"])]}
 

# build a graph with a tool node

builder = StateGraph(MessagesState)

builder.add_node("tool_calling_llm", tool_calling_llm)

builder.add_node("tool_node", ToolNode([multiply])) # this node Must be named as tools  

  

builder.add_edge(START, "tool_calling_llm")

builder.add_conditional_edges("tool_calling_llm", tools_condition,{"tools": "tool_node", END: END})

builder.add_edge("tool_node", "tool_calling_llm")

# If the last message has tool calls, go to the tool node

# if the last message does not have tool calls, go to the end

graph = builder.compile()
```

## 🔄 Flow (what actually happens at runtime)

** User asks Product of (4×68) × (3×34) **

1. The request is feed to the workflow, and the first node that receives is tool_calling_llm.
2. The LLM reasons the request, discovers the tools and generates  AIMessage: [Calling tool] [{'name': 'multiply', 'args': {'a': 4, 'b': 68}, 'id': 'call_AAxw5NXPr0rIbGD5Md07aVx0', 'type': 'tool_call'}, {'name': 'multiply', 'args': {'a': 3, 'b': 34}, 'id': 'call_xtzY0pN036CEFJUHM4kJLizK', 'type': 'tool_call'}]
3. This AIMessage results into 2 parallel tool invocation -
	1. ToolMessage (multiply): 272
	2. ToolMessage (multiply): 102
4. Now the first node is completed, but we have established the reasoning loop. So , the result will be feed to the LLM again. Here graph see back the state as
		"
			HumanMessage: "Product of (4×68) × (3×34)" 
			AIMessage: [tool_calls for 4×68 and 3×34] 
			ToolMessage: 272 
			ToolMessage: 102
		"
5. This is quite clear now for the LLM to reason like - I have now 2 results of the multiplication, but yet to complete the product of these 2 results.
6. LLM generates next message as AIMessage : Calling tool [{name: "multiply",args:  {a:272, b:102}}]
7. Finally the tool gets executed and append the result in the state of the graph
8. Output: No tool call, result is .....

## ⚠️ Gotchas I Hit

The power of ReAct can be easily demonstrated once the user input is more complex which means AI needs step by step breakdown of the problem to achieve the result. If we don't add the node tool_calling_llm from tool_node then we see the result is half baked. 
So, the magic is the loop of reason -> tool call -> reason is perfect to achieve a solution as the loop continues by the LLM and is broken by the LLM too. We don't need deterministic logic.

## 🧪 Test Questions for Future Me
<!-- Questions you'd want to answer in 3 months to prove you still get it -->
1. What routes control - tools or LLM decision?
2. Why do we loop back to the LLM instead of ending at ToolNode?
3. What's the risk of infinite loop and why doesn't it happen in practice?
4. When would you NOT want to loop back?

## 🏦 Banking Application
<!-- 
This is the muscle you need. For EVERY concept, ask:
"Where would I use this in a banking workflow?"
Give ONE concrete example (2-3 sentences).
-->


## 🔗 Related Concepts
- [[ToolNode-and-tools_condition]] — the routing helper this pattern relies on
- [[State-and-Reducers]] — how messages accumulate across the loop
- [[Memory-and-Checkpointer]] — next step: making this pattern remember across conversations

## 📚 Sources
- Mentorship session, 2026-07-13
- LangChain Academy Phase 2