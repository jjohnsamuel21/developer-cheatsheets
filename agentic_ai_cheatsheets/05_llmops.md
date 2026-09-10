# LLMOps — Study Cheatsheet

> DevOps/MLOps principles applied to LLM-powered systems: deploy, serve, monitor, control cost, keep safe — continuously.

---

## 1. Foundations

- [ ] **LLMOps vs MLOps vs DevOps** — LLMOps adds: prompt versioning, non-determinism handling, token-cost tracking, hallucination monitoring, RAG pipeline ops.
- [ ] **LLM app lifecycle** — experiment → eval → deploy → monitor → iterate (tight loop, prompts change far more often than classical ML models retrain).
- [ ] **API-based vs self-hosted models** — tradeoffs: control/privacy/cost at scale (self-host) vs speed-to-market/no infra burden (API).

---

## 2. Model Serving & Inference

- [ ] **Inference servers** — vLLM (PagedAttention, high throughput), TGI (Text Generation Inference, HuggingFace), TensorRT-LLM, Ollama (local/dev), llama.cpp (CPU/edge).
- [ ] **Key serving optimizations**:
  - Continuous batching (dynamic batching of concurrent requests)
  - KV-cache management / paging
  - Speculative decoding (small draft model proposes tokens, large model verifies — speeds generation)
  - Quantization (INT8/INT4/GPTQ/AWQ) — latency/memory vs quality tradeoff
- [ ] **Autoscaling for GPU workloads** — cold start problem, model loading time, scale-to-zero tradeoffs.
- [ ] **Multi-model serving** — routing across model versions/providers, canary deploys.
- [ ] **Latency budget breakdown** — TTFT (time to first token) vs total generation time vs tokens/sec throughput.

---

## 3. Cost Management

- [ ] **Token economics** — input vs output token pricing (output usually 3-5x input cost), context length cost impact.
- [ ] **Prompt caching** — reuse cached prefixes (system prompt, few-shot examples, tool defs) for major cost/latency cuts on repeated calls.
- [ ] **Model routing/cascading** — cheap model first, escalate to expensive model only if needed (confidence-based routing).
- [ ] **Batch API usage** — async batch processing at discount pricing for non-real-time workloads.
- [ ] **Cost observability** — per-request/per-user/per-feature cost attribution, budget alerts.
- [ ] **Output length control** — max_tokens tuning, stop sequences, avoiding runaway generation cost.

---

## 4. Observability & Monitoring

- [ ] **Tracing** — full request trace: prompt → retrieval → tool calls → generation → response, with latency/cost per span.
- [ ] **Tools**: LangSmith, Langfuse, Arize Phoenix, Helicone, Weights & Biases Weave, Datadog LLM Observability.
- [ ] **Key metrics to monitor**: latency (p50/p95/p99), error rate, token usage/cost, hallucination rate, user feedback (thumbs up/down), guardrail trigger rate.
- [ ] **Drift detection** — input distribution shift, output quality degradation over time, silent model-provider updates changing behavior.
- [ ] **Logging strategy** — what to log (prompts/responses/tool calls) vs PII/compliance constraints on logging.
- [ ] **Alerting** — cost spikes, latency SLA breach, error rate spikes, guardrail violation spikes.

---

## 5. Guardrails & Safety in Production

- [ ] **Input guardrails** — jailbreak detection, PII detection/redaction, topic/scope restriction, injection pattern detection.
- [ ] **Output guardrails** — toxicity filter, factuality/groundedness check, format validation, PII leak prevention.
- [ ] **Guardrail implementation patterns** — rule-based (regex/blocklist, fast/cheap) vs model-based (classifier or LLM judge, slower/smarter) vs hybrid.
- [ ] Tools: NeMo Guardrails, Guardrails AI, LlamaGuard, OpenAI Moderation API, Lakera Guard.
- [ ] **Rate limiting & abuse prevention** — per-user quotas, anomaly detection on usage patterns.

---

## 6. Deployment & CI/CD for LLM Apps

- [ ] **Prompt-as-code** — prompts in version control, code review for prompt changes, not edited live in a dashboard untracked.
- [ ] **Eval gates in CI** — block deploy if eval suite regresses (cross-ref file 02).
- [ ] **Canary / shadow deployment** — new prompt/model version gets a slice of traffic or runs in parallel (shadow) before full rollout.
- [ ] **Feature flags for prompt/model versions** — instant rollback capability.
- [ ] **Blue-green deployment for model version upgrades**.
- [ ] **Infrastructure as code** for GPU clusters/serving infra (Terraform, Kubernetes + KServe/Ray Serve/BentoML).

---

## 7. Data & Feedback Loops

- [ ] **Human feedback collection** — thumbs up/down, corrections, implicit signals (regeneration requests, abandonment).
- [ ] **Feedback → eval dataset pipeline** — flagged bad responses become new golden test cases.
- [ ] **Active learning loop** — surface low-confidence/high-disagreement cases for human review.
- [ ] **Data flywheel** — production logs inform fine-tuning data, prompt improvements, retrieval tuning.

---

## 8. Orchestration & Workflow Infra

- [ ] **Workflow engines for LLM pipelines** — Airflow/Dagster/Prefect for batch, LangGraph/Temporal for stateful agent workflows needing durability/resumability.
- [ ] **Durable execution** — long-running agent tasks surviving process restarts (Temporal, LangGraph checkpointing).
- [ ] **Queue-based architectures** — decouple ingestion/indexing from serving, handle backpressure.

---

## 9. Latest / 2025-2026

- [ ] **Agent-specific observability** — trajectory visualization, step-by-step replay debugging for multi-step agent runs.
- [ ] **Cost-aware agent design** — budgeting tokens/dollars per agent run, killing runaway loops.
- [ ] **Open-weight model self-hosting resurgence** — Llama, Qwen, DeepSeek, Mistral for cost/privacy/latency-sensitive workloads, serving stack maturity (vLLM ecosystem).
- [ ] **GPU cost optimization** — spot instances, multi-cloud arbitrage, model right-sizing.
- [ ] **Compliance-driven LLMOps** — EU AI Act, SOC2 for AI features, audit trail requirements.

---

## Interview Angles to Prep

1. Design the monitoring/observability stack for a production RAG chatbot serving 10K users/day.
2. A prompt change looks better in eval but users complain post-deploy — how do you catch this earlier / roll back safely?
3. Cost blew up 3x this month for an agentic feature — walk through your debugging approach.
4. CI/CD pipeline for prompt changes — what gates would you add before deploy?
5. Self-hosted vs API model serving — when does self-hosting pay off?
