# The Complete FastAPI Cheat Sheet for AI Engineers

From first endpoint to production: 30 short lessons with working code.

## Contents

1. [What is FastAPI?](#1-what-is-fastapi)
2. [Why AI engineers use FastAPI](#2-why-ai-engineers-use-fastapi)
3. [Installation and first app](#3-installation-and-first-app)
4. [Project structure](#4-project-structure)
5. [Path and query parameters](#5-path-and-query-parameters)
6. [HTTP methods](#6-http-methods)
7. [Pydantic request validation](#7-pydantic-request-validation)
8. [Pydantic response schemas](#8-pydantic-response-schemas)
9. [Async endpoints](#9-async-endpoints)
10. [Async with CPU-bound models](#10-async-with-cpu-bound-models)
11. [Streaming basics](#11-streaming-basics)
12. [Streaming with OpenAI](#12-streaming-with-openai)
13. [Dependency injection basics](#13-dependency-injection-basics)
14. [Dependency injection: model loading](#14-dependency-injection-model-loading)
15. [Authentication: API key](#15-authentication-api-key)
16. [Authentication: JWT](#16-authentication-jwt)
17. [Rate limiting setup](#17-rate-limiting-setup)
18. [Rate limiting: tiered plans](#18-rate-limiting-tiered-plans)
19. [Middleware: CORS and timing](#19-middleware-cors-and-timing)
20. [Background tasks](#20-background-tasks)
21. [File uploads](#21-file-uploads)
22. [Caching: in memory](#22-caching-in-memory)
23. [Caching: Redis](#23-caching-redis)
24. [Error handling](#24-error-handling)
25. [Serving ML models](#25-serving-ml-models)
26. [Health checks](#26-health-checks)
27. [Environment config](#27-environment-config)
28. [Routers: organizing large APIs](#28-routers-organizing-large-apis)
29. [Testing](#29-testing)
30. [Deployment with Docker](#30-deployment-with-docker)

---

## 1. What is FastAPI?

A modern Python framework for building APIs: fast, typed, and async-ready. It is built on **Starlette** (web layer) and **Pydantic** (data validation).

```text
Flask   -> no built-in validation, no native async
Django  -> too heavy for APIs
FastAPI -> lightweight + fast
```

**Key features**

- Automatic data validation
- Swagger docs at `/docs` for free
- Native async support
- Type hints mean fewer bugs

## 2. Why AI engineers use FastAPI

- Serve ML models as REST endpoints
- Wrap LLM calls behind an API
- Stream model responses
- Build RAG pipeline endpoints
- Create embedding APIs

**Request lifecycle**

```text
User sends text
      |
Validate input
      |
Run model
      |
Return response
```

## 3. Installation and first app

```bash
pip install fastapi "uvicorn[standard]"
```

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"status": "running"}
```

```bash
uvicorn main:app --reload
```

- API: `localhost:8000`
- Docs: `localhost:8000/docs`

## 4. Project structure

```text
project/
|-- main.py
|-- routes/
|   |-- predict.py
|   |-- embeddings.py
|-- services/
|   |-- ml_service.py
|-- models/
|   |-- schemas.py
|-- core/
|   |-- config.py
```

- **Routes:** HTTP logic only
- **Services:** ML and business logic
- **Schemas:** data validation only

## 5. Path and query parameters

**Path parameter**

```python
@app.get("/models/{name}")
def get_model(name: str):
    return {"model": name}
# GET /models/bert
```

**Query parameter**

```python
@app.get("/predictions")
def list_predictions(limit: int = 10):
    return {"limit": limit}
# GET /predictions?limit=5
```

FastAPI reads, types, and validates both automatically.

## 6. HTTP methods

```python
@app.get("/users/{id}")      # fetch
@app.post("/predict")        # run inference
@app.put("/users/{id}")      # update
@app.delete("/users/{id}")   # remove
```

**For AI APIs**

| Method | Typical use |
|--------|-------------|
| `GET` | Fetch results or model info |
| `POST` | Run inference or embeddings |
| `PUT` | Update settings |
| `DELETE` | Remove stored data |

## 7. Pydantic request validation

```python
from pydantic import BaseModel, Field

class PredictRequest(BaseModel):
    text: str
    temperature: float = Field(default=0.7, le=2.0)

@app.post("/predict")
def predict(request: PredictRequest):
    return model.predict(request.text)
```

Bad input is rejected automatically:

```text
{"temperature": 9.0}
-> 422 Error: value must be <= 2.0
```

Your function never runs on invalid data.

## 8. Pydantic response schemas

```python
class PredictResponse(BaseModel):
    prediction: str
    confidence: float

@app.post("/predict", response_model=PredictResponse)
def predict(request: PredictRequest):
    result = model.predict(request.text)
    return PredictResponse(
        prediction=result.label,
        confidence=result.score
    )
```

**Benefits**

- Filters out sensitive fields automatically
- Documents the response in Swagger
- Consistent payload every time

## 9. Async endpoints

AI calls are slow. Async lets the server handle other requests while it waits.

```text
Sync:  A(3s) -> B(3s) -> C(3s) = 9s
Async: A+B+C together          = 3s
```

```python
# Blocks the server
def predict(request: PredictRequest):
    return model.predict(request.text)

# Server stays free
async def predict(request: PredictRequest):
    return await model.predict(request.text)
```

## 10. Async with CPU-bound models

ML inference blocks even `async` functions. Use a thread pool to offload CPU work.

```python
from concurrent.futures import ThreadPoolExecutor
import asyncio

executor = ThreadPoolExecutor(max_workers=4)

@app.post("/embed")
async def embed(request: EmbedRequest):
    loop = asyncio.get_running_loop()
    result = await loop.run_in_executor(
        executor, model.encode, request.text
    )
    return {"embedding": result.tolist()}
```

```text
API call  -> async/await
ML model  -> run_in_executor
```

## 11. Streaming basics

Stream tokens as they are generated so users don't have to wait.

```python
from fastapi.responses import StreamingResponse

async def generate(prompt: str):
    async for token in llm.stream(prompt):
        yield f"data: {token}\n\n"

@app.post("/stream")
async def stream(request: ChatRequest):
    return StreamingResponse(
        generate(request.prompt),
        media_type="text/event-stream"
    )
```

```text
Without -> user waits, text appears all at once
With    -> text streams word by word
```

## 12. Streaming with OpenAI

```python
from openai import AsyncOpenAI

client = AsyncOpenAI()

async def openai_stream(messages: list):
    stream = await client.chat.completions.create(
        model="gpt-4", messages=messages, stream=True
    )
    async for chunk in stream:
        delta = chunk.choices[0].delta.content
        if delta:
            yield f"data: {delta}\n\n"
    yield "data: [DONE]\n\n"

@app.post("/chat/stream")
async def chat_stream(request: ChatRequest):
    return StreamingResponse(
        openai_stream(request.messages),
        media_type="text/event-stream"
    )
```

## 13. Dependency injection basics

Share logic across endpoints without repeating code.

```python
from fastapi import Depends, Header, HTTPException

def verify_key(api_key: str = Header(...)):
    if api_key not in VALID_KEYS:
        raise HTTPException(403)
    return api_key

@app.post("/predict")
def predict(
    request: PredictRequest,
    key = Depends(verify_key)
):
    return model.predict(request.text)
```

FastAPI runs `verify_key` before your function. If it fails, the request is rejected automatically.

## 14. Dependency injection: model loading

Load the model once and reuse it on every request.

```python
from functools import lru_cache
from sentence_transformers import SentenceTransformer

@lru_cache()
def get_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

@app.post("/embed")
def embed(request: EmbedRequest, model = Depends(get_model)):
    return {"embedding": model.encode(request.text).tolist()}
```

```text
Without -> reload model per request -> ~10s delay
With    -> load once, reuse always  -> instant
```

## 15. Authentication: API key

Simple and effective for most AI APIs.

```python
from fastapi.security import APIKeyHeader
from fastapi import Security

api_key_header = APIKeyHeader(name="X-API-Key")

def verify_api_key(api_key = Security(api_key_header)):
    if api_key not in VALID_KEYS:
        raise HTTPException(403, "Invalid key")
    return api_key

@app.post("/predict")
def predict(request: PredictRequest, key = Depends(verify_api_key)):
    return model.predict(request.text)
```

```text
Header: X-API-Key: abc123
Valid?   -> allow
Invalid? -> 403
```

## 16. Authentication: JWT

For user-level auth: login, sessions, permissions.

```python
from jose import jwt
from datetime import datetime, timedelta

def create_token(user_id: str):
    return jwt.encode(
        {"sub": user_id, "exp": datetime.utcnow() + timedelta(hours=24)},
        SECRET, algorithm="HS256"
    )

def verify_token(token = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET, ["HS256"])
        return payload.get("sub")
    except:
        raise HTTPException(401)
```

```text
Login            -> token issued
Every request    -> token verified
Expired/invalid  -> 401
```

## 17. Rate limiting setup

Protect your API from abuse and runaway costs.

```bash
pip install slowapi
```

```python
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.post("/predict")
@limiter.limit("10/minute")
async def predict(request: Request, data: PredictRequest):
    return model.predict(data.text)
```

Over the limit returns `429 Too Many Requests`.

## 18. Rate limiting: tiered plans

```python
def get_limit(request: Request):
    plan = get_plan(request.headers.get("X-API-Key"))
    return {
        "free": "10/minute",
        "pro":  "100/minute"
    }.get(plan, "5/minute")

@app.post("/generate")
@limiter.limit(get_limit)
async def generate(request: Request, data: GenerateRequest):
    return await generate_text(data.prompt)
```

| Caller | Limit |
|--------|-------|
| Free key | 10/min |
| Pro key | 100/min |
| No key | 5/min |
| Over limit | 429 |

## 19. Middleware: CORS and timing

Middleware runs on every request before it reaches your endpoint.

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourapp.com"],
    allow_methods=["*"],
    allow_headers=["*"]
)
```

```python
import time

@app.middleware("http")
async def add_timing(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    ms = (time.time() - start) * 1000
    response.headers["X-Response-Time"] = f"{ms:.0f}ms"
    return response
```

## 20. Background tasks

Run work after the response is sent so the user doesn't wait.

```python
from fastapi import BackgroundTasks

def save_log(text: str, result: str):
    db.save(text=text, result=result)

@app.post("/predict")
async def predict(
    request: PredictRequest,
    background_tasks: BackgroundTasks
):
    result = model.predict(request.text)
    background_tasks.add_task(save_log, request.text, result)
    return {"prediction": result}
```

```text
Response sent immediately
Logging runs afterwards in the background
```

## 21. File uploads

Accept PDFs and images for AI document pipelines.

```python
from fastapi import UploadFile, File
import pypdf, io

@app.post("/process-pdf")
async def process_pdf(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(400, "PDFs only")

    contents = await file.read()
    pdf = pypdf.PdfReader(io.BytesIO(contents))
    text = "".join(p.extract_text() for p in pdf.pages)

    return {"pages": len(pdf.pages), "chars": len(text)}
```

Always validate `content_type` before processing.

## 22. Caching: in memory

Never run the same computation twice.

```python
import hashlib

cache = {}

@app.post("/embed")
async def embed(request: EmbedRequest):
    key = hashlib.md5(request.text.encode()).hexdigest()

    if key in cache:
        return {"embedding": cache[key], "cached": True}

    result = model.encode(request.text).tolist()
    cache[key] = result
    return {"embedding": result, "cached": False}
```

```text
Same text -> cache hit -> instant
New text  -> run model -> store result
```

## 23. Caching: Redis

For production and multi-server deployments.

```python
import hashlib, json, redis

r = redis.Redis(host="localhost", port=6379)

@app.post("/embed")
async def embed(request: EmbedRequest):
    key = f"embed:{hashlib.md5(request.text.encode()).hexdigest()}"
    cached = r.get(key)

    if cached:
        return {"embedding": json.loads(cached), "cached": True}

    result = model.encode(request.text).tolist()
    r.setex(key, 3600, json.dumps(result))  # 1hr TTL
    return {"embedding": result, "cached": False}
```

```text
In-memory -> single server only
Redis     -> shared across all servers
```

## 24. Error handling

Never expose raw errors. Return clean, structured responses.

```python
from fastapi.responses import JSONResponse

@app.post("/predict")
async def predict(request: PredictRequest):
    if len(request.text) > 10000:
        raise HTTPException(400, "Text too long")

    if request.model not in MODELS:
        raise HTTPException(404, "Model not found")

    return model.predict(request.text)

@app.exception_handler(Exception)
async def global_handler(request: Request, exc: Exception):
    logger.error(f"Error: {exc}")
    return JSONResponse({"detail": "Something went wrong"}, status_code=500)
```

**Common status codes**

| Code | Meaning |
|------|---------|
| 400 | Bad input |
| 404 | Not found |
| 429 | Rate limit |
| 503 | Model loading |

## 25. Serving ML models

Load the model once at startup, never per request.

```python
from contextlib import asynccontextmanager

models = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    models["embedder"] = SentenceTransformer("all-MiniLM-L6-v2")
    yield
    models.clear()

app = FastAPI(lifespan=lifespan)

@app.post("/embed")
async def embed(request: EmbedRequest):
    return {"embedding": models["embedder"].encode(request.text).tolist()}
```

```text
Startup  -> load once
Requests -> reuse from memory
Shutdown -> cleanup
```

## 26. Health checks

Load balancers and Kubernetes rely on these.

```python
@app.get("/health")
async def health():
    return {"status": "alive"}

@app.get("/health/ready")
async def ready():
    if not models:
        raise HTTPException(503, "Models not loaded")
    return {"status": "ready", "models": list(models.keys())}
```

```text
/health        -> is the app alive?
/health/ready  -> is the app ready for traffic?

200 -> send traffic
503 -> remove from rotation
```

## 27. Environment config

Never hardcode secrets. Use environment variables.

```python
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    openai_api_key: str
    redis_url: str = "redis://localhost:6379"
    default_model: str = "gpt-4"
    debug: bool = False

@lru_cache()
def get_settings():
    return Settings()
```

`.env` file:

```bash
OPENAI_API_KEY=sk-xxxxxxxx
DEBUG=false
```

Inject it anywhere with `Depends(get_settings)`.

## 28. Routers: organizing large APIs

Split endpoints into feature modules.

```python
# routes/embeddings.py
router = APIRouter(prefix="/embeddings", tags=["Embeddings"])

@router.post("/")
async def create_embedding(request: EmbedRequest):
    return {"embedding": model.encode(request.text).tolist()}
```

```python
# main.py
from routes import embeddings, chat, documents

app.include_router(embeddings.router, prefix="/api/v1")
app.include_router(chat.router,       prefix="/api/v1")
```

```text
One file -> 500 lines mixed together
Routers  -> clean modules
```

## 29. Testing

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health():
    res = client.get("/health")
    assert res.status_code == 200

def test_predict():
    res = client.post(
        "/predict",
        json={"text": "hello"},
        headers={"X-API-Key": "test-key"}
    )
    assert res.status_code == 200
    assert "prediction" in res.json()

def test_missing_auth():
    res = client.post("/predict", json={"text": "hello"})
    assert res.status_code == 403
```

## 30. Deployment with Docker

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
```

```yaml
# docker-compose.yml
services:
  api:
    build: .
    ports: ["8000:8000"]
    env_file: .env
    depends_on: [redis]
  redis:
    image: redis:7-alpine
```

**Workers rule of thumb**

```text
I/O-bound  -> CPU cores * 2 + 1
CPU-bound  -> CPU cores + 1
```
