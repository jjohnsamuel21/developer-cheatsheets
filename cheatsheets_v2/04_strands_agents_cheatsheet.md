# AWS Strands Agents Framework — Interview Prep Cheatsheet

---

## 1. What is Strands Agents?

**Strands Agents** is an open-source SDK (by AWS) for building AI agents in Python and TypeScript. It follows a **model-driven agentic loop** — the LLM decides which tools to call, executes them, and iterates until the task is complete.

**Core Philosophy:** Minimal code to build production-ready agents with tools, memory, multi-agent orchestration, and observability.

```bash
pip install strands-agents strands-agents-tools
```

---

## 2. Basic Agent

```python
from strands import Agent
from strands_tools import calculator, current_time

# Simplest agent
agent = Agent(tools=[calculator, current_time])
response = agent("What is 25 * 47, and what time is it?")
print(response)

# With model config
from strands.models import BedrockModel

model = BedrockModel(
    model_id="us.amazon.nova-pro-v1:0",
    region_name="us-east-1",
    temperature=0.7,
    max_tokens=4096,
)

agent = Agent(
    model=model,
    system_prompt="You are a helpful assistant.",
    tools=[calculator, current_time],
)
```

---

## 3. The Agent Loop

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

## 4. Creating Custom Tools

Tools are Python functions decorated with `@tool`. Strands uses docstrings and type hints to build the tool schema for the LLM.

```python
from strands import tool

@tool
def get_weather(city: str, units: str = "celsius") -> str:
    """
    Get the current weather for a city.
    
    Args:
        city: The name of the city to get weather for
        units: Temperature units - 'celsius' or 'fahrenheit'
    
    Returns:
        Weather information as a string
    """
    # Your implementation
    return f"The weather in {city} is 22°{units[0].upper()}"

# Tool with complex types
from typing import List, Optional
from pydantic import BaseModel

class SearchResult(BaseModel):
    title: str
    url: str
    snippet: str

@tool
def search_web(query: str, max_results: int = 5) -> List[SearchResult]:
    """Search the web for information."""
    # Implementation
    return [SearchResult(title="...", url="...", snippet="...")]
```

---

## 5. Model Providers

### Amazon Bedrock (Default)
```python
from strands.models import BedrockModel

model = BedrockModel(
    model_id="us.anthropic.claude-3-5-sonnet-20241022-v2:0",
    region_name="us-east-1",
    temperature=0.5,
    max_tokens=8192,
    streaming=True,
)
```

### Anthropic
```python
from strands.models.anthropic import AnthropicModel

model = AnthropicModel(
    client_args={"api_key": "your-api-key"},
    model_id="claude-sonnet-4-20250514",
    max_tokens=8192,
)
```

### OpenAI
```python
from strands.models.openai import OpenAIModel

model = OpenAIModel(
    client_args={"api_key": "your-api-key"},
    model_id="gpt-4o",
    params={"temperature": 0.7}
)
```

### LiteLLM (100+ providers)
```python
from strands.models.litellm import LiteLLMModel

model = LiteLLMModel(
    model_id="gemini/gemini-1.5-pro",
    params={"temperature": 0.7}
)
```

### Ollama (Local)
```python
from strands.models.ollama import OllamaModel

model = OllamaModel(
    model_id="llama3.1",
    host="http://localhost:11434"
)
```

---

## 6. Agent State & Conversation Management

```python
from strands import Agent
from strands.agent.conversation_manager import SlidingWindowConversationManager

# Sliding window (keeps last N messages)
conv_manager = SlidingWindowConversationManager(
    window_size=20,  # keep last 20 messages
)

# Summarizing (summarizes old messages)
from strands.agent.conversation_manager import SummarizingConversationManager
conv_manager = SummarizingConversationManager(
    max_messages=50,
    summary_ratio=0.5,  # summarize oldest 50%
)

agent = Agent(
    tools=[...],
    conversation_manager=conv_manager,
)

# Access state
print(agent.messages)      # conversation history
print(agent.state)         # persistent agent state dict
agent.state["user_prefs"] = {"theme": "dark"}

# Multi-turn conversation
agent("Remember my name is Alice")
agent("What's my name?")  # Remembers Alice
```

---

## 7. Session Management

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

## 8. Multi-Agent Patterns

### Agents as Tools (Subagents)
```python
from strands import Agent, tool

# Create a specialized subagent
research_agent = Agent(
    system_prompt="You are a research specialist. Find accurate information.",
    tools=[web_search, read_url]
)

# Wrap as tool for orchestrator
@tool
def research(query: str) -> str:
    """Research a topic thoroughly."""
    return str(research_agent(query))

# Orchestrator uses subagent
orchestrator = Agent(
    system_prompt="You coordinate tasks using specialized agents.",
    tools=[research, code_agent_tool, write_tool]
)

orchestrator("Research quantum computing and write a blog post about it")
```

### Swarm (Parallel Agents)
```python
from strands.multiagent import Swarm

swarm = Swarm(
    agents=[agent1, agent2, agent3],
    max_rounds=5
)
result = swarm.run("Analyze this dataset from multiple perspectives")
```

### Graph (Workflow Orchestration)
```python
from strands.multiagent import Graph, Node

# Define nodes
extract_node = Node(agent=extract_agent, name="extract")
analyze_node = Node(agent=analyze_agent, name="analyze")
report_node = Node(agent=report_agent, name="report")

# Build graph
graph = Graph()
graph.add_edge(extract_node, analyze_node)
graph.add_edge(analyze_node, report_node)

result = graph.run("Process this document")
```

### Agent2Agent (A2A Protocol)
```python
from strands.multiagent.a2a import A2AServer, A2AExecutor

# Expose agent as A2A server
executor = A2AExecutor(agent=my_agent)
server = A2AServer(executor=executor, host="0.0.0.0", port=8080)
server.serve()

# Connect to another A2A agent
from strands.multiagent.a2a import A2AAgent
remote_agent = A2AAgent(url="http://other-agent:8080")
result = await remote_agent("Do something")
```

---

## 9. Model Context Protocol (MCP) Tools

MCP allows agents to use tools served by external MCP servers.

```python
from strands.tools.mcp import MCPClient
from mcp import stdio_server_params, SSEServerParams

# Connect to stdio MCP server
mcp_client = MCPClient(lambda: stdio_server_params(
    command="python",
    args=["my_mcp_server.py"]
))

# Connect to HTTP/SSE MCP server
mcp_client = MCPClient(lambda: SSEServerParams(
    url="http://localhost:8080/sse"
))

with mcp_client:
    tools = mcp_client.list_tools_sync()
    agent = Agent(tools=tools)
    result = agent("Use the MCP tools to help me")
```

---

## 10. Streaming

```python
from strands import Agent

agent = Agent(tools=[...])

# Callback-based streaming
def stream_handler(event):
    if "data" in event:
        print(event["data"], end="", flush=True)

agent("Tell me a story", callback_handler=stream_handler)

# Async iterator streaming
async def stream_response():
    async for event in agent.stream_async("Tell me a story"):
        if event.get("type") == "text":
            print(event["text"], end="")

# Sync streaming
for event in agent.stream("Tell me a story"):
    if "text" in event:
        print(event["text"], end="")
```

---

## 11. Hooks (Observability & Custom Logic)

```python
from strands import Agent
from strands.hooks import AgentInitializedEvent, MessageAddedEvent, AfterModelInvocationEvent

agent = Agent(tools=[...])

@agent.hooks.on(AgentInitializedEvent)
def on_init(event):
    print(f"Agent initialized with {len(event.agent.tools)} tools")

@agent.hooks.on(AfterModelInvocationEvent)
def on_model_response(event):
    usage = event.usage
    print(f"Tokens used: {usage.input_tokens} in, {usage.output_tokens} out")

@agent.hooks.on(MessageAddedEvent)
def on_message(event):
    print(f"New message: {event.message['role']}")
```

---

## 12. Structured Output

```python
from pydantic import BaseModel
from strands import Agent

class AnalysisResult(BaseModel):
    sentiment: str
    confidence: float
    key_points: list[str]
    summary: str

agent = Agent(tools=[])

result = agent.structured_output(
    AnalysisResult,
    "Analyze the sentiment of: 'This product is absolutely amazing!'"
)
print(result.sentiment)    # "positive"
print(result.confidence)   # 0.98
```

---

## 13. Guardrails & Safety

```python
from strands import Agent
from strands.safety import GuardrailConfig

# AWS Bedrock Guardrails
guardrail_config = GuardrailConfig(
    guardrail_id="your-guardrail-id",
    guardrail_version="DRAFT",
    trace="enabled"
)

model = BedrockModel(
    model_id="...",
    guardrail_config=guardrail_config
)

# Input validation (custom)
def input_guardrail(message: str) -> str:
    banned_words = ["harmful", "illegal"]
    for word in banned_words:
        if word in message.lower():
            raise ValueError(f"Message contains banned content")
    return message
```

---

## 14. Observability (OpenTelemetry)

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

## 15. Deployment Patterns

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

## 16. Key Concepts Summary

| Concept | Description |
|---------|-------------|
| **Agent Loop** | LLM decides → tool executes → loop until done |
| **Tool** | Python function with `@tool` decorator; schema auto-generated |
| **Model Provider** | Bedrock, Anthropic, OpenAI, Ollama, LiteLLM etc. |
| **Conversation Manager** | Controls how history is managed (sliding window, summarizing) |
| **Session Manager** | Persists conversation across restarts (file, Redis) |
| **Multi-agent** | Agents as tools, swarm, graph, A2A protocol |
| **MCP** | Model Context Protocol — standardized tool servers |
| **Hooks** | Event-driven observability and custom logic injection |
| **Structured Output** | Force LLM to return Pydantic model |
| **Guardrails** | Input/output safety filters (AWS Bedrock or custom) |

---

## 17. Interview Questions

**Q: What makes Strands different from LangChain or CrewAI?**
A: Strands uses a pure model-driven loop — the LLM decides tool usage without explicit orchestration code. Minimal abstractions, strong AWS/Bedrock integration, production observability built in.

**Q: How does the Strands agent loop work?**
A: Agent sends messages + tool schemas to LLM. LLM either responds with text (done) or requests a tool call. Agent executes the tool, appends result, calls LLM again. Repeats until no more tool calls.

**Q: How do you create a custom tool?**
A: Decorate a Python function with `@tool`. Strands uses the docstring and type hints to automatically generate the JSON schema sent to the LLM.

**Q: How do you persist agent memory across sessions?**
A: Use a `SessionManager` (FileSessionManager, Redis-based) with a consistent `session_id`. The conversation history is saved and restored automatically.

**Q: What is the A2A protocol?**
A: Agent2Agent — a standardized HTTP protocol for agents to communicate with each other. One agent can call another as if it were an API, enabling true distributed multi-agent systems.
