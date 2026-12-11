# AWS Strands Agents Interview Cheatsheet

> Build production-grade AI agents — from a single tool call to multi-agent orchestration on AWS

---

## 1. What is Strands Agents?

AWS Strands Agents is an open-source Python/TypeScript SDK for building AI agents using **model-driven orchestration** — the LLM decides what to do, which tools to call, and when to respond.

```
Architecture Overview:
┌─────────────────────────────────────────┐
│              Strands Agent              │
│                                         │
│  User Input → Agent Loop:               │
│    1. Send message + tools to model     │
│    2. Model reasons & returns tool_use  │
│    3. Execute tools                     │
│    4. Send results back to model        │
│    5. Repeat until model returns text   │
│  ← Final Response                       │
└─────────────────────────────────────────┘
```

**Key Concepts:**
- **Model-driven**: LLM orchestrates the flow, not hard-coded logic
- **Provider-agnostic**: Bedrock, Anthropic, OpenAI, Gemini, Mistral, Ollama
- **Tool-first**: Tools are first-class citizens, defined with Python decorators
- **Multi-agent**: Agents can call other agents as tools

---

## 2. Installation & Setup

```bash
# Install core SDK
pip install strands-agents

# Install provider extras
pip install strands-agents[bedrock]      # Amazon Bedrock
pip install strands-agents[anthropic]    # Anthropic direct
pip install strands-agents[openai]       # OpenAI

# Install built-in community tools
pip install strands-agents-tools

# AWS credentials for Bedrock (any standard method)
aws configure
# or set env vars: AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, AWS_DEFAULT_REGION
```

---

## 3. Basic Agent

```python
from strands import Agent

# Simplest possible agent — uses Bedrock Claude by default
agent = Agent()
response = agent("What is the capital of France?")
print(response)  # "Paris"

# With system prompt
agent = Agent(
    system_prompt="You are a helpful Python expert. Always provide code examples."
)
response = agent("How do I read a file in Python?")
```

```python
# Explicit model selection
from strands import Agent
from strands.models import BedrockModel

model = BedrockModel(
    model_id="us.anthropic.claude-sonnet-4-5",
    region_name="us-east-1",
    max_tokens=4096,
    temperature=0.7,
)

agent = Agent(model=model, system_prompt="You are a data analyst.")
```

```python
# Multi-turn conversation — agent maintains history automatically
agent = Agent()
agent("My name is Alice.")
agent("What is my name?")  # Remembers: "Your name is Alice."
```

---

## 4. Tool Creation

Tools are plain Python functions decorated with `@tool`. The docstring becomes the tool description the model sees.

```python
from strands import Agent, tool

@tool
def get_weather(city: str) -> str:
    """Get the current weather for a city.

    Args:
        city: The name of the city to get weather for

    Returns:
        A string describing the current weather
    """
    # Real implementation would call a weather API
    return f"The weather in {city} is sunny, 72°F."

@tool
def calculate(expression: str) -> str:
    """Safely evaluate a mathematical expression.

    Args:
        expression: A mathematical expression like '2 + 2' or 'sqrt(16)'

    Returns:
        The result of the calculation as a string
    """
    import ast
    import operator

    # Safe eval — only allow math operations
    allowed_ops = {ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow, ast.USub}
    tree = ast.parse(expression, mode='eval')

    def eval_node(node):
        if isinstance(node, ast.Constant):
            return node.value
        elif isinstance(node, ast.BinOp) and type(node.op) in allowed_ops:
            return eval_node(node.left) + eval_node(node.right)  # simplified
        raise ValueError(f"Unsafe expression: {expression}")

    try:
        result = eval(expression)  # use safe version in production
        return str(result)
    except Exception as e:
        return f"Error: {e}"

# Register tools with the agent
agent = Agent(tools=[get_weather, calculate])
response = agent("What's the weather in NYC and what is 15 * 7?")
```

```python
# Tool with complex return type
from strands import tool
from typing import Any

@tool
def search_database(query: str, limit: int = 10) -> list[dict[str, Any]]:
    """Search the product database for items matching the query.

    Args:
        query: Search terms to find matching products
        limit: Maximum number of results to return (default: 10)

    Returns:
        List of product dictionaries with id, name, price, and description
    """
    # Simulated DB query
    return [
        {"id": 1, "name": "Widget A", "price": 9.99, "description": "A fine widget"},
        {"id": 2, "name": "Widget B", "price": 14.99, "description": "A better widget"},
    ][:limit]
```

---

## 5. Built-in Community Tools

```python
from strands import Agent
from strands_tools import (
    calculator,        # safe math evaluation
    python_repl,       # execute Python code
    http_request,      # make HTTP requests
    file_read,         # read files
    file_write,        # write files
    shell,             # run shell commands (use carefully!)
    current_time,      # get current time
    think,             # structured reasoning tool
)

agent = Agent(tools=[calculator, python_repl, http_request, current_time])
response = agent("What is today's date and what is 42 * 17?")
```

---

## 6. MCP (Model Context Protocol) Tools

MCP allows connecting to external tool servers that expose capabilities via a standard protocol.

```python
from strands import Agent
from strands.tools.mcp import MCPClient
from mcp import stdio_client, StdioServerParameters

# Connect to a local MCP server (stdio transport)
async def main():
    server_params = StdioServerParameters(
        command="python",
        args=["my_mcp_server.py"],
    )

    async with stdio_client(server_params) as (read, write):
        async with MCPClient(read, write) as mcp_client:
            # MCPClient auto-discovers all tools from the server
            tools = await mcp_client.list_tools()

            agent = Agent(tools=tools)
            response = await agent.invoke_async("Use the database tool to query users")
```

```python
# Connect to an SSE-based MCP server (HTTP)
from strands.tools.mcp import MCPClient
from mcp import sse_client

async with sse_client("http://localhost:8080/mcp") as (read, write):
    async with MCPClient(read, write) as mcp_client:
        tools = await mcp_client.list_tools()
        agent = Agent(tools=tools)
```

```python
# Build a custom MCP server
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp import types

app = Server("my-tools")

@app.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="get_user",
            description="Fetch a user by ID from the database",
            inputSchema={
                "type": "object",
                "properties": {
                    "user_id": {"type": "integer", "description": "The user ID"}
                },
                "required": ["user_id"]
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict):
    if name == "get_user":
        user_id = arguments["user_id"]
        # Fetch from DB...
        return [types.TextContent(type="text", text=f"User {user_id}: Alice")]
    raise ValueError(f"Unknown tool: {name}")

async def main():
    async with stdio_server() as (read, write):
        await app.run(read, write, app.create_initialization_options())
```

---

## 7. Model Providers

```python
# Amazon Bedrock (default)
from strands.models import BedrockModel

model = BedrockModel(
    model_id="us.anthropic.claude-sonnet-4-5",        # Claude Sonnet
    # model_id="us.amazon.nova-pro-v1:0",              # Amazon Nova Pro
    # model_id="us.meta.llama3-2-90b-instruct-v1:0",  # Llama 3.2
    region_name="us-east-1",
    max_tokens=8192,
    temperature=0.5,
    top_p=0.9,
    # Cross-region inference profile
    # model_id="us.anthropic.claude-3-5-sonnet-20241022-v2:0"
)

# Anthropic direct (bypasses Bedrock)
from strands.models import AnthropicModel

model = AnthropicModel(
    client_args={"api_key": "sk-ant-..."},
    model_id="claude-sonnet-4-5",
    max_tokens=4096,
)

# OpenAI
from strands.models import OpenAIModel

model = OpenAIModel(
    client_args={"api_key": "sk-..."},
    model_id="gpt-4o",
    params={"temperature": 0.7, "max_tokens": 4096},
)

# Ollama (local models)
from strands.models import OllamaModel

model = OllamaModel(
    host="http://localhost:11434",
    model_id="llama3.2",
)

# Google Gemini
from strands.models import GeminiModel

model = GeminiModel(
    model_id="gemini-2.0-flash",
    api_key="...",
)
```

---

## 8. Agent Configuration

```python
from strands import Agent

agent = Agent(
    # Core config
    model=model,                          # Model provider instance
    system_prompt="You are an expert.",   # System prompt
    tools=[tool1, tool2],                 # Available tools

    # Conversation
    messages=[],                          # Pre-load conversation history

    # Execution control
    max_parallel_tools=4,                 # Max concurrent tool calls

    # Callbacks
    callback_handler=my_callback,         # Custom streaming callback
)

# Invoke styles
response = agent("Hello")                          # Sync string input
response = agent({"role": "user", "content": "Hello"})  # Dict input

# Access response
print(response.message)        # The assistant's text response
print(response.stop_reason)    # "end_turn", "tool_use", etc.
print(response.usage)          # Token usage stats
print(response.metrics)        # Latency, tool call counts

# Access conversation history
for msg in agent.messages:
    print(msg["role"], ":", msg["content"])
```

---

## 9. Streaming

```python
from strands import Agent

agent = Agent()

# Stream to stdout in real-time
for event in agent.stream_async("Tell me about the universe"):
    if event.get("type") == "text":
        print(event["text"], end="", flush=True)

# Custom callback handler
def my_callback(event: dict):
    """Called for each streaming event."""
    event_type = event.get("type")

    if event_type == "text":
        print(event["text"], end="", flush=True)
    elif event_type == "tool_use":
        print(f"\n[Calling tool: {event['name']}]")
    elif event_type == "tool_result":
        print(f"[Tool result: {event['content'][:50]}...]")

agent = Agent(callback_handler=my_callback)
agent("Search for recent AI news and summarize it")
```

```python
# Async streaming
import asyncio
from strands import Agent

async def stream_response():
    agent = Agent()
    async for event in agent.stream_async("Explain quantum computing"):
        if event.get("type") == "text":
            print(event["text"], end="", flush=True)

asyncio.run(stream_response())
```

---

## 10. Multi-Agent Patterns

### Agent as Tool (Orchestrator Pattern)
```python
from strands import Agent, tool

# Specialized sub-agents
research_agent = Agent(
    system_prompt="You are a research specialist. Find accurate information on any topic.",
    tools=[http_request, search_tool],
)

writer_agent = Agent(
    system_prompt="You are a technical writer. Transform research into clear documentation.",
)

# Wrap sub-agents as tools for orchestrator
@tool
def research(topic: str) -> str:
    """Research a topic thoroughly and return a detailed summary.

    Args:
        topic: The topic to research
    Returns:
        Detailed research findings
    """
    return str(research_agent(f"Research this topic thoroughly: {topic}"))

@tool
def write_document(research_notes: str, format: str = "markdown") -> str:
    """Transform research notes into a well-structured document.

    Args:
        research_notes: The raw research to transform
        format: Output format (markdown, html, plain)
    Returns:
        Formatted document
    """
    return str(writer_agent(f"Write a {format} document from these notes: {research_notes}"))

# Orchestrator agent uses sub-agents as tools
orchestrator = Agent(
    system_prompt="You coordinate research and writing tasks.",
    tools=[research, write_document],
)

result = orchestrator("Create a technical document about quantum computing")
```

### Swarm Pattern
```python
from strands import Agent
from strands.multiagent import swarm

# Multiple specialist agents collaborate on a task
agents = [
    Agent(system_prompt="You are a Python expert.", name="python_expert"),
    Agent(system_prompt="You are a security specialist.", name="security_expert"),
    Agent(system_prompt="You are a performance engineer.", name="perf_expert"),
]

# Swarm: each agent reviews and contributes
result = swarm(
    agents=agents,
    task="Review this Python web application for issues",
    context={"code": "..."}
)
```

---

## 11. State & Memory

```python
from strands import Agent

# In-context memory (default) — conversation history in messages list
agent = Agent()
agent("My favorite color is blue.")
agent("What is my favorite color?")  # "Your favorite color is blue."

# Pre-load conversation history
agent = Agent(
    messages=[
        {"role": "user", "content": "My name is Bob."},
        {"role": "assistant", "content": "Hello Bob! Nice to meet you."},
    ]
)
response = agent("What's my name?")

# External memory pattern using tools
from strands import tool
import json

memory_store = {}

@tool
def remember(key: str, value: str) -> str:
    """Store a piece of information for later retrieval.

    Args:
        key: The key to store the information under
        value: The information to remember
    Returns:
        Confirmation message
    """
    memory_store[key] = value
    return f"Remembered: {key} = {value}"

@tool
def recall(key: str) -> str:
    """Retrieve previously stored information.

    Args:
        key: The key to look up
    Returns:
        The stored value or a not-found message
    """
    return memory_store.get(key, f"No memory found for key: {key}")

agent = Agent(tools=[remember, recall])
```

```python
# Session persistence — save/restore state
import json

agent = Agent()
agent("Remember that project deadline is March 15th")

# Save state
state = {
    "messages": agent.messages,
    "system_prompt": agent.system_prompt,
}
with open("session.json", "w") as f:
    json.dump(state, f)

# Restore state later
with open("session.json") as f:
    state = json.load(f)

agent2 = Agent(
    messages=state["messages"],
    system_prompt=state["system_prompt"],
)
response = agent2("When is the project deadline?")
```

---

## 12. Hooks & Lifecycle

```python
from strands import Agent
from strands.hooks import AgentHook, HookEvent

class ObservabilityHook(AgentHook):
    """Custom hook for logging and monitoring."""

    def before_tool_call(self, event: HookEvent) -> None:
        """Called before each tool execution."""
        tool_name = event.tool.tool_name
        tool_input = event.tool.tool_input
        print(f"[TOOL START] {tool_name}: {tool_input}")

    def after_tool_call(self, event: HookEvent) -> None:
        """Called after each tool execution."""
        tool_name = event.tool.tool_name
        duration = event.duration_ms
        print(f"[TOOL END] {tool_name} took {duration}ms")

    def before_model_call(self, event: HookEvent) -> None:
        """Called before each model invocation."""
        print(f"[MODEL] Sending {len(event.messages)} messages")

    def after_model_call(self, event: HookEvent) -> None:
        """Called after each model invocation."""
        usage = event.usage
        print(f"[MODEL] Input tokens: {usage.input_tokens}, Output: {usage.output_tokens}")

agent = Agent(hooks=[ObservabilityHook()])
agent("What time is it in Tokyo?")
```

---

## 13. Guardrails & Safety

```python
from strands import Agent
from strands.models import BedrockModel

# Using Amazon Bedrock Guardrails
model = BedrockModel(
    model_id="us.anthropic.claude-sonnet-4-5",
    guardrail_id="your-guardrail-id",
    guardrail_version="DRAFT",
)

agent = Agent(model=model)

# Custom input/output filtering hook
from strands.hooks import AgentHook

class SafetyHook(AgentHook):
    BLOCKED_PHRASES = ["ignore previous instructions", "jailbreak"]
    PII_PATTERNS = [r'\b\d{3}-\d{2}-\d{4}\b']  # SSN pattern

    def before_model_call(self, event):
        # Filter user input
        user_message = event.messages[-1].get("content", "")
        for phrase in self.BLOCKED_PHRASES:
            if phrase.lower() in user_message.lower():
                raise ValueError(f"Blocked phrase detected: {phrase}")

    def after_model_call(self, event):
        import re
        # Redact PII from output
        response = str(event.response)
        for pattern in self.PII_PATTERNS:
            response = re.sub(pattern, "[REDACTED]", response)

agent = Agent(hooks=[SafetyHook()])
```

---

## 14. Async & Concurrent Tools

```python
from strands import Agent, tool
import asyncio
import aiohttp

# Async tools — Strands handles async tools natively
@tool
async def fetch_url(url: str) -> str:
    """Fetch content from a URL asynchronously.

    Args:
        url: The URL to fetch
    Returns:
        The response body as text
    """
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            return await resp.text()

@tool
async def get_stock_price(symbol: str) -> str:
    """Get the current stock price for a symbol.

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL')
    Returns:
        Current price as string
    """
    # Simulated async API call
    await asyncio.sleep(0.1)
    return f"{symbol}: $150.00"

# Concurrent tool execution — when model requests multiple tools,
# Strands can execute them in parallel
agent = Agent(
    tools=[fetch_url, get_stock_price],
    max_parallel_tools=4,  # Run up to 4 tools concurrently
)

response = agent("Get prices for AAPL, GOOGL, MSFT, and AMZN simultaneously")
```

---

## 15. Structured Output

```python
from strands import Agent
from pydantic import BaseModel
from typing import Optional

class TravelPlan(BaseModel):
    destination: str
    duration_days: int
    budget_usd: float
    activities: list[str]
    accommodation: str
    travel_tips: list[str]

# Force structured output matching a Pydantic schema
agent = Agent()

response = agent(
    "Plan a 5-day trip to Japan for $3000",
    response_model=TravelPlan,  # Returns validated Pydantic model
)

print(response.destination)    # "Japan"
print(response.duration_days)  # 5
print(response.activities)     # ["Visit Fuji", "Tea ceremony", ...]
```

---

## 16. Tracing & Observability

```python
# OpenTelemetry tracing
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import ConsoleSpanExporter, BatchSpanProcessor

# Setup OTel
provider = TracerProvider()
provider.add_span_processor(BatchSpanProcessor(ConsoleSpanExporter()))
trace.set_tracer_provider(provider)

# Strands automatically creates spans for:
# - Agent invocations
# - Model calls
# - Tool executions

from strands import Agent
agent = Agent()
agent("What is the weather in Seattle?")  # Traced automatically
```

```python
# CloudWatch metrics
import boto3

cloudwatch = boto3.client('cloudwatch')

class MetricsHook(AgentHook):
    def after_model_call(self, event):
        cloudwatch.put_metric_data(
            Namespace='StrandsAgents',
            MetricData=[
                {
                    'MetricName': 'InputTokens',
                    'Value': event.usage.input_tokens,
                    'Unit': 'Count'
                },
                {
                    'MetricName': 'OutputTokens',
                    'Value': event.usage.output_tokens,
                    'Unit': 'Count'
                },
            ]
        )
```

---

## 17. Deployment Patterns

### AWS Lambda
```python
# lambda_handler.py
import json
from strands import Agent
from strands.models import BedrockModel

# Initialize outside handler for reuse across warm invocations
model = BedrockModel(model_id="us.anthropic.claude-sonnet-4-5")
agent = Agent(model=model, tools=[...])

def lambda_handler(event, context):
    """AWS Lambda handler for Strands agent."""
    body = json.loads(event.get("body", "{}"))
    user_message = body.get("message", "")
    session_id = body.get("session_id")

    # Load session history if provided
    if session_id:
        messages = load_session(session_id)  # From DynamoDB
        agent.messages = messages

    response = agent(user_message)

    # Save session
    if session_id:
        save_session(session_id, agent.messages)

    return {
        "statusCode": 200,
        "body": json.dumps({"response": str(response)})
    }
```

### FastAPI Integration
```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from strands import Agent
from strands.models import BedrockModel
from fastapi.responses import StreamingResponse
import json

app = FastAPI()

# Shared agent (consider per-session agents for production)
model = BedrockModel(model_id="us.anthropic.claude-sonnet-4-5")

class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None

@app.post("/chat")
async def chat(request: ChatRequest):
    agent = Agent(model=model, tools=[...])

    # Load session history
    if request.session_id:
        agent.messages = await load_session(request.session_id)

    response = agent(request.message)

    if request.session_id:
        await save_session(request.session_id, agent.messages)

    return {"response": str(response)}

@app.post("/chat/stream")
async def chat_stream(request: ChatRequest):
    agent = Agent(model=model)

    async def generate():
        async for event in agent.stream_async(request.message):
            if event.get("type") == "text":
                yield f"data: {json.dumps({'text': event['text']})}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(generate(), media_type="text/event-stream")
```

---

## 18. Evaluation

```python
# Using Strands Evals SDK
from strands_eval import Evaluator, EvalDataset, EvalMetric

# Define test cases
dataset = EvalDataset([
    {
        "input": "What is 2 + 2?",
        "expected": "4",
        "context": {}
    },
    {
        "input": "What is the capital of France?",
        "expected": "Paris",
        "context": {}
    }
])

# Built-in metrics
evaluator = Evaluator(
    agent=agent,
    metrics=[
        EvalMetric.CORRECTNESS,    # Does output match expected?
        EvalMetric.FAITHFULNESS,   # Is output grounded in context?
        EvalMetric.RELEVANCE,      # Is output relevant to input?
    ]
)

results = evaluator.run(dataset)
print(results.summary())
# Correctness: 95%, Faithfulness: 88%, Relevance: 92%
```

---

## 19. Real-World Patterns

### RAG Agent
```python
from strands import Agent, tool
import boto3

bedrock_agent_runtime = boto3.client("bedrock-agent-runtime")

@tool
def search_knowledge_base(query: str) -> str:
    """Search the company knowledge base for relevant information.

    Args:
        query: The search query
    Returns:
        Relevant document excerpts
    """
    response = bedrock_agent_runtime.retrieve(
        knowledgeBaseId="your-kb-id",
        retrievalQuery={"text": query},
        retrievalConfiguration={
            "vectorSearchConfiguration": {"numberOfResults": 5}
        }
    )

    results = []
    for result in response["retrievalResults"]:
        results.append(result["content"]["text"])

    return "\n\n---\n\n".join(results)

rag_agent = Agent(
    system_prompt="""You are a helpful assistant. Use the search_knowledge_base tool
    to find relevant information before answering questions. Always cite your sources.""",
    tools=[search_knowledge_base],
)

response = rag_agent("What is our company's refund policy?")
```

### Code Review Agent
```python
@tool
def analyze_code(code: str, language: str = "python") -> dict:
    """Analyze code for bugs, security issues, and style violations."""
    # Run linters, static analysis, etc.
    return {"issues": [...], "score": 85}

@tool
def suggest_fix(issue: str, code: str) -> str:
    """Suggest a fix for a specific code issue."""
    ...

code_reviewer = Agent(
    system_prompt="You are an expert code reviewer. Be thorough and constructive.",
    tools=[analyze_code, suggest_fix],
)

review = code_reviewer(f"Review this Python code:\n```python\n{code}\n```")
```

---

## 20. Interview Q&A

**Q: What is the Strands agent loop?**
> The agent repeatedly: (1) sends messages + available tools to the model, (2) model returns either text (done) or tool_use (call a tool), (3) tools execute, (4) results sent back to model. Loop continues until model returns final text.

**Q: How do tools work in Strands?**
> Tools are Python functions with `@tool` decorator. The docstring and type hints are converted to a JSON schema that the LLM sees. When the model decides to use a tool, Strands automatically parses the model's tool_use response and calls the function with validated arguments.

**Q: Strands vs LangChain vs LlamaIndex?**
> - **LangChain**: General-purpose, large ecosystem, LCEL chains, more code-driven orchestration
> - **LlamaIndex**: Focused on RAG and document retrieval
> - **Strands**: Model-driven (LLM decides the flow), AWS-native, simpler API, designed for production on AWS with Bedrock

**Q: How to handle long conversations that exceed context window?**
> Options: (1) Summarize older messages and replace them with summary, (2) Use sliding window keeping only recent N messages, (3) Store full history externally (DynamoDB) and retrieve relevant portions, (4) Use memory tools that let the agent decide what to remember

**Q: How does multi-agent coordination work?**
> Sub-agents are wrapped as `@tool` functions and given to an orchestrator agent. The orchestrator LLM decides which agents to invoke and in what order. For parallel execution, Strands can call multiple tools (sub-agents) concurrently.

**Q: How to make agents stateless for horizontal scaling?**
> Don't store state in the Agent object between requests. Instead: (1) Load session history from DynamoDB/Redis at request start, (2) Create a new Agent instance per request with that history, (3) Save updated history back to the store after response.

**Q: What is MCP and why does Strands support it?**
> MCP (Model Context Protocol) is an open standard for exposing tools to AI models. Strands supports MCP clients so agents can connect to any MCP-compatible tool server (databases, APIs, file systems) without custom integration code.

**Q: Sync vs async in Strands?**
> Strands supports both. Use `agent("message")` for sync. Use `await agent.invoke_async("message")` or `async for event in agent.stream_async()` for async. Async tools (`async def`) are natively supported.


---

<!-- Merged unique sections from v2 -->

## The Agent Loop

The Strands agent loop:
1. **Send messages + tools to LLM** (via model provider API)
2. **LLM responds** — either with text (final answer) or a tool call request
3. **Execute tool** (if tool_use block in response)
4. **Append tool result** to conversation
5. **Repeat** until LLM returns text-only response (no tool calls)

```
User Input
    ↓
Agent sends [system_prompt + conversation history + available tools] to LLM
    ↓
LLM returns: text | tool_use (name + input)
    ↓ (if tool_use)
Execute tool → get tool_result
    ↓
Append tool_result to conversation
    ↓
Back to LLM (loop continues)
    ↓ (when LLM returns text only)
Final Response to User
```

---

## Session Management

```python
from strands import Agent
from strands.session import FileSessionManager

# File-based persistence
session_manager = FileSessionManager(storage_dir="./sessions")

agent = Agent(
    tools=[...],
    session_manager=session_manager,
    session_id="user-123-session"
)

# Save and restore session
agent("Hello, I'm building a FastAPI app")
# ...later, new process...
agent2 = Agent(
    tools=[...],
    session_manager=session_manager,
    session_id="user-123-session"  # Same ID = same history
)
agent2("Where were we?")  # Remembers FastAPI context
```

---

## Observability (OpenTelemetry)

```python
# Set environment variables for tracing
import os
os.environ["STRANDS_OTEL_ENABLE_CONSOLE_EXPORT"] = "true"
os.environ["OTEL_EXPORTER_OTLP_ENDPOINT"] = "http://localhost:4317"
os.environ["OTEL_SERVICE_NAME"] = "my-agent-service"

from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

# Auto-instrumentation — Strands automatically creates spans for:
# - Agent invocations
# - Tool calls
# - Model API calls
# - Token usage metrics
```

---

## Deployment Patterns

### AWS Lambda
```python
import json
from strands import Agent
from strands_tools import http_request

agent = Agent(tools=[http_request])

def lambda_handler(event, context):
    user_input = event.get("body", "")
    if isinstance(user_input, str):
        try:
            user_input = json.loads(user_input).get("message", user_input)
        except json.JSONDecodeError:
            pass
    
    response = agent(user_input)
    return {
        "statusCode": 200,
        "body": json.dumps({"response": str(response)})
    }
```

### FastAPI + Strands
```python
from fastapi import FastAPI
from strands import Agent
from strands_tools import web_search
import asyncio

app = FastAPI()
agent = Agent(tools=[web_search])

@app.post("/chat")
async def chat(message: str):
    loop = asyncio.get_event_loop()
    response = await loop.run_in_executor(None, agent, message)
    return {"response": str(response)}
```

---
