# Backend Engineering Cheatsheets — Index

A focused collection of tool-specific reference sheets covering all three backend exercises. Each file covers one tool or domain in full depth: installation, full API, patterns, and interview questions.

---

## Files in This Collection

| # | File | Covers | Exercise |
|---|------|--------|----------|
| 01 | `01_redis_streams_cheatsheet.md` | Redis Stream commands (XADD, XREADGROUP, XACK, XAUTOCLAIM, XPENDING, etc.), consumer group mechanics, crash recovery patterns | Ex 1 |
| 02 | `02_redis_py_cheatsheet.md` | redis-py Python client — connection, streams, hashes, pipelines, transactions, sorted sets, pub/sub, Lua scripting | Ex 1, 2 |
| 03 | `03_ioredis_nodejs_cheatsheet.md` | ioredis Node.js client — connection, streams, hashes, pipelines, transactions, sorted sets, flat-field parsing gotcha | Ex 1, 2 |
| 04 | `04_asyncio_python_cheatsheet.md` | asyncio — gather, create_task, sleep, Lock, Semaphore, wait_for, Queue, Event, run_in_executor, TaskGroup | Ex 1, 2, 3 |
| 05 | `05_fastapi_middleware_cheatsheet.md` | FastAPI middleware (function + class-based), Request/Response objects, rate limiter implementation, Depends, lifespan, exception handlers | Ex 2 |
| 06 | `06_express_middleware_cheatsheet.md` | Express middleware, req/res objects, rate limiter implementation, async-mutex, pluggable store pattern, error handling | Ex 2 |
| 07 | `07_httpx_hmac_python_cheatsheet.md` | httpx async client, HMAC-SHA256 signing and verification, timing attack prevention, aiosqlite, full webhook delivery engine (Python) | Ex 3 |
| 08 | `08_fetch_crypto_sqlite_nodejs_cheatsheet.md` | node-fetch, AbortController, crypto module (HMAC, randomUUID, timingSafeEqual), better-sqlite3, full webhook delivery engine (Node.js) | Ex 3 |

---

## Exercise → Tool Map

### Exercise 1 — Async Job Queue with Redis Streams
- **Core broker**: `01_redis_streams_cheatsheet.md`
- **Python client**: `02_redis_py_cheatsheet.md`
- **Node.js client**: `03_ioredis_nodejs_cheatsheet.md`
- **Async runtime**: `04_asyncio_python_cheatsheet.md`

### Exercise 2 — API Rate Limiter Middleware
- **Python HTTP layer**: `05_fastapi_middleware_cheatsheet.md`
- **Node.js HTTP layer**: `06_express_middleware_cheatsheet.md`
- **Redis sorted sets (Python)**: `02_redis_py_cheatsheet.md` → section 9
- **Redis sorted sets (Node.js)**: `03_ioredis_nodejs_cheatsheet.md` → section 8
- **Locking (Python)**: `04_asyncio_python_cheatsheet.md` → section 8
- **Locking (Node.js)**: `06_express_middleware_cheatsheet.md` → section 10

### Exercise 3 — Webhook Delivery Engine
- **Python delivery**: `07_httpx_hmac_python_cheatsheet.md`
- **Node.js delivery**: `08_fetch_crypto_sqlite_nodejs_cheatsheet.md`
- **Fan-out concurrency (Python)**: `04_asyncio_python_cheatsheet.md` → section 5
- **Fan-out concurrency (Node.js)**: `08_fetch_crypto_sqlite_nodejs_cheatsheet.md` → section 12

---

## Key Concepts Cross-Reference

| Concept | Python | Node.js | Cheatsheet |
|---------|--------|---------|------------|
| Redis client | `redis-py` | `ioredis` | 02, 03 |
| Stream append | `r.xadd(stream, {k:v})` | `r.xadd(stream,'*','k','v')` | 01, 02, 03 |
| Stream read (group) | `r.xreadgroup('grp','c',{s:'>'})` | `r.xreadgroup('GROUP','g','c',...,s,'>')` | 02, 03 |
| Acknowledge | `r.xack(stream, group, id)` | `r.xack(stream, group, id)` | 02, 03 |
| Crash recovery | `r.xautoclaim(s,g,c,30000,'0-0')` | `r.xautoclaim(s,g,c,30000,'0-0','COUNT',10)` | 02, 03 |
| Hash state | `r.hset(key, mapping={...})` | `r.hset(key, 'f','v','f2','v2')` | 02, 03 |
| Pipeline | `pipe = r.pipeline(); await pipe.execute()` | `pipe = r.pipeline(); await pipe.exec()` | 02, 03 |
| Sliding window | `deque` + `asyncio.Lock` | `Map` + `Mutex` | 04, 05, 06 |
| Middleware | `@app.middleware('http')` | `app.use(async (req,res,next)=>{})` | 05, 06 |
| Run concurrently | `asyncio.gather(*coros, return_exceptions=True)` | `Promise.allSettled(promises)` | 04, 08 |
| HMAC sign | `hmac.new(key,msg,sha256).hexdigest()` | `crypto.createHmac('sha256',k).update(m).digest('hex')` | 07, 08 |
| Constant-time compare | `hmac.compare_digest(a,b)` | `crypto.timingSafeEqual(bufA,bufB)` | 07, 08 |
| HTTP POST async | `httpx.AsyncClient().post(url,content=body)` | `fetch(url,{method:'POST',body})` | 07, 08 |
| SQLite open | `aiosqlite.connect('file.db')` | `new Database('file.db')` | 07, 08 |
| SQLite insert | `await db.execute('INSERT ...',(v,))` | `db.prepare('INSERT ...').run(v)` | 07, 08 |
| SQLite query many | `cursor.fetchall()` | `stmt.all(params)` | 07, 08 |
| Unique ID | `str(uuid4())` | `randomUUID()` | 02, 08 |
| Non-blocking wait | `await asyncio.sleep(s)` | `await new Promise(r=>setTimeout(r,ms))` | 04, 08 |
| Mutex | `asyncio.Lock()` + `async with` | `new Mutex()` + `runExclusive()` | 04, 06 |

---

## How to Study

1. **Start with Redis concepts** (`01`) — understand the data model before touching the client libraries
2. **Pick your language** — read `02` (Python) or `03` (Node.js) for the client API
3. **Learn asyncio fundamentals** (`04`) — it underpins everything in the Python exercises
4. **Study the middleware layer** for your language (`05` or `06`) — understand request/response lifecycle
5. **Work through the webhook engine** (`07` or `08`) — combines HTTP, signing, persistence, and concurrency

Each file is self-contained and can be read independently. The interview questions at the end of each section are the most likely to come up in a technical interview on that specific tool.
