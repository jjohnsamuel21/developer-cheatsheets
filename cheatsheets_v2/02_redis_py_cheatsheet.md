# redis-py (Python) — Cheatsheet

---

## 1. What is redis-py?

**redis-py** is the official Python client for Redis. Starting from v4.x it ships with **native asyncio support** under `redis.asyncio` — no separate `aioredis` package needed. It maps 1-to-1 to Redis commands and supports pipelines, transactions, pub/sub, Lua scripting, and connection pooling.

```bash
pip install redis
pip install redis[hiredis]   # recommended: C-accelerated parser, ~3x faster
```

---

## 2. Connection

### Sync connection
```python
import redis

r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
# decode_responses=True → returns str instead of bytes everywhere

# Test connection
r.ping()   # True

# From URL
r = redis.from_url("redis://localhost:6379/0", decode_responses=True)
r = redis.from_url("redis://:password@host:6379/0")
r = redis.from_url("rediss://host:6380/0")   # TLS
```

### Async connection
```python
from redis.asyncio import Redis

r = Redis(host='localhost', port=6379, decode_responses=True)

# From URL (async)
r = await Redis.from_url("redis://localhost:6379/0", decode_responses=True)

# Always close when done
await r.aclose()
```

### Connection Pool
```python
# Sync pool
from redis import ConnectionPool, Redis

pool = ConnectionPool(
    host='localhost',
    port=6379,
    db=0,
    max_connections=20,
    decode_responses=True,
)
r = Redis(connection_pool=pool)

# Async pool
from redis.asyncio import ConnectionPool, Redis

pool = ConnectionPool.from_url("redis://localhost:6379", max_connections=20, decode_responses=True)
r = Redis(connection_pool=pool)
```

---

## 3. Basic Key-Value Operations

```python
# String
await r.set('key', 'value')
await r.set('key', 'value', ex=60)        # expire in 60 seconds
await r.set('key', 'value', px=60000)     # expire in 60 ms
await r.set('key', 'value', nx=True)      # set only if NOT exists
await r.set('key', 'value', xx=True)      # set only if EXISTS

await r.get('key')                         # 'value' or None
await r.mset({'k1': 'v1', 'k2': 'v2'})
await r.mget('k1', 'k2')                  # ['v1', 'v2']
await r.delete('key')                      # returns count deleted
await r.exists('key')                      # 1 or 0
await r.expire('key', 60)                 # set TTL in seconds
await r.ttl('key')                         # remaining TTL (-1 = no expiry, -2 = not exist)
await r.persist('key')                     # remove TTL
await r.incr('counter')                    # atomic increment
await r.incrby('counter', 5)
await r.incrbyfloat('score', 1.5)
await r.getset('key', 'new_value')         # get old, set new (deprecated → use GETDEL/GETEX)
await r.keys('prefix:*')                  # glob pattern (avoid on large DBs → use SCAN)
await r.scan_iter('prefix:*', count=100)  # iterator, safe for production
```

---

## 4. Hash Operations

Hashes store field-value maps — perfect for job metadata.

```python
# Set fields
await r.hset('job:abc123', mapping={'status': 'pending', 'retries': 0, 'created_at': time.time()})
await r.hset('job:abc123', 'status', 'processing')   # single field

# Get
await r.hget('job:abc123', 'status')       # 'processing'
await r.hgetall('job:abc123')              # {'status': 'processing', 'retries': '0', ...}
await r.hmget('job:abc123', 'status', 'retries')  # ['processing', '0']
await r.hkeys('job:abc123')               # ['status', 'retries', 'created_at']
await r.hvals('job:abc123')               # ['processing', '0', '...']
await r.hlen('job:abc123')                # 3

# Update
await r.hincrby('job:abc123', 'retries', 1)    # atomic integer increment
await r.hincrbyfloat('job:abc123', 'progress', 0.5)

# Delete fields
await r.hdel('job:abc123', 'temp_field')
await r.hexists('job:abc123', 'status')   # True/False

# Set only if field does NOT exist
await r.hsetnx('job:abc123', 'created_at', time.time())
```

---

## 5. Stream Operations

### XADD — Append entry
```python
# Auto-generate ID
entry_id = await r.xadd('jobs:email', {'job_id': 'abc', 'payload': json.dumps(data)})
# Returns: '1700000000000-0'

# With stream size cap
entry_id = await r.xadd('jobs:email', {'job_id': 'abc'}, maxlen=10000, approximate=True)

# Explicit ID (avoid unless you have a reason)
entry_id = await r.xadd('jobs:email', {'job_id': 'abc'}, id='12345-0')
```

### XGROUP CREATE
```python
try:
    await r.xgroup_create('jobs:email', 'workers', id='0', mkstream=True)
    # id='0' → process all existing entries
    # id='$' → only new entries after now
except redis.exceptions.ResponseError as e:
    if 'BUSYGROUP' in str(e):
        pass  # group already exists, ignore
    else:
        raise
```

### XREADGROUP — Read as consumer
```python
# Read new entries (id = '>')
results = await r.xreadgroup(
    groupname='workers',
    consumername='worker-1',
    streams={'jobs:email': '>'},
    count=5,
    block=2000,    # block 2 seconds, then return []
    noack=False,   # add to PEL (default); True = auto-ACK immediately
)
# results: [('jobs:email', [('1700000000000-0', {'job_id': 'abc', 'payload': '...'})])]

# Parse entries
if results:
    stream_name, entries = results[0]
    for entry_id, data in entries:
        job_id = data['job_id']
        payload = json.loads(data['payload'])
```

### XACK — Acknowledge
```python
await r.xack('jobs:email', 'workers', '1700000000000-0')
# Returns: 1 (number ACK'd)

# ACK multiple
await r.xack('jobs:email', 'workers', '1700000000000-0', '1700000000000-1')
```

### XAUTOCLAIM — Crash recovery
```python
# Re-claim entries idle > 30 seconds
result = await r.xautoclaim(
    name='jobs:email',
    groupname='workers',
    consumername='worker-1',
    min_idle_time=30000,   # milliseconds
    start_id='0-0',        # scan PEL from beginning
    count=10,
)
# result: (next_cursor, [(entry_id, data), ...], [deleted_ids])
next_cursor, claimed_entries, deleted = result
```

### XPENDING — Inspect PEL
```python
# Summary
summary = await r.xpending('jobs:email', 'workers')
# {'pending': 5, 'min': '170...0-0', 'max': '170...0-4', 'consumers': {'worker-1': '3', 'worker-2': '2'}}

# Detailed — entries from '-' to '+', max 10
details = await r.xpending_range('jobs:email', 'workers', min='-', max='+', count=10)
# [{'message_id': '...', 'name': 'worker-1', 'time_since_delivered': 5000, 'times_delivered': 1}]

# Filter by consumer
details = await r.xpending_range('jobs:email', 'workers', min='-', max='+', count=10, consumername='worker-1')
```

### XLEN, XRANGE, XREVRANGE
```python
await r.xlen('jobs:email')                    # total entry count

# Range query
entries = await r.xrange('jobs:email', '-', '+')           # all
entries = await r.xrange('jobs:email', '-', '+', count=50) # first 50
entries = await r.xrange('jobs:email', '1700000000000-0', '+')  # from ID

entries = await r.xrevrange('jobs:email', '+', '-', count=10)   # last 10
```

### XINFO
```python
await r.xinfo_stream('jobs:email')     # stream metadata
await r.xinfo_groups('jobs:email')     # list of consumer groups
await r.xinfo_consumers('jobs:email', 'workers')  # consumers in group
```

---

## 6. Pipeline — Batch Commands

A pipeline sends multiple commands in one round-trip. All commands queue locally, then execute atomically on the server in a batch.

```python
# Basic pipeline
pipe = r.pipeline()
pipe.xadd('jobs:email', {'job_id': jid, 'payload': data})
pipe.hset(f'job:{jid}', mapping={'status': 'pending', 'retries': '0'})
pipe.expire(f'job:{jid}', 86400)     # 24h TTL
results = await pipe.execute()
# results: ['1700000000000-0', 1, True]

# Context manager form
async with r.pipeline() as pipe:
    pipe.hset(f'job:{jid}', 'status', 'done')
    pipe.hset(f'job:{jid}', 'result', json.dumps(result))
    await pipe.execute()
```

---

## 7. Transaction (MULTI/EXEC with WATCH)

Transactions guarantee atomic execution. WATCH adds optimistic locking — if the watched key changes before EXEC, the transaction is aborted.

```python
async with r.pipeline(transaction=True) as pipe:
    while True:
        try:
            await pipe.watch(f'job:{jid}')
            current_retries = int(await pipe.hget(f'job:{jid}', 'retries') or 0)

            pipe.multi()   # start queuing commands
            if current_retries >= 2:
                pipe.hset(f'job:{jid}', mapping={'status': 'failed', 'error': str(e)})
            else:
                pipe.hincrby(f'job:{jid}', 'retries', 1)
            await pipe.execute()   # atomic commit; raises WatchError if key changed
            break
        except redis.WatchError:
            continue  # retry
```

---

## 8. List Operations

Useful for simple FIFO queues (without consumer group semantics).

```python
await r.lpush('queue', 'item1', 'item2')      # push left
await r.rpush('queue', 'item3')               # push right
await r.lpop('queue')                          # pop left
await r.rpop('queue')                          # pop right
await r.blpop('queue', timeout=5)             # blocking pop
await r.brpop('queue', timeout=5)
await r.llen('queue')                          # length
await r.lrange('queue', 0, -1)                # all elements
```

---

## 9. Sorted Set Operations

Used in the rate limiter sliding window implementation.

```python
import time

# Add member with score
await r.zadd('window:tenant-1:/upload', {str(now): now})

# Remove members below cutoff (evict old timestamps)
await r.zremrangebyscore('window:tenant-1:/upload', 0, now - window_seconds)

# Count members in score range
await r.zcount('window:tenant-1:/upload', now - window_seconds, '+inf')

# Count all members
await r.zcard('window:tenant-1:/upload')

# Get all members with scores
await r.zrange('window:tenant-1:/upload', 0, -1, withscores=True)

# Remove oldest N members
await r.zpopmin('window:tenant-1:/upload', count=1)

# Set TTL on the whole key
await r.expire('window:tenant-1:/upload', window_seconds + 10)
```

---

## 10. Key Expiry & TTL

```python
await r.expire('key', 60)           # set TTL seconds (from now)
await r.expireat('key', timestamp)  # set expiry at unix timestamp
await r.pexpire('key', 60000)       # set TTL milliseconds
await r.ttl('key')                  # remaining seconds (-1 = none, -2 = gone)
await r.pttl('key')                 # remaining milliseconds
await r.persist('key')              # remove expiry, make permanent
```

---

## 11. Pub/Sub

```python
# Publisher
await r.publish('channel:events', json.dumps({'type': 'job_done', 'id': jid}))

# Subscriber
async def subscribe_loop():
    pubsub = r.pubsub()
    await pubsub.subscribe('channel:events')
    async for message in pubsub.listen():
        if message['type'] == 'message':
            data = json.loads(message['data'])
            print(data)

# Pattern subscribe
await pubsub.psubscribe('channel:*')
```

---

## 12. Lua Scripting (Atomic Custom Operations)

Run Lua scripts atomically — useful when you need multiple operations that must be atomic but MULTI/EXEC is too complex.

```python
# Atomic: check + update in one call
check_and_set = """
local current = redis.call('HGET', KEYS[1], 'retries')
if tonumber(current) >= tonumber(ARGV[1]) then
    redis.call('HSET', KEYS[1], 'status', 'failed')
    return 0
else
    redis.call('HINCRBY', KEYS[1], 'retries', 1)
    return 1
end
"""
result = await r.eval(check_and_set, 1, f'job:{jid}', MAX_RETRY)

# Register script (cached by SHA)
sha = await r.script_load(check_and_set)
result = await r.evalsha(sha, 1, f'job:{jid}', MAX_RETRY)
```

---

## 13. Error Handling

```python
import redis.exceptions

try:
    await r.get('key')
except redis.exceptions.ConnectionError:
    # Redis unreachable
    pass
except redis.exceptions.TimeoutError:
    # Command timed out
    pass
except redis.exceptions.ResponseError as e:
    # Redis returned an error (e.g., BUSYGROUP, WRONGTYPE)
    if 'BUSYGROUP' in str(e):
        pass
    else:
        raise
except redis.exceptions.AuthenticationError:
    # Wrong password
    pass
```

---

## 14. Job Queue — Full Pattern Reference

```python
import asyncio, json, time
from uuid import uuid4
from redis.asyncio import Redis

r = Redis(host='localhost', port=6379, decode_responses=True)
MAX_RETRY = 2
IDLE_MS = 30_000

async def enqueue(job_type: str, payload: dict) -> str:
    job_id = str(uuid4())
    pipe = r.pipeline()
    pipe.xadd(f'jobs:{job_type}', {'job_id': job_id, 'payload': json.dumps(payload)})
    pipe.hset(f'job:{job_id}', mapping={
        'status': 'pending', 'retries': '0',
        'job_type': job_type, 'created_at': str(time.time())
    })
    await pipe.execute()
    return job_id

async def process(job_type: str, handler_fn):
    stream = f'jobs:{job_type}'
    try:
        await r.xgroup_create(stream, 'workers', id='0', mkstream=True)
    except Exception as e:
        if 'BUSYGROUP' not in str(e): raise

    while True:
        # Step 1: Crash recovery — claim idle PEL entries
        _cursor, claimed, _deleted = await r.xautoclaim(stream, 'workers', 'worker-1', IDLE_MS, '0-0', count=10)
        entries = claimed

        if not entries:
            # Step 2: Read new entries
            resp = await r.xreadgroup('workers', 'worker-1', streams={stream: '>'}, count=5, block=2000)
            entries = resp[0][1] if resp else []

        for entry_id, data in entries:
            job_id = data['job_id']
            retries = int(await r.hget(f'job:{job_id}', 'retries') or '0')
            await r.hset(f'job:{job_id}', mapping={'status': 'processing', 'updated_at': str(time.time())})
            try:
                result = await handler_fn(json.loads(data['payload']))
                pipe = r.pipeline()
                pipe.hset(f'job:{job_id}', mapping={'status': 'done', 'result': json.dumps(result)})
                await pipe.execute()
                await r.xack(stream, 'workers', entry_id)
            except Exception as e:
                if retries < MAX_RETRY:
                    await r.hincrby(f'job:{job_id}', 'retries', 1)
                    # Leave in PEL — XAUTOCLAIM will redeliver
                else:
                    await r.hset(f'job:{job_id}', mapping={'status': 'failed', 'error': str(e)})
                    await r.xack(stream, 'workers', entry_id)

async def get_job_status(job_id: str) -> dict:
    return await r.hgetall(f'job:{job_id}')
```

---

## 15. Common Interview Questions

**Q: What is `decode_responses=True` and should you always use it?**
A: By default redis-py returns bytes (`b'value'`). `decode_responses=True` decodes all responses to Python strings automatically. Use it unless you need raw binary data (e.g., storing images or non-UTF-8 bytes).

**Q: What is the difference between a pipeline and a transaction in redis-py?**
A: A pipeline (`r.pipeline()`) batches commands into one network round-trip for performance but does NOT guarantee atomicity — other clients can interleave. A transaction (`r.pipeline(transaction=True)`) wraps commands in MULTI/EXEC, making them atomic. Use pipelines for performance; use transactions for atomicity.

**Q: How do you handle a BUSYGROUP error when creating a consumer group?**
A: Wrap `xgroup_create` in a try/except and check if `'BUSYGROUP'` is in the error message. If so, the group already exists — ignore the error and continue. Re-raise anything else.

**Q: What does `approximate=True` do in xadd with maxlen?**
A: It maps to the `~` modifier in `XADD ... MAXLEN ~ N`. Redis only trims when it can do so at efficient radix-tree node boundaries. The result is approximately N entries, not exactly N — but the operation is much faster because it avoids restructuring the internal tree on every single write.

**Q: What is the difference between xadd with `id='*'` and an explicit ID?**
A: `*` (or omitting the id parameter in redis-py) auto-generates `<ms>-<seq>`. Explicit IDs let you control ordering but must be monotonically increasing or Redis will reject them. Always use auto-generated IDs for job queues.
