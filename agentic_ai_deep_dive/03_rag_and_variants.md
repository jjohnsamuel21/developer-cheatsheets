> Companion deep-dive to [03_rag_and_variants.md](../agentic_ai_cheatsheets/03_rag_and_variants.md) — one detailed subsection per checklist item.

# RAG & Variants — Deep Dive

## 1. Naive RAG — the baseline pipeline

### Why RAG

**What it is:** Retrieval-Augmented Generation (RAG) injects relevant external text into an LLM's prompt at inference time instead of relying solely on knowledge baked into model weights during training (parametric memory). This lets the model answer questions about private, proprietary, or post-training-cutoff information without retraining. It also gives you a natural mechanism for citations, since you know exactly which documents were retrieved. Fine-tuning a model to "know" new facts is expensive, slow to update, and prone to catastrophic forgetting — RAG sidesteps all of that by keeping knowledge in an external, swappable store. The tradeoff is added system complexity: you now own a retrieval pipeline, not just a prompt.

**Real-world analogy:** An open-book exam versus a closed-book exam. A student who memorized the textbook (fine-tuned model) can answer from memory but might misremember details or not know about a chapter published after they studied. A student allowed to bring the textbook and flip to the relevant page (RAG) can look up exact facts, quote them, and adapt instantly when the textbook gets a new edition.

**Practical use case:** A SaaS company builds a customer support chatbot that must answer questions using the company's constantly-updated internal knowledge base (500+ articles, updated daily). Instead of retraining a model every day, they embed and index the articles once, then retrieve relevant ones per query.

**Pseudocode / example:**
```python
def rag_answer(query: str) -> str:
    query_vector = embed(query)
    top_chunks = vector_db.search(query_vector, k=5)
    context = "\n\n".join(chunk.text for chunk in top_chunks)
    prompt = f"""Answer using only the context below.
Context:
{context}

Question: {query}
Answer:"""
    return llm.generate(prompt)
```

### Document ingestion pipeline

**What it is:** The ingestion pipeline is the offline process that transforms raw source documents (PDFs, HTML, Confluence pages, Slack exports) into a searchable index. The canonical stages are: load (pull raw bytes/text from source systems), clean (strip boilerplate, headers/footers, HTML tags, fix encoding), chunk (split into retrieval-sized units), embed (convert each chunk to a vector), and index (write vectors + metadata into a vector database). Each stage has failure modes — bad PDF extraction, chunks split mid-sentence, stale embeddings — that silently degrade retrieval quality downstream, so the pipeline needs monitoring and idempotent reruns.

**Real-world analogy:** A library's cataloging department. Books arrive (load), get cleaned of dust jackets and inserts (clean), get divided into sections with call numbers (chunk), get index cards created describing their content (embed), and get placed on shelves in a system that lets you find them by topic (index). A sloppy cataloger creates a library where books "exist" but can never be found.

**Practical use case:** A legal-tech startup ingests thousands of contracts nightly from a document management system, running OCR cleanup, clause-aware chunking, and embedding as a scheduled Airflow DAG feeding a Qdrant index used by their contract-review copilot.

**Pseudocode / example:**
```python
def ingest_pipeline(source_docs):
    for doc in source_docs:
        raw = load(doc.uri)                    # load
        text = clean_html_boilerplate(raw)      # clean
        chunks = chunk_document(text, size=500, overlap=50)  # chunk
        for chunk in chunks:
            vector = embedding_model.embed(chunk.text)        # embed
            vector_db.upsert(id=chunk.id, vector=vector,
                              metadata={"doc_id": doc.id, "source": doc.uri})  # index
```

### Fixed-size chunking

**What it is:** Splits text into chunks of a fixed number of tokens or characters (e.g., 500 tokens), typically with an overlap window (e.g., 50 tokens) between consecutive chunks so context isn't lost at boundaries. It's the simplest, cheapest, and most predictable chunking strategy, making chunk-size budgeting for the LLM context window trivial. Its weakness is that it ignores semantic or structural boundaries — a chunk can start mid-sentence or split a table in half, hurting both embedding quality and readability of retrieved context.

**Real-world analogy:** Cutting a newspaper into equal-sized strips with scissors regardless of where sentences or articles end, then taping a small overlapping strip between cuts so you don't lose words at the cut line.

**Practical use case:** A quick MVP RAG chatbot over a company wiki, where engineering time is scarce and "good enough" retrieval from naive fixed-size chunks (e.g., LangChain's `RecursiveCharacterTextSplitter` in character-count mode) is acceptable for a first release.

**Pseudocode / example:**
```python
def fixed_size_chunk(text, size=500, overlap=50):
    tokens = tokenize(text)
    chunks = []
    start = 0
    while start < len(tokens):
        end = start + size
        chunks.append(detokenize(tokens[start:end]))
        start = end - overlap  # step forward, keep overlap
    return chunks
```

### Recursive/structure-aware chunking

**What it is:** Instead of blindly cutting by character/token count, this strategy tries a hierarchy of separators — first split on document headers or `\n\n` (paragraphs), then on sentences, then on words — only falling back to a harder cut when a section is still too big for the target chunk size. This keeps semantically coherent units (a full paragraph, a full bullet list) together far more often than fixed-size chunking, at the cost of variable chunk sizes that need careful token-budget handling downstream.

**Real-world analogy:** A house mover packing boxes: first try to keep an entire room's furniture together, then a piece of furniture, then, only if it still won't fit, disassemble it into parts — rather than sawing everything into uniform-length planks regardless of what they belonged to.

**Practical use case:** LangChain's `RecursiveCharacterTextSplitter` (default separator list `["\n\n", "\n", " ", ""]`) is the default chunker for most production RAG systems over markdown/HTML documentation because it preserves natural document structure.

**Pseudocode / example:**
```python
SEPARATORS = ["\n\n", "\n", ". ", " "]

def recursive_chunk(text, max_size, seps=SEPARATORS):
    if len(text) <= max_size or not seps:
        return [text]
    sep, rest_seps = seps[0], seps[1:]
    parts = text.split(sep)
    chunks, buffer = [], ""
    for part in parts:
        if len(buffer) + len(part) <= max_size:
            buffer += sep + part
        else:
            if buffer:
                chunks.extend(recursive_chunk(buffer, max_size, rest_seps))
            buffer = part
    if buffer:
        chunks.extend(recursive_chunk(buffer, max_size, rest_seps))
    return chunks
```

### Semantic chunking

**What it is:** Splits text at points where consecutive sentences' embeddings diverge significantly, rather than at fixed structural markers. The algorithm embeds each sentence (or small window of sentences), computes similarity between adjacent sentences, and cuts wherever similarity drops below a threshold — signaling a topic shift. This produces chunks that are topically coherent regardless of document formatting, which helps when source documents have poor or no structural markup (e.g., raw transcripts). It's more expensive at ingest time since it requires embedding at sentence granularity before deciding chunk boundaries.

**Real-world analogy:** Editing a raw, unpunctuated meeting transcript into sections by listening for when the conversation topic actually changes, rather than just cutting it every 5 minutes regardless of what's being discussed.

**Practical use case:** A podcast-transcript search product chunks hour-long unstructured transcripts semantically so that each retrieved chunk corresponds to one coherent topic segment of the conversation, improving both retrieval precision and the user-facing "jump to this part" experience.

**Pseudocode / example:**
```python
def semantic_chunk(sentences, threshold=0.75):
    embeddings = [embed(s) for s in sentences]
    chunks, current = [], [sentences[0]]
    for i in range(1, len(sentences)):
        sim = cosine_similarity(embeddings[i-1], embeddings[i])
        if sim < threshold:          # topic shift detected
            chunks.append(" ".join(current))
            current = [sentences[i]]
        else:
            current.append(sentences[i])
    chunks.append(" ".join(current))
    return chunks
```

### Document-aware chunking

**What it is:** Chunking logic that understands the document's native format — markdown headers, HTML tags, code block fences, table boundaries — and refuses to split inside a semantically atomic unit like a table row, a code function, or a markdown list item. It typically uses a format-specific parser (markdown AST, HTML DOM, AST for code) rather than plain-text heuristics, ensuring a retrieved chunk is never a mangled half-table or a syntactically broken code snippet.

**Real-world analogy:** A furniture mover who knows not to saw a chair in half just because it crosses the "one box per 2 cubic feet" rule — some objects (tables, code blocks) must move as a single indivisible unit.

**Practical use case:** A developer-docs RAG assistant (e.g., for an API reference site) uses markdown-aware chunking so that a full code example and its surrounding explanation always stay in the same chunk, since a broken code snippet retrieved alone is nearly useless to a developer.

**Pseudocode / example:**
```python
def document_aware_chunk(markdown_text, max_size):
    ast = parse_markdown(markdown_text)
    chunks, buffer = [], []
    for node in ast.blocks:
        if node.type in ("table", "code_block") or node.token_len > max_size:
            if buffer:
                chunks.append(render(buffer)); buffer = []
            chunks.append(render([node]))   # atomic unit, never split
        elif sum(n.token_len for n in buffer) + node.token_len > max_size:
            chunks.append(render(buffer)); buffer = [node]
        else:
            buffer.append(node)
    if buffer:
        chunks.append(render(buffer))
    return chunks
```

### Chunk size/overlap tradeoffs

**What it is:** Chunk size controls a precision/recall-like tradeoff for the retrieval step: chunks that are too small lose surrounding context (a sentence like "it costs $500" is useless without knowing what "it" refers to), while chunks that are too large mix multiple topics into one embedding, diluting semantic focus and wasting LLM context tokens with irrelevant text. Overlap (repeating the tail of one chunk at the head of the next) mitigates the "cut mid-idea" problem at chunk boundaries but increases storage and embedding cost proportionally. Tuning this is empirical — teams typically sweep chunk sizes (e.g., 200/500/1000 tokens) against a retrieval eval set (Recall@K) to find the sweet spot for their corpus.

**Real-world analogy:** Zooming a camera lens. Zoom in too far (small chunks) and you get sharp detail but miss the surrounding scene needed to understand what you're looking at. Zoom out too far (large chunks) and the subject you care about gets lost in a busy, cluttered frame.

**Practical use case:** An e-commerce product-QA RAG system found that 300-token chunks with 15% overlap maximized Recall@5 on their eval set, versus 1000-token chunks that buried the specific answer sentence among unrelated product specs.

**Pseudocode / example:**
```python
best_config, best_score = None, 0
for size in [200, 500, 1000]:
    for overlap_pct in [0, 0.1, 0.2]:
        chunks = fixed_size_chunk(corpus, size=size, overlap=int(size*overlap_pct))
        index = build_index(chunks)
        score = evaluate_recall_at_k(index, eval_queries, k=5)
        if score > best_score:
            best_config, best_score = (size, overlap_pct), score
print("Best config:", best_config, "Recall@5:", best_score)
```

### Embedding models

**What it is:** Embedding models convert text into fixed-length dense vectors such that semantically similar text ends up close together in vector space (by cosine similarity or dot product). Production choices include OpenAI's `text-embedding-3` family, Cohere `embed-v3`, open-weight models like BGE and E5, and Voyage AI's domain-tuned embeddings. Matryoshka embeddings are trained so that truncating the vector to a smaller dimension (e.g., 1536 → 256) still preserves most of the semantic signal, letting you trade storage/speed for accuracy without re-embedding. Model choice affects retrieval quality, cost per million tokens, and whether data leaves your infrastructure (open-weight models can run on-prem).

**Real-world analogy:** A universal translator that converts any sentence into a set of GPS coordinates on a giant "meaning map," where sentences about similar things land near each other. Different translator brands (OpenAI vs Cohere vs BGE) draw the map slightly differently, and a Matryoshka-trained translator can hand you a rough low-resolution coordinate or a precise high-resolution one, your choice.

**Practical use case:** A privacy-sensitive healthcare startup uses a self-hosted BGE embedding model (rather than an external API) to ensure patient record text never leaves their VPC while still getting strong retrieval quality on clinical documents.

**Pseudocode / example:**
```python
from openai import OpenAI
client = OpenAI()

def embed_text(text: str, dim: int = 1536) -> list[float]:
    resp = client.embeddings.create(
        model="text-embedding-3-large",
        input=text,
        dimensions=dim,   # Matryoshka: request smaller vector, still usable
    )
    return resp.data[0].embedding

full_vec = embed_text("refund policy for damaged items", dim=3072)
compact_vec = embed_text("refund policy for damaged items", dim=256)  # faster/cheaper ANN search
```

### Vector databases

**What it is:** Vector databases store embeddings alongside metadata and support approximate nearest-neighbor (ANN) search at scale. Managed options (Pinecone, Weaviate Cloud, Qdrant Cloud, Milvus/Zilliz) handle sharding, replication, and filtering; `pgvector` bolts vector search onto Postgres for teams wanting one database; Chroma is popular for local/dev prototyping; FAISS is a library (not a standalone service) for in-process ANN search, meaning you must build persistence, filtering, and scaling yourself. The key internal tradeoff is indexing algorithm: HNSW (Hierarchical Navigable Small World graphs) gives high recall and fast queries but higher memory use and slower inserts; IVF (Inverted File Index, cluster-based) uses less memory and indexes faster but needs a training/clustering step and generally trades some recall for speed at very large scale.

**Real-world analogy:** HNSW is like a multi-level highway system with express lanes at each altitude — you can jump close to your destination fast, but building and maintaining all those interchanges (graph edges) costs memory. IVF is like organizing a city into a fixed set of postal zones first (clusters), then only searching within the zone(s) nearest your address — faster to set up and lighter to store, but you might miss a match sitting just across a zone boundary.

**Practical use case:** A startup at 50M+ document chunks uses Milvus with an IVF index for cost-efficient bulk search, while a smaller real-time recommendation product with under 1M chunks uses Pinecone's HNSW-backed index for maximum recall at low latency.

**Pseudocode / example:**
```python
import pinecone

pinecone.init(api_key="...", environment="us-east-1")
index = pinecone.Index("docs", metric="cosine")  # HNSW-backed under the hood

index.upsert(vectors=[
    ("chunk_1", embed("refund policy"), {"source": "faq.md"}),
])

results = index.query(
    vector=embed("how do I get a refund?"),
    top_k=5,
    filter={"source": {"$eq": "faq.md"}},
)
```

### Similarity metrics

**What it is:** Cosine similarity measures the angle between two vectors, ignoring magnitude — most embedding models are trained/normalized for cosine, making it the default choice for semantic text search. Dot product also factors in vector magnitude, which is useful when magnitude carries meaning (e.g., some models encode confidence or frequency in vector length) and is cheaper to compute than cosine (skips normalization) if vectors are pre-normalized. Euclidean (L2) distance measures straight-line distance in vector space and is more common in classical ML/clustering contexts than text embeddings, though some models (e.g., certain CLIP variants) are trained specifically for L2. Using the wrong metric for a given embedding model's training objective can silently produce poor rankings even though the index "works."

**Real-world analogy:** Comparing two arrows: cosine similarity asks "do they point in the same direction?" regardless of length; dot product asks "same direction AND how long/strong are they?"; Euclidean distance asks "how far apart are their tips?" — three different questions that can give different rankings for the same set of arrows.

**Practical use case:** A team migrating from OpenAI embeddings (trained for cosine) to a custom fine-tuned model discovers retrieval quality drops until they check the model card and learn it was trained with dot product on unnormalized vectors — switching the vector DB's configured metric fixes it.

**Pseudocode / example:**
```python
import numpy as np

def cosine_sim(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def dot_product(a, b):
    return np.dot(a, b)

def euclidean_distance(a, b):
    return np.linalg.norm(a - b)

# Match the metric to how the embedding model was trained/normalized
vector_db.create_index(metric="cosine")  # safest default for most text embedding models
```

---

## 2. Retrieval Quality Improvements

### Hybrid search

**What it is:** Hybrid search combines dense retrieval (vector similarity, good at semantic/paraphrase matching) with sparse retrieval (BM25/keyword search, good at exact terms, acronyms, product codes, and rare tokens embeddings can blur together). Results from both retrievers are fused into a single ranked list, commonly via Reciprocal Rank Fusion (RRF), which combines rankings using each result's rank position rather than raw scores (avoiding the problem that BM25 and cosine scores aren't on comparable scales). This covers each method's blind spot — vector search alone often misses exact-match queries like part numbers, while keyword search alone misses paraphrases and synonyms.

**Real-world analogy:** Searching for a person using both a facial-recognition camera (catches "looks similar to this photo," i.e., semantic match) and a name badge scanner (catches "exact ID match," i.e., keyword match) at a building entrance, then combining both signals rather than trusting only one.

**Practical use case:** An e-commerce search system uses hybrid search so a query for "SKU-48213" (exact keyword match) and a query for "comfortable running shoes for flat feet" (semantic match) both retrieve well from the same pipeline.

**Pseudocode / example:**
```python
def hybrid_search(query, k=10):
    dense_results = vector_db.search(embed(query), k=k)       # returns ranked list
    sparse_results = bm25_index.search(query, k=k)             # returns ranked list

    def rrf_score(rank, c=60):
        return 1 / (c + rank)

    fused = {}
    for rank, doc in enumerate(dense_results):
        fused[doc.id] = fused.get(doc.id, 0) + rrf_score(rank)
    for rank, doc in enumerate(sparse_results):
        fused[doc.id] = fused.get(doc.id, 0) + rrf_score(rank)

    return sorted(fused.items(), key=lambda x: -x[1])[:k]
```

### Reranking

**What it is:** A cross-encoder reranker takes the top-N candidates from an initial (fast, approximate) retrieval pass and scores each query-document pair jointly through a transformer, producing a much more accurate relevance score than the bi-encoder embeddings used for the initial ANN search. Bi-encoders embed query and document independently (enabling fast pre-computed vector search), which loses fine-grained query-document interaction signal; cross-encoders see both texts together at once, at the cost of being too slow to run over an entire corpus — hence the two-stage "retrieve cheap, rerank precisely" pattern. Common rerankers: Cohere Rerank, BGE-reranker, ColBERT (a middle-ground "late interaction" model).

**Real-world analogy:** A résumé screening funnel: an ATS keyword filter (cheap bi-encoder retrieval) quickly narrows 10,000 résumés to 50, then a human recruiter (expensive cross-encoder) carefully reads each of those 50 side-by-side against the job description to pick the final 5 — too slow to do for all 10,000, but worth it for the shortlist.

**Practical use case:** A legal document search tool retrieves 100 candidate clauses via vector search, then reranks with Cohere Rerank to surface the 5 most contextually relevant clauses, since initial vector similarity alone frequently ranks near-duplicate but legally irrelevant clauses too highly.

**Pseudocode / example:**
```python
def retrieve_and_rerank(query, k_retrieve=100, k_final=5):
    candidates = vector_db.search(embed(query), k=k_retrieve)
    pairs = [(query, doc.text) for doc in candidates]
    scores = cross_encoder_reranker.score(pairs)   # joint query-doc scoring
    ranked = sorted(zip(candidates, scores), key=lambda x: -x[1])
    return [doc for doc, score in ranked[:k_final]]
```

### Query expansion / rewriting

**What it is:** An LLM rewrites the user's raw query into a clearer, more retrieval-friendly form before it hits the vector/keyword search — expanding abbreviations, adding synonyms, fixing ambiguous pronouns, or making an underspecified query more explicit. This helps when users type short, vague, or conversationally-dependent queries ("what about the other one?") that embed poorly on their own.

**Real-world analogy:** A reference librarian who, before going to the shelves, asks a confused patron "when you say 'that thing about interest rates,' do you mean mortgage rates or Fed policy?" and reformulates the request into something a card catalog can actually match against.

**Practical use case:** A conversational support bot rewrites "can it do that too?" (referring to a prior turn about CSV export) into "does the product support CSV export in addition to PDF export?" before retrieval, dramatically improving recall on follow-up questions.

**Pseudocode / example:**
```python
def rewrite_query(raw_query, conversation_history):
    prompt = f"""Given this conversation, rewrite the last user message
into a standalone, specific search query.

History: {conversation_history}
Last message: {raw_query}
Standalone query:"""
    return llm.generate(prompt)

standalone_query = rewrite_query("can it do that too?", history)
results = vector_db.search(embed(standalone_query))
```

### HyDE (Hypothetical Document Embeddings)

**What it is:** Instead of embedding the user's literal query, HyDE asks an LLM to first generate a hypothetical, plausible-sounding answer to the query (even if it might be factually wrong), then embeds that hypothetical answer and uses it to search the vector index. The intuition is that real documents in the corpus look more like an "answer" than like a "question," so embedding a fake-but-answer-shaped text often lands closer in vector space to the true relevant document than the terse original question would.

**Real-world analogy:** Instead of describing your symptoms directly to a librarian ("headache and light sensitivity"), you first sketch a rough guess of a medical textbook paragraph that might describe your condition, then hand that sketch to the librarian — because textbook indexes are organized like textbook prose, not like a patient's complaint.

**Practical use case:** A research-assistant RAG tool over scientific papers uses HyDE because short technical queries ("effect of dopamine on decision fatigue") embed poorly compared to a hypothetical abstract-style paragraph the LLM generates first, which matches actual paper abstracts far more closely in embedding space.

**Pseudocode / example:**
```python
def hyde_search(query, k=5):
    hypothetical_doc = llm.generate(
        f"Write a short passage that would answer this question: {query}"
    )
    hyde_vector = embed(hypothetical_doc)   # embed the fake answer, not the query
    return vector_db.search(hyde_vector, k=k)
```

### Multi-query retrieval

**What it is:** An LLM generates several rephrased variants of the original query (e.g., 3-5 different angles/wordings), each is used to independently retrieve from the vector index, and the result sets are unioned/deduplicated. This reduces sensitivity to any single phrasing's embedding quirks — if one rewording happens to land near an irrelevant cluster in vector space, the others likely still surface the correct chunks.

**Real-world analogy:** Instead of asking one friend "where's a good coffee shop nearby?", you text the same question worded three different ways to three friends ("best coffee around here?", "any good espresso spots?", "coffee recs near downtown?") and combine all their suggestions, since each phrasing might trigger a different friend's memory.

**Practical use case:** An internal-docs search assistant generates multiple query variants for ambiguous user questions like "how does deployment work," retrieving separately for "CI/CD pipeline steps," "how to deploy to production," and "release process documentation" to cover different ways the same content might be indexed.

**Pseudocode / example:**
```python
def multi_query_search(query, n_variants=3, k=5):
    variants = llm.generate(
        f"Generate {n_variants} different phrasings of this search query: {query}"
    ).split("\n")

    all_results = {}
    for variant in [query] + variants:
        for doc in vector_db.search(embed(variant), k=k):
            all_results[doc.id] = doc   # dedupe by id
    return list(all_results.values())
```

### Step-back prompting

**What it is:** The model first asks (and retrieves for) a broader, more general "step-back" question before tackling the specific original query, then uses both the general context and the specific query to generate the final answer. This helps with questions that require background/foundational knowledge the specific query alone wouldn't surface — e.g., a specific question about a law's application benefits from first retrieving the general principle behind that law.

**Real-world analogy:** Before answering a student's specific homework question ("why did the reaction in step 4 turn blue?"), a good tutor first steps back and asks "do you understand the general concept of pH indicators?" — retrieving and explaining that foundational concept makes the specific answer make sense.

**Practical use case:** A technical support RAG system handling "why is my API call returning a 429 on the batch endpoint specifically" first retrieves general rate-limiting documentation via a step-back query ("how does API rate limiting work") in addition to the specific batch-endpoint docs, giving the model enough context to explain root cause, not just recite a doc snippet.

**Pseudocode / example:**
```python
def step_back_rag(query):
    general_question = llm.generate(
        f"What is the more general question behind this specific question: {query}"
    )
    general_context = vector_db.search(embed(general_question), k=3)
    specific_context = vector_db.search(embed(query), k=3)

    combined_context = general_context + specific_context
    return llm.generate(build_prompt(query, combined_context))
```

### Metadata filtering

**What it is:** Vector search is combined with structured filters (date range, source system, document type, tenant ID, tags) applied either as a pre-filter (narrow the candidate set before ANN search) or a post-filter (search broadly, then discard non-matching results). Pre-filtering is generally preferred at scale because it avoids wasting the top-K budget on results that get thrown away, but it requires the vector DB to support efficient filtered ANN search (not all HNSW implementations do this well without recall loss). This is essential whenever queries have an implicit or explicit scope, like "what changed in the Q3 policy" (needs a date filter) or per-customer document isolation.

**Real-world analogy:** Searching a library catalog for "climate change" while restricting results to "published after 2020" and "non-fiction section only" — the topical relevance ranking (vector search) is layered on top of hard structural constraints (metadata filter) rather than replacing them.

**Practical use case:** A multi-tenant B2B SaaS RAG product filters every vector search by `tenant_id` metadata so that Customer A's uploaded documents are never retrievable in Customer B's queries, and additionally filters by `doc_type: "policy"` when the user's question is clearly about policy documents.

**Pseudocode / example:**
```python
results = vector_db.query(
    vector=embed("refund policy changes"),
    top_k=5,
    filter={
        "tenant_id": {"$eq": "acme_corp"},
        "published_date": {"$gte": "2025-01-01"},
        "doc_type": {"$eq": "policy"},
    },
)
```

### Parent-child / small-to-big retrieval

**What it is:** Small chunks are embedded and indexed for precise semantic matching (small chunks have focused, less-diluted embeddings), but each small chunk stores a reference to its larger "parent" chunk or full section. At retrieval time, the system searches using the small chunks but returns the larger parent chunk to the LLM, giving the generator more surrounding context than the tightly-scoped chunk that actually matched would provide alone.

**Real-world analogy:** A search index built on sentence-level index cards (for pinpoint matching), but when a card matches, you hand the reader the entire paragraph (or page) it came from, not just the isolated sentence — because the sentence alone lacks context to be useful.

**Practical use case:** A technical documentation RAG system indexes individual paragraphs (child) for precise matching but returns the entire parent section (including code examples and surrounding explanation) to the LLM, since a single matched paragraph about "set the timeout parameter" is meaningless without the surrounding function signature.

**Pseudocode / example:**
```python
def ingest_parent_child(document):
    parent_chunks = chunk_document(document, size=2000)
    for parent in parent_chunks:
        child_chunks = chunk_document(parent.text, size=200)
        for child in child_chunks:
            vector_db.upsert(
                id=child.id,
                vector=embed(child.text),
                metadata={"parent_id": parent.id, "parent_text": parent.text},
            )

def small_to_big_search(query, k=5):
    child_matches = vector_db.search(embed(query), k=k)
    return [match.metadata["parent_text"] for match in child_matches]  # return the big parent
```

### Contextual retrieval (Anthropic pattern)

**What it is:** At ingest time, an LLM generates a short chunk-specific summary explaining how this chunk fits into the overall document (e.g., "this chunk is from the Q3 2024 earnings report, discussing international revenue growth") and prepends that context to the chunk *before* embedding it. This fixes a core weakness of naive chunking: a chunk in isolation often loses disambiguating context ("revenue grew 3% this quarter" — which company, which quarter?) that only exists in the surrounding document. Anthropic's published results show this measurably reduces retrieval failure rates, especially combined with BM25 hybrid search, because both the semantic embedding and the keyword index now contain the disambiguating context.

**Real-world analogy:** Instead of filing a photograph with no caption, an archivist writes "Photo from the 1969 Apollo 11 mission, taken during lunar descent" on the back before filing it — so when someone searches the archive later, the photo's context travels with it rather than being lost the moment it's separated from its original album.

**Practical use case:** A financial-services RAG system over years of earnings call transcripts uses contextual retrieval so that a chunk saying "we saw strong growth in EMEA" is prepended with "[Q3 2024 earnings call, discussing EMEA segment]" before embedding, preventing confusion between similar-sounding statements from different quarters.

**Pseudocode / example:**
```python
def contextual_chunk(document, chunk):
    context_note = llm.generate(f"""
Document: {document.full_text[:2000]}...
Chunk: {chunk.text}
Write a 1-2 sentence context note situating this chunk within the document.
""")
    contextualized_text = f"{context_note}\n\n{chunk.text}"
    return contextualized_text  # this is what gets embedded, not the raw chunk

for chunk in chunks:
    enriched_text = contextual_chunk(document, chunk)
    vector_db.upsert(id=chunk.id, vector=embed(enriched_text),
                      metadata={"raw_text": chunk.text})
```

### Late chunking

**What it is:** Traditional chunking embeds each small chunk independently, losing any long-range context from the rest of the document since the embedding model never sees text outside the chunk boundary. Late chunking reverses the order: run the entire document (or as much as fits) through the embedding model's transformer layers first to get token-level representations informed by full-document context, and only then pool/split those token representations into chunk-level embeddings. This preserves cross-chunk context (e.g., a pronoun in chunk 5 referring to an entity introduced in chunk 1) that early chunking would have destroyed, at the cost of needing an embedding model that can process long inputs and expose token-level embeddings.

**Real-world analogy:** Reading an entire novel first to fully understand every character and reference, then afterward highlighting key passages — versus reading and judging each isolated page cut out of the book before you've read anything else. The "read whole, then extract" order preserves context that "cut first, understand in isolation" loses.

**Practical use case:** A RAG system over long legal contracts uses late chunking so that a clause referring back to "the Purchaser as defined in Section 1" retains embedding-level awareness of that earlier definition, rather than embedding the clause in isolation where "the Purchaser" is an undefined dangling reference.

**Pseudocode / example:**
```python
def late_chunking(document_text, chunk_boundaries):
    # Encode the full document through the transformer once
    token_embeddings = embedding_model.encode_tokens(document_text)  # full-context aware

    chunk_vectors = []
    for start, end in chunk_boundaries:
        token_slice = token_embeddings[start:end]
        chunk_vector = mean_pool(token_slice)   # pool AFTER full-context encoding
        chunk_vectors.append(chunk_vector)
    return chunk_vectors
```

---

## 3. Generation-Side Improvements

### Prompt construction with retrieved context

**What it is:** How retrieved chunks are arranged in the prompt materially affects answer quality, independent of retrieval accuracy. Best practice places the most relevant chunk(s) closest to the actual question (not buried first with a long list before it), clearly delimits each source (numbered or tagged), and includes enough metadata (source name, date) for the model to produce grounded citations. Poor prompt construction — e.g., dumping unordered chunks with no separators — can cause the model to blend or misattribute facts across sources even when the correct chunk was retrieved.

**Real-world analogy:** Handing a judge a stack of case-relevant documents in a random, unlabeled order right before they must rule, versus handing them clearly tabbed, ordered exhibits with the most relevant evidence placed prominently and each one labeled with its source — the judge reaches a better-grounded ruling in the second case even with identical underlying evidence.

**Practical use case:** A customer-support RAG system labels each retrieved chunk with `[Source: Refund Policy, updated 2025-06-01]` and orders chunks by relevance score, directly above the user's question, which measurably reduces cases where the bot cites the wrong policy version.

**Pseudocode / example:**
```python
def build_prompt(query, ranked_chunks):
    context_blocks = "\n\n".join(
        f"[Source {i+1}: {c.metadata['source']}]\n{c.text}"
        for i, c in enumerate(ranked_chunks)  # most relevant first
    )
    return f"""Use the sources below to answer. Cite source numbers in your answer.

{context_blocks}

Question: {query}
Answer:"""
```

### Lost-in-the-middle problem

**What it is:** Empirical studies show LLMs attend less reliably to information placed in the middle of a long context window compared to information near the start or end — accuracy on needle-in-a-haystack-style retrieval tasks dips for middle positions even when the model's stated context length easily accommodates the input. For RAG, this means that if you retrieve 10 chunks and stuff them in relevance order with the best chunk first, chunks 4-7 may get under-attended even though they might be more relevant, so critical chunks should be positioned at the start and/or end of the context, not buried in the middle.

**Real-world analogy:** In a long meeting, attendees remember what was said in the first few minutes and the last few minutes vividly, but the middle 40 minutes blur together — so a skilled presenter puts the most critical point either right at the start or saves it for a strong close, never buries it in the middle of a long agenda.

**Practical use case:** A legal-research RAG tool re-orders retrieved case-law excerpts so the single most relevant precedent appears both first and is echoed again in a closing summary line, compensating for attention degradation on the excerpts sandwiched between it.

**Pseudocode / example:**
```python
def order_chunks_for_context(ranked_chunks):
    # Interleave: best chunks go to start AND end, not middle
    n = len(ranked_chunks)
    ordered = [None] * n
    left, right = 0, n - 1
    for i, chunk in enumerate(ranked_chunks):  # ranked_chunks[0] = most relevant
        if i % 2 == 0:
            ordered[left] = chunk; left += 1
        else:
            ordered[right] = chunk; right -= 1
    return ordered
```

### Grounding / faithfulness enforcement

**What it is:** Explicit prompt instructions (and sometimes fine-tuning or guardrail post-checks) that constrain the model to answer only using the provided retrieved context, and to explicitly say "I don't know" or "not found in the provided documents" rather than filling gaps with parametric knowledge or fabricating an answer. Without this, an LLM's default behavior is to blend retrieved context with whatever it "remembers," producing plausible-sounding but ungrounded hallucinations that are hard to distinguish from grounded answers.

**Real-world analogy:** Instructing a witness in court to testify only to what they personally saw, and to say "I don't know" rather than speculating or filling in gaps with assumptions — even though the witness could easily guess a plausible-sounding answer.

**Practical use case:** A regulated-industry (e.g., pharma, finance) RAG assistant is instructed with strict grounding rules and refuses to answer questions where retrieval returns low-confidence or empty results, because a confidently wrong answer in a compliance context carries real legal/financial risk.

**Pseudocode / example:**
```python
GROUNDING_PROMPT = """Answer ONLY using the context below. Do not use outside knowledge.
If the answer is not present in the context, respond exactly: "I don't know based on the provided documents."

Context:
{context}

Question: {question}
Answer:"""

def grounded_answer(query, chunks):
    if not chunks or max(c.score for c in chunks) < RELEVANCE_THRESHOLD:
        return "I don't know based on the provided documents."
    return llm.generate(GROUNDING_PROMPT.format(
        context="\n\n".join(c.text for c in chunks), question=query))
```

### Citation generation

**What it is:** The system produces inline citations (e.g., `[1]`, `[Source: doc.pdf, p.4]`) in the generated answer that map back to specific retrieved chunks, letting users verify claims against the original source. This is typically achieved by numbering chunks in the prompt and instructing the model to cite the number next to each claim, then post-processing the output to render clickable links or footnotes back to the actual source documents. Citation accuracy needs separate verification — models sometimes cite a plausible-looking but wrong source number, so production systems often validate that cited claims are actually supported by the cited chunk's text.

**Real-world analogy:** An academic paper's footnote system: every factual claim in the body text has a superscript number pointing to a specific reference in the bibliography, letting a skeptical reader verify each claim rather than trusting the author's word alone.

**Practical use case:** An enterprise research assistant answering "what was our Q3 churn rate" responds with "Churn was 4.2% in Q3 [1]," where `[1]` is a clickable link back to the exact paragraph in the internal finance report it was extracted from, which builds user trust and supports audit requirements.

**Pseudocode / example:**
```python
def answer_with_citations(query, ranked_chunks):
    numbered_context = "\n".join(f"[{i+1}] {c.text}" for i, c in enumerate(ranked_chunks))
    prompt = f"""Answer using the sources. Cite using [n] after each claim.
{numbered_context}

Question: {query}"""
    raw_answer = llm.generate(prompt)

    citation_map = {i+1: c.metadata["source_url"] for i, c in enumerate(ranked_chunks)}
    return render_with_links(raw_answer, citation_map)  # replace [n] with actual links
```

### Context compression

**What it is:** Rather than feeding full retrieved chunks verbatim into the LLM, a compression step (extractive filtering, or a smaller/cheaper model summarizing) reduces each chunk to only the sentences or facts relevant to the query before it reaches the main generation model. Tools like LLMLingua use a small language model to identify and drop low-information tokens while preserving the semantic content that matters for the downstream task; recomp-style approaches train dedicated extractive or abstractive compressors. This cuts token cost and latency, and can improve accuracy by removing distracting irrelevant text from otherwise-relevant chunks — directly helping with the lost-in-the-middle problem too.

**Real-world analogy:** A paralegal who reads a 50-page deposition and hands the lawyer a one-page memo containing only the parts relevant to the current case question, rather than making the lawyer read all 50 pages themselves for every question.

**Practical use case:** A high-volume customer support bot compresses retrieved knowledge-base articles (which can run several thousand words) down to the 2-3 relevant sentences before generation, cutting per-query token costs significantly at production scale while keeping answer quality stable.

**Pseudocode / example:**
```python
def compress_context(query, chunks, compressor_model):
    compressed = []
    for chunk in chunks:
        relevant_sentences = compressor_model.extract_relevant(
            query=query, text=chunk.text, max_tokens=100
        )
        if relevant_sentences:
            compressed.append(relevant_sentences)
    return "\n\n".join(compressed)  # much shorter than raw chunks, same signal
```

---

## 4. RAG Architecture Variants

### Agentic RAG

**What it is:** Instead of a fixed "always retrieve once, then generate" pipeline, an LLM agent decides dynamically whether retrieval is even needed, what to search for, which tool/source to query (vector DB, web search, SQL database, API), and whether to issue additional retrieval rounds based on what the first round returned. This turns RAG from a static pipeline into a controllable loop, letting the agent reformulate a failed query, combine multiple sources for a complex question, or skip retrieval entirely for questions answerable from general knowledge or conversation context.

**Real-world analogy:** A research assistant who, given a question, first decides whether they even need to go to the library (skip retrieval for simple questions), and if they do, decides which section to check first, reads what they find, and decides whether to go back for more sources — versus a junior clerk trained to always pull exactly 5 books from the same shelf regardless of the question.

**Practical use case:** An enterprise AI assistant handles both "what's 15% of 200" (answered directly, no retrieval) and "compare our Q2 and Q3 marketing spend and explain the delta" (agent issues two separate retrieval calls against a financial database plus a web search for market context) within the same conversational interface.

**Pseudocode / example:**
```python
def agentic_rag(query, max_rounds=3):
    context = []
    for round_num in range(max_rounds):
        decision = llm.decide(f"""
Query: {query}
Context so far: {context}
Decide: RETRIEVE(source, search_query) or ANSWER(final_answer) or STOP
""")
        if decision.action == "ANSWER":
            return decision.final_answer
        elif decision.action == "RETRIEVE":
            new_chunks = tools[decision.source].search(decision.search_query)
            context.extend(new_chunks)
        else:
            break
    return llm.generate(build_prompt(query, context))
```

### Corrective RAG (CRAG)

**What it is:** After an initial retrieval, a lightweight grader (often a smaller/cheaper LLM or classifier) scores each retrieved document as relevant, ambiguous, or irrelevant to the query. If retrieval quality is judged poor overall, the system falls back to an alternative strategy — commonly a live web search — or triggers query rewriting and re-retrieval, rather than blindly passing weak context to the generator. This adds a self-correcting checkpoint between retrieval and generation that catches cases where the vector index simply doesn't have good coverage for a given query.

**Real-world analogy:** A quality-control inspector on an assembly line who checks each part before it moves to final assembly — if the parts pulled from inventory don't match the spec well, the inspector sends the order back to source better parts (or a different supplier/web search) instead of letting bad parts into the final product.

**Practical use case:** An internal-docs assistant grades retrieved chunks for a question about a brand-new product feature; when the grader detects the internal knowledge base has no good coverage yet (docs not written), it falls back to a web search of the public changelog rather than returning a low-confidence, poorly-grounded answer.

**Pseudocode / example:**
```python
def corrective_rag(query):
    chunks = vector_db.search(embed(query), k=5)
    grades = [grade_relevance(query, c) for c in chunks]  # "relevant"/"ambiguous"/"irrelevant"

    relevant_chunks = [c for c, g in zip(chunks, grades) if g == "relevant"]

    if len(relevant_chunks) < 2:  # poor retrieval quality overall
        rewritten_query = rewrite_query(query, history=[])
        relevant_chunks = web_search_tool.search(rewritten_query, k=5)

    return llm.generate(build_prompt(query, relevant_chunks))
```

### Self-RAG

**What it is:** A model specifically trained (via fine-tuning) to emit special "reflection tokens" interleaved with its generation — tokens that signal whether retrieval is needed at this point, whether a retrieved passage is relevant/supported/useful, and whether the generated segment is fully grounded in the retrieved evidence. Unlike CRAG's external grader, Self-RAG bakes the self-critique capability directly into the generation model's learned behavior, letting it decide retrieval timing and self-assess groundedness token-by-token during generation rather than as a separate pipeline stage.

**Real-world analogy:** A student trained to narrate their own thinking out loud while writing an essay — "I need to look this fact up," "this source doesn't actually support my claim, let me find a better one," "this paragraph is well-supported by the source" — versus a student who writes the whole essay first and only afterward gets it checked by an outside editor (CRAG's external grader).

**Practical use case:** Research prototypes and some production systems use Self-RAG-style trained models for long-form report generation where fine-grained, per-sentence groundedness self-checks reduce hallucination more effectively than a single post-hoc relevance grade over whole chunks.

**Pseudocode / example:**
```python
# Conceptual: reflection tokens are part of the model's learned output vocabulary
def self_rag_generate(query):
    output = []
    state = "NEED_RETRIEVE"  # model emits this token itself
    while state != "DONE":
        if state == "NEED_RETRIEVE":
            search_query = model.emit_search_query()
            passage = vector_db.search(embed(search_query), k=1)[0]
            relevance_token = model.assess(passage, query)   # ISREL token
            if relevance_token == "RELEVANT":
                segment = model.generate_segment(passage)
                support_token = model.assess_support(segment, passage)  # ISSUP token
                output.append(segment)
        state = model.decide_next_state()
    return " ".join(output)
```

### GraphRAG

**What it is:** Instead of (or in addition to) chunk-level vector similarity, GraphRAG first extracts entities and their relationships from the corpus into a knowledge graph, then optionally builds hierarchical community summaries (clusters of related entities summarized at increasing levels of abstraction). Retrieval happens via graph traversal (follow relationships between entities) or by pulling relevant community summaries, rather than pure nearest-neighbor chunk search. This is significantly stronger for multi-hop questions ("how are Company A and Company B connected through their board members?") and global/aggregate questions ("summarize the main themes across all documents") that pure vector similarity handles poorly since no single chunk contains the full answer.

**Real-world analogy:** Answering "how is this actor connected to that director?" by following a Wikipedia-style hyperlink chain of relationships (graph traversal) rather than searching for a single article that happens to mention both names close together (vector similarity) — the connection might require hopping through two or three intermediate people the vector search would never surface together.

**Practical use case:** Microsoft's GraphRAG (the origin of the term) is used for corpus-wide analytical questions like "what are the major recurring risk themes across all these regulatory filings," where the answer requires synthesizing patterns across the entire corpus rather than retrieving any single passage.

**Pseudocode / example:**
```python
def build_graph_index(documents):
    graph = KnowledgeGraph()
    for doc in documents:
        entities, relations = llm_extract_entities_relations(doc.text)
        graph.add_entities(entities)
        graph.add_relations(relations)
    communities = graph.detect_communities()  # cluster related entities
    for community in communities:
        community.summary = llm.summarize(community.entities, community.relations)
    return graph

def graph_rag_query(query, graph):
    seed_entities = extract_entities(query)
    subgraph = graph.traverse(seed_entities, max_hops=2)
    relevant_communities = graph.find_communities(subgraph)
    context = "\n".join(c.summary for c in relevant_communities)
    return llm.generate(build_prompt(query, context))
```

### Hybrid GraphRAG + vector

**What it is:** Combines graph traversal (strong for structural, relational, and multi-hop reasoning) with traditional vector similarity search (strong for direct semantic recall of specific facts) in a single retrieval pipeline, typically routing a query to one or both strategies depending on its type, or running both and merging results. This avoids the weakness of pure GraphRAG (expensive graph construction, can miss facts not captured as clean entity relations) and pure vector RAG (weak on relational/multi-hop questions) by using each where it's strongest.

**Real-world analogy:** A detective who uses both a case-file cross-reference board with strings connecting suspects (graph traversal, for "how is X connected to Y") and a searchable evidence database (vector search, for "find all reports mentioning a red car") — neither tool alone solves every type of case.

**Practical use case:** An enterprise knowledge system over both structured org charts (relationships: who reports to whom, which teams own which products) and unstructured meeting notes uses hybrid GraphRAG+vector so relational questions ("who approved this project and who do they report to") use graph traversal while content questions ("what did we decide about the pricing model") use vector search.

**Pseudocode / example:**
```python
def hybrid_graph_vector_search(query, graph, vector_db):
    query_type = classify_query(query)  # "relational" vs "factual" vs "both"

    results = []
    if query_type in ("relational", "both"):
        results += graph_rag_query(query, graph)
    if query_type in ("factual", "both"):
        results += vector_db.search(embed(query), k=5)

    return llm.generate(build_prompt(query, results))
```

### Multi-hop RAG

**What it is:** For questions that require chaining together multiple facts where each subsequent retrieval depends on what was learned in the previous step (e.g., "who is the CEO of the company that acquired Startup X" requires first finding the acquirer, then finding its CEO), the system performs iterative retrieval: retrieve, extract an intermediate fact/entity, formulate the next query using that fact, retrieve again, and repeat until the question is answerable. A single-shot retrieval pass over the original question would never surface the final answer directly, since no chunk mentions both the acquirer's identity and its CEO's name together.

**Real-world analogy:** Tracing a chain of custody in a supply-chain investigation: you find out which factory made a part, then use that factory's name to look up which supplier sourced its materials, then use that supplier's name to look up its country of origin — each lookup depends on the answer from the previous one, and no single document contains the whole chain.

**Practical use case:** A financial due-diligence research assistant answers "what regulatory risk does our newest acquisition target inherit from its previous parent company" by first retrieving the target's acquisition history, extracting the previous parent's name, then retrieving that parent's regulatory filings — a genuinely two-hop retrieval chain.

**Pseudocode / example:**
```python
def multi_hop_rag(query, max_hops=3):
    current_query = query
    accumulated_context = []

    for hop in range(max_hops):
        chunks = vector_db.search(embed(current_query), k=5)
        accumulated_context.extend(chunks)

        intermediate_answer = llm.generate(build_prompt(current_query, chunks))
        if llm.is_final_answer_reachable(query, accumulated_context):
            break
        current_query = llm.formulate_next_hop_query(query, intermediate_answer)

    return llm.generate(build_prompt(query, accumulated_context))
```

### Long-context RAG vs retrieval RAG

**What it is:** With modern LLMs offering 1M+ token context windows, an alternative to selective retrieval is "stuff everything" — simply feed the entire (smaller) corpus into the prompt directly, skipping the vector search step entirely. This eliminates retrieval failure modes (missed chunks, bad ranking) but costs far more per query (processing 1M tokens repeatedly is expensive and slow even with prompt caching) and doesn't scale to corpora larger than the context window. Retrieval RAG remains necessary for large or frequently-changing corpora, while long-context "stuff everything" can be simpler and more accurate for smaller, relatively static document sets, since it removes an entire class of retrieval bugs.

**Real-world analogy:** For a small home library of 50 books, you might just read the whole shelf every time you have a question (long-context) — slow but never misses anything. For a city library of 5 million books, you must use a card catalog to find the relevant few (retrieval) because reading the whole collection per question is simply infeasible.

**Practical use case:** A startup analyzing a single 200-page contract per session uses long-context "stuff the whole PDF into the prompt" instead of building a retrieval pipeline, since the corpus per session is small and retrieval overhead/failure risk isn't worth the engineering cost — but the same company's enterprise-wide document search product (millions of pages, many tenants) uses retrieval RAG because long-context is not viable at that scale or cost.

**Pseudocode / example:**
```python
def choose_rag_strategy(corpus_token_count, query_frequency):
    if corpus_token_count < 500_000 and query_frequency == "low":
        # long-context: simpler, avoids retrieval failure modes
        return llm.generate(f"Context: {full_corpus_text}\n\nQuestion: {query}")
    else:
        # retrieval RAG: necessary at scale, controls cost/latency
        chunks = vector_db.search(embed(query), k=10)
        return llm.generate(build_prompt(query, chunks))
```

### RAG over structured data

**What it is:** Not all knowledge lives in unstructured text — much enterprise data sits in relational databases, spreadsheets, and APIs. RAG over structured data typically means text-to-SQL (an LLM translates a natural language question into a SQL query, executes it, and uses the result as context for the final answer), or building retrieval interfaces over tables and APIs directly rather than treating everything as chunks of prose. This requires schema awareness (the model needs table/column definitions, not just data) and careful sandboxing (read-only DB users, query validation) since generated SQL executing against production data is a real operational and security risk.

**Real-world analogy:** Instead of asking a librarian to read through prose books to answer "what were total sales last quarter," you ask an accountant who knows how to query the ledger system directly and run the exact calculation — a fundamentally different retrieval mechanism than reading and summarizing text.

**Practical use case:** A business intelligence chatbot lets non-technical employees ask "what was our top-selling product in the Northeast region last month," where the system generates and executes a SQL query against the sales data warehouse rather than trying to find a pre-written document that happens to contain that answer.

**Pseudocode / example:**
```python
def text_to_sql_rag(query, db_schema):
    sql = llm.generate(f"""
Schema: {db_schema}
Question: {query}
Write a read-only SQL query to answer this question.
SQL:""")

    validate_read_only(sql)  # security: block INSERT/UPDATE/DELETE/DROP
    result_rows = db.execute(sql, readonly_user=True)

    return llm.generate(f"""
Question: {query}
SQL query used: {sql}
Query result: {result_rows}
Give a natural language answer:""")
```

### Multi-modal RAG

**What it is:** Extends retrieval beyond text to images, charts, diagrams, and tables by using models that can embed and reason over visual content directly, rather than lossily converting everything to text via OCR first (which loses layout, chart structure, and visual relationships). Approaches like ColPali embed entire document page images directly (treating a page as a visual object, preserving tables/charts/layout as-is) instead of extracting text and discarding the visual structure, then retrieve using visual similarity and let a vision-capable LLM reason directly over retrieved page images.

**Real-world analogy:** Instead of having someone read aloud the numbers from a financial chart to you (lossy transcription, loses the visual trend), you're handed the actual chart image to look at directly — you can see the shape of the trend, the relative bar heights, and the layout in ways a text description would strip away.

**Practical use case:** A financial-analyst copilot over annual reports full of charts, tables, and infographics uses ColPali-style visual retrieval so that a question like "what does the revenue trend chart on page 12 show" retrieves and reasons over the actual chart image, since OCR-based text extraction would mangle chart data into unusable, structure-less numbers.

**Pseudocode / example:**
```python
def multimodal_ingest(pdf_pages):
    for page in pdf_pages:
        page_image = render_page_as_image(page)
        page_vector = colpali_model.embed_image(page_image)  # embeds visual layout directly
        vector_db.upsert(id=page.id, vector=page_vector, metadata={"image_path": page.image_path})

def multimodal_query(query, k=3):
    query_vector = colpali_model.embed_text(query)
    top_pages = vector_db.search(query_vector, k=k)
    images = [load_image(p.metadata["image_path"]) for p in top_pages]
    return vision_llm.generate(query, images=images)  # LLM reasons over actual page images
```

---

## 5. Evaluation (cross-ref file 02)

### Retrieval metrics: Recall@K, Precision@K, MRR, NDCG

**What it is:** These metrics quantify retrieval quality against a labeled ground-truth set of (query, relevant-document) pairs. Recall@K measures what fraction of all truly relevant documents were found within the top K results — critical for not missing the right answer. Precision@K measures what fraction of the top K results are actually relevant — critical for not diluting context with noise. MRR (Mean Reciprocal Rank) rewards ranking the first relevant result as early as possible (1/rank, averaged over queries), useful when there's typically one right answer. NDCG (Normalized Discounted Cumulative Gain) generalizes this to graded relevance (not just binary relevant/irrelevant) and rewards putting the most relevant results at the very top, discounting relevance found lower in the ranking.

**Real-world analogy:** A hiring funnel: Recall@K asks "of all the qualified candidates in the applicant pool, how many did our top-20 shortlist actually include?" Precision@K asks "of our top-20 shortlist, how many were actually qualified?" MRR asks "on average, how far down the shortlist did we have to go before finding a genuinely great candidate?" NDCG asks the same but accounts for candidates being "great," "good," or "mediocre" rather than just pass/fail.

**Practical use case:** A RAG team building an eval harness maintains a golden set of 200 (query, expected-chunk-ids) pairs and tracks Recall@5 and MRR on every retrieval pipeline change (new embedding model, new chunk size) as a regression gate before deploying to production.

**Pseudocode / example:**
```python
def recall_at_k(retrieved_ids, relevant_ids, k):
    top_k = set(retrieved_ids[:k])
    return len(top_k & set(relevant_ids)) / len(relevant_ids)

def precision_at_k(retrieved_ids, relevant_ids, k):
    top_k = set(retrieved_ids[:k])
    return len(top_k & set(relevant_ids)) / k

def mrr(retrieved_ids, relevant_ids):
    for rank, doc_id in enumerate(retrieved_ids, start=1):
        if doc_id in relevant_ids:
            return 1 / rank
    return 0

def ndcg_at_k(retrieved_ids, relevance_scores, k):
    dcg = sum(relevance_scores.get(doc_id, 0) / np.log2(i + 2)
              for i, doc_id in enumerate(retrieved_ids[:k]))
    ideal = sorted(relevance_scores.values(), reverse=True)[:k]
    idcg = sum(rel / np.log2(i + 2) for i, rel in enumerate(ideal))
    return dcg / idcg if idcg > 0 else 0
```

### Generation metrics: Faithfulness, Answer Relevance (RAGAS)

**What it is:** RAGAS (RAG Assessment) is a framework of LLM-judged metrics for the generation side of RAG. Faithfulness measures whether every claim in the generated answer is actually supported by the retrieved context (catching hallucination even when retrieval was good). Answer Relevance measures whether the generated answer actually addresses the user's question (catching cases where the model answers a tangential or overly generic version of the question). Both are typically computed by decomposing the answer into atomic claims/questions and using an LLM-as-judge to verify each against context or the original query, since exact-match or embedding-similarity metrics can't capture semantic groundedness well.

**Real-world analogy:** Grading a student's essay on two independent axes: "did they actually answer the essay question that was asked" (answer relevance) and "is every claim they made actually backed up by the sources they cited, with no made-up facts" (faithfulness) — an essay can score well on one and poorly on the other.

**Practical use case:** A RAG product team runs RAGAS faithfulness and answer-relevance scores nightly against a sampled set of production queries and alerts if faithfulness drops below a threshold, since that signals the generation prompt (not retrieval) has started drifting toward hallucination, e.g., after a model version upgrade.

**Pseudocode / example:**
```python
def faithfulness_score(answer, context):
    claims = llm.extract_atomic_claims(answer)
    supported = [llm.is_supported_by_context(claim, context) for claim in claims]
    return sum(supported) / len(claims) if claims else 1.0

def answer_relevance_score(answer, original_question, n_samples=3):
    # Generate questions the answer WOULD be answering, compare to original
    generated_questions = [llm.generate_question_for_answer(answer) for _ in range(n_samples)]
    similarities = [cosine_sim(embed(q), embed(original_question)) for q in generated_questions]
    return sum(similarities) / len(similarities)
```

### End-to-end: task success, human eval

**What it is:** Beyond component-level metrics (retrieval quality, faithfulness), end-to-end evaluation asks whether the RAG system actually accomplished the user's real-world task — did the customer get their question resolved, did the analyst get an actionable answer. This is often measured via human evaluation (labelers or domain experts rating full interactions), task-completion proxies (did the user stop asking follow-up questions, did they take the suggested action), or A/B testing business metrics (support ticket deflection rate, task completion time). Component metrics can all look good while the end-to-end experience still fails (e.g., faithful, relevant, well-cited answer that's still too verbose or slow for the user's actual need), so end-to-end eval is the final validation layer.

**Real-world analogy:** A restaurant can score perfectly on every kitchen-inspection metric (food safety, ingredient freshness, plating consistency) yet still fail if diners leave unsatisfied because service was slow or the menu didn't match what they wanted — the individual quality checks don't guarantee the overall dining experience succeeded.

**Practical use case:** An internal IT-helpdesk RAG bot is evaluated end-to-end not just on retrieval/faithfulness metrics but on whether tickets that go through the bot get resolved without needing human escalation, tracked as a business KPI alongside the component-level offline evals.

**Pseudocode / example:**
```python
def end_to_end_eval(production_logs):
    results = {"human_rated_success": [], "escalation_rate": [], "task_completion_time": []}
    for session in production_logs:
        human_score = human_labeler.rate(session, criteria="did this fully resolve the user's need")
        results["human_rated_success"].append(human_score)
        results["escalation_rate"].append(session.escalated_to_human)
        results["task_completion_time"].append(session.duration_seconds)

    return {
        "success_rate": np.mean(results["human_rated_success"]),
        "escalation_rate": np.mean(results["escalation_rate"]),
        "median_completion_time": np.median(results["task_completion_time"]),
    }
```

---

## 6. Production Concerns

### Indexing pipeline freshness

**What it is:** Production knowledge bases change continuously — documents get added, edited, and deleted — so the index needs a strategy for staying current without expensive full reindexing on every change. Incremental updates (upsert only changed/new documents, delete removed ones by tracking document IDs and content hashes) are far cheaper than full reindexing but require careful bookkeeping to avoid orphaned or stale vectors (e.g., a deleted source document whose chunks never get removed from the vector DB, causing the bot to cite content that no longer exists).

**Real-world analogy:** A library that reshelves and re-catalogs its entire collection from scratch every time one book is returned (full reindex) versus one that just updates the single affected card catalog entry (incremental update) — the second approach scales, the first doesn't, but the second requires a disciplined process for pulling cards when books are permanently removed.

**Practical use case:** A company wiki-backed RAG system runs a content-hash-based incremental sync every 15 minutes: only chunks whose source content hash changed get re-embedded and re-upserted, and a nightly reconciliation job removes vector entries for documents deleted from the source wiki.

**Pseudocode / example:**
```python
def incremental_sync(source_docs, index_state):
    for doc in source_docs:
        content_hash = hash(doc.text)
        if index_state.get(doc.id) != content_hash:   # new or changed
            chunks = chunk_document(doc.text)
            vector_db.delete(filter={"doc_id": doc.id})  # clear old chunks
            for chunk in chunks:
                vector_db.upsert(id=chunk.id, vector=embed(chunk.text),
                                  metadata={"doc_id": doc.id})
            index_state[doc.id] = content_hash

    stale_ids = set(index_state.keys()) - {d.id for d in source_docs}
    for doc_id in stale_ids:                          # handle deletes
        vector_db.delete(filter={"doc_id": doc_id})
        del index_state[doc_id]
```

### Multi-tenancy

**What it is:** In a shared vector database serving many customers, multi-tenancy means isolating each tenant's vectors so that search operations, index management, and capacity planning can be reasoned about per-customer even though the underlying infrastructure is shared. Common approaches: separate namespaces/collections per tenant (strong isolation, more operational overhead per tenant), or a shared collection with a mandatory `tenant_id` metadata filter applied to every query (cheaper to operate at scale, but a missed filter is a serious data leak). The right choice depends on tenant count, per-tenant data volume, and compliance requirements.

**Real-world analogy:** A shared self-storage facility: some customers get a fully separate locked unit (namespace-per-tenant — total physical isolation), while others share a large warehouse room but each item is tagged with an owner ID and staff are required to only ever retrieve items matching the requester's ID tag (shared collection with mandatory metadata filter) — the second is cheaper to run but depends entirely on staff never forgetting to check the tag.

**Practical use case:** A B2B SaaS RAG platform with thousands of small customers uses a shared Pinecone index with mandatory `tenant_id` filtering (namespace-per-tenant would be operationally unwieldy at that count), while a smaller number of enterprise customers with strict data-isolation contracts get dedicated namespaces.

**Pseudocode / example:**
```python
def tenant_scoped_search(query, tenant_id, k=5):
    assert tenant_id is not None, "tenant_id is mandatory, never optional"
    return vector_db.query(
        vector=embed(query),
        top_k=k,
        filter={"tenant_id": {"$eq": tenant_id}},  # enforced on every single query
        namespace=f"tenant_{tenant_id}" if use_namespace_isolation else None,
    )
```

### Access control

**What it is:** Retrieval must respect the same document-level permissions that exist in the source systems — a user should never see content retrieved from a document they wouldn't otherwise have access to, even if it's the most semantically relevant chunk in the corpus. This requires propagating access control lists (ACLs) or permission metadata into the vector index at ingest time and filtering every query by the requesting user's actual permissions, not just their tenant. This is a common and dangerous gap in naive RAG implementations, since it's easy to build a working demo that ignores permissions entirely and only discover the leak in a security review.

**Real-world analogy:** A hospital's shared medical records search system must ensure a nurse searching for "patient symptoms" only ever retrieves records for patients under their current care, never another department's patients, even though the search index itself contains everyone's records — permission checks must happen at retrieval time, not just at the UI layer.

**Practical use case:** An enterprise RAG assistant over Google Drive/SharePoint content enforces that retrieval calls always include the requesting user's actual document-level ACLs (synced from the source system), so a chunk from a confidential HR document never surfaces to an employee who lacks access to that document, even if it's a perfect semantic match for their query.

**Pseudocode / example:**
```python
def access_controlled_search(query, user, k=5):
    user_accessible_doc_ids = permission_service.get_accessible_docs(user.id)
    candidates = vector_db.query(
        vector=embed(query),
        top_k=k * 3,  # over-fetch since some will be filtered out
        filter={"doc_id": {"$in": user_accessible_doc_ids}},
    )
    return candidates[:k]
```

### Caching

**What it is:** RAG systems can cache at multiple layers to cut cost and latency: embedding caches (avoid re-embedding identical or near-identical text at ingest or query time), query result caches (store the retrieved chunks or even the final generated answer for frequently repeated queries), and prompt/KV caches (many LLM APIs offer prompt caching that reuses computation for a repeated context prefix, valuable when the same retrieved context is reused across follow-up questions in a session). Cache invalidation is the hard part — a cached answer must be invalidated when the underlying source document changes, or the system will confidently serve stale information.

**Real-world analogy:** A restaurant kitchen prepping common ingredients in advance (embedding cache) and keeping popular dish combos pre-plated during a rush (query result cache) rather than cooking everything from raw ingredients on every single order — but the kitchen must throw out prepped items immediately if a recall notice comes in for that ingredient (cache invalidation on source change).

**Practical use case:** A high-traffic FAQ chatbot caches the full retrieval + generation result for its top 200 most frequently asked questions, refreshing the cache automatically whenever the underlying FAQ article's content hash changes, cutting both LLM cost and p50 latency significantly for the bulk of traffic.

**Pseudocode / example:**
```python
def cached_rag_query(query, cache, ttl_seconds=3600):
    cache_key = hash_normalize(query)
    cached = cache.get(cache_key)
    if cached and not is_stale(cached, ttl_seconds):
        return cached.answer

    chunks = vector_db.search(embed(query), k=5)
    answer = llm.generate(build_prompt(query, chunks))
    cache.set(cache_key, {"answer": answer, "source_hashes": [c.metadata["hash"] for c in chunks]},
              ttl=ttl_seconds)
    return answer
```

### Cost

**What it is:** RAG cost accumulates across several distinct axes: embedding cost at ingest time (scales with corpus size and re-embedding frequency), vector storage cost (scales with number of chunks and embedding dimensionality), and query-time cost (embedding the query, the retrieval/ANN search itself, cross-encoder reranking latency and API cost, and finally LLM generation tokens — often the largest single line item). Teams need to model cost per query and per-GB-ingested separately, since optimizing one (e.g., switching to a cheaper embedding model) can have outsized effects on total spend at scale, while over-provisioning reranking or oversized chunk contexts can quietly dominate the generation-side bill.

**Real-world analogy:** Running a restaurant's cost analysis separately for ingredient sourcing (ingest/embedding cost), refrigerated storage rent (vector storage cost), and the labor cost of actually cooking each order (query-time generation cost) — a cost overrun in any one category can blow the budget even if the others are well-optimized.

**Practical use case:** A startup discovers that switching from a large cross-encoder reranker on every query to reranking only when the initial vector search confidence is low cuts their per-query cost by a large margin with negligible answer-quality impact, since most queries didn't actually need reranking to get a good top result.

**Pseudocode / example:**
```python
def cost_aware_rag(query, confidence_threshold=0.8):
    chunks = vector_db.search(embed(query), k=20)  # cheap initial retrieval
    top_score = chunks[0].score

    if top_score < confidence_threshold:
        chunks = reranker.rerank(query, chunks, k=5)  # only pay for rerank when needed
    else:
        chunks = chunks[:5]

    return llm.generate(build_prompt(query, chunks))
```

### Latency budget

**What it is:** Every stage of a RAG pipeline — query embedding, vector search, metadata filtering, reranking, context compression, and final LLM generation — adds latency, and these stages are often sequential (each depends on the previous stage's output), so total response time is roughly additive. Teams need an explicit latency budget per stage (e.g., "embedding: 20ms, retrieval: 50ms, rerank: 150ms, generation: 2000ms, total target: under 2.5s") and must identify which stages can be parallelized, cached, or skipped under time pressure (e.g., skip reranking for simple high-confidence queries) versus which are on the unavoidable critical path.

**Real-world analogy:** An assembly line where each station (embedding, search, rerank, generate) takes a measurable amount of time, and the total time a customer waits is the sum of every station's time unless some stations can run in parallel — a factory manager who doesn't track per-station timing can't tell which single slow station is bottlenecking the whole line.

**Practical use case:** A voice-assistant RAG product with a strict sub-1-second latency requirement drops the cross-encoder reranking stage entirely for that specific product (accepting slightly lower precision) because reranking alone would consume more than half the available latency budget, while their non-voice web chatbot keeps reranking since it can tolerate a few seconds.

**Pseudocode / example:**
```python
import time

def latency_tracked_rag(query, budget_ms=2500):
    timings = {}
    t0 = time.time()
    q_vec = embed(query); timings["embed"] = (time.time() - t0) * 1000

    t0 = time.time()
    chunks = vector_db.search(q_vec, k=20); timings["retrieve"] = (time.time() - t0) * 1000

    remaining = budget_ms - sum(timings.values())
    if remaining > 300:  # only rerank if there's budget left
        t0 = time.time()
        chunks = reranker.rerank(query, chunks, k=5); timings["rerank"] = (time.time() - t0) * 1000
    else:
        chunks = chunks[:5]

    t0 = time.time()
    answer = llm.generate(build_prompt(query, chunks)); timings["generate"] = (time.time() - t0) * 1000
    return answer, timings
```

---

## 7. Latest / 2025-2026

### Agentic RAG as default architecture

**What it is:** The industry trend is moving away from static "always retrieve once, top-K, generate" pipelines toward LLM-orchestrated retrieval loops as the default architecture rather than a specialized variant. As agent frameworks and tool-calling matured, it became straightforward to let the model itself decide whether/what/how many times to retrieve, making the previously bespoke "agentic RAG" pattern the baseline expectation for new production systems rather than an advanced add-on reserved for complex use cases.

**Real-world analogy:** Just as GPS navigation moved from a fixed pre-planned route (static pipeline) to continuously re-routing based on live traffic conditions (agentic loop) as the default expectation for any modern map app, RAG systems are moving from a fixed retrieval step to a continuously reasoning retrieval loop as the default, not the exception.

**Practical use case:** New RAG product builds in 2025-2026 increasingly start from an agent framework (e.g., tool-calling LLM with a retrieval tool) rather than a hand-rolled LangChain retrieval chain, because the marginal engineering cost of agentic orchestration has dropped while the quality gains (handling multi-hop, ambiguous, or multi-source questions) are significant.

**Pseudocode / example:**
```python
# Modern default: retrieval as just one tool among several, agent decides usage
tools = [
    Tool(name="search_docs", fn=vector_db.search),
    Tool(name="search_web", fn=web_search),
    Tool(name="query_database", fn=text_to_sql_rag),
]

def agent_loop(query):
    agent = LLMAgent(tools=tools, system_prompt="Use tools as needed to answer accurately.")
    return agent.run(query)  # agent decides retrieval strategy internally, no fixed pipeline
```

### RAG vs long-context vs fine-tuning

**What it is:** These three approaches solve different problems and are frequently confused as interchangeable. RAG wins when knowledge is large-scale, frequently changing, and needs source attribution (dynamic/private/citable knowledge). Long-context wins when the relevant corpus is small enough to fit in a context window and the task benefits from the model reasoning over the *entire* document at once rather than retrieved fragments (e.g., "find all inconsistencies across this 100-page contract"). Fine-tuning wins for teaching style, format, tone, or domain-specific *behavior* (how to respond, what format to use) — it is a poor tool for teaching new facts, since fine-tuned factual knowledge is hard to update, verify, or attribute, and models can still hallucinate facts they were fine-tuned on if the training data was sparse.

**Real-world analogy:** Teaching a new employee: give them access to the company wiki for facts that change often (RAG), have them read an entire single project's full documentation before starting on it (long-context), and put them through a company culture/communication-style training program to shape *how* they write and speak (fine-tuning) — you wouldn't try to "fine-tune" them on this week's inventory numbers, since that data will be stale next week.

**Practical use case:** A company building an internal assistant uses RAG for "what's our current PTO policy" (frequently updated, needs citation), long-context for "summarize inconsistencies in this specific 80-page vendor contract" (bounded, single-document deep reasoning), and fine-tuning to make the assistant consistently respond in the company's specific tone and internal jargon (a behavioral/stylistic property, not a factual one).

**Pseudocode / example:**
```python
def choose_approach(task):
    if task.needs_frequent_updates or task.corpus_size == "large" or task.needs_citations:
        return "RAG"
    elif task.corpus_size == "small" and task.needs_whole_document_reasoning:
        return "long_context"
    elif task.is_about_style_tone_format_behavior:
        return "fine_tuning"
    else:
        return "RAG"  # safest default for factual/dynamic knowledge
```

### RAG + MCP

**What it is:** The Model Context Protocol (MCP) standardizes how LLM applications discover and call external tools/resources. Exposing retrieval as an MCP tool or resource (rather than a hardcoded, application-specific pipeline) means any MCP-compatible agent or client can access the same retrieval capability without custom integration code — retrieval becomes a reusable, discoverable capability rather than logic baked into one application's codebase. This decouples "who owns the knowledge base" from "who consumes it," letting multiple agents/products share one well-maintained retrieval service.

**Real-world analogy:** Instead of every department in a company building its own private phone line to the reference desk (hardcoded pipeline per application), the reference desk publishes a standard phone number and protocol that any department can call (MCP), so the reference desk only needs to be built and maintained once.

**Practical use case:** A company builds one MCP server exposing its internal document retrieval as a standard tool, then multiple internal agents (a Slack bot, a coding assistant, a customer-support agent) all call the same MCP retrieval tool rather than each team building and maintaining a separate RAG pipeline against the same underlying knowledge base.

**Pseudocode / example:**
```python
# MCP server exposing retrieval as a standard tool
@mcp_server.tool(name="search_knowledge_base")
def search_knowledge_base(query: str, k: int = 5) -> list[dict]:
    chunks = vector_db.search(embed(query), k=k)
    return [{"text": c.text, "source": c.metadata["source"]} for c in chunks]

# Any MCP-compatible agent can now call it without custom integration
agent = MCPClient(servers=["knowledge_base_server"])
response = agent.run("What is our refund policy?")  # agent discovers and calls the tool itself
```

### Real-time / streaming RAG

**What it is:** Rather than retrieving from a static, periodically-rebuilt index, real-time RAG retrieves directly against live-updating sources — search APIs, live database queries, streaming event logs — so the answer always reflects the current state of the world rather than the state at last index build time. This trades index-build complexity for query-time complexity (the retrieval call now hits a live system that must respond fast enough for interactive use) and is essential for domains where staleness of even a few minutes is unacceptable (stock prices, live inventory, breaking news).

**Real-world analogy:** Checking a live flight-status board at the airport (queries the live system directly, always current) versus checking a printed schedule handed out that morning (a static index that's already stale by the time delays happen) — for time-sensitive information, only the live board is trustworthy.

**Practical use case:** A trading-desk assistant answering "what's the current price and recent news on ticker X" queries a live market-data API and a live news search API directly at query time rather than retrieving from a periodically-refreshed vector index, since even a 10-minute-old index would be unacceptable for that use case.

**Pseudocode / example:**
```python
def realtime_rag(query):
    if is_time_sensitive(query):  # e.g., mentions "current", "latest", "now", "today"
        live_results = live_search_api.query(query)  # hits live source, not a static index
    else:
        live_results = vector_db.search(embed(query), k=5)  # static index is fine

    return llm.generate(build_prompt(query, live_results))
```

### Small embedding models / on-device RAG

**What it is:** Driven by privacy, offline-capability, and cost requirements, retrieval can run entirely on-device using small, efficient embedding models (quantized, distilled, or natively compact architectures) and a local vector index, rather than calling out to a cloud embedding API and a hosted vector database. This keeps sensitive query and document content from ever leaving the user's device, works without network connectivity, and avoids per-query API costs, at the expense of typically lower retrieval quality than large cloud-hosted embedding models and the operational burden of shipping/updating a local index.

**Real-world analogy:** Carrying a compact pocket dictionary on a hike versus needing to call a reference librarian on the phone every time you want to look up a word — the pocket dictionary works offline, protects your privacy (no one hears what you're looking up), and is instant, at the cost of having fewer, more compact entries than the full research library.

**Practical use case:** A note-taking mobile app offers on-device semantic search over a user's personal notes using a small quantized embedding model (e.g., a distilled MiniLM-class model) and a local SQLite/vector-index hybrid, ensuring private journal content never leaves the phone while still supporting "find that note about..." style semantic queries offline.

**Pseudocode / example:**
```python
# On-device: small quantized model, local index, no network calls
local_embedder = load_quantized_model("minilm-l6-int8.onnx")  # runs on-device
local_index = LocalVectorIndex(path="~/app_data/notes_index.db")

def on_device_search(query, k=5):
    query_vector = local_embedder.embed(query)          # no API call, no data leaves device
    return local_index.search(query_vector, k=k)          # local ANN search, works offline
```
