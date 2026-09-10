# Agentic AI — Study Cheatsheet

> Agent = LLM + memory + tools + planning loop, acting toward a goal with limited human oversight.

---

## 1. Foundations (Basics)

- [ ] **What makes something "agentic"** — autonomy, tool use, iterative reasoning, goal persistence vs single-shot LLM call.
- [ ] **ReAct pattern** — Reason → Act → Observe loop. Interleave chain-of-thought with tool calls.
  ```
  Thought: I need the current weather for Paris
  Action: get_weather(city="Paris")
  Observation: 18°C, cloudy
  Thought: I now have enough info
  Final Answer: It's 18°C and cloudy in Paris.
  ```
- [ ] **Agent loop anatomy**: perceive (input/context) → plan → act (tool call) → observe (result) → repeat until stop condition (goal met, max steps, budget exceeded).
- [ ] **System prompt design for agents** — role, tools available, output format, stop conditions, guardrails.
- [ ] **Function calling / tool calling basics** — JSON schema tool defs, model emits structured call, host executes, result fed back.

Market note: table-stakes. Every AI engineer interview probes ReAct + function calling first.

---

## 2. Planning & Reasoning Strategies

- [ ] **Chain-of-Thought (CoT)** — step-by-step reasoning before answer.
- [ ] **Tree-of-Thought (ToT)** — explore multiple reasoning branches, backtrack.
- [ ] **Plan-and-Execute** — separate planner (decomposes task into subtasks) from executor (runs each subtask), vs interleaved ReAct.
- [ ] **Reflexion / self-critique loops** — agent critiques own output, retries with feedback (verbal reinforcement learning).
- [ ] **Task decomposition** — breaking ambiguous goals into ordered subtasks / DAGs.
- [ ] **Self-consistency** — sample multiple reasoning paths, majority vote.
- [ ] **Orchestrator-worker pattern** — central planner dispatches to specialized sub-agents, aggregates results.

Market note: "plan-and-execute vs ReAct" and "when would you NOT use an agent" are common architect-level questions.

---

## 3. Memory Systems

- [ ] **Short-term / working memory** — conversation window, scratchpad within a run.
- [ ] **Long-term memory** — vector store recall across sessions (episodic).
- [ ] **Semantic memory** — facts/knowledge, often via RAG.
- [ ] **Procedural memory** — learned skills/workflows (tool-use patterns that worked before).
- [ ] **Memory compression/summarization** — rolling summary to fit context window as convo grows.
- [ ] **Memory write policy** — what gets persisted, when, dedup/conflict resolution.
- [ ] Tools: Mem0, Zep, LangGraph checkpointing, Letta (formerly MemGPT).

---

## 4. Tool Use & Function Calling

- [ ] **Tool schema design** — clear names, descriptions, typed params (this is prompt engineering, not just API design).
- [ ] **Parallel vs sequential tool calls**.
- [ ] **Tool selection at scale** — retrieval over large tool catalogs (100s of tools) instead of stuffing all in context.
- [ ] **Error handling** — malformed tool call, tool failure, retry/backoff, fallback tool.
- [ ] **Human-in-the-loop approval gates** — pause for confirmation before high-risk actions (payments, deletes, sends).
- [ ] **MCP (Model Context Protocol)** — standardized way to expose tools/resources/prompts to any LLM client. Know: servers, clients, resources vs tools vs prompts. (See file 04.)
- [ ] **Code execution as a tool** — sandboxed code interpreter for math/data tasks vs hand-rolled tools.

---

## 5. Multi-Agent Systems

- [ ] **Patterns**: supervisor/orchestrator, hierarchical, peer-to-peer/swarm, debate (two agents argue, third judges).
- [ ] **Handoffs** — one agent delegates full control to another (OpenAI Swarm/Agents SDK style).
- [ ] **Shared state vs isolated context per agent**.
- [ ] **Communication protocols** — A2A (Agent2Agent, Google), structured message passing.
- [ ] **When multi-agent beats single-agent** — parallelizable subtasks, role specialization, context isolation to avoid pollution. When it doesn't — added latency/cost/failure surface for simple tasks.
- [ ] **Failure modes** — infinite loops, agents talking past each other, compounding hallucination, cost blowup.

Market note: 2025-2026 hiring bar increasingly expects you to justify single-agent vs multi-agent, not just build multi-agent by default.

---

## 6. Frameworks (know 2 deeply, rest at a glance)

- [ ] **LangGraph** — graph-based agent orchestration, explicit state machine, checkpointing/persistence, human-in-the-loop interrupts. Most common in production 2025-2026.
- [ ] **LlamaIndex Agents / Workflows** — event-driven workflows, strong RAG integration.
- [ ] **OpenAI Agents SDK** (successor to Swarm) — lightweight handoffs, guardrails, tracing.
- [ ] **CrewAI** — role-based multi-agent, simpler abstraction, popular for demos/prototypes.
- [ ] **AutoGen (Microsoft)** — conversable agents, group chat pattern.
- [ ] **Strands Agents (AWS)** — model-driven agent loop, AWS-native. (You already have `aws_strands_cheatsheet.md`.)
- [ ] **Semantic Kernel (Microsoft)** — enterprise .NET/Python agent orchestration.
- [ ] Bare-metal (no framework) — raw loop with function calling API. Know how to build this from scratch; interviewers ask you to whiteboard it.

---

## 7. Agent Reliability & Safety

- [ ] **Guardrails** — input/output validation, PII filtering, jailbreak detection, topic restriction.
- [ ] **Sandboxing** — code execution isolation, filesystem/network restriction for tool-using agents.
- [ ] **Budget/step limits** — max iterations, max tokens, max cost per run, timeout.
- [ ] **Determinism vs autonomy tradeoff** — constrained workflows (low autonomy, predictable) vs open-ended agents (high autonomy, higher risk).
- [ ] **Observability** — trace every thought/action/observation (see LLMOps file for tooling: LangSmith, Langfuse, Arize).
- [ ] **Prompt injection defense** — untrusted tool outputs/web content treated as data not instructions; privilege separation.

---

## 8. Latest / 2025-2026 Frontier

- [ ] **Computer-use agents** — agents that operate GUIs directly (Claude Computer Use, OpenAI Operator-style).
- [ ] **Long-horizon autonomous agents** — multi-hour/multi-day tasks, checkpointing, resumability.
- [ ] **Agentic coding tools** as reference architecture (Claude Code, Cursor agents, Devin) — worth understanding their loop design as interview talking points.
- [ ] **A2A + MCP together** — MCP for agent↔tool, A2A for agent↔agent, emerging as the standard stack.
- [ ] **Model routing within agents** — cheap model for tool selection, strong model for final reasoning (cost optimization).
- [ ] **Evaluation-driven agent development** — build eval harness before/alongside agent (see file 02).

---

## Interview Angles to Prep

1. Design an agent that books a flight given constraints — walk through loop, tools, failure handling.
2. ReAct vs Plan-and-Execute — when each wins.
3. How do you stop an agent from looping forever / doing something destructive?
4. Single agent with many tools vs multi-agent with few tools each — tradeoffs.
5. How would you add memory to an agent without blowing the context window?
