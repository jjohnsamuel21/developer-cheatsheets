# LLM Application Engineering — Study Cheatsheet

> The plumbing between "cool model" and "shippable product": prompting, context, structured I/O, integration patterns.

---

## 1. Prompt Engineering

- [ ] **Prompt anatomy** — system/role, instructions, context, examples, output format, constraints.
- [ ] **Zero-shot / few-shot prompting** — when examples help vs hurt (token cost, anchoring bias).
- [ ] **Chain-of-thought prompting** — "think step by step", explicit reasoning before answer.
- [ ] **Role prompting** — persona framing to shift tone/behavior.
- [ ] **Structured prompting templates** — XML tags, markdown sections, delimiters to separate instructions from data (also a prompt-injection mitigation).
- [ ] **Negative prompting / constraints** — telling model what NOT to do (often weaker than positive framing — know this limitation).
- [ ] **Prompt versioning** — treat prompts as code: version control, changelogs, rollback.

---

## 2. Context Engineering (the 2025-2026 term of art)

- [ ] **Context engineering vs prompt engineering** — prompt eng = wording a single instruction; context eng = designing the *entire* information payload (system prompt, retrieved docs, memory, tool results, history) the model sees at inference time.
- [ ] **Context window budgeting** — allocate token budget across system prompt / few-shot / retrieved context / conversation history / output reserve.
- [ ] **Context compaction** — summarizing/pruning older turns to stay under budget in long-running agents.
- [ ] **Context pollution** — irrelevant/stale info degrading model performance even within window limits; prune aggressively.
- [ ] **Just-in-time context** — fetch/inject info only when needed (agentic retrieval) vs always front-loading everything.
- [ ] **Prompt caching** — cache static prefix (system prompt, tool defs) server-side to cut latency/cost on repeated calls.

---

## 3. Structured Output

- [ ] **JSON mode / structured output APIs** — constrained decoding to guarantee schema-valid JSON (OpenAI structured outputs, Anthropic tool-use-as-output pattern).
- [ ] **Pydantic / schema-first design** — define output schema in code, generate JSON schema, validate on response.
- [ ] **Function calling as structured output mechanism** — reuse tool-calling machinery purely to force a shape, even with no real tool execution.
- [ ] **Grammar-constrained decoding** — outlines, guidance, llguidance — token-level constraints for guaranteed valid output (regex/CFG).
- [ ] **Handling parse failures** — retry with error fed back, fallback parsing, validation loops.

---

## 4. Function/Tool Calling Deep Dive

- [ ] **Tool schema best practices** — descriptive names/params, avoid ambiguous overlapping tools, limit tool count in context (retrieval over tool catalogs at scale).
- [ ] **Parallel tool calls** — model emits multiple calls in one turn, execute concurrently.
- [ ] **Multi-turn tool use loops** — model → tool → result → model, until final answer.
- [ ] **Error propagation to model** — feed back tool errors so model can self-correct/retry differently.

---

## 5. Model Context Protocol (MCP)

- [ ] **What MCP solves** — standardizes how LLM apps connect to external tools/data (like "USB-C for AI"), avoids N×M integration explosion.
- [ ] **Core primitives** — Tools (callable functions), Resources (readable data), Prompts (reusable templates).
- [ ] **Client-server architecture** — MCP client (in the LLM app/agent) ↔ MCP server (exposes a system: GitHub, DB, filesystem, etc).
- [ ] **Transport** — stdio (local), HTTP/SSE (remote).
- [ ] **Building an MCP server** — define tools with schemas, handle requests, return structured results.
- [ ] **Security considerations** — trust boundary of third-party MCP servers, tool poisoning risk, scoping permissions.
- [ ] Know it's becoming a de facto standard (Anthropic-originated, adopted by OpenAI, Google, others by 2025).

---

## 6. Fine-Tuning & Model Adaptation (when prompting isn't enough)

- [ ] **When to fine-tune vs prompt vs RAG** — fine-tune for consistent style/format/domain jargon/latency-sensitive small-model distillation; not for injecting facts (use RAG).
- [ ] **Full fine-tuning vs PEFT** — LoRA / QLoRA (low-rank adapters, cheap, most common in industry), adapter layers.
- [ ] **RLHF / DPO** — aligning model to preference data; DPO simpler than full RLHF pipeline (no separate reward model needed).
- [ ] **Instruction tuning** — training on (instruction, response) pairs for better instruction-following.
- [ ] **Distillation** — train smaller/cheaper model to mimic larger model's outputs, for cost/latency reduction.
- [ ] **Synthetic data generation for fine-tuning** — using a strong LLM to generate training pairs.

---

## 7. Application Patterns

- [ ] **Streaming responses** — token-by-token streaming for perceived latency, SSE/websockets.
- [ ] **Chat vs completion vs agentic app shapes**.
- [ ] **Conversation state management** — session storage, multi-turn history truncation strategy.
- [ ] **Routing / model selection** — route simple queries to cheap/fast model, complex to frontier model (semantic router, classifier).
- [ ] **Fallback chains** — primary model fails/rate-limited → fallback provider/model.
- [ ] **Caching layers** — semantic cache (embed query, check similarity to past queries) to skip redundant LLM calls.
- [ ] **Multi-modal input handling** — images, PDFs, audio transcripts feeding into prompts.

---

## 8. Security for LLM Apps

- [ ] **Prompt injection** — direct (user types malicious instruction) vs indirect (malicious instruction hidden in retrieved/tool content).
- [ ] **Mitigations** — delimiter/tagging of untrusted content, least-privilege tool permissions, output validation, dedicated guardrail models.
- [ ] **PII handling** — redaction before sending to third-party APIs, data residency concerns.
- [ ] **Sandboxed code execution** for any code-interpreter feature.
- [ ] OWASP Top 10 for LLM Applications — know the list exists and its major categories (prompt injection, insecure output handling, training data poisoning, model DoS, supply chain, sensitive info disclosure, excessive agency, overreliance).

---

## 9. Latest / 2025-2026

- [ ] **Context engineering as primary skill** — industry shift in framing from "prompt engineer" to "context engineer."
- [ ] **Reasoning models (o1/o3-style, extended thinking)** — different prompting approach: less need for explicit CoT instruction, budget "thinking tokens," different eval needs.
- [ ] **Computer-use / browser-use integration** into app architectures.
- [ ] **MCP ecosystem maturity** — registries, auth (OAuth for MCP), server marketplaces.
- [ ] **Small language models (SLMs) for narrow tasks** — cost/latency-driven shift to fit-for-purpose smaller models rather than frontier-model-for-everything.

---

## Interview Angles to Prep

1. Design the context payload for a long-running coding agent — what goes in, what gets pruned, when.
2. Structured output guarantee — how do you ensure a model call always returns valid JSON matching your schema?
3. Explain MCP to a non-technical stakeholder, then to an engineer.
4. When would you fine-tune vs prompt-engineer vs RAG for a given product requirement?
5. Defend against prompt injection in a tool-using agent that reads untrusted web content.
