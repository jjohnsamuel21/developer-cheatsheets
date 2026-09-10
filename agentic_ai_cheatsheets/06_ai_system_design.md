# AI System Design — Study Cheatsheet

> System design interviews for AI/GenAI roles = classical distributed systems + AI-specific components (retrieval, inference, eval, guardrails). This file complements `resources/system-design-ai-prep-guide.md` (general backend fundamentals) with GenAI-architect-specific patterns.

---

## 1. Interview Framework (use every time)

1. **Clarify requirements** — functional (what must it do), non-functional (latency SLA, scale, cost ceiling, accuracy bar).
2. **Back-of-envelope estimation** — QPS, tokens/request, storage for vectors/docs, GPU count.
3. **High-level architecture** — draw the boxes: ingestion, retrieval, orchestration/agent layer, model serving, guardrails, observability.
4. **Deep dive 2-3 components** interviewer cares about most.
5. **Discuss tradeoffs & failure modes** — what breaks at 10x scale, what's the cheapest fix vs the right fix.
6. **Cost & safety** — always mention, rarely asked explicitly but scored.

---

## 2. Common AI System Design Prompts (practice these)

- [ ] Design a **RAG-based customer support chatbot** for a SaaS company.
- [ ] Design an **AI coding assistant** (autocomplete + agentic edits) like Cursor/Copilot.
- [ ] Design a **document processing pipeline** (ingest millions of PDFs, extract structured data).
- [ ] Design a **multi-agent research assistant** that searches web + internal docs + writes report.
- [ ] Design **content moderation** for AI-generated output at scale.
- [ ] Design an **LLM gateway/proxy** serving multiple internal teams (routing, auth, cost tracking, rate limits, caching).
- [ ] Design a **recommendation system enhanced by LLMs** (e.g. LLM-generated explanations, semantic search over catalog).
- [ ] Design a **voice AI agent** (speech-to-text → LLM → text-to-speech, latency-critical).
- [ ] Design **eval infrastructure** for an org shipping 20 LLM features.

---

## 3. Core Architectural Building Blocks

- [ ] **API Gateway / LLM Gateway** — auth, rate limiting, routing to model providers, request/response logging, cost attribution. (LiteLLM, Portkey, Kong AI Gateway.)
- [ ] **Orchestration layer** — agent/workflow engine (LangGraph, Temporal) coordinating retrieval, tools, generation.
- [ ] **Retrieval layer** — vector DB + hybrid search + reranking (see file 03).
- [ ] **Model serving layer** — inference servers, autoscaling, multi-model routing (see file 05).
- [ ] **Guardrail layer** — input/output filtering, sits at edges of the pipeline (see file 05).
- [ ] **Observability layer** — tracing, logging, metrics, eval-in-the-loop (see files 02, 05).
- [ ] **Data pipeline** — ingestion, chunking, embedding, indexing (batch + incremental/streaming).
- [ ] **State/memory store** — conversation history, agent memory, session store (Redis, Postgres, dedicated memory service).

---

## 4. Scalability Patterns Specific to AI Systems

- [ ] **Horizontal scaling of stateless inference** vs **stateful agent sessions** (sticky routing or externalized state).
- [ ] **Read replicas / sharding for vector DBs** at billion-vector scale.
- [ ] **Async processing** — queue long-running agent tasks (SQS/Kafka + worker pool) instead of holding HTTP connections open.
- [ ] **Backpressure handling** — rate limit upstream when model provider throttles/errors.
- [ ] **Multi-region deployment** — data residency, latency, model availability per region.
- [ ] **Load shedding strategies** — degrade gracefully (smaller model, cached response, "try again later") under overload rather than fail all.

---

## 5. Reliability & Failure Handling

- [ ] **Circuit breakers** for flaky model provider APIs.
- [ ] **Retries with backoff** — careful with non-idempotent side-effecting tool calls (don't blindly retry a "send_email" tool call).
- [ ] **Timeouts** at every layer (retrieval, tool call, generation) — prevent one slow component from cascading.
- [ ] **Graceful degradation** — fallback to smaller model, cached answer, or static response when primary path fails.
- [ ] **Idempotency keys** for agent actions with real-world side effects.
- [ ] **Dead-letter queues** for failed async agent tasks, human review path.

---

## 6. Cost & Capacity Planning

- [ ] **Estimate cost per request** — input tokens + output tokens + embedding calls + reranker calls + judge/eval calls, summed.
- [ ] **GPU capacity planning for self-hosted models** — tokens/sec throughput per GPU, concurrency, batch size tuning.
- [ ] **Storage estimation** — vector DB size = num_chunks × embedding_dim × bytes_per_float × replication factor.
- [ ] **Caching ROI** — estimate cache hit rate needed to justify caching infra cost.

---

## 7. Data & Privacy Architecture

- [ ] **Multi-tenant data isolation** — logical (metadata filter) vs physical (separate indexes/DBs) per tenant, based on compliance needs.
- [ ] **PII handling pipeline** — detection, redaction/tokenization before storage or before sending to third-party model API.
- [ ] **Data residency** — regional model/data deployment for GDPR and similar regulations.
- [ ] **Audit logging** — who asked what, what data was retrieved, what action was taken — for compliance and debugging.

---

## 8. Security Architecture

- [ ] **Trust boundaries** — user input, retrieved content, tool outputs are all untrusted; model output going to downstream systems is untrusted too.
- [ ] **Least-privilege tool permissions** — agent's tools scoped to minimum needed, not blanket DB/filesystem access.
- [ ] **Secrets management** — API keys for model providers/tools never in prompts or logs.
- [ ] **Human-in-the-loop approval gates** for high-risk agent actions (cross-ref file 01).

---

## 9. Latest / 2025-2026 Architecture Trends

- [ ] **LLM gateway as standard infra layer** in any org running multiple AI features (cost control, provider abstraction).
- [ ] **MCP as integration standard** reducing custom point-to-point tool integrations (cross-ref file 04).
- [ ] **Durable/stateful agent execution frameworks** (Temporal + LangGraph) for long-horizon tasks surviving restarts.
- [ ] **Eval-in-CI as a required system component**, not an afterthought — architects now expected to design for it upfront.
- [ ] **Hybrid self-hosted + API architecture** — sensitive/high-volume workloads self-hosted (open-weight models), exploratory/low-volume via frontier API.

---

## Interview Angles to Prep

1. Full whiteboard: design a production RAG chatbot end-to-end with 100K DAU — every box, every arrow, every tradeoff.
2. What changes in your design if latency SLA drops from 5s to 500ms?
3. What changes if this needs to run in an air-gapped/on-prem environment?
4. How do you estimate and control cost before launch, and monitor it after?
5. Walk through what breaks first as traffic grows 100x, and your mitigation order.
