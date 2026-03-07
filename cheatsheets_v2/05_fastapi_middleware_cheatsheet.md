# FastAPI — Middleware, Rate Limiting & Dependency Injection Cheatsheet

---

## 1. FastAPI Overview (Quick Recap)

FastAPI is an ASGI-based Python web framework built on **Starlette** (web layer) and **Pydantic** (validation). Every request flows through the ASGI stack: middleware chain → route handler → response.

```bash
pip install fastapi uvicorn[standard]
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

---

## 2. Middleware — How It Works

Middleware intercepts every request BEFORE it reaches any route handler, and every response AFTER the handler returns. Middleware runs in **reverse registration order** (last registered = outermost wrapper).

```
Incoming Request
    ↓
Middleware 3 (outermost, last registered)
    ↓
Middleware 2
    ↓
Middleware 1 (innermost, first registered)
    ↓
Route Handler
    ↓
Middleware 1 (response path)
    ↓
Middleware 2
    ↓
Middleware 3 (outermost)
    ↓
Outgoing Response
```

---

## 3. @app.middleware("http") — Function-Based

```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import time

app = FastAPI()

@app.middleware("http")
async def my_middleware(request: Request, call_next):
    # Before handler
    start_time = time.time()

    # Call the next middleware or route handler
    response = await call_next(request)

    # After handler
    duration = time.time() - start_time
    response.headers["X-Process-Time"] = str(duration)
    return response

# To short-circuit (return early without calling handler):
@app.middleware("http")
async def auth_middleware(request: Request, call_next):
    token = request.headers.get("Authorization")
    if not token:
        return JSONResponse({"error": "unauthorized"}, status_code=401)
    response = await call_next(request)
    return response
```

---

## 4. BaseHTTPMiddleware — Class-Based

```python
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, store, config):
        super().__init__(app)
        self.store = store
        self.config = config

    async def dispatch(self, request: Request, call_next):
        tenant = request.headers.get("X-Tenant-ID", "anonymous")
        route = request.url.path
        cfg = self.config["routes"].get(route, self.config["default"])
        key = f"{tenant}:{route}"

        count = await self.store.record_and_count(key, cfg["window"])
        if count > cfg["limit"]:
            retry = cfg["window"]
            return JSONResponse(
                {"error": "rate_limited", "retry_after": retry},
                status_code=429,
                headers={"Retry-After": str(retry)}
            )
        return await call_next(request)

app.add_middleware(RateLimitMiddleware, store=store, config=CONFIG)
```

---

## 5. Request Object — Everything You Can Read

```python
@app.middleware("http")
async def inspect_middleware(request: Request, call_next):
    # URL & Path
    request.url             # URL object: request.url.path, request.url.query, request.url.scheme
    request.url.path        # '/api/users'
    request.url.query       # 'page=1&limit=10'
    request.method          # 'GET', 'POST', 'PUT', 'DELETE', 'PATCH'
    request.base_url        # 'http://localhost:8000/'

    # Headers
    request.headers                          # dict-like, case-insensitive
    request.headers.get("X-Tenant-ID")      # None if missing
    request.headers["content-type"]         # raises KeyError if missing
    request.headers.items()                  # all headers as list of tuples

    # Path & Query params (only available in route handlers, not middleware)
    request.path_params    # {'user_id': '123'}

    # Client info
    request.client         # Address(host='127.0.0.1', port=52340) | None
    request.client.host    # '127.0.0.1'

    # Cookies
    request.cookies                        # dict of cookies
    request.cookies.get("session_id")

    # Body (async — consumes the stream)
    body_bytes = await request.body()      # bytes — can only read once unless you cache
    body_text = (await request.body()).decode("utf-8")
    body_json = await request.json()       # dict

    # State (pass data to route handler)
    request.state.user_id = "abc123"

    response = await call_next(request)
    return response
```

---

## 6. Response Object — What You Can Modify

```python
from fastapi.responses import JSONResponse, Response, PlainTextResponse, HTMLResponse

# Return early (short-circuit)
return JSONResponse({"error": "rate_limited", "retry_after": 60}, status_code=429)

# Modify a response from call_next
response = await call_next(request)
response.headers["X-Custom-Header"] = "value"
response.headers["Cache-Control"] = "no-cache"
return response

# Available response types:
JSONResponse(content={"key": "val"}, status_code=200, headers={})
PlainTextResponse("Hello", status_code=200)
HTMLResponse("<html>...</html>")
Response(content=b"raw bytes", media_type="application/octet-stream")
RedirectResponse(url="/new-path", status_code=307)
StreamingResponse(generator_fn(), media_type="text/plain")
FileResponse("path/to/file.pdf")
```

---

## 7. Rate Limiter — Full Implementation

```python
import json, time, asyncio
from collections import defaultdict, deque
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

# Load config from file at startup — no hardcoding
with open("rate_config.json") as f:
    CONFIG = json.load(f)
# rate_config.json:
# {
#   "default": { "limit": 100, "window": 60 },
#   "routes": {
#     "/upload": { "limit": 10, "window": 60 },
#     "/export": { "limit": 5,  "window": 60 }
#   }
# }

class InMemoryStore:
    """Sliding window rate limit store backed by in-memory deques."""
    def __init__(self):
        self._data: dict[str, deque] = defaultdict(deque)
        self._lock = asyncio.Lock()

    async def record_and_count(self, key: str, window: int) -> int:
        now = time.time()
        async with self._lock:
            q = self._data[key]
            q.append(now)
            # Evict timestamps outside the window
            while q and q[0] < now - window:
                q.popleft()
            return len(q)

    async def count(self, key: str, window: int) -> int:
        now = time.time()
        async with self._lock:
            return sum(1 for t in self._data[key] if t >= now - window)

    def all_keys(self):
        return list(self._data.keys())

store = InMemoryStore()
app = FastAPI()

@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    tenant = request.headers.get("X-Tenant-ID", "anonymous")
    route = request.url.path
    cfg = CONFIG["routes"].get(route, CONFIG["default"])
    key = f"{tenant}:{route}"

    count = await store.record_and_count(key, cfg["window"])

    if count > cfg["limit"]:
        retry_after = cfg["window"]
        return JSONResponse(
            {"error": "rate_limited", "retry_after": retry_after},
            status_code=429,
            headers={"Retry-After": str(retry_after)}
        )

    response = await call_next(request)
    response.headers["X-RateLimit-Limit"] = str(cfg["limit"])
    response.headers["X-RateLimit-Remaining"] = str(max(0, cfg["limit"] - count))
    return response

@app.get("/metrics")
async def metrics():
    result = {}
    for key in store.all_keys():
        tenant, route = key.split(":", 1)
        cfg = CONFIG["routes"].get(route, CONFIG["default"])
        result[key] = await store.count(key, cfg["window"])
    return result
```

---

## 8. Dependency Injection — Rate Limiting via Depends

An alternative to middleware — use DI for route-specific limits.

```python
from fastapi import Depends, HTTPException

def rate_limiter(limit: int, window: int):
    async def _check(request: Request):
        tenant = request.headers.get("X-Tenant-ID", "anon")
        key = f"{tenant}:{request.url.path}"
        count = await store.record_and_count(key, window)
        if count > limit:
            raise HTTPException(
                status_code=429,
                detail={"error": "rate_limited", "retry_after": window},
                headers={"Retry-After": str(window)}
            )
    return _check

# Apply to specific routes
@app.post("/upload", dependencies=[Depends(rate_limiter(limit=10, window=60))])
async def upload(): ...

@app.get("/search", dependencies=[Depends(rate_limiter(limit=100, window=60))])
async def search(): ...
```

---

## 9. Dependency Injection — Core Patterns

```python
from fastapi import Depends

# Simple dependency
async def get_current_tenant(request: Request) -> str:
    return request.headers.get("X-Tenant-ID", "anonymous")

@app.get("/items")
async def list_items(tenant: str = Depends(get_current_tenant)):
    return {"tenant": tenant}

# Dependency with yield (like a context manager)
async def get_db():
    db = await SessionLocal()
    try:
        yield db
    finally:
        await db.close()

@app.get("/users")
async def get_users(db = Depends(get_db)):
    return await db.query(User).all()

# Chained dependencies
async def get_current_user(
    token: str = Header(None, alias="Authorization"),
    db = Depends(get_db)
):
    if not token:
        raise HTTPException(401, "Missing token")
    user = await verify_token(token, db)
    return user

async def get_active_user(user = Depends(get_current_user)):
    if not user.is_active:
        raise HTTPException(400, "Inactive user")
    return user

@app.get("/profile")
async def profile(user = Depends(get_active_user)):
    return user

# Class-based dependency
class PaginationParams:
    def __init__(self, page: int = 1, limit: int = 20):
        self.skip = (page - 1) * limit
        self.limit = min(limit, 100)  # cap at 100

@app.get("/items")
async def list_items(params: PaginationParams = Depends()):
    return {"skip": params.skip, "limit": params.limit}
```

---

## 10. Lifespan — Startup and Shutdown

```python
from contextlib import asynccontextmanager
from fastapi import FastAPI

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup — runs before first request
    global store, CONFIG
    with open("rate_config.json") as f:
        CONFIG = json.load(f)
    store = InMemoryStore()
    await db.connect()
    print("App started")
    yield
    # Shutdown — runs after last request
    await db.disconnect()
    print("App stopped")

app = FastAPI(lifespan=lifespan)
```

---

## 11. Exception Handling

```python
from fastapi import HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.requests import Request

# Raise HTTP error from route handler
raise HTTPException(status_code=404, detail="User not found")
raise HTTPException(
    status_code=429,
    detail={"error": "rate_limited", "retry_after": 60},
    headers={"Retry-After": "60"}
)

# Custom exception
class RateLimitExceeded(Exception):
    def __init__(self, retry_after: int):
        self.retry_after = retry_after

@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        {"error": "rate_limited", "retry_after": exc.retry_after},
        status_code=429,
        headers={"Retry-After": str(exc.retry_after)}
    )

# Override validation error format
@app.exception_handler(RequestValidationError)
async def validation_error_handler(request, exc):
    return JSONResponse(
        {"error": "validation_failed", "details": exc.errors()},
        status_code=422
    )

# Override 404
from fastapi.exceptions import HTTPException as StarletteHTTPException
@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse({"error": exc.detail}, status_code=exc.status_code)
```

---

## 12. Built-in Middleware

```python
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # or ["*"] for dev
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

# GZip responses > 1KB
app.add_middleware(GZipMiddleware, minimum_size=1000)

# Only allow specific hosts
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["yourdomain.com", "*.yourdomain.com"])
```

---

## 13. Background Tasks

```python
from fastapi import BackgroundTasks

async def send_webhook(url: str, payload: dict):
    async with httpx.AsyncClient() as client:
        await client.post(url, json=payload)

@app.post("/events")
async def publish_event(event: dict, background_tasks: BackgroundTasks):
    background_tasks.add_task(send_webhook, "https://customer.com/hook", event)
    return {"status": "queued"}
    # Response sent immediately; webhook sends after response is returned
```

---

## 14. Common Interview Questions

**Q: What is the difference between `@app.middleware("http")` and `add_middleware(BaseHTTPMiddleware)`?**
A: `@app.middleware("http")` is a function decorator — simpler syntax, same behavior. `add_middleware(MyClass)` uses a class inheriting from `BaseHTTPMiddleware` — better for middleware that needs initialization parameters or complex state. Both call `call_next()` to invoke the next layer. Under the hood, both wrap the ASGI app in a Starlette middleware chain.

**Q: Can middleware access `request.body()` safely?**
A: Not directly with `@app.middleware("http")` because reading the body stream consumes it — `call_next()` won't be able to read it again in the route handler. You must cache it: `body = await request.body()` (Starlette caches the first read), then the handler can also call `request.body()`. Be aware this loads the entire body into memory.

**Q: How do you skip middleware for specific routes?**
A: Check `request.url.path` at the top of the middleware and call `call_next(request)` immediately for excluded paths. Example: skip auth middleware for `/health` and `/docs` by returning early without checks.

**Q: What is the execution order of multiple middleware layers?**
A: Last registered = outermost = runs first on request, last on response. Starlette middleware registration is like wrapping: the last `app.add_middleware(X)` wraps all the others, so X's `dispatch` runs first for incoming requests and last for outgoing responses.

**Q: What is the difference between middleware and Depends for rate limiting?**
A: Middleware applies to ALL routes globally — good for blanket per-tenant limits. `Depends` is per-route — good for endpoint-specific limits with different configs. Middleware can't easily access route-specific metadata (like the route function itself). `Depends` is more granular but requires adding it to every endpoint individually.

**Q: How do Background Tasks differ from asyncio.create_task()?**
A: `BackgroundTasks` are managed by Starlette — they run after the response is sent but within the same request lifecycle. `asyncio.create_task()` schedules a task on the event loop independently of the request. For simple fire-and-forget after response, use `BackgroundTasks`. For truly independent long-running work, use a proper job queue (Redis Streams).
