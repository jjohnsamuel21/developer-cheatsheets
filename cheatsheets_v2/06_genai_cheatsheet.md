# Generative AI & Modern AI Concepts — Interview Prep Cheatsheet

---

## 1. Large Language Models (LLMs) Fundamentals

### Transformer Architecture
```
Input Tokens → Embeddings → Positional Encoding
                               ↓
                    Multi-Head Self-Attention
                               ↓
                    Feed-Forward Network
                               ↓
                    Layer Norm + Residual
                               ↓ (N layers)
                    Output Logits → Softmax → Token Probabilities
```

**Self-Attention Formula:**
```
Attention(Q, K, V) = softmax(QKᵀ / √dₖ) · V

Q = Query matrix (what am I looking for?)
K = Key matrix (what do I contain?)
V = Value matrix (what do I return?)
dₖ = dimension of key vectors (scaling to avoid vanishing gradients)
```

**Multi-Head Attention:** Run h attention heads in parallel → concatenate → linear projection. Each head learns different relationships.

### Key Concepts
| Term | Description |
|------|-------------|
| **Token** | Smallest unit processed (word, subword, character) |
| **Tokenization** | BPE, WordPiece, SentencePiece algorithms |
| **Context Window** | Max tokens model can process at once (8K to 1M+) |
| **Temperature** | Controls randomness: 0 = deterministic, 1 = normal, >1 = creative |
| **Top-p (nucleus)** | Sample from top tokens whose cumulative prob ≥ p |
| **Top-k** | Sample from top k most likely tokens |
| **Embedding** | Dense vector representation of tokens/sentences |
| **Hallucination** | Model generates plausible but factually incorrect content |
| **Grounding** | Connecting model output to verifiable facts/sources |

---

## 2. Prompt Engineering

### Core Techniques
```
Zero-shot:   "Classify: 'I love this!' → Sentiment:"
             (no examples provided)

One-shot:    "Example: 'Great!' → positive
              Classify: 'Terrible!' → Sentiment:"
             (one example)

Few-shot:    Multiple examples before the actual task
             Most effective for complex or unusual tasks
```

### Advanced Prompting Strategies

**Chain-of-Thought (CoT):**
```
"Think step by step: If a store has 15 apples, sells 7, then gets 20 more, 
how many does it have? Let's think through this carefully..."
→ Model shows reasoning steps → more accurate for math/logic
```

**Zero-shot CoT:**
```
"[Question]. Let's think step by step."
```

**Self-Consistency:**
- Generate multiple CoT paths
- Majority vote on final answer
- More accurate than single generation

**ReAct (Reasoning + Acting):**
```
Thought: I need to find the population of Tokyo
Action: search("Tokyo population")
Observation: Tokyo has 13.9 million people
Thought: Now I can answer
Answer: Tokyo's population is approximately 13.9 million
```

**System Prompts:**
```
System: You are an expert Python developer. Always write clean, 
        PEP 8 compliant code with type hints and docstrings.
User: Write a function to sort a list...
```

**Prompt Templates:**
```python
from langchain.prompts import PromptTemplate

template = PromptTemplate(
    input_variables=["language", "task"],
    template="Write a {language} function to {task}. Include error handling."
)
prompt = template.format(language="Python", task="parse JSON from a file")
```

---

## 3. RAG (Retrieval-Augmented Generation)

RAG connects an LLM to external knowledge bases to reduce hallucinations and provide up-to-date information.

### RAG Architecture
```
User Query
    ↓
[Query Embedding] ← Embedding Model (e.g., text-embedding-3-small)
    ↓
[Vector Search] ← Vector DB (Pinecone, Weaviate, ChromaDB, FAISS)
    ↓
[Retrieved Documents] (top-K most similar chunks)
    ↓
[Augmented Prompt] = System + Retrieved Context + User Query
    ↓
[LLM] → Response grounded in retrieved documents
```

### RAG Pipeline Implementation
```python
# Step 1: Ingest & chunk documents
from langchain.text_splitter import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,   # overlap preserves context at boundaries
    separators=["\n\n", "\n", " ", ""]
)
chunks = splitter.split_documents(documents)

# Step 2: Embed chunks
from langchain_openai import OpenAIEmbeddings
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vectors = embeddings.embed_documents([chunk.page_content for chunk in chunks])

# Step 3: Store in vector database
from langchain_community.vectorstores import FAISS
vectorstore = FAISS.from_documents(chunks, embeddings)

# Step 4: Retrieve at query time
retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

# Step 5: Generate with context
from langchain.chains import RetrievalQA
from langchain_openai import ChatOpenAI

qa_chain = RetrievalQA.from_chain_type(
    llm=ChatOpenAI(model="gpt-4"),
    chain_type="stuff",    # stuff / map_reduce / refine / map_rerank
    retriever=retriever,
    return_source_documents=True
)
result = qa_chain.invoke({"query": "What is the refund policy?"})
```

### RAG Variants
| Type | Description |
|------|-------------|
| **Naive RAG** | Basic chunk → embed → retrieve → generate |
| **Advanced RAG** | Query rewriting, hybrid search, re-ranking |
| **Modular RAG** | Pipeline components are swappable modules |
| **GraphRAG** | Knowledge graph for entity relationships |
| **HyDE** | Generate hypothetical document, then search |
| **Parent-Child** | Store parent, retrieve child chunks |
| **Self-RAG** | Model decides when to retrieve, critiques output |
| **CRAG** | Corrective RAG — evaluates retrieval quality |

### Chunking Strategies
- **Fixed size**: Simple, consistent; may split mid-sentence
- **Recursive character**: Splits on `\n\n`, then `\n`, then space
- **Semantic**: Split at semantic boundaries (sentences, paragraphs)
- **Document-based**: Respect headings, sections (Markdown, HTML)
- **Sliding window**: Overlapping chunks; preserves context

### Vector Similarity Metrics
```
Cosine Similarity: cos(A,B) = A·B / (|A||B|)   ← Most common for text
Dot Product:       A·B = Σaᵢbᵢ                  ← Fast, needs normalized vectors
Euclidean:         √Σ(aᵢ-bᵢ)²                   ← Good for absolute distances
```

---

## 4. Fine-Tuning

### When to Fine-Tune vs RAG vs Prompting
| Approach | When to Use |
|----------|------------|
| **Prompting** | Few-shot capable, simple formatting |
| **RAG** | Dynamic knowledge, factual queries, citation needed |
| **Fine-Tuning** | Specific style/format, domain terminology, consistent behavior |
| **Both RAG + FT** | Domain-specific + up-to-date knowledge |

### Fine-Tuning Techniques

#### Full Fine-Tuning
- Update all model parameters
- Requires large GPU memory (7B model ≈ 14GB for inference, 42GB+ for training)
- Risk of **catastrophic forgetting** (loses general knowledge)

#### LoRA (Low-Rank Adaptation)
```
Original: W (d × d matrix)
LoRA:    W + BA where B (d × r), A (r × d), r << d

Only train A and B matrices
r = rank (4, 8, 16, 32 are common) — smaller r = fewer params
α = scaling factor (usually = r)

Memory savings: 10-100x fewer trainable parameters
```

#### QLoRA (Quantized LoRA)
- Quantize base model to 4-bit (NF4/FP4)
- Apply LoRA adapters on top
- Train 65B model on single consumer GPU
- Small accuracy loss from quantization

#### PEFT (Parameter Efficient Fine-Tuning)
- **LoRA/QLoRA**: Adapter matrices
- **Prefix Tuning**: Prepend trainable tokens to input
- **Prompt Tuning**: Learn soft prompt tokens
- **Adapter Layers**: Small bottleneck layers between transformer layers

### RLHF (Reinforcement Learning from Human Feedback)
```
Step 1: Supervised Fine-Tuning (SFT)
        Train on high-quality human demonstrations

Step 2: Reward Model Training  
        Humans rank model outputs → train reward predictor

Step 3: PPO (Proximal Policy Optimization)
        Optimize LLM to maximize reward signal
        KL penalty: keep SFT model close (prevent reward hacking)
```

**DPO (Direct Preference Optimization):** Skips reward model; directly fine-tunes on human preferences (preferred vs rejected pairs). Simpler, more stable than PPO-based RLHF.

### Fine-Tuning Data
```python
# Instruction tuning format (Alpaca/ShareGPT)
{
    "instruction": "Translate to French",
    "input": "Hello, how are you?",
    "output": "Bonjour, comment allez-vous?"
}

# Chat format (OpenAI/Anthropic)
{
    "messages": [
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "Explain RAG"},
        {"role": "assistant", "content": "RAG stands for..."}
    ]
}
```

---

## 5. Model Context Protocol (MCP)

MCP is an open standard (by Anthropic) for connecting AI assistants to external tools and data sources in a **standardized way**.

### MCP Architecture
```
Host Application (Claude, IDE, Agent)
    ↕ MCP Protocol (JSON-RPC over stdio/HTTP/SSE)
MCP Server (tools, resources, prompts)
    ↕
External Systems (databases, APIs, file system, services)
```

### MCP Components
| Component | Description |
|-----------|-------------|
| **Tools** | Functions the LLM can call (like function calling) |
| **Resources** | Read-only data sources (files, DB records, API data) |
| **Prompts** | Reusable prompt templates |
| **Sampling** | Server asks host to generate LLM completions |

### Building an MCP Server (Python)
```python
from mcp.server import Server
from mcp.server.models import InitializationOptions
from mcp.types import Tool, TextContent
import mcp.server.stdio

app = Server("my-server")

@app.list_tools()
async def handle_list_tools() -> list[Tool]:
    return [
        Tool(
            name="get_weather",
            description="Get current weather for a city",
            inputSchema={
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "City name"}
                },
                "required": ["city"]
            }
        )
    ]

@app.call_tool()
async def handle_call_tool(name: str, arguments: dict) -> list[TextContent]:
    if name == "get_weather":
        city = arguments["city"]
        # fetch weather...
        return [TextContent(type="text", text=f"Weather in {city}: 22°C, sunny")]

async def main():
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, InitializationOptions(...))
```

### MCP Transport Types
- **stdio**: Local server launched as subprocess (VS Code extensions, Claude Desktop)
- **HTTP+SSE**: Remote server over HTTP (web services, cloud deployment)
- **WebSocket**: Bidirectional streaming

---

## 6. AI Agents

### Agent Components
```
Agent = LLM + Memory + Tools + Planning
```

| Component | Examples |
|-----------|---------|
| **LLM Brain** | GPT-4, Claude, Gemini, Llama |
| **Memory** | Buffer, vector store, summary, external DB |
| **Tools** | Web search, code execution, APIs, file I/O |
| **Planning** | ReAct, Chain-of-Thought, Tree-of-Thought |

### ReAct Pattern (Reasoning + Acting)
```
Thought → Action → Observation → Thought → Action → ... → Final Answer
```

### Multi-Agent Patterns
- **Orchestrator-Worker**: One agent coordinates, others execute
- **Peer-to-Peer**: Agents communicate directly (A2A protocol)
- **Assembly Line**: Sequential agent pipeline
- **Debate**: Multiple agents argue, judge decides
- **Mixture of Experts**: Route to specialized agent based on task

### Tool Calling (Function Calling)
```python
tools = [{
    "type": "function",
    "function": {
        "name": "search_web",
        "description": "Search the internet for information",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "num_results": {"type": "integer", "default": 5}
            },
            "required": ["query"]
        }
    }
}]

response = openai.chat.completions.create(
    model="gpt-4",
    messages=messages,
    tools=tools,
    tool_choice="auto"  # auto | none | required
)

# Check if tool was called
if response.choices[0].message.tool_calls:
    tool_call = response.choices[0].message.tool_calls[0]
    function_name = tool_call.function.name
    arguments = json.loads(tool_call.function.arguments)
    # Execute function, append result, call LLM again
```

---

## 7. Vector Databases

| Database | Best For | Notes |
|----------|---------|-------|
| **Pinecone** | Production, managed | Fully managed, scales easily |
| **Weaviate** | Open-source, hybrid search | GraphQL API, built-in modules |
| **Qdrant** | High performance | Written in Rust, advanced filtering |
| **ChromaDB** | Local development | Simple API, in-memory or persistent |
| **FAISS** | Research, local | Facebook AI, not a service |
| **pgvector** | PostgreSQL users | Vector column in Postgres |
| **Milvus** | Enterprise scale | Kubernetes-native |

### FAISS Index Types
```python
import faiss

# Flat (exact search - baseline)
index = faiss.IndexFlatL2(dimension)
index = faiss.IndexFlatIP(dimension)  # Inner Product (cosine if normalized)

# IVF (Inverted File - faster approximate)
quantizer = faiss.IndexFlatL2(dimension)
index = faiss.IndexIVFFlat(quantizer, dimension, nlist=100)
index.train(vectors)
index.nprobe = 10  # clusters to search

# HNSW (Hierarchical Navigable Small World - best speed/recall tradeoff)
index = faiss.IndexHNSWFlat(dimension, M=32)  # M = connections per node
```

---

## 8. Evaluation of GenAI Systems

### RAG Evaluation (RAGAS Framework)
| Metric | Measures |
|--------|---------|
| **Faithfulness** | Is answer grounded in retrieved context? |
| **Answer Relevancy** | Does answer address the question? |
| **Context Precision** | Retrieved docs relevant to question? |
| **Context Recall** | Was all necessary info retrieved? |

### LLM Evaluation Methods
- **ROUGE**: N-gram overlap (summarization)
- **BLEU**: Bilingual evaluation (translation)
- **BERTScore**: Semantic similarity via BERT embeddings
- **G-EVAL**: GPT-4 as judge (most flexible)
- **Human Evaluation**: Gold standard, expensive
- **LLM-as-Judge**: Use LLM to score other LLM outputs

---

## 9. GenAI Production Concerns

### Hallucination Mitigation
1. RAG — ground in retrieved facts
2. Lower temperature
3. Explicit uncertainty instructions ("say I don't know if unsure")
4. Fact-checking tool integration
5. Fine-tuning on domain-specific data

### Prompt Injection Defense
- Separate system instructions from user input with clear delimiters
- Input validation and sanitization
- Principle of least privilege for tools
- Output filtering

### Cost Optimization
- Cache common queries (semantic caching with vector DB)
- Use smaller models for classification/routing, bigger for generation
- Batch inference
- Prompt compression (remove redundant tokens)
- Model distillation (train smaller model on larger model's outputs)

### Latency Optimization
- Streaming responses (token-by-token)
- Parallel tool calls
- Retrieval caching
- Edge deployment

---

## 10. Common Interview Questions

**Q: What is RAG and why use it instead of fine-tuning?**
A: RAG retrieves relevant external documents at query time and provides them as context. It's preferred over fine-tuning when knowledge changes frequently, when citations are needed, or when you want to avoid hallucinations on factual questions.

**Q: Explain transformer self-attention.**
A: Each token creates Q, K, V vectors. Q·Kᵀ gives attention scores (how much each token attends to others). Scaled by √dₖ to stabilize gradients. Softmax normalizes scores. Scores × V gives weighted output — tokens "look at" relevant other tokens.

**Q: What is LoRA and why is it used?**
A: LoRA (Low-Rank Adaptation) fine-tunes LLMs by adding small trainable matrices alongside frozen weights. Reduces trainable params by 10-100x, enabling fine-tuning on consumer hardware. Adapters can be swapped without reloading the base model.

**Q: What is the difference between RAG and fine-tuning?**
A: RAG is for dynamic, factual, cite-able knowledge. Fine-tuning is for teaching the model a specific style, format, behavior, or domain vocabulary that's difficult to capture in prompts.

**Q: What is MCP?**
A: Model Context Protocol — an open standard for connecting AI models to external tools and data sources. Standardizes how models call tools, access resources, and interact with services across different implementations.

**Q: How do you evaluate a RAG system?**
A: Use RAGAS metrics: faithfulness (is answer grounded in context?), answer relevancy, context precision, and context recall. Also check end-to-end metrics like ROUGE/BLEU for factual tasks, or LLM-as-judge for quality.

**Q: What causes hallucinations and how do you reduce them?**
A: LLMs generate based on probability, not "knowing" facts. Reduce with: RAG to ground in real data, lower temperature, explicit instructions to say "I don't know", retrieval verification, and fine-tuning on accurate domain data.
