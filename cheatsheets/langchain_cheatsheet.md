# The Complete LangChain Cheatsheet

Every component, every concept, and one real app built step by step.

## Contents

1. [What is LangChain?](#what-is-langchain)
2. [Why do we need LangChain?](#why-do-we-need-langchain)
3. [Architecture overview](#architecture-overview)
4. [Core components](#core-components)
   - [Models](#models) · [Prompts](#prompts) · [Output parsers](#output-parsers) · [Runnables and LCEL](#runnables-and-lcel) · [Runnable variants](#runnable-variants) · [Memory](#memory)
   - [Document loaders](#document-loaders) · [Text splitters](#text-splitters) · [Embeddings](#embeddings) · [Vector stores](#vector-stores) · [Retrievers](#retrievers)
   - [Chains](#chains) · [Tools](#tools) · [Agents](#agents) · [Callbacks](#callbacks) · [LangGraph](#langgraph)
5. [Build: a RAG Q&A app](#build-a-rag-qa-app)
6. [Quick reference](#quick-reference)

---

## What is LangChain?

**What it is.** LangChain is an open-source framework for building applications powered by LLMs. It doesn't replace the model. It gives you the plumbing around it: connecting prompts, models, data sources, memory, and tools into one coherent pipeline.

**The core idea.** Instead of writing custom glue code every time you connect an LLM to a database, an API, or a document store, LangChain gives you standardized, reusable building blocks (called **Runnables**) that snap together.

**In one line.** If the LLM is the engine, LangChain is the car: the chassis, wiring, and controls that turn raw model power into a working application.

## Why do we need LangChain?

**The problem.** Raw LLM API calls are stateless, have no memory, can't access your private data, and can't take real-world actions on their own.

**What LangChain solves**

- Connects LLMs to your own documents and data (RAG)
- Adds memory across conversation turns
- Lets LLMs call external tools and APIs
- Standardizes prompt → model → output pipelines
- Makes multi-step, multi-model workflows composable

**Examples**

- A customer support bot that answers from your company docs (RAG)
- An agent that checks the weather, books a flight, and emails a confirmation (tools)
- A chatbot that remembers your name across 20 messages (memory)

## Architecture overview

Every LangChain app is built from a combination of these core pieces:

| Piece | Role |
|-------|------|
| Models | The LLM or chat model |
| Prompts | Structured input templates |
| Output parsers | Structured output extraction |
| Runnables / LCEL | The composition layer connecting everything |
| Memory | Conversational state |
| Document loaders + splitters | Ingesting external data |
| Embeddings + vector stores | Semantic search |
| Retrievers | Fetching relevant context |
| Chains | Multi-step pipelines |
| Agents + tools | Autonomous decision-making |
| Callbacks | Logging, monitoring, streaming |

---

## Core components

### Models

**What.** The interface to the actual LLM. LangChain supports two types: **LLM** (text in, text out) and **ChatModel** (messages in, message out), which is what you'll use most of the time.

**Key classes.** `ChatOpenAI`, `ChatAnthropic`, `ChatGoogleGenerativeAI`, and others.

```python
from langchain_anthropic import ChatAnthropic

model = ChatAnthropic(model="claude-sonnet-4-6")
response = model.invoke("Explain RAG in one line")
print(response.content)
```

Every model implements the standard Runnable interface, so swapping `ChatAnthropic` for `ChatOpenAI` is a one-line change.

> **Why it matters:** Prompts, chains, and logic stay identical regardless of provider.

### Prompts

**What.** Templates that structure input to the model. Instead of hardcoding strings, you define reusable templates with variables.

**Key classes.** `PromptTemplate` (single string), `ChatPromptTemplate` (multi-message, with roles).

```python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful {role}."),
    ("human", "{question}")
])
formatted = prompt.invoke({"role": "tutor", "question": "What is a vector?"})
```

The template has placeholders like `{role}` and `{question}`, and `.invoke()` fills them in before the prompt reaches the model.

> **Why it matters:** Prompts become parameterized, testable, and reusable instead of scattered string concatenation across your codebase.

### Output parsers

**What.** Convert raw LLM text into structured data your code can use: strings, JSON, lists, or custom objects.

**Key classes.** `StrOutputParser`, `JsonOutputParser`, `PydanticOutputParser`.

```python
from langchain_core.output_parsers import StrOutputParser

parser = StrOutputParser()
chain = prompt | model | parser
result = chain.invoke({"role": "tutor", "question": "What is a vector?"})
```

We pipe `prompt | model | parser`. The parser takes raw text from the LLM and formats it for downstream code.

> **Why it matters:** Without parsing you're stuck doing fragile manual string manipulation. Parsers make outputs reliable for downstream code.

### Runnables and LCEL

**What.** LCEL (LangChain Expression Language) is the `|` pipe syntax that chains components together. Every component (prompts, models, parsers, retrievers) implements the **Runnable** interface, so they all share the same `.invoke()`, `.stream()`, and `.batch()` methods.

```python
chain = prompt | model | parser

chain.invoke({"role": "tutor", "question": "Explain embeddings"})

# streaming
chain.stream({"role": "tutor", "question": "Explain embeddings"})

# batch
chain.batch([
    {"role": "tutor", "question": "Q1"},
    {"role": "tutor", "question": "Q2"},
])
```

> **Why it matters:** This unified interface is what makes LangChain composable. Any Runnable can be swapped, combined, or run in parallel using the same syntax.

### Runnable variants

| Variant | What it does |
|---------|--------------|
| `RunnableParallel` | Runs multiple chains simultaneously and combines the results |
| `RunnableLambda` | Wraps any custom Python function into the pipeline |
| `RunnablePassthrough` | Passes input through unchanged, often used to keep the original data alongside transformed data in RAG chains |

> **Why it matters:** These let you build non-linear pipelines (parallel branches, custom logic, data preservation) all within the same LCEL syntax.

### Memory

**What.** Gives your chain awareness of previous conversation turns. Without it, every `.invoke()` call is stateless and isolated.

**Key approach.** Modern LangChain favors `RunnableWithMessageHistory` wrapping a chain, backed by a message store (in-memory, Redis, and so on).

```python
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

store = {}

def get_history(session_id):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

chain_with_memory = RunnableWithMessageHistory(chain, get_history)
```

The wrapper intercepts every input, fetches past messages for that session, and appends them.

> **Why it matters:** Without memory, your chatbot forgets the user's name the moment they say it. Memory makes multi-turn conversation possible.

### Document loaders

**What.** Pull data from external sources (PDFs, websites, databases, Notion, and more) into LangChain's standard `Document` format.

**Key classes.** `PyPDFLoader`, `WebBaseLoader`, `CSVLoader`, `DirectoryLoader`.

```python
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("company_policy.pdf")
docs = loader.load()
```

`PyPDFLoader` takes a file path and converts it into `Document` objects containing text and metadata.

> **Why it matters:** This is step one of any RAG pipeline. Without loaders, your LLM has no standardized way to read your data sources.

### Text splitters

**What.** Break large documents into smaller chunks that fit within context limits and retrieve cleanly.

**Key class.** `RecursiveCharacterTextSplitter` (the most common; it splits intelligently by paragraph, then sentence, then word).

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(docs)
```

This slices documents into 500-character chunks with a 50-character overlap to preserve context.

> **Why it matters:** Bad chunking breaks retrieval quality. It is one of the most impactful preprocessing steps in any RAG pipeline.

### Embeddings

**What.** Convert text chunks into numeric vectors that capture semantic meaning, used for similarity search.

**Key classes.** `OpenAIEmbeddings`, `HuggingFaceEmbeddings`, `VoyageAIEmbeddings`.

```python
from langchain_openai import OpenAIEmbeddings

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vector = embeddings.embed_query("What is LangChain?")
```

The vectors are high-dimensional and can be compared mathematically for semantic similarity.

> **Why it matters:** Embeddings make semantic search possible. Every vector store and retriever is built on them.

### Vector stores

**What.** Databases optimized to store embeddings and run fast similarity search over them.

**Key classes.** Chroma, FAISS, Pinecone, Qdrant.

```python
from langchain_chroma import Chroma

vectorstore = Chroma.from_documents(chunks, embedding=embeddings)
```

This initializes a Chroma vector store directly from the document chunks and the embedding model.

> **Why it matters:** This is where your processed, embedded knowledge lives: the searchable index your retriever queries.

### Retrievers

**What.** The interface that takes a query and returns relevant documents from a vector store. It wraps the vector store with extra retrieval logic.

```python
retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
relevant_docs = retriever.invoke("What is the refund policy?")
```

`as_retriever()` creates a Runnable that returns the top `k` most relevant chunks when queried.

**Advanced variants.** `MultiQueryRetriever` (query expansion) and `ContextualCompressionRetriever` (reranking and compression).

> **Why it matters:** Retrievers are Runnables too, so they snap directly into LCEL chains alongside prompts and models.

### Chains

**What.** Common multi-step LLM workflows, built manually with LCEL or through LangChain's higher-level helper functions.

**Key example.** The RAG chain.

```python
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain

doc_chain = create_stuff_documents_chain(model, prompt)
rag_chain = create_retrieval_chain(retriever, doc_chain)
rag_chain.invoke({"input": "What is the refund policy?"})
```

`create_retrieval_chain` combines a document-stuffing chain with your retriever to automate RAG.

> **Why it matters:** Chains save you from rewriting common patterns like "retrieve, stuff into prompt, generate" every time.

### Tools

**What.** Functions an LLM can call to interact with the outside world: APIs, calculators, search engines, databases.

```python
from langchain_core.tools import tool

@tool
def get_weather(city: str) -> str:
    """Get current weather for a city."""
    return f"It's sunny in {city}"
```

The `@tool` decorator makes LangChain inspect the function signature and docstring to expose it to the LLM.

> **Why it matters:** Tools turn a passive text generator into something that can take real actions. They are the foundation of agentic behavior.

### Agents

**What.** LLM-driven systems that decide which tools to call, and in what order, based on reasoning rather than a fixed, predefined sequence.

```python
from langchain.agents import create_react_agent, AgentExecutor

agent = create_react_agent(model, tools=[get_weather], prompt=agent_prompt)
executor = AgentExecutor(agent=agent, tools=[get_weather])
executor.invoke({"input": "What's the weather in Hyderabad?"})
```

The model and tools go into an `AgentExecutor`, and the agent autonomously determines which tools to call.

> **Why it matters:** Agents handle open-ended tasks where the steps aren't known in advance. The model reasons about what to do next at each step.

### Callbacks

**What.** Hooks into the execution lifecycle of a chain, used for logging, streaming tokens, monitoring costs, and debugging.

```python
from langchain_core.callbacks import StdOutCallbackHandler

chain.invoke(
    {"question": "Explain RAG"},
    config={"callbacks": [StdOutCallbackHandler()]}
)
```

`StdOutCallbackHandler` prints intermediate steps, API calls, and raw outputs as the chain runs.

> **Why it matters:** In production, callbacks are how you get observability. You can see the exact input and output at every stage, which is crucial for debugging agent workflows where the LLM may make several hidden calls before answering.

### LangGraph

**What.** LangChain's framework for building more complex, stateful, cyclical agent workflows, for when simple linear chains or basic agents aren't enough (multi-agent systems, loops, human-in-the-loop approval steps).

**When to use it**

- Simple Q&A or RAG → stick with LCEL chains
- Complex multi-step agent workflows with branching or looping logic → LangGraph

> **Why it matters:** LCEL is ideal for predictable, linear workflows. LangGraph adds cycles and state, so agents can loop, self-correct, and pause for human approval before running dangerous tools.

---

## Build: a RAG Q&A app

**What we're building.** A RAG-powered Q&A app over a company FAQ document, using nearly every component above.

**Flow**

```text
Load document → Split into chunks → Embed → Store in vector DB →
Retrieve relevant chunks → Generate grounded answer →
Add memory for follow-up questions
```

**Stack.** LangChain + Anthropic Claude + Chroma vector store.

### Step 1: Load and split the document

```python
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

loader = TextLoader("faq.txt")
docs = loader.load()
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(docs)
print(f"Loaded {len(chunks)} chunks")
```

We load the raw FAQ file and break it into retrieval-friendly chunks. The 50-character overlap matters: if a concept spans the end of chunk A and the start of chunk B, the overlap means the LLM still gets the full context whichever chunk is retrieved.

### Step 2: Embed and store in a vector DB

```python
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vectorstore = Chroma.from_documents(chunks, embedding=embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
```

Each chunk becomes a high-dimensional vector (via OpenAI's embedding model) and is saved into Chroma. With `k=3` the retriever fetches only the three most similar chunks per question, which saves tokens and improves accuracy.

### Step 3: Build the prompt and model

```python
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

model = ChatAnthropic(model="claude-sonnet-4-6")
prompt = ChatPromptTemplate.from_messages([
    ("system", "Answer only using the provided context.\nContext:\n{context}"),
    MessagesPlaceholder("chat_history"),
    ("human", "{input}")
])
```

A strict system prompt with a `{context}` variable forces the LLM to answer from the retrieved chunks. This grounding is the core mechanism that reduces hallucination. The `chat_history` placeholder is where Step 5 injects earlier turns.

### Step 4: Assemble the RAG chain

```python
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain

doc_chain = create_stuff_documents_chain(model, prompt)
rag_chain = create_retrieval_chain(retriever, doc_chain)
response = rag_chain.invoke({"input": "What is your refund policy?", "chat_history": []})
print(response["answer"])
```

`create_stuff_documents_chain` stuffs the retrieved documents into the prompt, and `create_retrieval_chain` runs the search against the vector database. A single `.invoke()` triggers the whole pipeline.

### Step 5: Add memory for follow-up questions

```python
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

store = {}

def get_history(session_id):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

conversational_rag = RunnableWithMessageHistory(
    rag_chain, get_history,
    input_messages_key="input",
    history_messages_key="chat_history",
    output_messages_key="answer"
)
```

Wrapping the RAG chain in `RunnableWithMessageHistory` intercepts every question, fetches that session's history, and adds it to the prompt, so the LLM can resolve pronouns like "it" or "that".

> **Note:** The retriever in this setup still searches on the latest question alone. For follow-ups that depend heavily on earlier turns, `create_history_aware_retriever` rewrites the question using the history before retrieval.

### Step 6: Run the full app

```python
config = {"configurable": {"session_id": "user_123"}}

r1 = conversational_rag.invoke({"input": "What is your refund policy?"}, config=config)
print(r1["answer"])

r2 = conversational_rag.invoke({"input": "Does that apply to international orders too?"}, config=config)
print(r2["answer"])
```

Because memory is attached, the second question doesn't need to mention "refund policy". The chain treats it as a follow-up. The pattern combines loaders, splitters, embeddings, vector stores, and memory.

---

## Quick reference

| Component | Purpose |
|-----------|---------|
| Model | Talk to the LLM |
| Prompt | Structure input |
| Output Parser | Structure output |
| Runnable / LCEL | Compose everything |
| Memory | Persist conversation state |
| Document Loader | Ingest external data |
| Text Splitter | Chunk documents |
| Embeddings | Convert text → vectors |
| Vector Store | Store and search vectors |
| Retriever | Fetch relevant chunks |
| Chain | Multi-step pipeline |
| Tool | Action the LLM can call |
| Agent | Reasoning + tool use |
| Callback | Logging / monitoring |
| LangGraph | Complex stateful workflows |
