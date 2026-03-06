# FastAPI Python — Interview Prep Cheatsheet

---

## 1. What is FastAPI?

FastAPI is a **modern, high-performance web framework** for building APIs with Python 3.7+ based on standard Python type hints. It is built on top of **Starlette** (for the web parts) and **Pydantic** (for data validation).

**Key Features:**
- Automatic OpenAPI & Swagger UI docs (`/docs`, `/redoc`)
- Data validation via Pydantic
- Async support (ASGI-based, runs on Uvicorn/Hypercorn)
- Dependency injection system
- OAuth2, JWT, API key auth support

---

## 2. Installation & Quickstart

```bash
pip install fastapi uvicorn[standard]
uvicorn main:app --reload
```

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}
```

---

## 3. Path Parameters & Query Parameters

```python
@app.get("/users/{user_id}")
def get_user(user_id: int):  # Path param - required, type-validated
    return {"user_id": user_id}

@app.get("/search")
def search(q: str, skip: int = 0, limit: int = 10):  # Query params
    return {"q": q, "skip": skip, "limit": limit}

# Optional query param
from typing import Optional
@app.get("/items/{item_id}")
def get_item(item_id: int, q: Optional[str] = None):
    ...
```

---

## 4. Request Body with Pydantic

```python
from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime

class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float = Field(..., gt=0, description="Price must be positive")
    tax: Optional[float] = None
    tags: List[str] = []

    @validator('name')
    def name_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError('Name must not be empty')
        return v

@app.post("/items/")
def create_item(item: Item):
    item_dict = item.dict()
    if item.tax:
        item_dict["price_with_tax"] = item.price + item.tax
    return item_dict
```

---

## 5. Response Models & Status Codes

```python
from fastapi import status
from pydantic import BaseModel

class UserOut(BaseModel):
    id: int
    username: str
    email: str
    # password NOT included - response model filters it

class UserIn(UserOut):
    password: str

@app.post("/users/", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(user: UserIn):
    return user  # password is stripped from response automatically

# Multiple response types
from typing import Union
@app.get("/items/{id}", response_model=Union[Item, dict])
def get_item(id: int):
    ...
```

---

## 6. HTTP Methods & REST Patterns

```python
@app.get("/items/")          # Read list
@app.get("/items/{id}")      # Read single
@app.post("/items/")         # Create
@app.put("/items/{id}")      # Full update
@app.patch("/items/{id}")    # Partial update
@app.delete("/items/{id}")   # Delete
```

---

## 7. Dependency Injection

FastAPI's DI system is one of its most powerful features.

```python
from fastapi import Depends, HTTPException

# Simple dependency
def get_db():
    db = SessionLocal()
    try:
        yield db  # yield makes it a context manager
    finally:
        db.close()

@app.get("/users/")
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()

# Chained dependencies
def get_current_user(token: str = Depends(oauth2_scheme), db = Depends(get_db)):
    user = verify_token(token, db)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return user

def get_active_user(current_user = Depends(get_current_user)):
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user

@app.get("/me")
def read_me(user = Depends(get_active_user)):
    return user

# Class-based dependency
class QueryParams:
    def __init__(self, q: str = None, skip: int = 0, limit: int = 100):
        self.q = q
        self.skip = skip
        self.limit = limit

@app.get("/items/")
def list_items(params: QueryParams = Depends()):
    return params
```

---

## 8. Headers, Cookies & Form Data

```python
from fastapi import Header, Cookie, Form, File, UploadFile

@app.get("/items/")
def read_items(user_agent: Optional[str] = Header(None)):
    return {"User-Agent": user_agent}

@app.get("/me")
def read_me(session_id: Optional[str] = Cookie(None)):
    return {"session_id": session_id}

@app.post("/login/")
def login(username: str = Form(...), password: str = Form(...)):
    return {"username": username}

@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    contents = await file.read()
    return {"filename": file.filename, "size": len(contents)}
```

---

## 9. Error Handling

```python
from fastapi import HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.requests import Request

# Standard HTTP exception
@app.get("/items/{id}")
def get_item(id: int):
    item = db.get(id)
    if not item:
        raise HTTPException(
            status_code=404,
            detail=f"Item {id} not found",
            headers={"X-Error": "item-not-found"}
        )
    return item

# Custom exception class
class UnicornException(Exception):
    def __init__(self, name: str):
        self.name = name

@app.exception_handler(UnicornException)
async def unicorn_exception_handler(request: Request, exc: UnicornException):
    return JSONResponse(status_code=418, content={"message": f"Oops! {exc.name}"})

# Override validation error handler
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    return JSONResponse(status_code=422, content={"detail": exc.errors()})
```

---

## 10. Async & Background Tasks

```python
import asyncio
from fastapi import BackgroundTasks

# Async endpoint
@app.get("/async-items/")
async def read_async_items():
    await asyncio.sleep(1)  # non-blocking
    return {"items": []}

# Background tasks (fire and forget)
def send_email(email: str, message: str):
    # runs after response is sent
    print(f"Sending email to {email}: {message}")

@app.post("/notify/")
async def notify_user(
    email: str,
    background_tasks: BackgroundTasks
):
    background_tasks.add_task(send_email, email, "You have a notification")
    return {"message": "Notification will be sent"}
```

---

## 11. Middleware

```python
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
import time

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# GZip compression
app.add_middleware(GZipMiddleware, minimum_size=1000)

# Custom middleware
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

class TimingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start = time.time()
        response = await call_next(request)
        duration = time.time() - start
        response.headers["X-Process-Time"] = str(duration)
        return response

app.add_middleware(TimingMiddleware)
```

---

## 12. Routers & App Structure

```python
# routers/users.py
from fastapi import APIRouter

router = APIRouter(
    prefix="/users",
    tags=["users"],
    dependencies=[Depends(get_api_key)],
    responses={404: {"description": "Not found"}},
)

@router.get("/")
def list_users(): ...

@router.get("/{id}")
def get_user(id: int): ...

# main.py
from routers import users, items, auth

app = FastAPI()
app.include_router(users.router)
app.include_router(items.router, prefix="/api/v1")
app.include_router(auth.router, tags=["authentication"])
```

---

## 13. Authentication — OAuth2 + JWT

```python
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from datetime import datetime, timedelta

SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def create_access_token(data: dict):
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode = data.copy()
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if username is None:
            raise credentials_exception
        return username
    except JWTError:
        raise HTTPException(status_code=401, detail="Could not validate credentials")

@app.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect credentials")
    token = create_access_token(data={"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}

@app.get("/protected")
async def protected_route(token: str = Depends(oauth2_scheme)):
    username = verify_token(token)
    return {"user": username}
```

---

## 14. Database Integration (SQLAlchemy + Async)

```python
# SQLAlchemy Sync
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "postgresql://user:pass@localhost/db"
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Async with SQLAlchemy 1.4+
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession

async_engine = create_async_engine("postgresql+asyncpg://user:pass@localhost/db")
AsyncSessionLocal = sessionmaker(async_engine, class_=AsyncSession)

async def get_async_db():
    async with AsyncSessionLocal() as session:
        yield session
```

---

## 15. WebSockets

```python
from fastapi import WebSocket, WebSocketDisconnect
from typing import List

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, ws: WebSocket):
        await ws.accept()
        self.active_connections.append(ws)

    def disconnect(self, ws: WebSocket):
        self.active_connections.remove(ws)

    async def broadcast(self, message: str):
        for conn in self.active_connections:
            await conn.send_text(message)

manager = ConnectionManager()

@app.websocket("/ws/{client_id}")
async def websocket_endpoint(ws: WebSocket, client_id: int):
    await manager.connect(ws)
    try:
        while True:
            data = await ws.receive_text()
            await manager.broadcast(f"Client #{client_id}: {data}")
    except WebSocketDisconnect:
        manager.disconnect(ws)
```

---

## 16. Lifespan Events (Startup / Shutdown)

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

## 17. Testing

```python
from fastapi.testclient import TestClient
import pytest

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Hello": "World"}

def test_create_item():
    response = client.post("/items/", json={"name": "Test", "price": 9.99})
    assert response.status_code == 201
    assert response.json()["name"] == "Test"

# Async testing
import pytest_asyncio
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_async():
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/")
        assert response.status_code == 200
```

---

## 18. Pydantic V2 Key Features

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

## 19. Performance & Production Tips

| Tip | Details |
|-----|---------|
| Use `async def` | For I/O-bound operations (DB, HTTP calls) |
| Use `def` (sync) | For CPU-bound tasks — FastAPI runs in thread pool |
| Uvicorn workers | `uvicorn main:app --workers 4` |
| Gunicorn + Uvicorn | `gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker` |
| Connection pooling | Use async DB drivers (asyncpg, motor) |
| Cache responses | Redis + `fastapi-cache2` |
| Rate limiting | `slowapi` library |
| HTTPS | Nginx reverse proxy or Caddy |

---

## 20. Common Interview Questions

**Q: What is the difference between `def` and `async def` in FastAPI?**
A: `async def` is for async/non-blocking I/O. `def` (sync) functions are run in a thread pool automatically by FastAPI so they don't block the event loop.

**Q: How does FastAPI handle request validation?**
A: Via Pydantic models. Type annotations on path/query params and request body are validated automatically; invalid requests return HTTP 422.

**Q: What is dependency injection used for?**
A: Database sessions, auth, shared configuration, logging — anything reusable across endpoints.

**Q: How do you handle file uploads?**
A: Using `UploadFile` and `File` from `fastapi`. Supports multipart/form-data.

**Q: How do you version an API in FastAPI?**
A: Using API routers with prefixes: `app.include_router(router, prefix="/api/v1")` or running multiple app instances.

**Q: What is the difference between `HTTPException` and a custom exception handler?**
A: `HTTPException` is for standard HTTP errors. Custom exception handlers catch application-specific exceptions and return custom JSON responses.
