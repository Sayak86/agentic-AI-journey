---
topic: memory
category: Langgraph
phase: "2"
confidence: 🔴 New | 🟡 Understood | 🟢 Solid 
date-learned:
  2026-08-08: concepts of short and long term memory
related:
tags:
---

# Memory

## 🎯 What It Is (my words)

Memory is required to persist the state of a graph. In general, LLM is stateless and thus the graph state that organically develops during an invoke is lost as soon as the invocation is completed and the control is outside of the graph. LLM conversation is lost too as it is not maintained either by the LLM provider nor by the client application that calls the LLM. And there the memory concept comes in which fakes the persistence.

In analogy to Pega, when we calculate or retrieve data using an activity or data page, then this data is in the heap memory and is lost unless we persist. In Pega we persist data by updating a case and then followed by committing the case.

### Short Term Memory

The data of a case is ideally not accessible by another case - this is `short term memory` in Lang graph. The data is only accessible by a single thread. Here thread is analogous to case in Pega. Thread is a label that points to a persistence of a graph state. 

So, a graph invocation starts. The graph state seamlessly flows through the nodes, we can ideally give one checkpointer strategy (In memory, PostgreSQL...) along with a label to a graph invocation. This label is the thread and the state of the graph is the thread memory. While the workflow is running, after each node execution, langgraph validates the field's reducer and updates the state of the graph in the checkpointer strategy.

For a next graph invocation, if the same thread pointer is passed then the graph state is restored and the nodes can update /extend on top of the previous state. Whether to update or extend a specific field in the state is a result of what reducer is applied on the field. The default reducer is `overwrite` which means the field is updated. If the reducer is `append` then the field is extended.


### Long Term Memory

This is the memory aspect that we would like to store and make accessible across threads. The memory can be persisted in a database or filesystem or in memory (Dev) or in a vector DB in a way that it can be retrieved by any thread. Langgraph provides the API that eases our job in storing and retrieving the long term memory accorss different storage techniques.
One of the fundamental differences between short and long term memory is that long term memory is not automatically updated after a node execution, whereas short term memory is automatically updated after each node execution. Long term memory is only updated when a node explicitly updates it through code.
Long term memory in graph is a separate object - the `BaseStore` - bound to a graph at compile together with a checkpointer.

Pseudocode for a graph with long term memory:

```
from langgraph.store.memory import InMemoryStore
from langgraph.checkpoint.memory import InMemorySaver 

store = InMemoryStore()
checkpointer = InMemoryCheckpointer()
graph = builder.compile(checkpointer=checkpointer, store=store)

```

As checkpointer uses label to persist the state of the graph, BaseStore uses a namespace tuple and a key. The tuple helps to scope the memory on various dimensions. For example, namespace = ("orderingParty","African Asset Management") and the key can  be "SailCompany".

```
  namespace = ("orderingParty","African Asset Management")
  store.put(namespace, "SailCompany", {"framing": "conservative"})


```


## 🤔 Why It Exists (problem it solves)
An agent needs memory to update the context with what had happened before (recall) from the previous interactions and maintain context so that it can be easily loaded when needed. Memory is a critical part for an agent to make a decision along with the prompts and input that it has received. Langgraph provides simple API to manage both short and long term memory. Without memory, an agent possibly will commit the same mistake or never learn from previous interactions. And with Langgraph memory APIs, the entire memory management complexity is abstracted away from the agent developer and they can focus on the business logic of the agent.


## 🔑 Mental Model (one line)

An agent's memory allows it to recall past interactions and maintain context, enabling more informed decision-making.

## 🏗️ Architecture / Visual
```mermaid

```
<!-- Or link to Excalidraw: ![[diagram.excalidraw]] -->

## 🔄 How It Works (runtime flow)


1. A graph execution starts and if a checkpointer is passed along with a label then the state of the graph is persisted after every node execution.
2. A checkpointer also maintains from which node an error was thrown so that if the graph execution fails, it can be resumed from the last successful node execution.
3. Long term memory uses BaseStore API to persist and retrieve the memory across threads. The BaseStore is bound to a graph at compile time along with a checkpointer.
4. Long term memory uses touple to define the scope of the memory along with a key.

## 💻 Minimal Code
<!-- Link to the code file, then paste the "aha" snippet inline -->
See: [[code/01-example.py]]

```python
# The 3-5 lines that capture the essence

```

## ⚠️ Gotchas I Hit
<!-- Real bugs/surprises. Specific, not generic. -->
- 
- 

## 💡 Insights & Trade-offs
<!--
What did you learn that isn't in the docs?
When would you NOT use this?
What did the mentor push back on?
-->
- 
- 

## 🧪 Test Questions for Future Me
<!-- Questions that test real understanding, not memorization -->
1. 
2. 
3. 

## Sanction Investigation Use Case

Sanctions screening assistant. An investigator screens companies in a payment against a sanctions watchlist.

Short-term: within one case, the investigator screens several companies across multiple turns; a new case starts fresh and can't see the previous case's companies.
Long-term: when a company is cleared as a false positive, that clearance is remembered across all future cases so no one re-investigates it.


## 🔗 Related Concepts
- [[]] — 
- [[]] — 

## 📚 Sources
- Mentorship session, {{date:YYYY-MM-DD}}
-