# FastAPI: Basics to Advanced – Interview Prep Guide

Nov 15, 2026 · @John Samuel

A 10-module path from your first endpoint to production-grade FastAPI, with runnable code, Windows CMD commands, and an interview Q&A bank at the end.

## Roadmap

Study the modules in order: each one builds on the previous, and Modules 3, 4, 5 and 7 carry most of the interview weight.

| # | Module | What you can do afterwards | Interview weight |
| --- | --- | --- | --- |
| 1 | Foundations | Explain ASGI, run an app, read the auto docs | Medium |
| 2 | Requests and responses | Validate any input and shape any output with Pydantic v2 | High |
| 3 | Dependency injection | Design reusable, testable building blocks | Very high |
| 4 | Databases | Run async SQLAlchemy 2.0 with migrations | High |
| 5 | Security | Build JWT login and role checks | High |
| 6 | App plumbing | Structure routers, middleware, lifespan, errors, settings | High |
| 7 | Async and real-time | Pick `def` vs `async def`, build WebSockets and SSE | Very high |
| 8 | Testing | Test endpoints and override dependencies | High |
| 9 | Production | Containerize, scale, log, tune | Medium to high |
| 10 | Advanced and AI/SAP | Stream LLM output, rate limit, queue work, expose MCP tools | Differentiator |

**How to study each module**

1. Type the code yourself; do not paste it.
2. Break it on purpose (wrong type, missing field, blocked event loop) and read the error.
3. Answer the module's interview questions out loud without looking.

**Assumptions:** Python 3.11+, FastAPI 0.115+, Pydantic v2, SQLAlchemy 2.0. All terminal commands are Windows CMD; anything PowerShell-only is labeled.

## Module 1: Foundations

FastAPI is an ASGI web framework built on Starlette (web layer) and Pydantic (data layer); it turns Python type hints into validation, serialization and OpenAPI docs.

### Why FastAPI

- **Fast to run:** async-first on ASGI; throughput comparable to Node.js and Go frameworks for I/O-bound work.
- **Fast to write:** type hints drive validation, editor autocomplete and docs, so there is far less boilerplate.
- **Standards-based:** generates OpenAPI 3.1 and JSON Schema; docs at `/docs` (Swagger UI) and `/redoc`.

### WSGI vs ASGI

|  | WSGI (Flask, Django classic) | ASGI (FastAPI, Starlette) |
| --- | --- | --- |
| Model | Synchronous, one request per worker thread | Async event loop, many concurrent requests per worker |
| Protocols | HTTP only | HTTP, WebSockets, SSE, lifespan events |
| Server | Gunicorn, uWSGI | Uvicorn, Hypercorn, Daphne |
| Best for | CPU-light CRUD | I/O-heavy work: DB, HTTP calls, LLMs, streaming |

### Setup (Windows CMD)

```
mkdir fastapi-learn
cd fastapi-learn
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install "fastapi[standard]"
pip freeze > requirements.txt
```

`fastapi[standard]` installs FastAPI, Uvicorn, the `fastapi` CLI, httpx, Jinja2 and python-multipart.

### First app

Create `main.py`:

```python
from fastapi import FastAPI

app = FastAPI(title="Learn API", version="0.1.0")

@app.get("/")
async def root():
    return {"message": "Hello, FastAPI"}

@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
```

Run it:

```
fastapi dev main.py
```

`fastapi dev` enables auto-reload. For production-like runs use `fastapi run main.py` or `uvicorn main:app --host 0.0.0.0 --port 8000`. Open `http://127.0.0.1:8000/docs`.

### What just happened

1. `@app.get("/items/{item_id}")` registers a **path operation** (HTTP method + path + function).
2. `item_id: int` makes FastAPI convert the path segment to `int`; `/items/abc` returns **422** automatically.
3. `q: str | None = None` is an optional **query parameter**.
4. The returned dict is serialized to JSON, and the OpenAPI schema is built from the signature.

### Request lifecycle (know this for interviews)

Client → ASGI server (Uvicorn) → middleware stack → router → dependency resolution → parameter validation (Pydantic) → your function → response serialization (`response_model`) → middleware (reverse) → client.

### Interview checkpoints

- What is ASGI and why does FastAPI need it?
- What do Starlette and Pydantic each contribute?
- How does FastAPI generate `/docs` without extra code?
- Difference between `fastapi dev` and `uvicorn`?

## Module 2: Requests and responses

Every input is declared with a type hint; FastAPI decides where it comes from (path, query, body, header, cookie, form, file) and validates it with Pydantic.

### Where each parameter comes from

| Declared as | Source | Example |
| --- | --- | --- |
| Name matches `{placeholder}` in path | Path | `item_id: int` |
| Simple type, not in path | Query string | `limit: int = 10` |
| Pydantic model | JSON body | `item: ItemCreate` |
| `Header()`, `Cookie()` | Header, cookie | `user_agent: str = Header()` |
| `Form()`, `File()`, `UploadFile` | Form data / multipart | `file: UploadFile` |

### Validation with `Path`, `Query`, `Annotated`

Use `Annotated` (the modern style) to attach constraints and metadata:

```python
from typing import Annotated
from fastapi import FastAPI, Path, Query

app = FastAPI()

@app.get("/users/{user_id}/orders")
async def list_orders(
    user_id: Annotated[int, Path(gt=0, description="User id")],
    status: Annotated[str | None, Query(pattern="^(open|closed)$")] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    tags: Annotated[list[str] | None, Query()] = None,   # ?tags=a&tags=b
):
    return {"user_id": user_id, "status": status, "limit": limit, "tags": tags}
```

### Request bodies with Pydantic v2

```python
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field, field_validator, model_validator, ConfigDict

class UserCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    email: EmailStr
    password: str = Field(min_length=8)
    age: int = Field(ge=18, le=120)
    nickname: str | None = None

    @field_validator("password")
    @classmethod
    def password_has_digit(cls, v: str) -> str:
        if not any(c.isdigit() for c in v):
            raise ValueError("password must contain a digit")
        return v

class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)   # was orm_mode in v1

    id: int
    email: EmailStr
    nickname: str | None = None
    created_at: datetime
```

`EmailStr` needs `pip install email-validator`.

### `response_model`, status codes, and separate in/out models

Never return the same model you accept: input has the password, output must not.

```python
from fastapi import status

@app.post("/users", response_model=UserOut, status_code=status.HTTP_201_CREATED)
async def create_user(payload: UserCreate):
    # hash password, save, return ORM object
    ...
```

`response_model` filters out any field not declared in the output model, validates the return value, and drives the OpenAPI response schema. Useful options: `response_model_exclude_unset=True`, `response_model_exclude_none=True`.

### Pydantic v2 vs v1 (frequently asked)

| v1 | v2 |
| --- | --- |
| `@validator` | `@field_validator` (classmethod) |
| `@root_validator` | `@model_validator(mode="before"/"after")` |
| `.dict()`, `.json()` | `.model_dump()`, `.model_dump_json()` |
| `parse_obj` | `model_validate` |
| `orm_mode = True` | `from_attributes=True` |
| Python core | Rust core (`pydantic-core`), 5–50x faster |

### Headers, cookies, forms, files

```python
from fastapi import Header, Cookie, Form, File, UploadFile

@app.post("/upload")
async def upload(
    file: UploadFile,                      # streamed, spooled to disk when large
    description: Annotated[str, Form()],
    x_request_id: Annotated[str | None, Header()] = None,   # reads X-Request-Id
):
    content = await file.read()
    return {"name": file.filename, "size": len(content), "rid": x_request_id}
```

Prefer `UploadFile` over `bytes`: it does not load the whole file into memory.

### Errors

- Validation failure → automatic **422** with a list of `loc`, `msg`, `type`.
- Business errors → `raise HTTPException(status_code=404, detail="User not found")`.
- Other response classes: `JSONResponse`, `PlainTextResponse`, `RedirectResponse`, `FileResponse`, `StreamingResponse`, `ORJSONResponse`.

### Interview checkpoints

- How does FastAPI decide path vs query vs body?
- Why separate `UserCreate` and `UserOut`? What does `response_model` actually do?
- Why 422 and not 400 for validation errors?
- What changed between Pydantic v1 and v2?
- When is a field required? (No default, or `...`; `str | None` alone is still required in v2 unless it has `= None`.)

## Module 3: Dependency injection

A dependency is any callable that FastAPI runs before your endpoint, passing its result in as a parameter; this is the single most-asked FastAPI topic because it powers auth, DB sessions, pagination and testing.

### The basics

```python
from typing import Annotated
from fastapi import Depends, FastAPI

app = FastAPI()

async def pagination(skip: int = 0, limit: int = 20) -> dict:
    return {"skip": skip, "limit": limit}

Page = Annotated[dict, Depends(pagination)]   # reusable alias

@app.get("/items")
async def items(page: Page):
    return page

@app.get("/users")
async def users(page: Page):
    return page
```

The dependency's own parameters (`skip`, `limit`) become query parameters of every endpoint that uses it, and appear in the OpenAPI docs.

### Dependencies can depend on dependencies

```python
async def get_token(authorization: Annotated[str | None, Header()] = None) -> str:
    if not authorization:
        raise HTTPException(401, "Missing token")
    return authorization.removeprefix("Bearer ")

async def get_current_user(token: Annotated[str, Depends(get_token)]) -> User:
    user = await decode_and_load_user(token)
    if not user:
        raise HTTPException(401, "Invalid token")
    return user

async def require_admin(user: Annotated[User, Depends(get_current_user)]) -> User:
    if not user.is_admin:
        raise HTTPException(403, "Admins only")
    return user
```

FastAPI builds the dependency graph, resolves it once per request, and **caches** the result per request: if two dependencies both need `get_current_user`, it runs once. Disable with `Depends(fn, use_cache=False)`.

### `yield` dependencies: setup and teardown

```python
async def get_db():
    async with SessionLocal() as session:
        try:
            yield session            # injected into the endpoint
            await session.commit()
        except Exception:
            await session.rollback()
            raise
```

Code before `yield` runs before the endpoint; code after it is the teardown, run once the endpoint finishes. Exactly when it runs relative to sending the response has changed between FastAPI releases, so check the release notes for your version before relying on it (for example, before using the yielded resource in a background task).

### Where dependencies can be attached

| Level | Syntax | Use for |
| --- | --- | --- |
| Parameter | `user: Annotated[User, Depends(get_current_user)]` | You need the value |
| Decorator | `@app.get("/x", dependencies=[Depends(verify_key)])` | Side effect only (check, log) |
| Router | `APIRouter(dependencies=[Depends(auth)])` | Protect a whole group |
| App | `FastAPI(dependencies=[Depends(rate_limit)])` | Global policy |

### Class-based dependencies

Useful when the dependency holds configuration or state:

```python
class RoleChecker:
    def __init__(self, allowed: list[str]):
        self.allowed = allowed

    def __call__(self, user: Annotated[User, Depends(get_current_user)]) -> User:
        if user.role not in self.allowed:
            raise HTTPException(403, "Forbidden")
        return user

@app.delete("/reports/{rid}", dependencies=[Depends(RoleChecker(["admin", "auditor"]))])
async def delete_report(rid: int): ...
```

### Overriding dependencies (the testing superpower)

```python
app.dependency_overrides[get_db] = get_test_db
app.dependency_overrides[get_current_user] = lambda: User(id=1, role="admin")
# ... run tests ...
app.dependency_overrides.clear()
```

### Sync vs async dependencies

A plain `def` dependency runs in the thread pool; an `async def` one runs on the event loop. Both work, so pick by what the body does (blocking library call → `def`; `await`ing → `async def`).

### Interview checkpoints

- What is `Depends` and how is the dependency graph resolved? What is cached per request?
- Difference between a dependency in the parameter list vs in `dependencies=[...]`?
- How does a `yield` dependency differ from a middleware for DB sessions?
- How do you swap a real DB or auth for a fake one in tests?
- Why use a class with `__call__` as a dependency?

## Module 4: Databases

FastAPI has no built-in ORM; the standard stack is SQLAlchemy 2.0 (async) + Alembic migrations, with a `yield` dependency providing one session per request.

### Install (Windows CMD)

```
pip install sqlalchemy[asyncio] asyncpg alembic aiosqlite
```

Use `asyncpg` for PostgreSQL, `aiosqlite` for local SQLite experiments.

### Engine, session, and the dependency

```python
# app/db.py
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

DATABASE_URL = "postgresql+asyncpg://user:pass@localhost:5432/appdb"

engine = create_async_engine(DATABASE_URL, pool_size=10, max_overflow=20, pool_pre_ping=True)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

async def get_db():
    async with SessionLocal() as session:
        yield session
```

`expire_on_commit=False` is important in async code: otherwise attributes expire after commit and accessing them triggers an implicit (illegal) lazy load.

### Models (SQLAlchemy 2.0 typed style)

```python
from datetime import datetime
from sqlalchemy import ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    orders: Mapped[list["Order"]] = relationship(back_populates="user")

class Order(Base):
    __tablename__ = "orders"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    total: Mapped[float]
    user: Mapped[User] = relationship(back_populates="orders")
```

### CRUD endpoints

```python
from sqlalchemy import select
from sqlalchemy.orm import selectinload

DB = Annotated[AsyncSession, Depends(get_db)]

@app.post("/users", response_model=UserOut, status_code=201)
async def create_user(payload: UserCreate, db: DB):
    exists = await db.scalar(select(User).where(User.email == payload.email))
    if exists:
        raise HTTPException(409, "Email already registered")
    user = User(email=payload.email, hashed_password=hash_password(payload.password))
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

@app.get("/users/{user_id}", response_model=UserOut)
async def get_user(user_id: int, db: DB):
    user = await db.get(User, user_id)
    if not user:
        raise HTTPException(404, "User not found")
    return user

@app.get("/users/{user_id}/orders")
async def user_orders(user_id: int, db: DB):
    stmt = select(User).where(User.id == user_id).options(selectinload(User.orders))
    user = (await db.execute(stmt)).scalar_one_or_none()
    return user.orders if user else []
```

### Pitfalls interviewers probe

- **N+1 queries:** accessing `user.orders` in a loop fires one query per user. Fix with `selectinload` / `joinedload`. In async, lazy loading raises `MissingGreenlet`, so you must eager-load.
- **Session scope:** one session per request, never a global session shared across requests.
- **Blocking drivers:** using `psycopg2` or sync `Session` inside `async def` blocks the event loop. Use async drivers, or declare the endpoint with plain `def`.
- **Transactions:** `commit()` explicitly; wrap multi-step writes in `async with db.begin():` for atomicity.
- **Pagination:** prefer keyset (`WHERE id > :last ORDER BY id LIMIT n`) over large `OFFSET`.

### Alembic migrations (Windows CMD)

```
alembic init -t async migrations
alembic revision --autogenerate -m "create users and orders"
alembic upgrade head
alembic downgrade -1
alembic current
```

In `migrations\env.py` set `target_metadata = Base.metadata` and import your models so autogenerate can see them. Always review autogenerated migrations by hand.

### SQLModel and other options

| Option | Notes |
| --- | --- |
| SQLModel | By the FastAPI author; one class for ORM and Pydantic; good for small apps, less flexible for complex schemas |
| Tortoise ORM, Beanie (MongoDB ODM) | Async-native alternatives; Beanie fits your Mongo background |
| Motor / PyMongo async | Direct MongoDB access, no ORM |

### Interview checkpoints

- How do you provide a DB session per request, and why `yield`?
- Why `expire_on_commit=False` in async SQLAlchemy?
- What is the N+1 problem and how do you fix it?
- What happens if you use a sync driver inside `async def`?
- How do you manage schema changes in production?

## Module 5: Security

FastAPI ships security *helpers* (OAuth2 schemes, API key readers) that integrate with the docs UI; you supply the hashing, token and lookup logic.

### Install (Windows CMD)

```
pip install pyjwt "pwdlib[argon2]" python-multipart
```

Prefer `pwdlib` (Argon2) or `bcrypt` directly. `passlib` is unmaintained and breaks with recent `bcrypt` releases, though many older tutorials still use it.

### Password hashing

```python
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()     # Argon2id

def hash_password(plain: str) -> str:
    return password_hash.hash(plain)

def verify_password(plain: str, hashed: str) -> bool:
    return password_hash.verify(plain, hashed)
```

Never store plain or fast-hashed (MD5, SHA-256) passwords; use a slow, salted algorithm (Argon2id, bcrypt).

### OAuth2 password flow with JWT

```python
from datetime import datetime, timedelta, timezone
from typing import Annotated
import jwt
from jwt.exceptions import InvalidTokenError
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

SECRET_KEY = "load-from-env-never-hardcode"
ALGORITHM = "HS256"
ACCESS_TOKEN_MINUTES = 15

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")

def create_access_token(sub: str, minutes: int = ACCESS_TOKEN_MINUTES) -> str:
    now = datetime.now(timezone.utc)
    payload = {"sub": sub, "iat": now, "exp": now + timedelta(minutes=minutes)}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

@app.post("/auth/token")
async def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], db: DB):
    user = await db.scalar(select(User).where(User.email == form.username))
    if not user or not verify_password(form.password, user.hashed_password):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Bad credentials",
                            headers={"WWW-Authenticate": "Bearer"})
    return {"access_token": create_access_token(str(user.id)), "token_type": "bearer"}

async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], db: DB) -> User:
    try:
        data = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = int(data["sub"])
    except (InvalidTokenError, KeyError, ValueError):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid token",
                            headers={"WWW-Authenticate": "Bearer"})
    user = await db.get(User, user_id)
    if not user:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "User not found")
    return user

CurrentUser = Annotated[User, Depends(get_current_user)]

@app.get("/me", response_model=UserOut)
async def me(user: CurrentUser):
    return user
```

Using `OAuth2PasswordBearer` makes the **Authorize** button appear in Swagger UI.

### Access tokens and refresh tokens

|  | Access token | Refresh token |
| --- | --- | --- |
| Lifetime | Short (5–15 min) | Long (days) |
| Sent with | Every API call (`Authorization: Bearer`) | Only to a refresh endpoint |
| Storage | Memory | HttpOnly, Secure cookie, or DB-backed and rotated |
| Revocation | Hard (stateless), so keep it short | Store/rotate server-side so it can be revoked |

### Authorization: roles and scopes

- **Roles:** the `RoleChecker` class dependency from Module 3.
- **OAuth2 scopes:** `OAuth2PasswordBearer(tokenUrl=..., scopes={"orders:read": "Read orders"})` plus `Security(get_current_user, scopes=["orders:read"])` and `SecurityScopes` inside the dependency.
- **Row-level checks:** always verify the resource belongs to the user (`order.user_id == user.id`); this prevents IDOR bugs, a classic interview trap.

### API keys

```python
from fastapi.security import APIKeyHeader

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

async def verify_api_key(key: Annotated[str | None, Depends(api_key_header)]):
    if key not in VALID_KEYS:          # compare with secrets.compare_digest in real code
        raise HTTPException(403, "Invalid API key")
```

### Security checklist

- Secrets from environment variables, never in code.
- HTTPS only; set `exp` on tokens; validate `algorithms=[...]` explicitly when decoding.
- Restrict CORS origins (Module 6); do not use `*` with credentials.
- Rate limit login endpoints (Module 10); return identical errors for unknown user and wrong password.
- Validate and size-limit uploads; never trust filenames.
- Use parameterized queries (the ORM does this) to prevent SQL injection.

### Interview checkpoints

- Walk through the OAuth2 password flow with JWT end to end.
- Where does FastAPI help (schemes, docs integration) and where must you write code (hashing, signing, lookup)?
- Why short-lived access tokens plus refresh tokens? How would you revoke a JWT?
- Authentication vs authorization; what is IDOR?
- Why not SHA-256 for passwords?

## Module 6: App plumbing

This module covers everything between "a few endpoints" and "a maintainable service": routers, lifespan, middleware, CORS, background tasks, error handling and configuration.

### APIRouter: split the app

```python
# app/routers/users.py
from fastapi import APIRouter, Depends

router = APIRouter(prefix="/users", tags=["users"], dependencies=[Depends(get_current_user)])

@router.get("/")
async def list_users(): ...

# app/main.py
from app.routers import users, orders

app = FastAPI()
app.include_router(users.router, prefix="/api/v1")
app.include_router(orders.router, prefix="/api/v1")
```

Versioning: mount routers under `/api/v1`, `/api/v2` (or sub-apps via `app.mount`).

### Lifespan: startup and shutdown

`@app.on_event("startup")` is deprecated; use `lifespan`:

```python
from contextlib import asynccontextmanager
import httpx

@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup: create shared, expensive resources once
    app.state.http = httpx.AsyncClient(timeout=10)
    app.state.model = load_ml_model()
    yield
    # shutdown: release them
    await app.state.http.aclose()
    await engine.dispose()

app = FastAPI(lifespan=lifespan)
```

Good for HTTP client pools, DB engines, ML models, Redis/Kafka connections, SAP RFC connection pools.

### Settings with pydantic-settings

```
pip install pydantic-settings
```

```python
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str
    secret_key: str
    debug: bool = False

@lru_cache
def get_settings() -> Settings:
    return Settings()

# use via Depends so tests can override it
SettingsDep = Annotated[Settings, Depends(get_settings)]
```

### Middleware

Middleware wraps every request/response, so use it for cross-cutting concerns:

```python
import time, uuid
from fastapi import Request

@app.middleware("http")
async def add_request_id_and_timing(request: Request, call_next):
    rid = request.headers.get("x-request-id", str(uuid.uuid4()))
    start = time.perf_counter()
    response = await call_next(request)
    response.headers["X-Request-Id"] = rid
    response.headers["X-Process-Time"] = f"{time.perf_counter() - start:.4f}"
    return response
```

Built-ins: `CORSMiddleware`, `GZipMiddleware`, `TrustedHostMiddleware`, `HTTPSRedirectMiddleware`. Middleware order: the **last added runs first** on the way in.

`@app.middleware("http")` (`BaseHTTPMiddleware`) has known limitations with streaming responses and background tasks; for high-performance or streaming apps write a pure ASGI middleware.

### CORS

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://app.example.com"],   # explicit list in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

CORS is enforced by the **browser**; it does not protect your API from non-browser clients. `allow_origins=["*"]` cannot be combined with credentials.

### Background tasks

```python
from fastapi import BackgroundTasks

def send_welcome_email(email: str): ...

@app.post("/signup", status_code=202)
async def signup(payload: UserCreate, tasks: BackgroundTasks):
    tasks.add_task(send_welcome_email, payload.email)
    return {"status": "accepted"}
```

Runs in the same process after the response is sent. Fine for short, non-critical work. For retries, durability, long jobs or scaling, use a task queue (Module 10).

### Exception handling

```python
from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

class DomainError(Exception):
    def __init__(self, code: str, message: str, status: int = 400):
        self.code, self.message, self.status = code, message, status

@app.exception_handler(DomainError)
async def domain_error_handler(request: Request, exc: DomainError):
    return JSONResponse(status_code=exc.status, content={"error": exc.code, "message": exc.message})

@app.exception_handler(RequestValidationError)
async def validation_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(status_code=422, content={"error": "validation_error", "details": exc.errors()})
```

Keep services free of HTTP concerns: raise domain exceptions in business code, translate them to HTTP in handlers.

### Interview checkpoints

- `lifespan` vs `on_event`: why was it replaced?
- Middleware vs dependency: when do you choose each?
- Why does CORS not secure an API?
- `BackgroundTasks` vs Celery/ARQ: when does each fit?
- How do you structure a large FastAPI codebase? (Routers by feature, services layer, repositories, schemas, core config; see Module 9.)

## Module 7: Async, concurrency and real-time

The core rule: `async def` endpoints run **on the event loop** and must never block; plain `def` endpoints run in a **thread pool** (default 40 threads via AnyIO) so blocking code is safe there.

### `def` vs `async def`

| Your function does | Use | Why |
| --- | --- | --- |
| `await` an async library (httpx, asyncpg, Motor, aioredis) | `async def` | Event loop handles many requests while waiting |
| Calls a blocking library (requests, psycopg2, `noderfc`-style sync SDKs, file I/O) | `def` | Runs in a worker thread; the loop stays free |
| Heavy CPU work (parsing, ML, hashing in bulk) | Offload to a process pool or worker service | Threads still share the GIL; the loop would stall |

The classic bug:

```python
@app.get("/bad")
async def bad():
    time.sleep(5)            # blocks the whole event loop: every request waits
    requests.get(url)        # same problem

@app.get("/good")
async def good():
    await asyncio.sleep(5)
    async with httpx.AsyncClient() as c:
        await c.get(url)

@app.get("/also-good")
def also_good():             # sync def: FastAPI runs it in a thread
    time.sleep(5)
```

When you need to call blocking code from an `async def`:

```python
from fastapi.concurrency import run_in_threadpool
result = await run_in_threadpool(blocking_sap_call, args)
# or: await asyncio.to_thread(blocking_sap_call, args)
```

### Concurrent I/O with `asyncio.gather`

```python
@app.get("/dashboard")
async def dashboard(request: Request):
    http: httpx.AsyncClient = request.app.state.http
    users, orders, stats = await asyncio.gather(
        http.get("https://svc-a/users"),
        http.get("https://svc-b/orders"),
        http.get("https://svc-c/stats"),
    )
    return {"users": users.json(), "orders": orders.json(), "stats": stats.json()}
```

Three 200 ms calls finish in about 200 ms, not 600 ms. For many tasks with error handling use `asyncio.TaskGroup` (Python 3.11+). Add `asyncio.timeout()` / client timeouts so one slow upstream cannot hang the request.

### Concurrency vs parallelism

- **Concurrency (async):** one thread interleaves many waiting tasks; ideal for I/O.
- **Parallelism:** multiple processes (`--workers N`, Gunicorn) use multiple cores; needed for CPU work.
- Scale = async per worker + several workers + several replicas behind a load balancer.

### WebSockets

```python
from fastapi import WebSocket, WebSocketDisconnect

class ConnectionManager:
    def __init__(self):
        self.active: set[WebSocket] = set()

    async def connect(self, ws: WebSocket):
        await ws.accept()
        self.active.add(ws)

    def disconnect(self, ws: WebSocket):
        self.active.discard(ws)

    async def broadcast(self, message: str):
        for ws in list(self.active):
            await ws.send_text(message)

manager = ConnectionManager()

@app.websocket("/ws/{room}")
async def room_socket(ws: WebSocket, room: str):
    await manager.connect(ws)
    try:
        while True:
            text = await ws.receive_text()
            await manager.broadcast(f"{room}: {text}")
    except WebSocketDisconnect:
        manager.disconnect(ws)
```

The in-memory manager only works for a **single process**. With multiple workers or replicas, fan out messages through Redis pub/sub, Kafka or NATS. Authenticate WebSockets via a token in the query string or first message (browsers cannot set custom headers on a WebSocket handshake).

### Streaming and Server-Sent Events (SSE)

```python
from fastapi.responses import StreamingResponse

async def event_stream():
    for i in range(10):
        yield f"data: tick {i}\n\n"       # SSE frame format
        await asyncio.sleep(1)

@app.get("/stream")
async def stream():
    return StreamingResponse(event_stream(), media_type="text/event-stream")
```

|  | WebSocket | SSE |
| --- | --- | --- |
| Direction | Two-way | Server to client only |
| Transport | Upgraded TCP | Plain HTTP, auto-reconnect in browsers |
| Good for | Chat, collaboration, live control | Progress bars, notifications, **LLM token streaming** |

FastAPI 0.135.0 added native SSE support ([reference](https://fastapi.tiangolo.com/reference/sse/)): `yield` from a path operation and set `response_class=EventSourceResponse`, and it handles the wire format for you. Declaring the return type as `AsyncIterable[Model]` makes FastAPI validate, document and serialize each yielded item with Pydantic. Yield `ServerSentEvent` objects when you need `event`, `id` or `retry` fields. On older versions, hand-roll frames as above or use `sse-starlette`.

```python
from collections.abc import AsyncIterable
from fastapi.sse import EventSourceResponse
from pydantic import BaseModel

class Token(BaseModel):
    text: str

@app.get("/tokens", response_class=EventSourceResponse)
async def tokens() -> AsyncIterable[Token]:
    for word in ["Hello", "from", "SSE"]:
        yield Token(text=word)
```

### Interview checkpoints

- What happens if you call `time.sleep` or `requests.get` inside `async def`?
- How does FastAPI run a `def` endpoint? How many threads, and can you tune that?
- Concurrency vs parallelism, and how do you scale a FastAPI service for CPU-bound work?
- How do you broadcast WebSocket messages across multiple instances?
- WebSocket vs SSE: how do you choose?
- What does `asyncio.gather` do on exceptions (`return_exceptions`)?

## Module 8: Testing

FastAPI tests run in-process (no real server), and `dependency_overrides` lets you swap the DB, auth and external services.

### Install and run (Windows CMD)

```
pip install pytest pytest-asyncio httpx anyio
pytest -q
pytest tests\test_users.py::test_create_user -vv
pytest --cov=app --cov-report=term-missing
```

(`pytest-cov` is needed for the last command.)

### Sync tests with `TestClient`

```python
# tests/test_basic.py
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json() == {"message": "Hello, FastAPI"}

def test_validation_error():
    r = client.get("/items/not-an-int")
    assert r.status_code == 422
```

Use `with TestClient(app) as client:` when you need **lifespan** startup/shutdown to run.

### Async tests with `httpx.AsyncClient`

Needed when the test itself must `await` things (async DB calls, fixtures):

```python
import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app

@pytest.mark.anyio
async def test_create_user(async_client):
    r = await async_client.post("/users", json={"email": "a@b.com", "password": "secret123", "age": 30})
    assert r.status_code == 201
    assert "password" not in r.json()
```

### A realistic `conftest.py`

```python
# tests/conftest.py
import pytest
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from app.main import app
from app.db import Base, get_db

TEST_URL = "sqlite+aiosqlite:///:memory:"

@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"

@pytest.fixture
async def db_session():
    engine = create_async_engine(TEST_URL)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    Session = async_sessionmaker(engine, expire_on_commit=False)
    async with Session() as session:
        yield session
    await engine.dispose()

@pytest.fixture
async def async_client(db_session):
    async def override_get_db():
        yield db_session
    app.dependency_overrides[get_db] = override_get_db
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
        yield c
    app.dependency_overrides.clear()
```

SQLite is fast but differs from PostgreSQL (types, locking, JSON). For critical paths run the same tests against a real Postgres container (e.g. via `testcontainers`) in CI.

### Mocking external systems

- Override a dependency that wraps the external client (best option): `app.dependency_overrides[get_sap_client] = lambda: FakeSapClient()`.
- Mock outgoing HTTP with `respx` (for httpx) or `pytest-httpx`.
- Patch with `unittest.mock.patch` only when there is no seam to inject.
- Test WebSockets with `client.websocket_connect("/ws/room1")`.

### What to test

| Layer | Test type | Focus |
| --- | --- | --- |
| Services / domain logic | Unit | Pure functions, no HTTP |
| Endpoints | Integration | Status codes, schemas, auth, 422 cases |
| DB queries | Integration | Real DB engine, migrations apply |
| Whole system | E2E / contract | Few, critical flows |

### Interview checkpoints

- `TestClient` vs `httpx.AsyncClient`: when do you need the async one?
- How do you test an endpoint behind JWT auth without creating real tokens?
- How do you isolate DB state between tests?
- How do you make lifespan events run in tests?
- How do you test code that calls SAP or another third-party API?

## Module 9: Production

Production readiness means a layered project structure, a container image, multiple workers behind a reverse proxy, structured logs, health checks and tuned I/O.

### Project structure (feature- or layer-based)

```
myservice/
  app/
    main.py              # app factory, lifespan, include routers
    core/
      config.py          # pydantic-settings
      security.py        # hashing, JWT
      logging.py
    db/
      session.py         # engine, get_db
      base.py
    models/              # SQLAlchemy models
    schemas/             # Pydantic in/out models
    repositories/        # DB access only
    services/            # business logic, no HTTP imports
    api/
      deps.py            # shared dependencies
      v1/
        users.py
        orders.py
  migrations/
  tests/
  Dockerfile
  pyproject.toml
```

Flow: **router** (HTTP, validation) → **service** (business rules) → **repository** (queries) → DB. Each layer is testable on its own and only knows the layer below it.

### Running with multiple workers

| Environment | Command |
| --- | --- |
| Windows dev (CMD) | `uvicorn app.main:app --reload` |
| Windows, multiple workers | `uvicorn app.main:app --workers 4` |
| Linux production (Gunicorn manages Uvicorn workers) | `gunicorn app.main:app -k uvicorn.workers.UvicornWorker -w 4 -b 0.0.0.0:8000` |
| Container / Kubernetes | One Uvicorn process per container, scale with replicas |

Gunicorn does not run on Windows, so develop with Uvicorn and use Gunicorn only inside Linux containers. Rule of thumb for workers: roughly the number of CPU cores per container; in Kubernetes prefer one worker per pod and scale pods.

### Dockerfile

```dockerfile
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app
RUN useradd -m appuser
USER appuser

EXPOSE 8000
HEALTHCHECK CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/healthz')"
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--proxy-headers"]
```

Build and run (Windows CMD):

```
docker build -t myservice:latest .
docker run --rm -p 8000:8000 --env-file .env myservice:latest
```

Put the app behind Nginx, Traefik or a cloud load balancer for TLS termination, compression and buffering.

### Health checks

```python
@app.get("/healthz", include_in_schema=False)      # liveness: process is up
async def healthz():
    return {"status": "ok"}

@app.get("/readyz", include_in_schema=False)       # readiness: dependencies reachable
async def readyz(db: DB):
    await db.execute(text("SELECT 1"))
    return {"status": "ready"}
```

### Logging and observability

- **Structured JSON logs** (`structlog` or `python-json-logger`) with a request id from middleware (Module 6) in every line.
- **Metrics:** `prometheus-fastapi-instrumentator` exposes `/metrics` (latency, status codes, in-flight requests).
- **Tracing:** OpenTelemetry (`opentelemetry-instrumentation-fastapi`) to follow a request across services.
- **Errors:** Sentry SDK has a FastAPI integration.

### Performance checklist

1. Reuse clients: one `httpx.AsyncClient` and one DB engine for the app lifetime (lifespan).
2. Tune the DB pool (`pool_size`, `max_overflow`) against DB max connections × number of workers and replicas.
3. Avoid N+1 queries; add indexes; paginate every list endpoint.
4. Never block the loop (Module 7); offload CPU work.
5. Use `ORJSONResponse` or Pydantic v2 serialization for large payloads; add `GZipMiddleware` for big JSON.
6. Cache hot reads (Redis, in-process TTL cache) and set HTTP caching headers (`ETag`, `Cache-Control`).
7. Set timeouts on every outbound call; use retries with backoff only for idempotent requests.
8. Load test (Locust, k6) before claiming numbers.

### Deployment choices

| Target | Notes |
| --- | --- |
| Docker + Kubernetes | Standard for scale; readiness/liveness probes, HPA on CPU or RPS |
| AWS ECS/Fargate, App Runner | Simple managed containers |
| AWS Lambda + Mangum | Serverless adapter; watch cold starts, WebSockets are awkward |
| VM + systemd + Nginx | Simple and cheap for small services |

### Interview checkpoints

- How would you structure a large FastAPI project and why separate services from routers?
- Uvicorn vs Gunicorn: what does each do, and how do you choose worker counts?
- Liveness vs readiness probes?
- How do you run FastAPI in Kubernetes (one worker per pod?)
- A service is slow under load: what do you check first?

## Module 10: Advanced patterns and the AI/SAP angle

These are the topics that separate a senior answer from a tutorial answer, and the last three sections map directly onto agentic AI and SAP integration work.

### Generic response envelopes

```python
from typing import Generic, TypeVar
from pydantic import BaseModel

T = TypeVar("T")

class Page(BaseModel, Generic[T]):
    items: list[T]
    total: int
    next_cursor: str | None = None

@app.get("/users", response_model=Page[UserOut])
async def list_users(...): ...
```

Also know **discriminated unions** (`Field(discriminator="type")`) for polymorphic payloads such as different event or tool-call shapes.

### OpenAPI and docs customization

```python
app = FastAPI(
    title="Orders API", version="1.2.0",
    openapi_tags=[{"name": "orders", "description": "Order lifecycle"}],
    docs_url="/docs", redoc_url=None,          # None disables
)

@app.get("/internal/stats", include_in_schema=False)       # hide from docs
async def stats(): ...

class Item(BaseModel):
    model_config = {"json_schema_extra": {"examples": [{"name": "Pump", "price": 99.5}]}}
```

The generated OpenAPI file at `/openapi.json` can produce typed clients (`openapi-generator`, `openapi-typescript`), which is a strong selling point for a React or Angular front end. Set stable `operation_id`s for clean client method names. Disable docs in production if the API is not public.

### Rate limiting, caching and idempotency

| Concern | Typical tool | Key idea |
| --- | --- | --- |
| Rate limiting | `slowapi`, or Redis token bucket in a dependency/middleware | Limit per API key or user, not just IP; return 429 + `Retry-After` |
| Response caching | `fastapi-cache2` + Redis, or manual `GET` cache | Cache key includes user/tenant; invalidate on write |
| Idempotency | `Idempotency-Key` header stored in Redis/DB | Safe retries of `POST` (payments, order creation) |
| Conditional requests | `ETag` / `If-None-Match` | Return 304 and save bandwidth |

In multi-instance deployments rate limits and caches must live in a **shared store** (Redis), not process memory.

### Background work at scale

| Tool | Fits when |
| --- | --- |
| `BackgroundTasks` | Short, best-effort, same process |
| ARQ / Taskiq / Dramatiq | Async-friendly queue on Redis; simple, retries |
| Celery | Mature, scheduling (beat), rich ecosystem; sync-first |
| Kafka / SQS / Pub-Sub consumers | Event-driven, high volume, replay |
| Temporal / Step Functions | Long-running, multi-step workflows with state |

Pattern for long jobs: `POST /jobs` returns **202 + job id** → worker processes → client polls `GET /jobs/{id}` or subscribes by SSE/WebSocket. Never hold an HTTP request open for minutes.

### Pure ASGI middleware and sub-applications

- Write pure ASGI middleware (`__call__(self, scope, receive, send)`) when `BaseHTTPMiddleware` hurts streaming or you need to intercept WebSocket traffic.
- `app.mount("/admin", admin_app)` mounts another ASGI app (even a Flask app via `WSGIMiddleware`) under a path; mounted apps have their own docs and dependencies.
- Custom `APIRoute` subclasses (`router.route_class = TimedRoute`) let you wrap request handling per router (gzip request bodies, audit logs).

### Streaming LLM output (agentic AI)

Stream tokens to the UI as they arrive, and stop work when the client disconnects:

```python
from fastapi import Request
from fastapi.responses import StreamingResponse

@app.post("/chat")
async def chat(body: ChatIn, request: Request):
    async def gen():
        async for chunk in agent.astream(body.message):     # your Bedrock/Strands/LangGraph stream
            if await request.is_disconnected():
                break                                       # stop paying for tokens nobody reads
            yield f"data: {json.dumps({'token': chunk})}\n\n"
        yield "data: [DONE]\n\n"
    return StreamingResponse(gen(), media_type="text/event-stream")
```

Agent-service design points to be ready to discuss:

- **Session state** (conversation memory) in Redis/DB keyed by session id, never in process memory.
- **Timeouts and budgets** per request: max steps, max tokens, wall-clock timeout.
- **Tool calls** are I/O: keep them async, bound concurrency with `asyncio.Semaphore`, and make them idempotent where possible.
- **Long agent runs** use the 202 + job id pattern above; stream progress events over SSE.
- **Observability:** log prompt/response ids, tool latency and token usage per request id.

### Exposing tools over MCP

FastAPI services can double as agent tools. Options: build a dedicated MCP server with the official Python MCP SDK or FastMCP and run it alongside the API, or mount an MCP ASGI app inside FastAPI (note: a mounted app's lifespan must be wired into the parent's lifespan). Check the current docs of the library you pick, since these APIs are evolving quickly.

### SAP integration patterns

SAP RFC libraries for Python (such as `pyrfc`) are **blocking and connection-bound**, so treat them carefully:

```python
import asyncio
from fastapi.concurrency import run_in_threadpool

sap_slots = asyncio.Semaphore(8)           # never exceed what the SAP system allows

async def call_sap(fm_name: str, **params):
    async with sap_slots:
        return await run_in_threadpool(rfc_pool.call, fm_name, **params)
```

- Keep a **connection pool** created in `lifespan`; close it on shutdown.
- Bound concurrency to the SAP dialog/RFC work-process limit; otherwise a traffic spike becomes an SAP incident.
- Add per-call timeouts, retries only for idempotent function modules, and a circuit breaker for system outages.
- Return business-friendly Pydantic models; translate SAP exceptions (`ABAPApplicationError`, communication errors) into domain errors and proper HTTP codes (404/409 for business, 502/503 for connectivity).
- For monitoring dashboards (queues, jobs), collect on a schedule into your own store and serve reads from there; push live updates over WebSocket or SSE.

### Interview checkpoints

- How do you stream an LLM response and handle client disconnects?
- How would you design an endpoint that triggers a 10-minute agent run?
- Where must rate-limit state live in a multi-replica deployment?
- How do you integrate a blocking SAP RFC client into an async service without exhausting SAP?
- What does `BaseHTTPMiddleware` get wrong, and what is the alternative?
- How do you ship typed client SDKs from a FastAPI service?

## Interview questions and model answers

Practice answering each aloud in under 60 seconds, then add one concrete example from your own projects.

### Level 1: Fundamentals

**1. What is FastAPI and why choose it over Flask or Django REST?** A modern async Python framework built on Starlette and Pydantic. It gives type-driven validation, automatic OpenAPI docs, native async, WebSockets and dependency injection out of the box. Flask is minimal and sync-first (you add validation and docs yourself); Django REST is batteries-included and ORM-centric but heavier and mostly synchronous.

**2. What are Starlette and Pydantic doing for FastAPI?** Starlette provides routing, middleware, requests/responses, WebSockets and the ASGI plumbing. Pydantic provides data validation, serialization and JSON Schema generation. FastAPI glues them together through type hints and adds dependency injection and OpenAPI.

**3. What is ASGI and how does it differ from WSGI?** ASGI is the async successor to WSGI. It supports async handlers and long-lived connections (WebSockets, SSE) as well as HTTP, so one worker can serve many concurrent I/O-bound requests.

**4. How does FastAPI generate documentation?** It inspects path operation signatures, type hints and Pydantic models to build an OpenAPI schema served at `/openapi.json`; Swagger UI (`/docs`) and ReDoc (`/redoc`) render it.

**5. How does FastAPI tell path, query and body parameters apart?** Names in the path template are path params; scalar types not in the path are query params; Pydantic models (or `Body()`) are the JSON body. `Header`, `Cookie`, `Form`, `File` override the source explicitly.

**6. Why does validation failure return 422?** The request is syntactically valid but semantically invalid (Unprocessable Entity). The body lists each error with `loc`, `msg` and `type`. You can override the handler for `RequestValidationError` to change format or code.

**7. `response_model` vs returning a model directly?** `response_model` (or the return annotation) filters and validates the output and shapes the docs. It is how you keep `hashed_password` out of responses and avoid leaking ORM fields.

**8. Which HTTP status codes do you use for create, update, delete?** `201` (with `Location`) for create, `200` for update returning the resource, `204` for delete with no body, `404` for missing, `409` for conflicts, `422` for validation, `401` unauthenticated, `403` unauthorized.

**9. PUT vs PATCH?** PUT replaces the whole resource; PATCH changes part of it. In FastAPI a PATCH model has all-optional fields and you apply `payload.model_dump(exclude_unset=True)` so omitted fields are not overwritten.

**10. Why can `/users/me` be shadowed by `/users/{user_id}`?** Routes match in declaration order, so declare fixed paths before parameterized ones.

### Level 2: Intermediate

**11. Explain dependency injection in FastAPI.** A dependency is a callable declared with `Depends`. FastAPI resolves the dependency graph per request, runs sub-dependencies first, caches each result for that request, and injects values into the endpoint. It is used for DB sessions, current user, pagination, settings and permission checks, and it can be replaced in tests with `dependency_overrides`.

**12. `def` vs `async def` endpoints: what is the difference and when do you pick which?** `async def` runs on the event loop and must only `await` non-blocking code. `def` runs in a thread pool (AnyIO, 40 threads by default), so blocking libraries are safe. Using blocking calls inside `async def` freezes every request on that worker.

**13. How do you manage a DB session per request?** A `yield` dependency that opens a session from a sessionmaker, yields it, and closes (and rolls back on error) afterwards. One session per request, never a global.

**14. What is the N+1 query problem?** Loading a list then lazily loading a relation per row produces 1 + N queries. Fix with eager loading (`selectinload`, `joinedload`) or a single joined query; in async SQLAlchemy lazy loads raise errors anyway.

**15. How would you implement JWT authentication?** Hash passwords with Argon2/bcrypt; `/token` verifies credentials and returns a short-lived signed JWT with `sub` and `exp`; a dependency using `OAuth2PasswordBearer` decodes and verifies the token, loads the user and raises 401 on failure. Authorization is a second dependency (roles/scopes) plus ownership checks per resource.

**16. Middleware vs dependency?** Middleware wraps all requests (CORS, request ids, timing, compression) and sees raw request/response. Dependencies are per-endpoint, typed, can receive validated parameters, show up in docs and are overridable in tests.

**17. How do `lifespan` events work and what goes in them?** An async context manager: code before `yield` runs at startup (create DB engine, HTTP client, load a model), code after at shutdown (close them). It replaces the deprecated `on_event` handlers.

**18. `BackgroundTasks` vs Celery?** `BackgroundTasks` run in-process after the response; they are lost if the process dies and have no retries. Celery/ARQ/Dramatiq give durability, retries, scheduling and separate scaling.

**19. How do you handle errors consistently?** Raise domain exceptions in services, register `exception_handler`s that map them to JSON error bodies and codes, and customize `RequestValidationError`. Add a catch-all handler that logs and returns a safe 500.

**20. How do you version an API?** Prefix routers (`/api/v1`, `/api/v2`) or mount sub-apps; keep old versions until clients migrate; never break response shapes inside a version.

### Level 3: Senior and design

**21. A FastAPI service has latency spikes across all endpoints under load. How do you investigate?** First suspect a blocked event loop: blocking calls in `async def`, CPU-heavy work, sync DB drivers. Then check DB pool exhaustion and slow queries, N+1, missing indexes, upstream timeouts, worker count, and GC or memory pressure. Use request-level tracing and metrics (p95/p99, in-flight requests, pool wait time), and profile with `py-spy`.

**22. How do you scale a FastAPI app?** Stateless processes, several workers per host or one per container, replicas behind a load balancer, shared state in Redis/DB, async I/O, caching, queues for slow work, DB read replicas and connection pooling (PgBouncer). CPU-bound work goes to worker services.

**23. Design an endpoint that starts a 10-minute agent run.** `POST /runs` validates input, persists a run record, enqueues the job and returns `202` with a run id. A worker executes the agent, writes progress and results. The client polls `GET /runs/{id}` or subscribes via SSE/WebSocket (events fan out through Redis pub/sub). Add idempotency keys, timeouts, cancellation and budgets.

**24. How do you revoke a JWT?** Stateless tokens cannot be revoked directly. Keep access tokens short, store refresh tokens server-side and rotate them, and use a denylist of `jti` values (Redis with TTL equal to token expiry) for emergency revocation.

**25. How do you implement multi-tenancy?** Derive the tenant from the token or subdomain in a dependency, then enforce it everywhere: tenant id on every row and query filter (or PostgreSQL row-level security, or schema/database per tenant). Tests must prove one tenant cannot read another's data.

**26. How do you receive webhooks safely?** Verify the signature over the raw body, check timestamp to prevent replay, respond `2xx` immediately, enqueue processing, and deduplicate by event id so retries are harmless.

**27. How do you protect a blocking SAP RFC call path from overload?** Wrap calls in a connection pool created in `lifespan`, run them via a thread pool, cap concurrency with a semaphore sized to the SAP system's capacity, add timeouts and a circuit breaker, and translate SAP errors into domain errors.

**28. How do you design for graceful shutdown?** On SIGTERM Uvicorn stops accepting new connections and finishes in-flight requests; set a graceful timeout, close pools in `lifespan` shutdown, make readiness fail first so the load balancer drains traffic, and make queue workers finish or requeue their jobs.

**29. Where would you put business logic and why?** In a service layer free of FastAPI imports, called by routers and by workers/CLI alike. Routers only handle HTTP concerns; repositories only talk to the DB. That keeps logic unit-testable and reusable.

**30. What are common FastAPI pitfalls you have seen?** Blocking calls in `async def`; one shared DB session; returning ORM objects without `from_attributes`; missing `response_model` leaking secrets; wildcard CORS with credentials; unbounded list endpoints; secrets in code; swallowing exceptions in background tasks; creating a new HTTP client per request.

### Rapid-fire (one-liners)

| Question | Answer |
| --- | --- |
| Default thread pool size for `def` endpoints? | 40 (AnyIO limiter, configurable) |
| Pydantic v2 `orm_mode` replacement? | `from_attributes=True` |
| How to read a header named `X-Token`? | `x_token: Annotated[str, Header()]` (underscores convert to hyphens) |
| Disable docs in production? | `FastAPI(docs_url=None, redoc_url=None, openapi_url=None)` |
| Run code on shutdown? | Code after `yield` in `lifespan` |
| Share state across requests? | `app.state` or dependencies, never module globals mutated per request |
| Return a file? | `FileResponse` (disk) or `StreamingResponse` (generated/large) |
| Serve static files? | `app.mount("/static", StaticFiles(directory="static"), name="static")` |
| Make a field required but nullable? | Annotate it as Optional\[str\] (a union of str and None) and give it no default value |
| Test with auth bypass? | `app.dependency_overrides[get_current_user] = lambda: fake_user` |

## Practice plan

Reading is not enough: build one project that grows module by module, and you will have real stories for the interview.

### 4-week schedule

| Week | Modules | Build | Self-check before moving on |
| --- | --- | --- | --- |
| 1 | 1, 2, 3 | A notes/tasks CRUD API with Pydantic models, pagination and a `settings` dependency | Explain the dependency graph and `response_model` without notes |
| 2 | 4, 5, 6 | Add PostgreSQL (async SQLAlchemy + Alembic), JWT login, roles, routers, lifespan, error handlers | Draw the request flow from router to DB; list three security mistakes |
| 3 | 7, 8, 9 | Add a WebSocket or SSE live feed, pytest suite with overrides (aim for 80% coverage on services), Dockerfile, health checks | Prove no endpoint blocks the event loop; run tests in CI |
| 4 | 10 + Q&A bank | Add the agent or SAP gateway project below; do two timed mock interviews | Answer all 30 questions aloud in under a minute each |

Short on time? Do a 7-day pass: Day 1 Modules 1–2, Day 2 Module 3, Day 3 Modules 4–5, Day 4 Modules 6–7, Day 5 Modules 8–9, Day 6 Module 10, Day 7 the Q&A bank and rapid-fire table.

### Portfolio projects that stand out

1. **Agent gateway:** `POST /runs` returns 202 + run id, a worker executes an agent (Bedrock/Strands or LangGraph), progress streams over SSE, sessions live in Redis, every run has token and latency metrics.
2. **SAP RFC gateway:** REST facade over a few function modules with a connection pool in `lifespan`, a semaphore for concurrency, circuit breaker, typed Pydantic models, and a live monitor over WebSocket.
3. **Multi-tenant SaaS skeleton:** tenant resolution dependency, row-level isolation tests, API keys per tenant, rate limits per tenant, generated typed client for a React front end.

Each one should have tests, a Dockerfile, structured logs and a README with an architecture diagram; that combination is what interviewers remember.

### Study loop for each module

1. Read the module and type the examples.
2. Break something on purpose and read the traceback.
3. Write three questions of your own, then answer them.
4. Explain the module aloud as if teaching a junior.

### Official references

- [FastAPI documentation](https://fastapi.tiangolo.com/): the Tutorial first, then the Advanced User Guide.
- [Pydantic documentation](https://docs.pydantic.dev/): models, validators, settings.
- [SQLAlchemy 2.0 documentation](https://docs.sqlalchemy.org/en/20/): ORM quickstart and asyncio extension.
- [Starlette documentation](https://www.starlette.io/): middleware, lifespan and ASGI details that FastAPI inherits.
- [FastAPI SSE reference](https://fastapi.tiangolo.com/reference/sse/): confirms native SSE support, which the docs mark as added in FastAPI 0.135.0.

Version-sensitive points (yield-dependency teardown timing, SSE helpers, MCP mounting) change between releases, so re-check them against the docs for the version you install.
