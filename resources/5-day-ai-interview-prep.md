# 5-Day AI Interview Prep Plan
### LLMs · Agentic AI · LangChain · LangGraph — From Zero to Interview-Ready

> **Who this is for:** Someone with little/no prior AI background who needs to be interview-ready in 5 days.
> Each day = ~4–6 hours of focused study. Skip nothing on Days 1–2 — they underpin everything else.

---

## How to Use This Guide

- Follow the days in order. Day 1 unlocks Day 2, which unlocks everything after.
- Each day has: **concepts to understand**, **the 2–3 best resources** (no rabbit holes), a **mini hands-on task**, and **interview questions to practice out loud**.
- You don't need to become an expert — you need to explain things clearly and connect ideas. That's what interviewers test.

---

## Day 1 — AI & ML Foundations

> Goal: Understand what AI/ML is, how models learn, and be able to explain core concepts without handwaving.

### Concepts to Cover

| Concept | What You Need to Know |
|---|---|
| AI vs ML vs Deep Learning | AI is the broad field; ML is learning from data; DL is ML with neural networks |
| Supervised vs Unsupervised vs Reinforcement Learning | Labeled data vs patterns vs reward signals |
| Neural networks | Layers of neurons, weights, activation functions |
| Training loop | Forward pass → loss → backpropagation → weight update |
| Overfitting / Underfitting | Model too specific vs too general — bias-variance tradeoff |
| Embeddings | Representing text/data as dense vectors; why similarity search works |
| Tokens | How LLMs see text — not words, but token pieces |

### Resources

| Resource | Link | Time |
|---|---|---|
| 3Blue1Brown — Neural Networks (playlist, watch first 3 videos) | https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi | ~45 min |
| Google ML Crash Course — Introduction | https://developers.google.com/machine-learning/crash-course/ml-intro | ~30 min |
| What are Embeddings? — Vicki Boykis (short article) | https://vickiboykis.com/what_are_embeddings | ~20 min |

> **Skip:** math-heavy derivations, backprop equations. Focus on the intuition.

### Mini Task

Open a Python notebook and run this — don't skip it, watching embeddings work cements the concept:

```python
# pip install sentence-transformers
from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

sentences = ["I love cats", "I love dogs", "The stock market crashed"]
embeddings = model.encode(sentences)

def cosine_sim(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

print(cosine_sim(embeddings[0], embeddings[1]))  # High — both about pets
print(cosine_sim(embeddings[0], embeddings[2]))  # Low — unrelated
```

### Interview Questions to Practice (say the answers out loud)

1. What's the difference between AI, ML, and Deep Learning?
2. What is a neural network and how does it learn?
3. What is an embedding and why is it useful?
4. What does "tokenization" mean in the context of LLMs?
5. What is overfitting and how do you prevent it?

---

## Day 2 — LLMs: How They Work

> Goal: Understand LLMs end-to-end — architecture, training, prompting — well enough to explain any part in an interview.

### Concepts to Cover

| Concept | What You Need to Know |
|---|---|
| Transformer architecture | Attention mechanism, encoder vs decoder, self-attention |
| Pre-training | Predicting the next token on massive text corpora |
| Fine-tuning | Training a pre-trained model on a smaller, task-specific dataset |
| RLHF | Reinforcement Learning from Human Feedback — how ChatGPT was trained to be helpful |
| Instruction tuning | Teaching a model to follow instructions (vs just predicting text) |
| Prompt Engineering | Zero-shot, few-shot, chain-of-thought (CoT), system prompts |
| RAG | Retrieval-Augmented Generation — giving an LLM access to external knowledge |
| Hallucination | Why LLMs confidently generate false information |
| Context window | The maximum tokens an LLM can see at once |
| Temperature / Top-P | How randomness in generation is controlled |

### Resources

| Resource | Link | Time |
|---|---|---|
| The Illustrated Transformer — Jay Alammar | https://jalammar.github.io/illustrated-transformer | ~40 min |
| Andrej Karpathy — "State of GPT" (watch first 30 min) | https://www.youtube.com/watch?v=bZQun8Y4L2A | ~30 min |
| Prompt Engineering Guide — Core techniques | https://www.promptingguide.ai/techniques | ~30 min |

### RAG in a Nutshell

You **must** be able to draw and explain this pipeline from memory:

```
User Query
    ↓
Embed the query → vector
    ↓
Search vector DB (FAISS / Chroma / Pinecone) → top-K relevant chunks
    ↓
Stuff chunks into LLM prompt as context
    ↓
LLM generates grounded answer
```

**Fine-tuning vs RAG — know this cold:**

| | Fine-tuning | RAG |
|---|---|---|
| When to use | Teaching the model new behavior/style | Giving the model access to fresh/private data |
| Cost | High (GPU training) | Low (retrieval + inference) |
| Data staleness | Baked in at training time | Always up-to-date |
| Hallucination risk | Still present | Lower (grounded in retrieved docs) |

### Mini Task

Try a basic prompt engineering experiment using any LLM API or the Claude / ChatGPT web UI:

1. Ask a math word problem with zero-shot prompting — note the answer
2. Ask the same question with chain-of-thought: append "Let's think step by step."
3. Compare accuracy — this is CoT in action

### Interview Questions to Practice

1. Explain the Transformer architecture and why attention is important.
2. What is RLHF and why do modern LLMs use it?
3. What is RAG and when would you use it instead of fine-tuning?
4. What causes LLM hallucination and how can you mitigate it?
5. What is chain-of-thought prompting and why does it improve reasoning?
6. What is a context window? What happens when you exceed it?

---

## Day 3 — Agentic AI

> Goal: Understand what AI agents are, how they work architecturally, and the main patterns used in production systems.

### Concepts to Cover

| Concept | What You Need to Know |
|---|---|
| What is an AI Agent? | An LLM that can take actions in a loop (perceive → think → act) |
| Tool Use / Function Calling | LLM outputs a structured call to a function; the result is fed back to the LLM |
| ReAct Pattern | Reasoning + Acting — agent interleaves thoughts and tool calls |
| Agent Memory | Short-term (in-context), long-term (vector DB), episodic (past runs) |
| Multi-Agent Systems | Multiple specialized agents collaborating — orchestrator + sub-agents |
| Human-in-the-Loop | Pausing an agent workflow to get human approval before proceeding |
| Agentic loops | The core loop: LLM → tool call → result → LLM (repeat until done) |
| MCP (Model Context Protocol) | Anthropic's standard for connecting agents to external tools/servers |

### The Core Agent Loop

```
System Prompt (role + tools available)
    ↓
User Message
    ↓
LLM thinks → decides to call a tool
    ↓
Tool executes (search, calculator, API call, code runner...)
    ↓
Result added to context
    ↓
LLM continues → calls more tools OR produces final answer
    ↓
Final Answer
```

### ReAct Pattern (must know)

```
Thought: I need to find the current price of AAPL stock.
Action: search("AAPL stock price today")
Observation: AAPL is trading at $189.45 as of March 2026.
Thought: I have the answer now.
Final Answer: AAPL is currently $189.45.
```

### Resources

| Resource | Link | Time |
|---|---|---|
| Anthropic Docs — Tool Use | https://docs.anthropic.com/en/docs/tool-use | ~30 min |
| Prompt Engineering Guide — Agents | https://www.promptingguide.ai/research/llm-agents | ~25 min |
| LangChain Blog — ReAct Agent Explained | https://blog.langchain.dev/react-agent-explained | ~20 min |

### Mini Task

Read and understand the tool-use JSON schema. You should be able to write one from scratch:

```json
{
  "name": "get_weather",
  "description": "Get the current weather for a city",
  "input_schema": {
    "type": "object",
    "properties": {
      "city": {
        "type": "string",
        "description": "The name of the city"
      }
    },
    "required": ["city"]
  }
}
```

Then, using the Anthropic or OpenAI Python SDK, make one real API call that uses a tool. Read the raw response to see how the LLM returns tool calls as structured JSON.

### Interview Questions to Practice

1. What is an AI agent? How is it different from a regular LLM call?
2. Explain the ReAct pattern. Why does it help with complex tasks?
3. What is function calling / tool use and how does it work under the hood?
4. What are the different types of memory in an agentic system?
5. When would you use a multi-agent system instead of a single agent?
6. What is human-in-the-loop and when is it necessary in production?
7. What is MCP (Model Context Protocol) and what problem does it solve?

---

## Day 4 — LangChain

> Goal: Know LangChain's core abstractions well enough to build and explain a real pipeline in an interview.

### Core Abstractions to Know

| Abstraction | What It Does |
|---|---|
| `ChatPromptTemplate` | Parameterized prompt with variables — renders into messages |
| LLM / ChatModel | The model interface — works with OpenAI, Anthropic, Ollama, etc. |
| `StrOutputParser` / `StructuredOutputParser` | Parses LLM output into plain string or typed object |
| LCEL (LangChain Expression Language) | `chain = prompt | llm | parser` — pipe operator composing components |
| Tools | Functions an agent can call, wrapped with a schema |
| `AgentExecutor` | Runs the agent loop — takes tools + LLM, handles tool calls |
| `ConversationBufferMemory` | Maintains chat history in context |
| Retrievers | Interfaces to vector DBs — returns relevant documents |

### LCEL — The Key Concept

LangChain 0.2+ uses a pipe syntax. You **must** be able to read and write this:

```python
from langchain_core.prompts import ChatPromptTemplate
from langchain_anthropic import ChatAnthropic
from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{question}")
])

llm = ChatAnthropic(model="claude-sonnet-4-6")
parser = StrOutputParser()

chain = prompt | llm | parser  # LCEL pipe composition

result = chain.invoke({"question": "What is RAG?"})
```

### RAG Pipeline in LangChain

```python
from langchain_community.vectorstores import FAISS
from langchain_anthropic import ChatAnthropic, AnthropicEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

# 1. Build vector store
embeddings = AnthropicEmbeddings()
vectorstore = FAISS.from_texts(["Your document text here..."], embeddings)
retriever = vectorstore.as_retriever()

# 2. Define prompt
prompt = ChatPromptTemplate.from_template("""
Answer the question based on the context below.
Context: {context}
Question: {question}
""")

# 3. Chain everything
llm = ChatAnthropic(model="claude-sonnet-4-6")
chain = (
    {"context": retriever, "question": RunnablePassthrough()}
    | prompt
    | llm
)

chain.invoke("What does the document say?")
```

### Resources

| Resource | Link | Time |
|---|---|---|
| LangChain Docs — Tutorials (do the first 3) | https://python.langchain.com/docs/tutorials | ~2 hrs |
| LangChain Academy — Intro to LangChain (free) | https://academy.langchain.com | ~1 hr |

### Mini Task

Build a minimal RAG chatbot end to end:
1. Load a short text document (any `.txt` file)
2. Split it into chunks, embed with any model, store in FAISS
3. Set up a retriever + prompt + LLM chain
4. Ask 3 questions and verify the answers are grounded in the document

### Interview Questions to Practice

1. What is LCEL and why did LangChain introduce it?
2. Explain the difference between a Chain and an AgentExecutor in LangChain.
3. How would you build a RAG pipeline in LangChain from scratch?
4. What is a retriever and how does it connect to a vector store?
5. How do you add memory to a LangChain conversation?
6. What are the trade-offs of using LangChain vs building agent logic from scratch?

---

## Day 5 — LangGraph + Full Review

> Goal: Understand LangGraph's stateful graph model, then consolidate all 4 days with mock interview practice.

### Why LangGraph?

LangChain's `AgentExecutor` is good for simple loops. LangGraph is for when you need:
- **Branching logic** — different paths depending on what the agent decides
- **Cycles** — looping back to previous steps (e.g., "retry if the tool failed")
- **Persistence** — save and resume agent state across requests
- **Human-in-the-loop** — pause at a node and wait for approval
- **Multi-agent** — separate graphs communicating with each other

### Core Concepts

| Concept | What It Is |
|---|---|
| `StateGraph` | The graph object — you add nodes and edges to it |
| State | A typed dictionary (TypedDict) shared across all nodes in the graph |
| Node | A Python function — receives state, returns updated state |
| Edge | A connection from one node to another |
| Conditional Edge | A function that decides which node to go to next |
| `END` | Special node marking the graph exit |
| Checkpointer | Saves graph state to a DB (SQLite, Postgres, MongoDB) for persistence |

### Minimal LangGraph Agent

```python
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END
import operator

# 1. Define state
class AgentState(TypedDict):
    messages: Annotated[list, operator.add]  # messages accumulate

# 2. Define nodes (each is a function that updates state)
def call_llm(state: AgentState):
    # call your LLM here, append response to messages
    return {"messages": ["LLM response here"]}

def should_continue(state: AgentState):
    # decide whether to loop or end
    last_message = state["messages"][-1]
    if "DONE" in last_message:
        return "end"
    return "continue"

# 3. Build the graph
graph = StateGraph(AgentState)
graph.add_node("llm", call_llm)
graph.set_entry_point("llm")
graph.add_conditional_edges(
    "llm",
    should_continue,
    {"continue": "llm", "end": END}
)

app = graph.compile()

# 4. Run
result = app.invoke({"messages": ["What is 2+2?"]})
```

### LangGraph vs AgentExecutor — Know This Cold

| | LangChain AgentExecutor | LangGraph |
|---|---|---|
| Control flow | Simple loop (think → act → observe) | Full graph with branches and cycles |
| Persistence | None by default | Built-in checkpointing |
| Human-in-the-loop | Workaround needed | First-class support |
| Multi-agent | Not designed for it | Native support via subgraphs |
| Complexity | Low — good for simple agents | Higher — needed for production workflows |

### Resources

| Resource | Link | Time |
|---|---|---|
| LangChain Academy — Intro to LangGraph (free, do modules 1–3) | https://academy.langchain.com/courses/intro-to-langgraph | ~2 hrs |
| LangGraph Docs — Quickstart | https://langchain-ai.github.io/langgraph/tutorials/introduction | ~45 min |

### Mini Task

Build a LangGraph agent with at least 2 nodes and one conditional edge:

- Node 1: Call the LLM with the user's question
- Node 2: Call a tool (e.g., a simple Python function that searches a list)
- Conditional edge: if the LLM wants to call a tool → go to Node 2, else → END

### Full Review — Day 5 Afternoon

Spend the last 2 hours doing a rapid-fire self-quiz across all topics:

**Quick-fire: answer each in 60 seconds or less**

- What is the difference between fine-tuning and RAG?
- Walk me through the ReAct pattern with an example.
- What problem does LangGraph solve that LangChain AgentExecutor doesn't?
- What is a context window and what happens when you exceed it?
- What is RLHF?
- What is an embedding and how is similarity calculated?
- Draw the core agentic loop from memory.
- What is a conditional edge in LangGraph?
- What are the trade-offs of multi-agent systems?
- When should you NOT use an AI agent?

### Interview Questions to Practice

1. What is LangGraph and when would you choose it over LangChain's AgentExecutor?
2. Explain state management in LangGraph — what is State and how does it flow?
3. How do you implement human-in-the-loop in LangGraph?
4. Walk me through building a multi-step agentic workflow in LangGraph.
5. How does checkpointing work in LangGraph and why is it useful in production?
6. What are conditional edges and when do you use them?

---

## Key Concepts Cheat Sheet

> Print or keep this open during your final review.

### LLMs

| Term | One-line definition |
|---|---|
| Transformer | Neural network architecture using self-attention; the basis of all modern LLMs |
| Token | The unit of text an LLM processes; roughly 0.75 words on average |
| Context window | Maximum tokens the model can see at once (input + output) |
| Temperature | Controls randomness: 0 = deterministic, 1+ = creative/random |
| RLHF | Training technique using human feedback to align model behavior |
| Hallucination | Model generates confident but factually wrong output |
| RAG | Retrieval-Augmented Generation — ground LLM answers in retrieved documents |
| Fine-tuning | Adapting a pre-trained model on domain-specific data |
| Embedding | Dense vector representation of text; similar meanings are close in vector space |

### Agents

| Term | One-line definition |
|---|---|
| Agent | An LLM in a loop that can use tools and act on the world |
| Tool / Function Calling | LLM outputs a structured call; the result feeds back into context |
| ReAct | Reasoning + Acting pattern — LLM alternates thoughts and tool calls |
| Memory (short-term) | The current conversation context window |
| Memory (long-term) | External vector DB storing past information the agent can retrieve |
| Multi-agent | Multiple LLM-based agents collaborating, each with a specialized role |
| MCP | Model Context Protocol — open standard for agent-to-tool connections |
| Human-in-the-loop | A breakpoint in the agent workflow requiring human approval to proceed |

### LangChain

| Term | One-line definition |
|---|---|
| LCEL | LangChain Expression Language — compose chains with the `|` pipe operator |
| ChatPromptTemplate | Reusable prompt with variables; renders to a list of messages |
| Retriever | Abstraction over a vector DB — returns relevant documents for a query |
| AgentExecutor | Runs the agent loop — handles tool dispatch and observation feeding |
| Tool (LangChain) | Python function + docstring + schema, callable by an agent |

### LangGraph

| Term | One-line definition |
|---|---|
| StateGraph | The graph builder — you define nodes and edges on it |
| State | Shared TypedDict passed between all nodes in the graph |
| Node | A Python function: receives state → returns state update |
| Edge | Directed connection from one node to another |
| Conditional Edge | A routing function that returns the name of the next node to execute |
| Checkpointer | Persists graph state to a DB; enables pause, resume, and human-in-the-loop |
| Subgraph | A full LangGraph graph used as a node inside another graph (multi-agent) |

---

## Common Interview Anti-Patterns to Avoid

- **Memorizing without understanding:** Interviewers follow up. If you say "RLHF trains using human feedback", they will ask *how*. Know one level deeper than the definition.
- **Confusing LangChain and LangGraph:** LangChain = chains and simple agents. LangGraph = stateful, cyclical, multi-step workflows. Know when to use each.
- **Not tying theory to use cases:** After explaining a concept, immediately give a concrete example. "Chain-of-thought prompting helps with multi-step math — for example, asking an LLM to 'think step by step' before answering a word problem increases accuracy."
- **Overselling what agents can do:** Agents fail. They loop. They call the wrong tool. Know the failure modes — this signals real-world experience.

---

## What to Do If You Have Extra Time

| Extra time | What to do |
|---|---|
| +1 day | Build a working LangGraph agent with tool use and memory from scratch |
| +2 days | Explore CrewAI for multi-agent patterns; build a 2-agent research pipeline |
| +3 days | Read the Anthropic Prompt Engineering guide end-to-end; study the LangGraph `prebuilt` agents |
| Long term | See [system-design-ai-prep-guide.md](./system-design-ai-prep-guide.md) for the full AI/ML track |

---

*5-day focused plan for LLMs, Agentic AI, LangChain, and LangGraph. Good luck.*
