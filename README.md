# Agentic AI Solution Architect — Master Plan

**Target role:** Enterprise Agentic AI Solution Architect **Primary sprint:** 8 weeks | **Extended horizon:** 6 months

---

## Guiding Rules

1. Deep mastery: **LangGraph + MCP**. Literate only: everything else.
2. No concept is "learned" until verified by running code.
3. Every activity in the 8-week window must map to a pillar or the flagship. Cut the rest.
4. Honest complementarity with Pega/rules — never evangelism.
5. Think like a consulting architect: business problem → is AI right? → pattern → architecture → risks → cost.

---

## The 8 Mastery Pillars

1. **AI Fundamentals** — LLMs, embeddings, RAG, function calling, structured output, MCP, context/token economics
2. **Agentic Patterns** — the 6 Anthropic patterns (see §Patterns)
3. **Enterprise Architecture** — observability, tracing, eval, guardrails, PII, audit, HA/DR
4. **AI Design Patterns** — when to use RAG vs fine-tuning vs KG vs workflow vs deterministic logic
5. **Use Case Analysis** — daily habit; 40 by week 8, 100 by month 6
6. **Hands-on Projects** — 1 flagship + 2 supporting in 8 weeks; 5 more by month 6
7. **Framework Knowledge** — LangGraph + MCP deep; OpenAI Agents SDK, AutoGen, CrewAI, Semantic Kernel literate
8. **AI Governance** — responsible AI, hallucination, prompt injection, agent permissions, cost governance, HITL, audit

---

## LangGraph Curriculum (10 Phases)

Verified against LangChain Academy. Each phase requires a running exercise before moving on.

1. LangChain Foundations — tools, `@tool`, LCEL, prompts, basic agent
2. LangGraph Core Mechanics — state schemas, reducers, conditional edges, ReAct
3. Memory & Persistence — checkpointers, MemorySaver, thread isolation, Store
4. HITL & Time Travel — `interrupt_before`, replay, state editing
5. Agentic Patterns — the 6 patterns implemented in LangGraph
6. Multi-Agent Systems — supervisor, hierarchical, network topologies
7. RAG inside LangGraph — retriever nodes, hybrid search
8. Streaming — token, event, state streaming
9. Deployment — LangGraph Platform, LangSmith, observability
10. MCP + LangGraph Integration — MCP clients as tool sources, distributed tool registry

---

## Six Agentic Patterns (Anthropic Taxonomy)

Build each in the flagship's domain context. Sequence matters — each builds on the previous.

1. Prompt Chaining
2. Routing
3. Parallelization (Send API)
4. Evaluator-Optimizer
5. Orchestrator-Workers
6. ReAct (formal tool-calling loop)

Per pattern: concept quiz → architecture walkthrough → code build → stress-test edges.

---

## Flagship Project

**camt.056 fraud ring investigation agent.** Starts Week 3.

Deliverables:

- Architecture + sequence diagrams
- Multi-agent orchestration with MCP tool sources
- Memory strategy (thread + long-term)
- HITL approval nodes
- Evaluation harness
- Failure modes documented
- Cost model
- LangSmith tracing
- README written as a design doc

This is the interview artifact.

---

## 8-Week Sprint

### Weeks 1–2 — Foundation

- LangGraph Phases 1–3
- MCP: build a working server + client end-to-end
- Read: Anthropic _Building Effective Agents_, MCP specification
- Daily use case analysis begins

### Weeks 3–4 — Patterns + Flagship Kickoff

- LangGraph Phase 4
- Build Patterns 1–3 in flagship domain
- Flagship: design doc + repo scaffolding

### Weeks 5–6 — Multi-Agent + Governance

- LangGraph Phases 5–6
- Build Patterns 4–6
- Flagship: working prototype with HITL + LangSmith tracing
- Governance layer: guardrails, PII, audit trail

### Weeks 7–8 — Production Polish + Interview Prep

- LangGraph Phases 7–10
- Flagship: eval harness, cost model, polished README
- Mock architecture interviews
- Portfolio + narrative ("Pega → Agentic architect") ready

---

## Months 3–6 — Breadth

- 5 additional builds: invoice processing, HR policy agent, loan underwriting, regulatory compliance, research assistant
- Framework literacy tour: OpenAI Agents SDK → AutoGen → CrewAI → Semantic Kernel
- Continue daily use case analysis to 100
- 2–3 public showcase repos

---

## Daily Habits (Non-Negotiable)

- **1 use case analysis** (30 min): problem → AI fit? → pattern → architecture → risks → cost. Present as if to an ARB.
- **1 concept verified by running code**.
- **1 Obsidian note** capturing what was learned.

## Weekly Cadence

- **Mon–Thu:** LangGraph phase work + code
- **Fri:** Architecture drill — 30-min whiteboard on a banking problem, hard critique
- **Sat:** Flagship build (2–3 hrs)
- **Sun:** Read one paper/doc + Obsidian synthesis

---

## Reading List

- Anthropic — _Building Effective Agents_
- Anthropic — Tool use guide
- MCP specification
- LangGraph docs — persistence, HITL, multi-agent
- OpenAI — function calling & structured outputs guides
- Google — Agent Development Kit concepts
- Microsoft — AI architecture guidance
- One recent paper on agentic evaluation

---

## The 10-Minute Whiteboard Test

At any point, must be able to draw and defend end-to-end:

```
User → API Gateway → Agent Orchestrator
                        ├→ Search Agent
                        ├→ Policy Agent
                        └→ DB Agent
                              ↓
                    Memory Layer → Vector DB → Enterprise APIs
```

Every box's _why_. What happens when each fails. Cost. Governance touchpoints.

---

## Anti-Patterns to Avoid

- Framework tourism before LangGraph mastery
- Marking topics "done" without running code
- Chasing volume of shallow use cases over depth of builds
- Any activity in the 8-week window that doesn't serve a pillar or the flagship
- Overselling agents where rules/workflow are the honest answer
