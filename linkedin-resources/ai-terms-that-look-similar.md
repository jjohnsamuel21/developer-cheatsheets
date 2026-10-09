# AI Terms That Look Similar but Mean Different Things

A practical vocabulary guide to 25 AI term pairs that often get used interchangeably, and why the difference matters when you build or talk about AI systems.

## Contents

- [Models & Training](#models--training)
- [Retrieval & Knowledge](#retrieval--knowledge)
- [Agents & Automation](#agents--automation)
- [Memory & Context](#memory--context)
- [APIs, Tools & Output](#apis-tools--output)
- [Evaluation & Quality](#evaluation--quality)
- [Production & Performance](#production--performance)
- [Quick Reference Table](#quick-reference-table)

---

## Models & Training

### 1. Training vs Inference

| | |
|---|---|
| **Training** | Teaching the model by adjusting its weights. |
| **Inference** | Using the trained model to generate output. |

- **Why it's confusing:** Both involve the model doing something with data.
- **When it matters:** Training happens once (or periodically). Inference happens every time you send a prompt.
- **Example:** A large model is trained over months on massive datasets. Every response you get from it afterwards is inference, and no learning happens.
- **Common mistake:** Thinking the model "learns" from your conversation. That is inference, not training.

### 2. Fine-tuning vs Prompt Engineering

| | |
|---|---|
| **Fine-tuning** | Updates the model's internal weights using new examples. |
| **Prompt Engineering** | Crafts better inputs without touching the model. |

- **Why it's confusing:** Both aim to get better outputs.
- **When it matters:** Need quick iteration at low cost → prompt engineering. Need consistent behavior baked in at scale → fine-tuning.
- **Example:** Adding "respond only in bullet points" to a prompt is prompt engineering. Training the model on 10,000 bullet-formatted examples is fine-tuning.
- **Common mistake:** Jumping to fine-tuning before exhausting prompt engineering. Most problems can be solved with better prompts, which are cheaper and faster.

### 3. Open Source vs Open Weight

| | |
|---|---|
| **Open Source** | Full transparency: code, training data, and methodology are all available. |
| **Open Weight** | Only the trained parameters are released. Training data and code stay private. |

- **Why it's confusing:** Both get marketed as "open."
- **When it matters:** Compliance, auditing, and reproducibility. Open-weight models can't be fully audited or retrained from scratch.
- **Example:** Llama models are open weight: you get the weights, not the full training pipeline or dataset.
- **Common mistake:** Calling open-weight models "open source." It's common but technically inaccurate.

### 4. Quantization vs Compression

| | |
|---|---|
| **Quantization** | Reduces the numeric precision of weights (e.g., 32-bit → 4-bit). |
| **Compression** | The broader umbrella: quantization, pruning, distillation, and more. |

- **Why it's confusing:** Quantization is the most common compression technique, so people use it as a stand-in for the whole category.
- **When it matters:** When choosing a model-shrinking strategy. Quantization is one tool, not the only one.
- **Example:** Running a 4-bit quantized model on a laptop is quantization. Combining quantization, pruning, and distillation for a mobile model is a full compression pipeline.
- **Common mistake:** Saying "we compressed the model" when you only quantized it. That leaves out the other available techniques.

### 5. GPT vs ChatGPT

| | |
|---|---|
| **GPT** | The underlying model/architecture (e.g., GPT-4). |
| **ChatGPT** | The product: chat interface, memory, plugins, and UX wrapped around the model. |

- **Why it's confusing:** Most people only ever interact with ChatGPT, so they assume the two are the same thing.
- **When it matters:** Developers use GPT via API (no chat UI, no memory by default). End users use ChatGPT (the full product experience).
- **Example:** You can call GPT-4 through the API with zero chat history. That's not "using ChatGPT."
- **Common mistake:** Saying "ChatGPT's API." There is no such thing; it's the GPT model's API.

### 6. Temperature vs Top-P

| | |
|---|---|
| **Temperature** | Scales the entire probability distribution to control randomness. |
| **Top-P (nucleus sampling)** | Truncates the distribution to the smallest set of tokens whose cumulative probability reaches P. |

- **Why it's confusing:** Both are "randomness knobs" for generation.
- **When it matters:** When tuning creative vs. deterministic output. They interact, and adjusting both without understanding each can give unpredictable results.
- **Example:** Temperature 0.9 + Top-P 1.0 gives broad, creative sampling. Temperature 0.9 + Top-P 0.3 is creative but restricted to only the most likely tokens.
- **Common mistake:** Cranking both high at once, expecting more control. It usually just adds chaos.

### 7. Token vs Word

| | |
|---|---|
| **Token** | The model's basic unit of text (subword chunks). |
| **Word** | A human linguistic unit. |

- **Why it's confusing:** For simple English words it's often roughly 1:1, so people assume they're equivalent.
- **When it matters:** Pricing, context limits, and rate limits are all token-based, not word-based.
- **Example:** "Tokenization" might split into "Token" + "ization": one word, two tokens.
- **Common mistake:** Estimating cost by word count. Token count (often ~1.3x word count) is what actually bills you.

---

## Retrieval & Knowledge

### 8. RAG vs Fine-Tuning

| | |
|---|---|
| **RAG** | Retrieves external knowledge at query time, with no weight changes. |
| **Fine-tuning** | Retrains the model's weights on new data. |

- **Why it's confusing:** Both are "ways to make the model know more."
- **When it matters:** RAG → fast-changing, factual, document-heavy knowledge. Fine-tuning → changing tone, behavior, format, or domain reasoning style.
- **Example:** A legal chatbot that needs today's case law → RAG. A chatbot that needs to "sound like a senior partner" → fine-tuning.
- **Common mistake:** Fine-tuning a model to "add facts." Facts go stale; RAG handles that far better.

### 9. Embedding vs Vector

| | |
|---|---|
| **Embedding** | The process/technique of converting data into a numeric representation. |
| **Vector** | The output: the actual array of numbers. |

- **Why it's confusing:** People use them as synonyms in casual speech.
- **When it matters:** When talking architecture: "we embed the text" (verb/process) vs. "we store the vector" (noun/result).
- **Example:** "The embedding model converts text into a 1536-dimension vector." One sentence, both terms, both correct.
- **Common mistake:** Saying "vector model" instead of "embedding model." The model embeds; the vector is what it produces.

### 10. Vector Database vs Knowledge Graph

| | |
|---|---|
| **Vector Database** | Stores embeddings and retrieves by similarity. |
| **Knowledge Graph** | Stores entities and the explicit relationships between them. |

- **Why it's confusing:** Both are "ways to store knowledge for AI to query."
- **When it matters:** Fuzzy, semantic similarity search → vector DB. Precise relationship reasoning ("who reports to whom") → knowledge graph.
- **Example:** "Find documents similar to this one" → vector DB. "Find all employees who report to someone in Finance" → knowledge graph.
- **Common mistake:** Using a vector DB for relationship-heavy queries. It can't reliably answer multi-hop relational questions.

### 11. Similarity Search vs Semantic Search

| | |
|---|---|
| **Similarity Search** | Pure vector-distance matching (cosine similarity, etc.). |
| **Semantic Search** | A broader system that incorporates meaning and intent, often combining similarity search with ranking, filters, or hybrid methods. |

- **Why it's confusing:** Semantic search is often implemented using similarity search, so the terms blur.
- **When it matters:** When designing a search system. Similarity search is one component; semantic search is the user-facing capability.
- **Example:** Pure similarity search might return "Apple the fruit" for a query about "Apple the company" if the vectors are close. Semantic search systems add context and ranking to avoid that.
- **Common mistake:** Calling raw cosine-similarity retrieval "semantic search." It's a building block, not the whole system.

### 12. Dense Retrieval vs Sparse Retrieval

| | |
|---|---|
| **Dense Retrieval** | Uses embeddings to find conceptually similar text. |
| **Sparse Retrieval** | Uses keyword/term matching (e.g., BM25, TF-IDF). |

- **Why it's confusing:** Both are "retrieval methods" used in RAG pipelines.
- **When it matters:** Conceptual or paraphrased queries → dense. Exact keyword, legal, or code search → sparse. The best systems use both (hybrid retrieval).
- **Example:** Searching "car problems" and finding a doc about "automobile issues" is dense retrieval working. Searching an exact product SKU is sparse retrieval winning.
- **Common mistake:** Going all-in on dense retrieval and losing exact-match accuracy for codes, IDs, or names.

---

## Agents & Automation

### 13. Agent vs Workflow

| | |
|---|---|
| **Agent** | Decides its own next steps using reasoning. |
| **Workflow** | Follows a fixed, predefined sequence. |

- **Why it's confusing:** Both "automate a process."
- **When it matters:** Predictable, repeatable task → workflow (cheaper, more reliable). Open-ended, judgment-based task → agent.
- **Example:** "Send invoice every Friday" is a workflow. "Investigate why revenue dropped and decide what to check next" is an agent.
- **Common mistake:** Calling every LLM-powered automation an "agent." Most are just workflows with an LLM step.

### 14. Autonomous vs Automated

| | |
|---|---|
| **Automated** | Follows fixed, predefined rules with no decision-making. |
| **Autonomous** | Makes independent decisions based on context and reasoning. |

- **Why it's confusing:** Both mean "runs without a human."
- **When it matters:** Marketing vs. reality. Many "autonomous agents" are really automated scripts with an LLM bolted on.
- **Example:** A cron job emailing a report is automated. An agent that decides whether a report is even needed today is autonomous.
- **Common mistake:** Overselling automation as autonomy, which sets the wrong expectations for what the system can handle.

### 15. Reflection vs Self-Correction

| | |
|---|---|
| **Reflection** | The model evaluates or critiques its own output. |
| **Self-Correction** | The model acts on that critique to produce a better output. |

- **Why it's confusing:** They're sequential steps of the same loop, so people merge them into one idea.
- **When it matters:** When designing agent loops. Reflection without self-correction is just commentary; you need both for real improvement.
- **Example:** "This answer is missing a citation" is reflection. Regenerating the answer with the citation added is self-correction.
- **Common mistake:** Building a "reflection step" that never feeds back into generation. That's wasted compute with no improvement.

---

## Memory & Context

### 16. Context Window vs Memory

| | |
|---|---|
| **Context Window** | The token limit the model can "see" in one session. |
| **Memory** | Information that persists across sessions. |

- **Why it's confusing:** Both relate to "what the model remembers," but the context window resets and memory doesn't.
- **When it matters:** Building a chatbot? The context window decides conversation length. Memory decides whether it remembers you tomorrow.
- **Example:** A chat product's memory feature doesn't expand the context window. It injects saved facts back into a fresh context window each time.
- **Common mistake:** Assuming a bigger context window means the model "remembers" you. It doesn't, once the session ends.

### 17. Long-Term Memory vs Context Window

| | |
|---|---|
| **Context Window** | The temporary working memory for one session. |
| **Long-Term Memory** | A separate persistent store that the system retrieves from and feeds back into context. |

- **Why it's confusing:** Both feel like "what the model remembers."
- **When it matters:** When designing personalized AI products. Long-term memory needs its own storage and retrieval system; it doesn't just "grow" the context window.
- **Example:** A coding assistant that remembers your preferred code style across projects is long-term memory feeding facts back into a fresh context window each time.
- **Common mistake:** Assuming a long context window equals long-term memory. Without a memory architecture, everything is forgotten once the session ends.

---

## APIs, Tools & Output

### 18. MCP vs API

| | |
|---|---|
| **API** | A general interface contract that lets two systems talk. |
| **MCP (Model Context Protocol)** | A standardized protocol specifically for exposing tools and context to LLMs. |

- **Why it's confusing:** MCP is built on API-like communication, so people think it's "just another API."
- **When it matters:** One-off integration → API. Something reusable across multiple AI agents/clients → MCP.
- **Example:** A weather API returns JSON for any app. An MCP server exposes that same data in a way any LLM client (Claude, etc.) can discover and use automatically.
- **Common mistake:** Thinking MCP replaces APIs. It doesn't; MCP often wraps APIs to make them LLM-consumable.

### 19. Tool Calling vs Function Calling

| | |
|---|---|
| **Function Calling** | The specific term/implementation (popularized by OpenAI) for invoking a single defined function. |
| **Tool Calling** | The broader concept: functions, APIs, plugins, retrieval, code execution, etc. |

- **Why it's confusing:** Function calling was the first popularized version, so it became the generic term.
- **When it matters:** Cross-provider work. Claude, Gemini, and others use "tool calling" as the umbrella term; "function calling" is narrower.
- **Example:** A "tool" can be a calculator function, a web search, or a database query. Function calling usually refers to just the function-style invocation.
- **Common mistake:** Using the terms interchangeably in technical docs, which confuses readers across different model providers.

### 20. Structured Output vs JSON Mode

| | |
|---|---|
| **JSON Mode** | Guarantees the output is valid JSON, but not any specific shape. |
| **Structured Output** | Enforces a specific schema (defined fields, types, structure). |

- **Why it's confusing:** Both sound like "the model returns clean, parseable data."
- **When it matters:** Production pipelines. JSON mode alone can still give you wrong or missing fields; structured output enforces the exact contract your code expects.
- **Example:** JSON mode might return `{"result": "yes"}` when you expected `{"status": "approved", "confidence": 0.9}`. Structured output forces that exact shape.
- **Common mistake:** Relying on JSON mode alone for critical pipelines, then writing brittle code to handle unexpected shapes.

---

## Evaluation & Quality

### 21. Precision vs Recall

| | |
|---|---|
| **Precision** | Of what you retrieved, how much was relevant. |
| **Recall** | Of all relevant items that exist, how many you retrieved. |

- **Why it's confusing:** Both sound like the "accuracy" of a retrieval system.
- **When it matters:** Search engines often favor precision (top results matter). Legal and medical search favors recall (you can't miss anything).
- **Example:** Retrieving 3 docs, all relevant, is high precision. But if 10 relevant docs existed, recall is low.
- **Common mistake:** Optimizing only for precision in RAG systems, which leads to confident answers built on incomplete context.

### 22. Accuracy vs Precision

| | |
|---|---|
| **Accuracy** | Overall correctness across all predictions (right vs. total). |
| **Precision** | Correctness specifically among the positive predictions. |

- **Why it's confusing:** Both sound like "how often is the model right."
- **When it matters:** Imbalanced datasets. Accuracy can be misleading; precision (together with recall) tells a sharper story.
- **Example:** A spam filter that marks everything "not spam" can hit 95% accuracy if spam is rare, yet it catches 0% of actual spam (recall of 0).
- **Common mistake:** Reporting only accuracy on imbalanced classification tasks. It hides real performance issues.

### 23. Hallucination vs Bias

| | |
|---|---|
| **Hallucination** | The model confidently generates false or fabricated information. |
| **Bias** | The model's outputs are systematically skewed toward certain patterns, viewpoints, or groups. |

- **Why it's confusing:** Both are "the model gets it wrong," but one is about truth and the other about fairness/skew.
- **When it matters:** Debugging output errors. Fact-check for hallucination, audit for bias; the fixes are different.
- **Example:** A model citing a fake research paper is hallucination. A model consistently associating certain job titles with one gender is bias.
- **Common mistake:** Lumping all "wrong" outputs under "hallucination." Bias often needs dataset-level fixes, not fact-checking.

---

## Production & Performance

### 24. Latency vs Response Time

| | |
|---|---|
| **Latency** | Time until the first token/byte arrives. |
| **Response Time** | Total time until the entire response is complete. |

- **Why it's confusing:** Both feel like "how fast is it," but one measures a starting point and the other a full journey.
- **When it matters:** Chat UIs care about latency (it feels instant). Batch jobs care about response time (total throughput).
- **Example:** A model with 200ms latency but a 10-second response time feels fast, because streaming starts quickly even though the full answer takes long.
- **Common mistake:** Optimizing response time and wondering why users still say the app "feels slow." Latency was ignored.

### 25. Monitoring vs Observability

| | |
|---|---|
| **Monitoring** | Tracking known, predefined metrics (latency, error rate, token usage). |
| **Observability** | The ability to debug unknown issues using logs, traces, and system internals. |

- **Why it's confusing:** Both are "watching the system."
- **When it matters:** Monitoring tells you something broke. Observability tells you why it broke.
- **Example:** Monitoring shows latency spiked at 2pm. Observability lets you trace it to a specific slow tool call inside an agent chain.
- **Common mistake:** Having dashboards (monitoring) but no tracing (observability). You see the symptom, never the cause.

---

## Quick Reference Table

| # | Pair | One-line distinction |
|---|------|----------------------|
| 1 | Training vs Inference | Adjusting weights vs. using the trained model |
| 2 | Fine-tuning vs Prompt Engineering | Changing the model vs. changing the input |
| 3 | Open Source vs Open Weight | Everything released vs. only the weights |
| 4 | Quantization vs Compression | One technique vs. the whole category |
| 5 | GPT vs ChatGPT | The model vs. the product |
| 6 | Temperature vs Top-P | Scales randomness vs. truncates the candidate pool |
| 7 | Token vs Word | What the model processes and bills vs. a human unit |
| 8 | RAG vs Fine-Tuning | Retrieve knowledge at query time vs. retrain weights |
| 9 | Embedding vs Vector | The process vs. the output |
| 10 | Vector DB vs Knowledge Graph | Similarity lookup vs. explicit relationships |
| 11 | Similarity vs Semantic Search | A building block vs. the full system |
| 12 | Dense vs Sparse Retrieval | Meaning-based vs. keyword-based |
| 13 | Agent vs Workflow | Decides its own steps vs. fixed steps |
| 14 | Autonomous vs Automated | Makes decisions vs. follows rules |
| 15 | Reflection vs Self-Correction | Critique vs. acting on the critique |
| 16 | Context Window vs Memory | Per-session limit vs. persists across sessions |
| 17 | Long-Term Memory vs Context Window | Persistent store vs. temporary working memory |
| 18 | MCP vs API | Protocol for LLM tools vs. general interface |
| 19 | Tool vs Function Calling | Broad concept vs. narrower function-style call |
| 20 | Structured Output vs JSON Mode | Enforced schema vs. just valid JSON |
| 21 | Precision vs Recall | Relevance of results vs. coverage of relevant items |
| 22 | Accuracy vs Precision | Overall correctness vs. correctness of positives |
| 23 | Hallucination vs Bias | False information vs. systematic skew |
| 24 | Latency vs Response Time | Time to first token vs. time to complete |
| 25 | Monitoring vs Observability | Knowing something broke vs. knowing why |
