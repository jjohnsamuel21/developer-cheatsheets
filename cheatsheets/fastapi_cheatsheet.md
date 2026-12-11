# FastAPI Interview Cheatsheet

> Production-ready Python APIs — from first endpoint to async databases, auth, and deployment

---

## 1. FastAPI Basics

```python
# Install
# pip install fastapi uvicorn[standard] pydantic

from fastapi import FastAPI

app = FastAPI(
    title="My API",
    description="API for managing users",
    version="1.0.0",
    docs_url="/docs",         # Swagger UI
    redoc_url="/redoc",       # ReDoc UI
    openapi_url="/openapi.json"
)

# Run: uvicorn main:app --reload --port 8000
# Production: uvicorn main:app --workers 4 --host 0.0.0.0 --port 8000
```

**Project Structure:**
```
app/
├── main.py           # FastAPI app, lifespan, mount routers
├── routers/
│   ├── users.py
│   └── items.py
├── models/           # SQLAlchemy ORM models
│   └── user.py
├── schemas/          # Pydantic request/response schemas
│   └── user.py
├── crud/             # DB operations
│   └── user.py
├── core/
│   ├── config.py     # Settings (pydantic-settings)
│   └── security.py   # JWT, hashing
└── db/
    └── session.py    # DB engine, SessionLocal
```

---

## 2. Path Operations

```python
from fastapi import FastAPI, Path, Query, Body
from typing import Optional

app = FastAPI()

# GET - list resources
@app.get("/users", tags=["users"])
def list_users(
    skip: int = Query(0, ge=0, description="Records to skip"),
    limit: int = Query(10, ge=1, le=100),
    active: Optional[bool] = None,
):
    return {"skip": skip, "limit": limit, "active": active}

# GET - single resource with path param
@app.get("/users/{user_id}", tags=["users"])
def get_user(
    user_id: int = Path(..., ge=1, description="The user ID"),
):
    return {"user_id": user_id}

# POST - create resource
@app.post("/users", status_code=201, tags=["users"])
def create_user(user: UserCreate):
    return {"message": "created", "user": user}

# PUT - full update (all fields required)
@app.put("/users/{user_id}")
def update_user(user_id: int, user: UserUpdate):
    return {"user_id": user_id, "user": user}

# PATCH - partial update
@app.patch("/users/{user_id}")
def patch_user(user_id: int, user: UserPatch):
    return {"user_id": user_id, "user": user}

# DELETE
@app.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int):
    return None  # 204 No Content

# Multiple path params
@app.get("/users/{user_id}/posts/{post_id}")
def get_user_post(user_id: int, post_id: int):
    return {"user_id": user_id, "post_id": post_id}
```

---

## 3. Request Body & Pydantic Models

```python
from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Optional, Annotated
from datetime import datetime
from enum import Enum

class Role(str, Enum):
    admin = "admin"
    user = "user"
    guest = "guest"

class UserBase(BaseModel):
    email: str = Field(..., description="User email address")
    name: str = Field(..., min_length=2, max_length=50)
    age: Optional[int] = Field(None, ge=0, le=150)
    role: Role = Role.user

class UserCreate(UserBase):
    password: str = Field(..., min_length=8)

    @field_validator("email")
    @classmethod
    def email_must_be_valid(cls, v: str) -> str:
        if "@" not in v:
            raise ValueError("Invalid email address")
        return v.lower()

    @field_validator("password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        if not any(c.isupper() for c in v):
            raise ValueError("Password must contain uppercase letter")
        return v

class UserResponse(UserBase):
    id: int
    created_at: datetime

    model_config = {"from_attributes": True}  # Pydantic v2: ORM mode

class UserUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=50)
    age: Optional[int] = Field(None, ge=0, le=150)

# Nested models
class Address(BaseModel):
    street: str
    city: str
    country: str = "US"

class UserWithAddress(UserCreate):
    address: Address
    tags: list[str] = []

# Use in endpoint
@app.post("/users", response_model=UserResponse, status_code=201)
def create_user(user: UserCreate):
    # user.email, user.name, user.password are all validated
    db_user = save_to_db(user)  # Returns ORM object
    return db_user  # Auto-serialized by response_model
```

```python
# Pydantic v2 key differences from v1
# v1: class Config: orm_mode = True
# v2: model_config = {"from_attributes": True}

# v1: @validator("field")
# v2: @field_validator("field") with @classmethod

# v1: @root_validator
# v2: @model_validator(mode="before"/"after")

class UserModel(BaseModel):
    start_date: datetime
    end_date: datetime

    @model_validator(mode="after")
    def check_dates(self) -> "UserModel":
        if self.end_date <= self.start_date:
            raise ValueError("end_date must be after start_date")
        return self
```

---

## 4. Response Models & Status Codes

```python
from fastapi import FastAPI
from fastapi.responses import JSONResponse, HTMLResponse, PlainTextResponse
from pydantic import BaseModel
from typing import Optional

class Item(BaseModel):
    id: int
    name: str
    price: float
    secret_field: str = "hidden"  # Will be excluded by response_model

class ItemResponse(BaseModel):
    id: int
    name: str
    price: float
    # secret_field NOT here — excluded from response

# response_model controls output serialization
@app.get("/items/{id}", response_model=ItemResponse)
def get_item(id: int):
    return Item(id=id, name="Widget", price=9.99, secret_field="secret")
    # secret_field is NOT in the response — response_model filters it!

# Multiple response types
@app.get(
    "/items/{id}",
    response_model=ItemResponse,
    responses={
        404: {"description": "Item not found"},
        200: {"model": ItemResponse},
    }
)
def get_item_detailed(id: int):
    ...

# Union response models
from typing import Union
@app.get("/result", response_model=Union[ItemResponse, ErrorResponse])
def get_result():
    ...

# Custom JSON response
@app.get("/custom")
def custom_response():
    return JSONResponse(
        content={"message": "hello"},
        status_code=200,
        headers={"X-Custom-Header": "value"}
    )

# Exclude None from response
class ItemOptional(BaseModel):
    id: int
    name: str
    description: Optional[str] = None

@app.get("/items/{id}", response_model=ItemOptional, response_model_exclude_none=True)
def get_item_no_nulls(id: int):
    return {"id": id, "name": "Widget"}  # description omitted
```

---

## 5. Dependency Injection

```python
from fastapi import FastAPI, Depends, HTTPException, Query
from typing import Annotated

# Simple dependency function
def get_pagination(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
) -> dict:
    return {"skip": skip, "limit": limit}

@app.get("/items")
def list_items(pagination: Annotated[dict, Depends(get_pagination)]):
    return {"pagination": pagination}

# Dependency chaining
def get_db():
    db = SessionLocal()
    try:
        yield db           # Yield makes it a context manager
    finally:
        db.close()         # Always runs — even on exceptions

def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    user = verify_token_and_get_user(token, db)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")
    return user

@app.get("/me")
def get_me(current_user: User = Depends(get_current_user)):
    return current_user

# Class-based dependencies
class CommonQueryParams:
    def __init__(
        self,
        q: Optional[str] = None,
        skip: int = 0,
        limit: int = 10,
    ):
        self.q = q
        self.skip = skip
        self.limit = limit

@app.get("/items")
def list_items(commons: CommonQueryParams = Depends()):
    # Depends() without args uses the type annotation
    return {"q": commons.q, "skip": commons.skip}

# Dependencies with yield — great for DB sessions, connections
async def get_redis():
    redis = await aioredis.create_redis_pool("redis://localhost")
    try:
        yield redis
    finally:
        redis.close()
        await redis.wait_closed()

# Global dependencies (apply to all routes)
app = FastAPI(dependencies=[Depends(verify_api_key)])
```

---

## 6. Authentication & Security

```python
# pip install python-jose[cryptography] passlib[bcrypt]
from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

SECRET_KEY = "your-secret-key-min-32-chars"  # Use secrets.token_hex(32) in prod
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=15))
    to_encode["exp"] = expire
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    user = db.query(User).filter(User.id == int(user_id)).first()
    if user is None:
        raise credentials_exception
    return user

# Login endpoint
@app.post("/auth/token")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.email == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
        )
    token = create_access_token({"sub": str(user.id)})
    return {"access_token": token, "token_type": "bearer"}

# Role-based authorization
def require_admin(current_user: User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return current_user

@app.delete("/users/{id}")
def delete_user(id: int, _: User = Depends(require_admin)):
    ...

# API Key auth
from fastapi.security import APIKeyHeader

api_key_header = APIKeyHeader(name="X-API-Key")

def verify_api_key(api_key: str = Depends(api_key_header)):
    if api_key != settings.API_KEY:
        raise HTTPException(status_code=403, detail="Invalid API key")
```

---

## 7. Database Integration

```python
# pip install sqlalchemy psycopg2-binary alembic

# db/session.py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://user:pass@localhost/dbname"

engine = create_engine(
    DATABASE_URL,
    pool_size=10,           # Connection pool size
    max_overflow=20,        # Extra connections when pool full
    pool_pre_ping=True,     # Test connections before using
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# models/user.py
from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    posts = relationship("Post", back_populates="author")

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# CRUD operations
def get_user(db: Session, user_id: int) -> Optional[User]:
    return db.query(User).filter(User.id == user_id).first()

def create_user(db: Session, user: UserCreate) -> User:
    db_user = User(
        email=user.email,
        name=user.name,
        hashed_password=hash_password(user.password),
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)  # Reload from DB to get generated fields
    return db_user
```

```python
# Async SQLAlchemy (recommended for FastAPI)
# pip install sqlalchemy[asyncio] asyncpg

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

DATABASE_URL = "postgresql+asyncpg://user:pass@localhost/dbname"

engine = create_async_engine(DATABASE_URL, pool_size=10, echo=False)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)

async def get_async_db():
    async with AsyncSessionLocal() as session:
        yield session

# Async endpoint
@app.get("/users/{user_id}")
async def get_user(
    user_id: int,
    db: AsyncSession = Depends(get_async_db),
):
    from sqlalchemy import select
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
```

```bash
# Alembic migrations
alembic init alembic
# Edit alembic.ini: sqlalchemy.url = postgresql://...
# Edit alembic/env.py: target_metadata = Base.metadata

alembic revision --autogenerate -m "create users table"
alembic upgrade head
alembic downgrade -1
alembic history
```

---

## 8. Background Tasks

```python
from fastapi import BackgroundTasks
import smtplib

def send_welcome_email(email: str, name: str):
    """Runs after response is sent — non-blocking."""
    # Real email sending here
    print(f"Sending welcome email to {email}")

@app.post("/users", status_code=201)
def create_user(
    user: UserCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
):
    db_user = crud.create_user(db, user)
    # Add task — runs AFTER response is returned to client
    background_tasks.add_task(send_welcome_email, user.email, user.name)
    return db_user

# Celery for heavy tasks (background tasks are in-process — not scalable)
# tasks.py
from celery import Celery

celery_app = Celery("tasks", broker="redis://localhost:6379/0")

@celery_app.task
def process_large_file(file_path: str):
    # Heavy processing
    ...

@app.post("/process")
def trigger_processing(file_path: str):
    task = process_large_file.delay(file_path)
    return {"task_id": task.id, "status": "queued"}

@app.get("/tasks/{task_id}")
def get_task_status(task_id: str):
    from celery.result import AsyncResult
    result = AsyncResult(task_id)
    return {"status": result.status, "result": result.result}
```

---

## 9. Middleware

```python
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.middleware.gzip import GZipMiddleware
import time

app = FastAPI()

# CORS — must be added FIRST (outermost layer)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://myapp.com", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# GZip compression
app.add_middleware(GZipMiddleware, minimum_size=1000)

# Trusted hosts (prevent Host header attacks)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["myapp.com", "*.myapp.com"])

# Custom middleware
@app.middleware("http")
async def logging_middleware(request: Request, call_next):
    start_time = time.time()
    # Code before request
    response = await call_next(request)
    # Code after response
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    print(f"{request.method} {request.url} - {response.status_code} ({process_time:.3f}s)")
    return response

# Starlette BaseHTTPMiddleware (class-based)
from starlette.middleware.base import BaseHTTPMiddleware

class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, max_requests: int = 100):
        super().__init__(app)
        self.max_requests = max_requests
        self.request_counts = {}

    async def dispatch(self, request: Request, call_next):
        client_ip = request.client.host
        count = self.request_counts.get(client_ip, 0) + 1
        self.request_counts[client_ip] = count

        if count > self.max_requests:
            from fastapi.responses import JSONResponse
            return JSONResponse({"detail": "Rate limit exceeded"}, status_code=429)

        return await call_next(request)

app.add_middleware(RateLimitMiddleware, max_requests=100)
```

---

## 10. WebSockets

```python
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from typing import List

app = FastAPI()

# Connection manager for broadcasting
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def send_personal(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)

manager = ConnectionManager()

@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: int):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            await manager.broadcast(f"Client {client_id}: {data}")
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        await manager.broadcast(f"Client {client_id} disconnected")

# WebSocket with auth
@app.websocket("/ws/secure")
async def secure_ws(
    websocket: WebSocket,
    token: str = Query(...),  # Pass token as query param
):
    user = verify_token(token)
    if not user:
        await websocket.close(code=1008)  # Policy violation
        return
    await websocket.accept()
    ...
```

---

## 11. File Upload & Download

```python
from fastapi import UploadFile, File, Form
from fastapi.responses import FileResponse, StreamingResponse
import shutil
import os

# Single file upload
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    # file.filename, file.content_type, file.size
    contents = await file.read()         # Read entire file into memory
    # OR stream it:
    # while chunk := await file.read(1024 * 1024):  # 1MB chunks
    #     process(chunk)

    save_path = f"uploads/{file.filename}"
    with open(save_path, "wb") as f:
        f.write(contents)

    return {"filename": file.filename, "size": len(contents)}

# Multiple files + form data
@app.post("/upload/multi")
async def upload_multiple(
    files: list[UploadFile] = File(...),
    description: str = Form(...),     # Form field alongside file
):
    results = []
    for file in files:
        with open(f"uploads/{file.filename}", "wb") as f:
            shutil.copyfileobj(file.file, f)   # Stream to disk
        results.append(file.filename)
    return {"files": results, "description": description}

# File download
@app.get("/download/{filename}")
def download_file(filename: str):
    file_path = f"files/{filename}"
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(
        path=file_path,
        media_type="application/octet-stream",
        filename=filename,  # Content-Disposition header
    )

# Streaming large files
@app.get("/stream/{filename}")
def stream_file(filename: str):
    def generate():
        with open(f"files/{filename}", "rb") as f:
            while chunk := f.read(64 * 1024):  # 64KB chunks
                yield chunk

    return StreamingResponse(
        generate(),
        media_type="application/octet-stream",
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )
```

---

## 12. Testing

```python
# pip install pytest httpx pytest-asyncio

# test_users.py
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
import pytest

from main import app

client = TestClient(app)

# Basic test
def test_create_user():
    response = client.post("/users", json={
        "email": "test@example.com",
        "name": "Test User",
        "password": "SecurePass1",
    })
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@example.com"

# Test with auth
def test_protected_endpoint():
    # Get token first
    login_resp = client.post("/auth/token", data={
        "username": "user@example.com",
        "password": "password123",
    })
    token = login_resp.json()["access_token"]

    # Use token
    resp = client.get(
        "/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert resp.status_code == 200

# Override dependencies for testing
def override_get_db():
    db = TestSessionLocal()
    try:
        yield db
    finally:
        db.close()

def override_get_current_user():
    return User(id=1, email="test@test.com", name="Test")

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

# Fixtures
@pytest.fixture(scope="module")
def test_client():
    with TestClient(app) as client:
        yield client

@pytest.fixture(autouse=True)
def clean_db():
    # Setup
    Base.metadata.create_all(bind=engine)
    yield
    # Teardown
    Base.metadata.drop_all(bind=engine)

# Async tests
@pytest.mark.asyncio
async def test_async_endpoint():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/async-route")
    assert response.status_code == 200
```

---

## 13. Async Patterns

```python
import asyncio
import httpx
from fastapi import FastAPI

app = FastAPI()

# Async endpoint — frees event loop while waiting for I/O
@app.get("/async")
async def async_route():
    # Non-blocking — other requests can run while waiting
    await asyncio.sleep(1)
    return {"result": "done"}

# Sync endpoint — blocks event loop (runs in thread pool via anyio)
@app.get("/sync")
def sync_route():
    import time
    time.sleep(1)  # This blocks, but FastAPI runs it in threadpool
    return {"result": "done"}

# Parallel async calls
@app.get("/parallel")
async def parallel_requests():
    async with httpx.AsyncClient() as client:
        # Run both requests simultaneously
        results = await asyncio.gather(
            client.get("https://api1.example.com/data"),
            client.get("https://api2.example.com/data"),
        )
    return {"data1": results[0].json(), "data2": results[1].json()}

# IMPORTANT: Never use sync DB calls inside async endpoints
# BAD: db.query(User).all() — blocks event loop
# GOOD: await db.execute(select(User))  — use async SQLAlchemy
```

---

## 14. Error Handling

```python
from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

app = FastAPI()

# Raise HTTP exceptions
@app.get("/users/{id}")
def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(
            status_code=404,
            detail=f"User with id {id} not found",
            headers={"X-Error": "UserNotFound"},  # Optional headers
        )
    return user

# Custom exception class
class UserNotFoundError(Exception):
    def __init__(self, user_id: int):
        self.user_id = user_id

# Custom exception handler
@app.exception_handler(UserNotFoundError)
async def user_not_found_handler(request: Request, exc: UserNotFoundError):
    return JSONResponse(
        status_code=404,
        content={"error": "USER_NOT_FOUND", "user_id": exc.user_id}
    )

# Override default validation error format
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = []
    for error in exc.errors():
        errors.append({
            "field": " -> ".join(str(x) for x in error["loc"]),
            "message": error["msg"],
            "type": error["type"],
        })
    return JSONResponse(
        status_code=422,
        content={"detail": "Validation failed", "errors": errors}
    )

# Global HTTP exception handler
@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.detail, "status_code": exc.status_code}
    )
```

---

## 15. OpenAPI / Docs Customization

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="My Awesome API",
    description="""
## Welcome to My API

You can do the following things:
* **Create users**
* **Read items**
""",
    version="2.0.0",
    contact={"name": "Dev Team", "email": "dev@example.com"},
    license_info={"name": "MIT"},
)

class Item(BaseModel):
    name: str = Field(..., example="Widget A", description="The item name")
    price: float = Field(..., example=9.99, gt=0)

    model_config = {
        "json_schema_extra": {
            "examples": [{
                "name": "Widget A",
                "price": 9.99,
            }]
        }
    }

@app.post(
    "/items",
    response_model=ItemResponse,
    summary="Create an item",
    description="Create a new item with name and price",
    tags=["items"],
    responses={
        201: {"description": "Item created"},
        400: {"description": "Invalid input"},
    },
    deprecated=False,           # Mark as deprecated in docs
    include_in_schema=True,     # Set False to hide from docs
)
def create_item(item: Item):
    ...

# Hide docs in production
if settings.ENVIRONMENT == "production":
    app = FastAPI(docs_url=None, redoc_url=None)
```

---

## 16. Performance & Production

```python
# Lifespan events (startup/shutdown) — replaces @app.on_event (deprecated)
from contextlib import asynccontextmanager
from fastapi import FastAPI
import redis.asyncio as aioredis

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: create DB tables, open connections
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    app.state.redis = await aioredis.from_url("redis://localhost")
    print("App started")

    yield  # App runs here

    # Shutdown: close connections
    await app.state.redis.close()
    await engine.dispose()
    print("App shutting down")

app = FastAPI(lifespan=lifespan)

# Redis caching with dependency
async def get_redis(request: Request) -> aioredis.Redis:
    return request.app.state.redis

@app.get("/users/{id}")
async def get_user_cached(
    id: int,
    redis: aioredis.Redis = Depends(get_redis),
    db: AsyncSession = Depends(get_async_db),
):
    # Check cache first
    cached = await redis.get(f"user:{id}")
    if cached:
        return json.loads(cached)

    # DB fallback
    user = await crud.get_user(db, id)
    if not user:
        raise HTTPException(404, "User not found")

    # Cache for 5 minutes
    await redis.setex(f"user:{id}", 300, json.dumps(user.dict()))
    return user
```

```python
# Settings with pydantic-settings
# pip install pydantic-settings

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    REDIS_URL: str = "redis://localhost:6379"
    ENVIRONMENT: str = "development"
    DEBUG: bool = False

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}

settings = Settings()
```

---

## 17. Common Interview Q&A

**Q: How does FastAPI's dependency injection work?**
> `Depends()` creates a directed acyclic graph (DAG) of dependencies. FastAPI resolves them automatically, calling each function and injecting results. Dependencies with `yield` act as context managers — code before `yield` is setup, after is cleanup. Sub-dependencies are cached per request by default.

**Q: Sync vs async endpoints — which to use?**
> Use `async def` when doing I/O (DB queries with async driver, HTTP calls with httpx/aiohttp). Use `def` for CPU-bound work (FastAPI runs sync endpoints in a thread pool via anyio so they don't block). Mixing async DB calls in sync endpoints (or sync calls in async) causes problems.

**Q: How does Pydantic validation work?**
> When a request arrives, FastAPI parses the JSON body and passes it to Pydantic. Pydantic validates types, runs validators, and raises `RequestValidationError` (HTTP 422) if invalid. The validated model is then injected into your function.

**Q: Pydantic v1 vs v2 differences?**
> v2 is 5-50x faster (Rust core). Key changes: `from_attributes=True` replaces `orm_mode=True`, `@field_validator` replaces `@validator`, `@model_validator` replaces `@root_validator`, `model_config` dict replaces `class Config`.

**Q: How to handle N+1 query problem?**
> Use SQLAlchemy eager loading: `db.query(User).options(joinedload(User.posts)).all()` or `selectinload` for async. Avoid lazy loading in API endpoints.

**Q: How does FastAPI compare to Django REST Framework?**
> FastAPI: faster (Starlette + Pydantic), async-first, auto OpenAPI docs, type hints everywhere, no ORM included. DRF: more batteries-included (serializers, viewsets, auth), larger ecosystem, synchronous by default.

**Q: How to deploy FastAPI in production?**
> `uvicorn main:app --workers 4` (multiple processes). With Docker + nginx as reverse proxy. Use gunicorn with uvicorn workers: `gunicorn -k uvicorn.workers.UvicornWorker main:app`. On AWS: ECS/Fargate, App Runner, or Lambda (with Mangum adapter).

**Q: What is the `response_model` parameter for?**
> It does three things: (1) filters output to only include response model fields (removes sensitive data), (2) validates the output (raises error if response doesn't match), (3) generates the OpenAPI schema for the response.


---

<!-- Merged unique sections from v2 -->

## Lifespan Events (Startup / Shutdown)

```python
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("Starting up...")
    await db.connect()
    yield
    # Shutdown
    print("Shutting down...")
    await db.disconnect()

app = FastAPI(lifespan=lifespan)
```

---

## Pydantic V2 Key Features

```python
from pydantic import BaseModel, model_validator, field_validator, ConfigDict

class User(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, frozen=True)

    name: str
    age: int

    @field_validator('age')
    @classmethod
    def age_must_be_positive(cls, v):
        if v < 0:
            raise ValueError('Age must be positive')
        return v

    @model_validator(mode='after')
    def check_name_length(self):
        if len(self.name) < 2:
            raise ValueError('Name too short')
        return self

# Serialization
user = User(name="Alice", age=30)
user.model_dump()           # dict
user.model_dump_json()      # JSON string
User.model_validate({"name": "Bob", "age": 25})  # from dict
```

---
