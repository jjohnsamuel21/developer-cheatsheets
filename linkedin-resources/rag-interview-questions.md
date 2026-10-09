# 40 RAG Interview Questions

From basic concepts to production debugging. Not just definitions.

**Systems covered:** Parsing, Chunking, Embeddings, Retrieval, Reranking, Context, Generation, Evaluation.

> **Source:** Reformatted to Markdown from "40 RAG Interview Questions" (Day 2 of the AI Engineering Interview Series) by Devadharshani A. Content and credit belong to the original author.

## Contents

1. [RAG fundamentals (Q1–Q4)](#rag-fundamentals)
2. [Document processing (Q5–Q8)](#document-processing)
3. [Chunking deep dive (Q9–Q12)](#chunking-deep-dive)
4. [Embeddings and search (Q13–Q16)](#embeddings-and-search)
5. [Retrieval strategies (Q17–Q20)](#retrieval-strategies)
6. [Reranking and query transformation (Q21–Q24)](#reranking-and-query-transformation)
7. [Context and generation (Q25–Q28)](#context-and-generation)
8. [Failure modes (Q29–Q32)](#failure-modes)
9. [RAG evaluation (Q33–Q36)](#rag-evaluation)
10. [Advanced and scenario questions (Q37–Q40)](#advanced-and-scenario-questions)
11. [Debugging framework](#debugging-framework-your-rag-answer-is-wrong)
12. [How to structure your interview answers](#how-to-structure-your-interview-answers)
13. [Closing thought](#closing-thought)

---

## RAG fundamentals

### Q1. What is RAG?

Retrieval-Augmented Generation connects an LLM to a retrieval layer. Instead of answering only from its internal weights, the system first retrieves external documents that match the query and uses them to build the prompt context.

```text
Query → Retriever (vector / keyword DB) → LLM → Grounded answer
```

> **Core concept:** Retrieve relevant knowledge at inference time instead of trying to encode everything in the model's parameters.

### Q2. What are the main components?

A production RAG pipeline has two operational phases:

| Phase | Flow |
|-------|------|
| **1. Indexing (offline)** | Docs → Parse → Chunk → Embed |
| **2. Querying (online)** | Query → Retrieve → Rerank → LLM |

Both phases connect through a vector index or database.

> **Engineering tip:** Optimizing the LLM prompt without fixing the indexing, parsing, and retrieval layers is a common design error.

### Q3. Indexing vs retrieval

These phases happen at different times in the lifecycle:

- **Indexing (offline):** prepares the documents, cuts them into chunks, computes embedding vectors, and indexes them in a database.
- **Retrieval (online):** triggered by a user query. Computes the query embedding, searches for the closest matches, and builds the context.

> **Interview insight:** If retrieval quality is poor, replacing the LLM will not fix your system. Garbage retrieval means poor context, which means a poor answer.

### Q4. Why not send the whole file?

Sending entire large documents into the context window causes several problems.

| Whole 500-page file | RAG context (5 chunks) |
|---------------------|------------------------|
| High latency, high cost, noise | Low latency, low cost, precise |

> **Takeaway:** RAG is not about giving the model more data. It's about supplying the right details at the right time.

---

## Document processing

### Q5. Why is chunking necessary?

Embedding a large, multi-topic document as a single vector makes retrieval coarse and noisy.

```text
Handbook doc → one blended vector (leave policy + payroll + insurance)
vs.
Handbook doc → Leave Policy vector | Payroll vector | Insurance vector → precise match
```

> **Reason:** Chunking breaks documents into topic-focused blocks, so vector similarity matches specific details instead of document averages.

### Q6. What is fixed-size chunking?

Fixed-size chunking splits text strictly by predefined token or character counts, regardless of document layout.

```text
Chunk 1: tokens 1–500
Chunk 2: tokens 401–900   (100-token overlap)
```

> **Limitation:** It is simple to write, but it can cut lists, tables, or sentences in the middle.

### Q7. What is semantic chunking?

Instead of splitting only by token count, semantic chunking finds the document's natural boundaries:

- Chapter or section headings
- Markdown code blocks or lists
- Paragraph and sentence endings
- Shifts in embedding similarity between sentences

> **Why it helps:** Chunks that represent one coherent idea are easier to retrieve and give the LLM cleaner context.

### Q8. How do you choose chunk size?

There is no universal optimal chunk size. It depends on the layout of your corpus:

- **Legal text:** larger chunks, to preserve complete clauses.
- **Code:** split at class or function boundaries.
- **FAQs:** keep each question and answer together as one chunk.

> **Design rule:** Don't copy tutorial settings. Benchmark different sizes (for example 256 vs 512 tokens) against your real query distribution.

---

## Chunking deep dive

### Q9. Why use chunk overlap?

Overlap repeats key tokens at adjacent boundaries to keep meaning continuous. Without it, a sentence split across two chunks loses context. For example, "Employees can claim travel expenses if..." in one chunk and "...the trip was approved by their manager" in the next.

- **Pro:** preserves context across sentence boundaries.
- **Con:** uses more storage and more prompt tokens.

> **Rule of thumb:** Start with 10–20% overlap (for example 50 tokens for 256-token chunks) for continuous prose.

### Q10. What is parent-child chunking?

It separates the small text unit used for vector search from the larger text supplied to the LLM.

```text
Parent block (context sent to LLM)
├── Child 1 (embedded for search)
├── Child 2
└── Child 3
```

> **Benefit:** Child chunks make search matching accurate. Parent blocks give the reasoning model the logical context it needs.

### Q11. How should you chunk tables?

Converting a table into plain text strings destroys the row and column relationships and confuses the model. For example, `Product Price A 100 B 120` is ambiguous.

| Flat text (bad) | Table-aware (good) |
|-----------------|--------------------|
| `"Product Price A 100 B 120"` | `[{"row": 1, "col": "A"}]` and similar structures |

> **Solution:** Use structural parsers that keep coordinates explicit, such as Markdown tables or JSON objects.

### Q12. How do you handle PDF layout parsing?

A PDF is a formatting layout, not structured data. To prepare PDFs for chunking:

- Filter out header, footer, and page-number noise.
- Reconstruct multi-column text correctly.
- OCR scanned images to capture text in graphics.
- Attach metadata containing section headers.

> **Lesson:** Poor PDF extraction guarantees broken search relevance before your chunking algorithm even runs.

---

## Embeddings and search

### Q13. What is the role of embeddings in RAG?

Embeddings translate both text queries and database documents into the same high-dimensional vector space.

```text
"Vacation days" query → embedding model → [0.12, -0.43, ...] → vector database match
```

> **Critical path:** The embedding model is the foundation of retrieval quality. A weak model returns irrelevant chunks.

### Q14. What is vector similarity search?

Comparing document vectors against the query vector using a distance metric:

| Metric | What it measures |
|--------|------------------|
| **Cosine similarity** | Angle between vectors, ignoring magnitude |
| **Dot product** | Angle and length; efficient for normalized (unit) vectors |
| **Euclidean distance** | Straight-line distance |

> **Purpose:** Vector databases run these metrics to quickly return nearest-neighbor candidates.

### Q15. What is ANN search?

Approximate Nearest Neighbor (ANN) search trades a small amount of accuracy for large speed gains. Instead of comparing the query to every record, it groups vectors using navigation graphs or trees.

- **HNSW:** navigation graphs that traverse layers of nodes.
- **IVF:** buckets the search space into local clusters.

> **Interview insight:** We choose speed and scalability over exact precision, because real-world RAG needs low query latency.

### Q16. What is the impact of broken embeddings?

A weak embedding model compromises the entire retrieval layer:

```text
Broken embeddings → Wrong document match → Hallucinated answer
```

> **Debugging focus:** When RAG output fails, inspect and test the vector similarity scores before changing the LLM prompt.

---

## Retrieval strategies

### Q17. What is Top-K retrieval?

Top-K is the number of candidate chunks returned by the vector search. Passing raw Top-K results straight into the prompt is risky, so a more robust workflow adds a validation step:

```text
Stage 1: Top-20 → Reranker (filters noise) → Stage 2: Top-5 context
```

> **Benefit:** The retriever targets high recall, and the reranker optimizes precise document selection for the prompt.

### Q18. Why can a high Top-K hurt RAG?

Adding too many chunks to the context lowers answer quality:

- **Token bloat:** sharply increases input API costs.
- **Attention dilution:** the LLM overlooks key facts.
- **Noise integration:** irrelevant or conflicting statements get injected.

> **Fact:** Higher retrieval recall does not mean better answers. Relevance filtering is required.

### Q19. What is metadata filtering?

Applying hard, SQL-like filters to narrow the search scope before matching vector similarity.

```text
User query + metadata filter (year = 2025) → vector search over that subset only
```

> **Benefits:** Enforces strict access control, lowers search latency, and prevents matching errors.

### Q20. What is hybrid search?

Hybrid search combines semantic similarity with lexical keyword matching (BM25).

```text
Query ├→ Dense vector (concepts)      ┐
      └→ Lexical BM25 (IDs / exact)   ┴→ Reciprocal Rank Fusion (RRF)
```

> **Rule of thumb:** Vector search captures meaning. Keyword search captures product codes, names, and error IDs accurately.

---

## Reranking and query transformation

### Q21. What is reranking?

Reranking runs a cross-encoder model to evaluate how well each query and retrieved-document pair actually match. Unlike fast approximate nearest-neighbor search, a reranker spends more compute to optimize precision.

```text
Retrieved Top-20 → Cross-encoder (computes relevance) → High-precision Top-5
```

> **Why:** The vector database provides speed and recall. The cross-encoder reranker ensures context relevance.

### Q22. Why use two-stage retrieval?

Two stages separate the two goals of retrieval:

| Stage | Model | Strength |
|-------|-------|----------|
| **Stage 1** | Bi-encoder (dense vector query) | Extremely fast, targets high **recall** so facts aren't missed |
| **Stage 2** | Cross-encoder | Slower but highly accurate, targets **precision** to filter noise |

> **Standard practice:** This combination optimizes both serving speed and prompt accuracy, and lowers inference cost.

### Q23. What is query rewriting?

Translating the user's query into the terminology used by the indexed documents. If a user asks "How much time off can I take after baby?" and the document says "parental leave policy":

```text
"time off after baby" → Rewriter LLM → "parental leave policy"
```

> **Objective:** Align user wording with indexing terminology to improve recall.

### Q24. What is query expansion?

Query expansion generates multiple search variations to capture synonyms and different phrasings. For example, "remote work policy" expands to "work from home guidelines", "telecommuting rules", and "hybrid schedules".

- **Pro:** increases recall.
- **Con:** adds search latency and extra vector database queries.

> **System rule:** Use expansion only if recall is low and your latency budget allows parallel queries.

---

## Context and generation

### Q25. What is context construction?

Building the final prompt context from the retrieved chunks:

```text
Retrieved chunks → Context optimizer (deduplicate, threshold, sort) → Evidence-based prompt
```

> **Importance:** Don't just concatenate chunks. Deduplicate, sort by relevance, and add layout tags for clarity.

### Q26. Why does chunk ordering matter?

Concatenating retrieved chunks in random order degrades generation quality. Common ordering strategies:

- Put the most relevant evidence at the top or bottom of the prompt to avoid the "lost-in-the-middle" problem.
- Sort chunks chronologically for logs or conversations.
- Group chunks that come from the same source document.

> **Goal:** Shape the context so the model can parse and reason over it easily.

### Q27. What should a RAG prompt contain?

A production-grade prompt template defines its parts explicitly:

- **System role:** defines behavior and limits.
- **Grounding rules:** prevent reasoning outside the context.
- **Context tags:** clear XML markers such as `<context>`.
- **Query block:** where the user's question goes.

> **Example constraint:** "Answer using only the context below. If the context does not support the answer, reply: 'Information not found.'"

### Q28. How do citations help?

Citations map claims in the generated answer back to the source chunks. For example: "leave limit is 20 days [HR Policy, p. 4]".

```text
Source chunk: HR_Policy.pdf (id: 42) → Answer: "Limit is 20 days [Source: 42]"
```

> **Warning:** Citations build user trust, but engineers must check that the cited sources actually support the claims.

---

## Failure modes

### Q29. How do you debug irrelevant chunks?

If retrieval returns bad candidates, debug the search stack step by step:

1. Verify document parsing extracted clean text.
2. Check whether chunk sizes are too large or too small.
3. Test whether the query's wording matches the embedding vocabulary.
4. Add metadata pre-filtering to narrow the search space.

> **First action:** Make sure the target information is actually present in the source files before changing any search parameters.

### Q30. Right context, wrong answer?

If retrieval succeeds but the answers are still wrong, debug the generation layer:

- The retrieved chunk lacks surrounding sentence context.
- Conflicting chunks confuse the prompt logic.
- The prompt allows the model too much guessing.

> **Debugging focus:** Isolate your system. Test retrieval quality (recall) separately from generation quality (faithfulness).

### Q31. How do you debug high latency?

Break the query pipeline into separate phases to find the bottleneck:

```text
Vector search 50ms  →  Reranker 350ms  →  LLM generation 1200ms
```

> **Rule:** Isolate bottlenecks first. Then speed up the vector index, restrict the reranker's candidate pool, and stream output tokens.

### Q32. How do you reduce RAG costs?

Input context tokens are the largest hidden cost in production. Reduce them with:

- **Rerank and filter:** lower the number of Top-K chunks in context.
- **Context compression:** summarize or strip filler from retrieved text.
- **Semantic caching:** reuse answers for repeated queries.

```text
Retrieve broadly → Rerank → Compress → Send only top evidence → LLM
```

---

## RAG evaluation

### Q33. How do you evaluate RAG?

Don't test only final answers. Benchmark three aspects separately to isolate where the pipeline fails:

- **Retrieval accuracy:** precision, recall, and context coverage.
- **Generation quality:** correctness, complete reasoning, and style.
- **Faithfulness:** verifying that answers stay within the grounding constraints.

> **Standard framework:** Evaluating each layer independently isolates failures and ensures prompt edits don't break search logic.

### Q34. What is retrieval relevance?

Retrieval relevance measures how much of the retrieved content is actually useful for the user's query.

```text
Query: "Maternity leave policy?"

1. Maternity handbook section  → relevant
2. Benefits handbook           → relevant
3. Office dress code           → noise
4. Cafeteria guidelines        → noise
```

> **Relevance metric:** A pipeline that regularly returns noise chunks like 3 and 4 has a retrieval precision problem.

### Q35. What is faithfulness in RAG?

Faithfulness measures whether the generated answer is supported only by the retrieved chunks. If the context says "vacation is 20 days" and the answer says "vacation is 20 days and carries over for 10", but the chunks contain no carry-over information, the answer is unfaithful.

> **Crucial distinction:** An answer can be true in the real world and still be unfaithful if the retrieved chunks don't support it.

### Q36. What is a golden dataset?

A golden dataset is a curated regression test suite made of representative user queries, reference document keys, and expected outputs.

```text
Golden query → RAG pipeline run → Evaluate output → Factuality score
```

> **Methodology:** Run golden-dataset evaluations whenever you change chunk sizes, embeddings, or prompts.

---

## Advanced and scenario questions

### Q37. When is hybrid search better?

Use hybrid search when queries mix semantic concepts and exact identifiers:

- **Concept matching:** "how do I request vacation leaves?" (dense semantic match)
- **Lexical matching:** "error code AUTH-403" (exact BM25 match)

> **Selection rule:** Don't guess. Analyze production query logs. If queries contain alphanumeric codes or exact SKU names, implement hybrid search.

### Q38. When should you NOT use RAG?

RAG adds latency and ingestion cost. Avoid semantic retrieval when:

- The task is a pure text transformation (for example "format this text block").
- The query needs real-time transactional data (for example "my current credit balance?"). Use structured APIs instead.
- The model already has enough knowledge on its own.

> **Interview insight:** Use retrieval-augmented pipelines to ground answers in external evidence, not because RAG is fashionable.

### Q39. How do you secure multi-tenant RAG?

Never rely on system-prompt instructions to enforce document access. Secure it at the database layer:

```text
User (role: Sales) → ACL metadata filter: roles = [Sales, Public] → authorized chunks only
```

> **Principle:** The vector database must block unauthorized chunks before they ever reach the prompt.

### Q40. Design a production RAG system

A production-ready architecture separates search from generation:

- **Ingestion:** document parsing → chunking → embedding → vector database
- **Search:** query rewrite → hybrid search → metadata filters → cross-encoder reranker
- **Generation:** context builder → prompt template → LLM inference → response verification

> **Takeaway:** A production RAG application is not just a vector index plus an API call. It is a complete information retrieval system.

---

## Debugging framework: your RAG answer is wrong?

Follow this hierarchy to locate the fault:

| Step | Check | Question to ask |
|------|-------|-----------------|
| 1 | Source files | Does the correct information exist in the database? |
| 2 | Parsing | Was the document structure extracted cleanly? |
| 3 | Chunking | Was semantic continuity maintained? |
| 4 | Embedding | Did the vector metrics produce clean matches? |
| 5 | Retrieval | Did the correct facts make the Top-K list? |
| 6 | Reranking | Did the cross-encoder promote the target evidence? |

```text
Data → Parse → Chunk → Embed → Retrieve → Rerank → Context → LLM
```

> **Debugging axiom:** Don't debug the LLM first. Trace upstream: document extraction, vector similarity, and context filters.

## How to structure your interview answers

| Topic | What to talk about |
|-------|--------------------|
| **Improving retrieval** | Chunking, vector embeddings, metadata filters, hybrid BM25 search, cross-encoder rerankers |
| **Reducing hallucinations** | Factual grounding constraints, citation mapping, faithfulness metrics, fallback handling |
| **Lowering latency** | Approximate nearest neighbor index speed, reranking threshold caps, semantic caching, token output streaming |
| **Optimizing cost** | Document compression, input context token limits, semantic search reuse, cheap classification models |
| **System evaluation** | Context precision and recall, faithfulness assertions, direct answer relevance ratios |

Use these pillars to structure your RAG architecture answers.

## Closing thought

Don't say "I built a RAG app." Be ready to answer the engineering decisions behind it:

- Why this chunk size and overlap ratio?
- Why this embedding model and index?
- Why reranking, hybrid search, or query rewriting?
- How do you evaluate retrieval quality and secure tenants?

> Explain why your RAG system works, and how you would fix it when it doesn't.
