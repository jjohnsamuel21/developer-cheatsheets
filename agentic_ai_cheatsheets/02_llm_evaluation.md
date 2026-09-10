# LLM Evaluation — Study Cheatsheet

> "You can't ship what you can't measure." Eval is the #1 differentiator between hobby and production GenAI work.

---

## 1. Foundations

- [ ] **Why LLM eval differs from classical ML eval** — open-ended output, no single ground truth, non-determinism (temperature), subjective quality.
- [ ] **Offline vs online eval** — offline: fixed test set, pre-deployment. Online: live traffic, A/B, user feedback signals.
- [ ] **Eval levels**: model-level (base capability), component-level (retriever, prompt), system-level (full app), task-level (business KPI).
- [ ] **Golden dataset construction** — curated input/expected-output pairs, sourced from real logs + synthetic + edge cases.

---

## 2. Metrics — Deterministic / Reference-Based

- [ ] **Exact match / F1** — QA-style, string overlap.
- [ ] **BLEU, ROUGE, METEOR** — n-gram overlap, translation/summarization legacy metrics (know limitations: penalize valid paraphrase).
- [ ] **BERTScore** — embedding-based semantic similarity, better than n-gram overlap.
- [ ] **Perplexity** — model-level fluency metric, not task quality.
- [ ] **Code eval**: pass@k (execute generated code against test cases) — standard for code-gen models.

---

## 3. Metrics — Model-Based / LLM-as-Judge

- [ ] **LLM-as-judge pattern** — stronger model scores weaker model's output against a rubric.
  ```
  System: You are an impartial judge. Score the response 1-5 on:
  - Faithfulness to context
  - Relevance to question
  - Completeness
  Respond with JSON: {"score": int, "reasoning": str}
  ```
- [ ] **Pairwise comparison / Elo ranking** — judge picks A vs B, aggregate into leaderboard (used by Chatbot Arena / LMSYS).
- [ ] **Rubric-based scoring** — decompose "good answer" into explicit sub-criteria before scoring (higher reliability than single holistic score).
- [ ] **Judge bias & mitigation** — position bias (order of A/B), verbosity bias (longer = "better"), self-preference bias (model favors own outputs). Mitigate: swap order, multiple judges, calibration set.
- [ ] **Judge-model selection** — use a model you don't need to evaluate, ideally different family, or strongest available.

---

## 4. RAG-Specific Evaluation

- [ ] **RAGAS framework** — Faithfulness, Answer Relevance, Context Precision, Context Recall.
- [ ] **Faithfulness / groundedness** — is the answer actually supported by retrieved context (hallucination check).
- [ ] **Context relevance / precision** — did retriever pull useful chunks vs noise.
- [ ] **Context recall** — did retriever pull ALL needed info.
- [ ] **Answer relevance** — does answer address the actual question (not just grounded, but on-topic).
- [ ] Tools: RAGAS, TruLens, DeepEval, Arize Phoenix.

---

## 5. Agent-Specific Evaluation

- [ ] **Task success rate** — did the agent achieve the end goal (outcome-based, not just fluency).
- [ ] **Trajectory evaluation** — was the path taken (tool calls, order, reasoning) efficient/correct, not just final answer.
- [ ] **Tool call accuracy** — right tool, right params, right timing.
- [ ] **Step efficiency** — number of steps/tokens/cost to reach goal.
- [ ] **Multi-turn consistency** — does agent maintain state/context correctly across turns.
- [ ] Frameworks: LangSmith evals, Braintrust, OpenAI Evals, AgentBench, GAIA benchmark, τ-bench (tool-use benchmark).

---

## 6. Safety, Robustness & Red-Teaming

- [ ] **Hallucination detection** — factuality checks, self-consistency sampling, citation verification.
- [ ] **Toxicity / bias / PII leakage checks**.
- [ ] **Jailbreak / prompt injection resistance testing**.
- [ ] **Adversarial red-teaming** — manual + automated attack generation (e.g. PAIR, TAP algorithms) to find failure modes before attackers do.
- [ ] **Robustness to input perturbation** — typos, paraphrase, irrelevant context injection.
- [ ] Tools: Garak, PyRIT (Microsoft), Giskard, Lakera.

---

## 7. Benchmarks (know what they measure, not just names)

- [ ] **MMLU / MMLU-Pro** — broad knowledge, multiple-choice.
- [ ] **HumanEval / MBPP** — code generation correctness.
- [ ] **GSM8K / MATH** — mathematical reasoning.
- [ ] **HellaSwag** — commonsense reasoning.
- [ ] **TruthfulQA** — resistance to generating false-but-plausible answers.
- [ ] **MT-Bench** — multi-turn conversation quality via LLM judge.
- [ ] **GAIA** — general AI assistant benchmark, real-world multi-step tasks.
- [ ] **SWE-bench** — real GitHub issue resolution, key benchmark for coding agents.
- [ ] Know: benchmarks measure model capability, NOT your application's fitness — you still need custom eval sets.

---

## 8. Eval Harness Engineering (production practice)

- [ ] **CI-integrated eval** — run eval suite on every prompt/model/pipeline change, block regression (eval-as-unit-test).
- [ ] **Eval dataset versioning** — track dataset changes alongside model/prompt changes.
- [ ] **Human feedback loop** — thumbs up/down, correction capture, feed back into golden set.
- [ ] **A/B testing in production** — statistical significance, guardrail metrics (latency, cost) alongside quality.
- [ ] **Regression testing for prompts** — snapshot testing, catch silent quality drops from prompt edits or model version bumps.
- [ ] **Cost of eval** — LLM-judge calls cost money/latency; sample strategically, cache judge results.

---

## 9. Latest / 2025-2026

- [ ] **Reasoning-model eval** — evaluating chain-of-thought/thinking-token models needs different rubrics (process reward, not just outcome).
- [ ] **Multi-modal eval** — image/audio/video-in, text-out correctness grading.
- [ ] **Continuous eval / online monitoring** — production traffic auto-sampled and judged in near-real-time, drift detection.
- [ ] **Constitutional AI / self-eval alignment methods** as eval design pattern.
- [ ] **Eval frameworks landscape 2026**: DeepEval, Braintrust, LangSmith, Arize Phoenix, Weights & Biases Weave, Confident AI.

---

## Interview Angles to Prep

1. Design an eval pipeline for a customer-support RAG chatbot from scratch.
2. LLM-as-judge — how do you trust the judge? How do you validate it against human labels?
3. How do you eval an agent's multi-step trajectory, not just final answer?
4. Catching silent regressions when you change a prompt or swap model versions.
5. Tradeoffs: automated eval cost/speed vs human eval accuracy.
