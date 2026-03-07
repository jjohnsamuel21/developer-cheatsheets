# httpx + HMAC Signing (Python) — Webhook Delivery Cheatsheet

---

## 1. What is httpx?

**httpx** is a modern Python HTTP client that supports both **sync and async** APIs, HTTP/1.1 and HTTP/2, connection pooling, timeouts, redirects, and more. It's the recommended replacement for `requests` in async codebases.

```bash
pip install httpx
pip install httpx[http2]   # optional: HTTP/2 support
```

---

## 2. Async Client — Core API

### Basic requests
```python
import httpx

async with httpx.AsyncClient() as client:
    # GET
    r = await client.get('https://api.example.com/users')

    # POST with JSON
    r = await client.post('https://api.example.com/users', json={"name": "Alice"})

    # POST with raw bytes (webhook delivery)
    body = json.dumps(payload).encode('utf-8')
    r = await client.post(url, content=body, headers={"Content-Type": "application/json"})

    # PUT / PATCH / DELETE
    r = await client.put(url, json=data)
    r = await client.patch(url, json={"field": "value"})
    r = await client.delete(url)

    # With headers
    r = await client.get(url, headers={"Authorization": "Bearer token"})

    # With query params
    r = await client.get(url, params={"page": 1, "limit": 10})
    # → GET /url?page=1&limit=10
```

### Request body options
```python
# JSON — sets Content-Type: application/json automatically
r = await client.post(url, json={"key": "value"})

# Raw bytes — use content= for pre-encoded data (e.g., webhook bodies)
body = json.dumps(payload).encode('utf-8')
r = await client.post(url, content=body, headers={"Content-Type": "application/json"})

# Form data (URL-encoded)
r = await client.post(url, data={"username": "alice", "password": "secret"})

# Multipart form
r = await client.post(url, files={"file": open("report.pdf", "rb")})

# Stream a large body
async def body_generator():
    yield b"chunk 1"
    yield b"chunk 2"
r = await client.post(url, content=body_generator())
```

---

## 3. Response Object — Complete Reference

```python
r = await client.get(url)

# Status
r.status_code          # 200, 404, 429, 500, etc.
r.is_success           # True if 2xx (200-299)
r.is_redirect          # True if 3xx
r.is_client_error      # True if 4xx
r.is_server_error      # True if 5xx
r.is_error             # True if 4xx or 5xx

# Body
r.text                 # response body as string
r.content              # response body as bytes
r.json()               # parse JSON body → dict/list
await r.aread()        # async read (for streaming responses)

# Headers
r.headers              # dict-like, case-insensitive
r.headers["content-type"]
r.headers.get("X-Rate-Limit-Remaining")

# Request info
r.url                  # final URL (after redirects)
r.request              # the original Request object
r.elapsed              # timedelta of total request time
r.encoding             # detected encoding

# HTTP version
r.http_version         # "HTTP/1.1" or "HTTP/2"
```

---

## 4. Timeouts

```python
# Single timeout (applied to each phase — connect, read, write)
async with httpx.AsyncClient(timeout=10.0) as client:
    r = await client.post(url, content=body)

# Fine-grained timeout
timeout = httpx.Timeout(
    connect=5.0,    # time to establish connection
    read=30.0,      # time to read response body
    write=10.0,     # time to send request body
    pool=5.0        # time to acquire connection from pool
)
async with httpx.AsyncClient(timeout=timeout) as client:
    r = await client.post(url, content=body)

# Per-request timeout (overrides client default)
r = await client.post(url, timeout=5.0)
r = await client.post(url, timeout=None)  # no timeout (not recommended)

# Disable timeout entirely (dangerous for webhooks — always set a timeout)
async with httpx.AsyncClient(timeout=None) as client:
    ...
```

---

## 5. Connection Pooling — Reuse for Webhook Delivery

Creating a new `AsyncClient` for every webhook is wasteful. Reuse a client across deliveries.

```python
import httpx

# Module-level client (reused across all deliveries)
_client: httpx.AsyncClient | None = None

async def get_client() -> httpx.AsyncClient:
    global _client
    if _client is None or _client.is_closed:
        _client = httpx.AsyncClient(
            timeout=httpx.Timeout(connect=5.0, read=15.0),
            limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
            follow_redirects=True,
        )
    return _client

async def deliver(url, body, headers):
    client = await get_client()
    r = await client.post(url, content=body, headers=headers)
    return r

# FastAPI lifespan pattern
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app):
    global _client
    _client = httpx.AsyncClient(timeout=10.0)
    yield
    await _client.aclose()
```

---

## 6. Exception Handling

```python
import httpx

async def safe_post(url, body, headers):
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            r = await client.post(url, content=body, headers=headers)
            r.raise_for_status()   # raises HTTPStatusError for 4xx/5xx
            return r.status_code, "success"
    except httpx.TimeoutException as e:
        # Covers ConnectTimeout, ReadTimeout, WriteTimeout, PoolTimeout
        return None, f"timeout: {e}"
    except httpx.ConnectError as e:
        # DNS failure, refused connection, etc.
        return None, f"connection_error: {e}"
    except httpx.HTTPStatusError as e:
        # 4xx or 5xx response (after raise_for_status)
        return e.response.status_code, f"http_error: {e.response.status_code}"
    except httpx.RequestError as e:
        # Catch-all for all request errors (parent of Timeout, ConnectError, etc.)
        return None, f"request_error: {e}"

# Exception hierarchy:
# httpx.HTTPError
#   ├── httpx.RequestError          ← network-level errors
#   │   ├── httpx.TimeoutException
#   │   │   ├── ConnectTimeout
#   │   │   ├── ReadTimeout
#   │   │   ├── WriteTimeout
#   │   │   └── PoolTimeout
#   │   ├── httpx.ConnectError
#   │   ├── httpx.ReadError
#   │   └── ...
#   └── httpx.HTTPStatusError       ← bad HTTP response status
```

---

## 7. HMAC-SHA256 Signing

HMAC (Hash-based Message Authentication Code) proves both the **authenticity** (who signed it) and **integrity** (wasn't tampered with) of a message.

### The algorithm
```
HMAC-SHA256(secret_key, message) → 256-bit digest
```
- The digest changes completely if either `secret_key` or `message` changes
- Only someone with `secret_key` can produce the correct digest
- Deterministic — same inputs always produce same output

### Python implementation
```python
import hmac
import hashlib
import json

def sign_payload(secret: str, payload: bytes) -> str:
    """
    Compute HMAC-SHA256 signature.
    secret:  the endpoint's shared secret (str)
    payload: the exact bytes that will be sent in the request body
    returns: hex-encoded digest (64 hex characters)
    """
    return hmac.new(
        key=secret.encode('utf-8'),    # key must be bytes
        msg=payload,                   # message must be bytes
        digestmod=hashlib.sha256
    ).hexdigest()                      # hex string, e.g. 'a3f9...'

# Usage
payload_dict = {"event_type": "user.created", "data": {"id": "abc"}}
body_bytes = json.dumps(payload_dict, separators=(',', ':')).encode('utf-8')
# Use separators to get compact JSON — whitespace changes the signature!

signature = sign_payload("my-secret-key", body_bytes)

headers = {
    "Content-Type": "application/json",
    "X-Signature": signature,
    "X-Timestamp": str(int(time.time())),   # optional — used for replay prevention
}

r = await client.post(endpoint_url, content=body_bytes, headers=headers)
```

### Verification (receiver side)
```python
def verify_signature(secret: str, payload: bytes, received_sig: str) -> bool:
    """
    Verify an incoming webhook signature.
    NEVER use == to compare — use hmac.compare_digest to prevent timing attacks.
    """
    expected = hmac.new(
        key=secret.encode('utf-8'),
        msg=payload,
        digestmod=hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(expected, received_sig)

# FastAPI webhook receiver endpoint
from fastapi import FastAPI, Request, HTTPException

@app.post("/webhook")
async def receive_webhook(request: Request):
    body = await request.body()   # raw bytes — read BEFORE parsing JSON
    received_sig = request.headers.get("X-Signature", "")

    if not verify_signature(WEBHOOK_SECRET, body, received_sig):
        raise HTTPException(status_code=401, detail="Invalid signature")

    data = json.loads(body)
    # process event...
    return {"status": "ok"}
```

---

## 8. Why `hmac.compare_digest` — Timing Attack Prevention

```python
# WRONG — vulnerable to timing attack
if expected == received:     # short-circuits on first different byte
    ...                      # attacker can measure response time to guess signature

# CORRECT — constant time comparison
import hmac
if hmac.compare_digest(expected, received):  # always compares all bytes
    ...

# Equivalent in Python
import secrets
if secrets.compare_digest(expected, received):  # also constant time
    ...
```

A **timing attack** lets an attacker guess the correct signature one byte at a time by measuring how long the comparison takes. `compare_digest` always takes the same time regardless of where the strings differ.

---

## 9. HMAC with Timestamp (Replay Prevention)

```python
import time

def sign_with_timestamp(secret: str, body: bytes, timestamp: int) -> str:
    """Sign the body + timestamp to prevent replay attacks."""
    message = f"{timestamp}.".encode() + body
    return hmac.new(secret.encode(), message, hashlib.sha256).hexdigest()

# Sender
timestamp = int(time.time())
sig = sign_with_timestamp(secret, body, timestamp)
headers = {
    "X-Signature": sig,
    "X-Timestamp": str(timestamp),
}

# Receiver — verify signature AND freshness
def verify_with_timestamp(secret, body, received_sig, received_ts, tolerance=300):
    """Reject requests older than `tolerance` seconds (default 5 minutes)."""
    now = int(time.time())
    if abs(now - int(received_ts)) > tolerance:
        return False   # replay attack or clock skew
    expected = sign_with_timestamp(secret, body, int(received_ts))
    return hmac.compare_digest(expected, received_sig)
```

---

## 10. Webhook Delivery Engine — Full Implementation

```python
import asyncio, hashlib, hmac, json, sqlite3, time
from uuid import uuid4
import httpx

# Database setup
DB = sqlite3.connect('webhooks.db', check_same_thread=False)
DB.executescript('''
    CREATE TABLE IF NOT EXISTS endpoints (
        id TEXT PRIMARY KEY,
        url TEXT NOT NULL,
        secret TEXT NOT NULL,
        event_types TEXT NOT NULL,  -- JSON array
        created_at REAL
    );
    CREATE TABLE IF NOT EXISTS delivery_log (
        id TEXT PRIMARY KEY,
        endpoint_id TEXT NOT NULL,
        event_type TEXT,
        attempt INTEGER DEFAULT 0,
        status TEXT,          -- delivering | success | failed | permanently_failed
        http_code INTEGER,
        error TEXT,
        attempted_at REAL
    );
''')

DELAYS = [10, 30, 120, 600]   # exponential backoff seconds

def sign_payload(secret: str, body: bytes) -> str:
    return hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()

def register_endpoint(url: str, secret: str, event_types: list) -> str:
    eid = str(uuid4())
    DB.execute(
        'INSERT INTO endpoints VALUES (?,?,?,?,?)',
        (eid, url, secret, json.dumps(event_types), time.time())
    )
    DB.commit()
    return eid

async def _deliver_once(endpoint: dict, body: bytes) -> tuple[str, int | None, str | None]:
    """Single delivery attempt. Returns (status, http_code, error)."""
    sig = sign_payload(endpoint['secret'], body)
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            r = await client.post(
                endpoint['url'],
                content=body,
                headers={
                    "Content-Type": "application/json",
                    "X-Signature": sig,
                }
            )
            return ("success" if r.is_success else "failed", r.status_code, None)
    except httpx.TimeoutException:
        return ("failed", None, "timeout")
    except httpx.ConnectError as e:
        return ("failed", None, f"connection_error: {e}")
    except Exception as e:
        return ("failed", None, str(e))

async def _deliver_with_retry(endpoint: dict, body: bytes, event_type: str):
    """Deliver with exponential backoff. Each endpoint runs independently."""
    for attempt in range(len(DELAYS) + 1):
        status, http_code, error = await _deliver_once(endpoint, body)

        final_status = status if attempt < len(DELAYS) or status == "success" else "permanently_failed"
        DB.execute(
            'INSERT INTO delivery_log VALUES (?,?,?,?,?,?,?,?)',
            (str(uuid4()), endpoint['id'], event_type, attempt, final_status, http_code, error, time.time())
        )
        DB.commit()

        if status == "success":
            return

        if attempt < len(DELAYS):
            await asyncio.sleep(DELAYS[attempt])
        else:
            # All retries exhausted
            return

async def publish_event(event_type: str, payload: dict):
    """Fan out event to all matching endpoints. Failures are isolated per endpoint."""
    body = json.dumps({"event_type": event_type, "payload": payload}).encode('utf-8')
    rows = DB.execute('SELECT * FROM endpoints').fetchall()
    endpoints = [
        {"id": r[0], "url": r[1], "secret": r[2], "event_types": json.loads(r[3])}
        for r in rows
    ]
    targets = [ep for ep in endpoints if event_type in ep["event_types"]]

    # Run all deliveries concurrently — one failure doesn't affect others
    await asyncio.gather(
        *[_deliver_with_retry(ep, body, event_type) for ep in targets],
        return_exceptions=True
    )

def delivery_log(endpoint_id: str) -> list:
    rows = DB.execute(
        'SELECT * FROM delivery_log WHERE endpoint_id=? ORDER BY attempted_at DESC LIMIT 50',
        (endpoint_id,)
    ).fetchall()
    return [
        {"id": r[0], "endpoint_id": r[1], "event_type": r[2], "attempt": r[3],
         "status": r[4], "http_code": r[5], "error": r[6], "attempted_at": r[7]}
        for r in rows
    ]
```

---

## 11. aiosqlite vs sqlite3

```python
# sqlite3 (sync — use when wrapping in thread or running sync code)
import sqlite3
db = sqlite3.connect('file.db', check_same_thread=False)
db.row_factory = sqlite3.Row   # makes rows dict-like

cursor = db.execute('SELECT * FROM table WHERE id=?', (id,))
rows = cursor.fetchall()
row = cursor.fetchone()
db.execute('INSERT INTO table VALUES (?,?)', (v1, v2))
db.commit()

# aiosqlite (async wrapper around sqlite3)
import aiosqlite

async with aiosqlite.connect('file.db') as db:
    db.row_factory = aiosqlite.Row
    async with db.execute('SELECT * FROM table WHERE id=?', (id,)) as cursor:
        rows = await cursor.fetchall()
    await db.execute('INSERT INTO table VALUES (?,?)', (v1, v2))
    await db.commit()

# Module-level async connection
db = await aiosqlite.connect('file.db')
await db.execute('...')
await db.commit()
await db.close()
```

---

## 12. Common Interview Questions

**Q: Why use `content=body_bytes` instead of `json=payload_dict` in httpx for webhooks?**
A: Because the HMAC signature is computed over the **exact bytes** being sent. If you pass `json=dict`, httpx serializes it internally — but your signature was computed over a different serialization (different key order, whitespace). Using `content=body_bytes` means you control the exact bytes, sign them, then send the same bytes. Both the signature and body will match.

**Q: What is the difference between `hmac.new()` and `hashlib.sha256()`?**
A: `hashlib.sha256(data).hexdigest()` is a plain hash — it only verifies integrity (data wasn't changed), but anyone can compute it without a secret. `hmac.new(secret, data, sha256).hexdigest()` is a keyed hash — only someone who knows the `secret` can produce the correct value. Always use HMAC for webhook signing.

**Q: What is a timing attack and why does `compare_digest` prevent it?**
A: A naive string comparison (`==`) short-circuits on the first unequal character — an attacker can measure response time to determine how many leading characters of their guess are correct, then brute-force the signature one byte at a time. `hmac.compare_digest` always iterates all bytes regardless of where they differ, making the comparison time constant and the attack ineffective.

**Q: How do exponential backoff retry delays work and why not just retry immediately?**
A: Immediate retries overwhelm a struggling endpoint — if it's down due to overload, hammering it makes recovery impossible. Exponential backoff (10s → 30s → 2m → 10m) gives the service time to recover. The delays grow geometrically so short transient errors are retried quickly, while persistent failures back off progressively. A `permanently_failed` state after exhaustion prevents infinite retries.

**Q: How does `asyncio.gather(return_exceptions=True)` ensure all endpoints receive delivery attempts?**
A: Without `return_exceptions=True`, the first exception raised by any delivery coroutine would propagate immediately and cancel all other coroutines. With it, exceptions become return values — all coroutines run to completion regardless of others failing. This is essential for fan-out: if endpoint A is down, endpoints B through J must still receive the event.

**Q: Why is `check_same_thread=False` needed for sqlite3 in async code?**
A: SQLite's Python driver throws an error by default if you use the same connection from multiple threads. In async code with `asyncio`, even though it's single-threaded, the connection may appear to be used across different "contexts." Setting `check_same_thread=False` disables this check. However, you must still ensure you don't make concurrent writes — use a lock or switch to `aiosqlite` which handles this properly.
