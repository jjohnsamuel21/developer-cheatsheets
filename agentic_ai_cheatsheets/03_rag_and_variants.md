# RAG & Variants — Study Cheatsheet

> Retrieval-Augmented Generation: ground LLM output in external, up-to-date, or private data instead of relying on parametric memory.

---

## 1. Naive RAG — the baseline pipeline

```
Query → Embed → Vector search → Top-K chunks → Stuff into prompt → LLM → Answer
```

- [ ] **Why RAG** — reduces hallucination, adds fresh/private knowledge, avoids fine-tuning cost, cites sources.
- [ ] **Document ingestion pipeline** — load → clean → chunk → embed → index.
- [ ] **Chunking strategies**:
  - Fixed-size (token/char count, with overlap)
  - Recursive/structure-aware (split on headers, paragraphs first)
  - Semantic chunking (split at embedding-similarity boundaries)
  - Document-aware (respect tables, code blocks, markdown structure)
- [ ] **Chunk size/overlap tradeoffs** — too small: loses context; too large: dilutes relevance, wastes tokens.
- [ ] **Embedding models** — OpenAI text-embedding-3, Cohere embed-v3, BGE, E5, Voyage AI, Matryoshka embeddings (variable dimension).
- [ ] **Vector databases** — Pinecone, Weaviate, Qdrant, Milvus, pgvector, Chroma, FAISS (library not DB). Know: HNSW vs IVF indexing tradeoffs (recall vs speed).
- [ ] **Similarity metrics** — cosine, dot product, Euclidean — when each applies.

---

## 2. Retrieval Quality Improvements

- [ ] **Hybrid search** — dense (vector) + sparse (BM25/keyword) combined, fused via Reciprocal Rank Fusion (RRF).
- [ ] **Reranking** — cross-encoder rerank of top-N candidates for precision (Cohere Rerank, BGE-reranker, ColBERT).
- [ ] **Query transformation**:
  - Query expansion / rewriting (LLM rewrites vague query)
  - HyDE (Hypothetical Document Embeddings — generate a fake answer, embed that instead of the raw query)
  - Multi-query (generate N query variants, union results)
  - Step-back prompting (ask broader question first)
- [ ] **Metadata filtering** — filter by date/source/tags before or alongside vector search.
- [ ] **Parent-child / small-to-big retrieval** — embed small chunks for precision, return larger parent chunk for context.
- [ ] **Contextual retrieval (Anthropic pattern)** — prepend chunk-specific context (generated once at ingest) to each chunk before embedding, boosts retrieval accuracy significantly.
- [ ] **Late chunking** — embed full document first, chunk in embedding space (preserves long-range context).

---

## 3. Generation-Side Improvements

- [ ] **Prompt construction with retrieved context** — ordering (most relevant near the query), source attribution/citations.
- [ ] **Lost-in-the-middle problem** — LLMs attend less to info in the middle of long context; put critical chunks at start/end.
- [ ] **Grounding / faithfulness enforcement** — instruct model to answer only from context, say "I don't know" if absent.
- [ ] **Citation generation** — inline citations mapped back to source chunks.
- [ ] **Context compression** — summarize/filter retrieved chunks before feeding to LLM to cut tokens (LLMLingua, recomp).

---

## 4. RAG Architecture Variants

- [ ] **Agentic RAG** — LLM decides IF/WHEN/WHAT to retrieve (vs always-retrieve), can issue multiple retrieval rounds, reformulate queries, choose between tools/sources.
- [ ] **Corrective RAG (CRAG)** — grade retrieved docs for relevance; if poor, fall back to web search or query rewrite.
- [ ] **Self-RAG** — model trained to emit reflection tokens deciding when to retrieve and critiquing its own output.
- [ ] **GraphRAG** — build knowledge graph from corpus (entities + relations), retrieve via graph traversal/community summaries instead of pure vector similarity. Strong for multi-hop/global questions ("summarize themes across all docs").
- [ ] **Hybrid GraphRAG + vector** — combine graph traversal for structure with vector search for semantic recall.
- [ ] **Multi-hop RAG** — iterative retrieval where each hop's answer informs the next query (for questions needing chained facts).
- [ ] **Long-context RAG vs retrieval RAG** — with 1M+ token context windows, sometimes "stuff everything" beats retrieval for smaller corpora; know the cost/latency tradeoff.
- [ ] **RAG over structured data** — text-to-SQL, RAG over tables/APIs, not just unstructured text.
- [ ] **Multi-modal RAG** — retrieve/reason over images, tables, charts (e.g. ColPali visual retrieval, avoids lossy OCR).

---

## 5. Evaluation (cross-ref file 02)

- [ ] Retrieval metrics: Recall@K, Precision@K, MRR (Mean Reciprocal Rank), NDCG.
- [ ] Generation metrics: Faithfulness, Answer Relevance (RAGAS).
- [ ] End-to-end: task success, human eval.

---

## 6. Production Concerns

- [ ] **Indexing pipeline freshness** — incremental updates vs full reindex, handling deletes/edits.
- [ ] **Multi-tenancy** — namespace/metadata isolation per customer in shared vector DB.
- [ ] **Access control** — retrieval must respect document-level permissions (don't leak across users).
- [ ] **Caching** — cache embeddings, cache frequent query results.
- [ ] **Cost** — embedding costs at ingest scale, storage costs, query-time reranking latency/cost.
- [ ] **Latency budget** — retrieval + rerank + generation all add up; know where to cut.

---

## 7. Latest / 2025-2026

- [ ] **Agentic RAG as default architecture** — static pipelines giving way to LLM-orchestrated retrieval loops.
- [ ] **RAG vs long-context vs fine-tuning** — know when each wins: RAG for dynamic/large/attributable knowledge, long-context for smaller corpora needing full-doc reasoning, fine-tuning for style/format/domain-specific behavior (not for facts).
- [ ] **RAG + MCP** — retrieval exposed as an MCP tool/resource rather than hardcoded pipeline, lets any agent access it.
- [ ] **Real-time / streaming RAG** — retrieval against live-updating sources (search APIs, DB queries) vs static index.
- [ ] **Small embedding models / on-device RAG** — privacy-driven local retrieval.

---

## Interview Angles to Prep

1. Design a RAG system for internal company docs with access control — full pipeline.
2. Naive RAG failing on multi-hop questions — how do you fix it (GraphRAG / multi-hop / agentic RAG)?
3. Chunking strategy tradeoffs for legal contracts vs chat logs vs code.
4. Retrieval returns relevant-looking but wrong chunks — debug methodology.
5. RAG vs fine-tuning vs long-context — how do you decide for a given use case?
