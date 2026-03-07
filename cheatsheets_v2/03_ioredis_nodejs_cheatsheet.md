# ioredis (Node.js) — Cheatsheet

---

## 1. What is ioredis?

**ioredis** is the most widely used, production-grade Redis client for Node.js. It supports the full Redis command set, Cluster, Sentinel, pipelining, transactions, Lua scripting, and Streams — with a Promise-based async API.

```bash
npm install ioredis
```

---

## 2. Connection

```javascript
const Redis = require('ioredis');

// Basic (localhost:6379)
const r = new Redis();

// With options
const r = new Redis({
  host: 'localhost',
  port: 6379,
  password: 'yourpassword',
  db: 0,
  lazyConnect: true,          // don't connect until first command
  connectTimeout: 10000,      // ms
  commandTimeout: 5000,       // per-command timeout
  retryStrategy(times) {      // auto-reconnect
    return Math.min(times * 50, 2000);   // ms to wait
  }
});

// From URL
const r = new Redis('redis://localhost:6379');
const r = new Redis('redis://:password@localhost:6379/0');
const r = new Redis('rediss://host:6380');   // TLS

// Cluster
const cluster = new Redis.Cluster([
  { host: 'node1', port: 6379 },
  { host: 'node2', port: 6379 },
]);

// Test connection
await r.ping();   // 'PONG'

// Close
r.quit();    // graceful — waits for pending commands
r.disconnect();  // immediate
```

---

## 3. Basic Key-Value Operations

```javascript
// String
await r.set('key', 'value');
await r.set('key', 'value', 'EX', 60);        // expire 60 seconds
await r.set('key', 'value', 'PX', 60000);     // expire 60ms
await r.set('key', 'value', 'NX');            // set only if NOT exists
await r.set('key', 'value', 'XX');            // set only if EXISTS
await r.set('key', 'value', 'EX', 60, 'NX'); // combined

await r.get('key');                            // 'value' | null
await r.mset('k1', 'v1', 'k2', 'v2');
await r.mget('k1', 'k2');                     // ['v1', 'v2']
await r.del('key');                            // returns count
await r.exists('key');                         // 1 | 0
await r.expire('key', 60);                    // TTL in seconds
await r.ttl('key');                            // -1 = no expiry, -2 = not found
await r.persist('key');                        // remove TTL
await r.incr('counter');                       // atomic increment, returns new value
await r.incrby('counter', 5);
await r.incrbyfloat('score', 1.5);
await r.keys('prefix:*');                     // avoid on large DBs
```

**Scanning safely:**
```javascript
// SCAN iterator — safe for production (non-blocking)
const stream = r.scanStream({ match: 'job:*', count: 100 });
stream.on('data', (keys) => {
  for (const key of keys) {
    console.log(key);
  }
});
stream.on('end', () => console.log('done'));
```

---

## 4. Hash Operations

```javascript
// Set fields
await r.hset('job:abc123', 'status', 'pending', 'retries', 0, 'created_at', Date.now());
// ioredis hset accepts: key, field, value, field, value, ... (flat args)
// OR: key, fieldValueObject (plain object)
await r.hset('job:abc123', { status: 'pending', retries: 0 });

// Get
await r.hget('job:abc123', 'status');            // 'pending'
await r.hgetall('job:abc123');                   // { status: 'pending', retries: '0', ... }
await r.hmget('job:abc123', 'status', 'retries'); // ['pending', '0']
await r.hkeys('job:abc123');                     // ['status', 'retries', ...]
await r.hvals('job:abc123');                     // ['pending', '0', ...]
await r.hlen('job:abc123');                      // 3

// Update
await r.hincrby('job:abc123', 'retries', 1);     // atomic increment
await r.hincrbyfloat('job:abc123', 'progress', 0.5);

// Check & delete
await r.hexists('job:abc123', 'status');         // 1 | 0
await r.hdel('job:abc123', 'temp_field');
await r.hsetnx('job:abc123', 'created_at', Date.now()); // set if not exists
```

---

## 5. Stream Operations

### XADD
```javascript
// Auto ID (*)
const entryId = await r.xadd('jobs:email', '*', 'job_id', 'abc123', 'payload', JSON.stringify(data));
// Returns: '1700000000000-0'

// With max length cap
const entryId = await r.xadd('jobs:email', 'MAXLEN', '~', '10000', '*', 'job_id', 'abc123', 'payload', JSON.stringify(data));
```

### XGROUP CREATE
```javascript
try {
  await r.xgroup('CREATE', 'jobs:email', 'workers', '0', 'MKSTREAM');
  // '0' = process all existing; '$' = only new
} catch (e) {
  if (!e.message.includes('BUSYGROUP')) throw e;
}
```

### XREADGROUP
```javascript
const results = await r.xreadgroup(
  'GROUP', 'workers', 'worker-1',
  'COUNT', 5,
  'BLOCK', 2000,   // block 2s
  'STREAMS', 'jobs:email', '>'   // '>' = new entries only
);
// results: [['jobs:email', [['1700000000000-0', ['job_id','abc123','payload','...']], ...]]]
// Returns null if block timeout with no messages

// Parse entries — CRITICAL: ioredis returns fields as a flat array [k,v,k,v,...]
function parseFields(flatArray) {
  const obj = {};
  for (let i = 0; i < flatArray.length; i += 2) {
    obj[flatArray[i]] = flatArray[i + 1];
  }
  return obj;
}

if (results) {
  const [streamName, entries] = results[0];
  for (const [entryId, flatFields] of entries) {
    const data = parseFields(flatFields);
    const jobId = data.job_id;
    const payload = JSON.parse(data.payload);
  }
}
```

### XACK
```javascript
await r.xack('jobs:email', 'workers', '1700000000000-0');
// Returns: 1 (count acknowledged)

// Multiple
await r.xack('jobs:email', 'workers', 'id1', 'id2', 'id3');
```

### XAUTOCLAIM
```javascript
const result = await r.xautoclaim(
  'jobs:email',     // stream
  'workers',        // group
  'worker-1',       // new consumer
  30000,            // min idle ms
  '0-0',            // start of PEL
  'COUNT', 10
);
// result: [nextCursorId, [[entryId, flatFields], ...], [deletedIds]]
const [nextCursor, claimedEntries, deletedIds] = result;
```

### XPENDING
```javascript
// Summary
const summary = await r.xpending('jobs:email', 'workers');
// [totalCount, minId, maxId, [[consumerName, count], ...]]

// Detail — range
const details = await r.xpending('jobs:email', 'workers', '-', '+', 10);
// [[id, consumerName, idleMs, deliveryCount], ...]

// Filter by consumer
const details = await r.xpending('jobs:email', 'workers', '-', '+', 10, 'worker-1');
```

### XLEN, XRANGE, XREVRANGE
```javascript
await r.xlen('jobs:email');

const entries = await r.xrange('jobs:email', '-', '+');           // all
const entries = await r.xrange('jobs:email', '-', '+', 'COUNT', 50);
const entries = await r.xrevrange('jobs:email', '+', '-', 'COUNT', 10); // last 10
```

### XINFO
```javascript
await r.xinfo('STREAM', 'jobs:email');
await r.xinfo('GROUPS', 'jobs:email');
await r.xinfo('CONSUMERS', 'jobs:email', 'workers');
```

---

## 6. Pipeline — Batch Commands

```javascript
// Standard pipeline
const pipe = r.pipeline();
pipe.xadd('jobs:email', '*', 'job_id', jid, 'payload', data);
pipe.hset(`job:${jid}`, 'status', 'pending', 'retries', '0');
pipe.expire(`job:${jid}`, 86400);
const results = await pipe.exec();
// results: [[null, '1700000000000-0'], [null, 1], [null, 1]]
// Format: [[error, result], [error, result], ...]

// Check errors
for (const [err, result] of results) {
  if (err) console.error('Command failed:', err);
}
```

---

## 7. Transaction (MULTI/EXEC with WATCH)

```javascript
// Optimistic locking with WATCH
async function incrementWithRetry(key, field, maxRetries = 3) {
  for (let attempt = 0; attempt < maxRetries; attempt++) {
    try {
      await r.watch(key);
      const current = parseInt(await r.hget(key, field) ?? '0');

      const pipe = r.multi();    // queue commands after WATCH
      pipe.hset(key, field, current + 1);
      const results = await pipe.exec();  // null if WATCH key changed (aborted)

      if (results === null) continue;  // retry
      return results;
    } catch (e) {
      await r.unwatch();
      throw e;
    }
  }
  throw new Error('Transaction failed after max retries');
}
```

---

## 8. Sorted Set Operations

Used for sliding window rate limiting.

```javascript
const now = Date.now() / 1000;  // float seconds
const windowKey = `window:${tenantId}:${route}`;

// Add current timestamp as both member and score
await r.zadd(windowKey, now, String(now));   // zadd(key, score, member)

// Remove timestamps older than window
await r.zremrangebyscore(windowKey, 0, now - windowSeconds);

// Count remaining (within window)
const count = await r.zcard(windowKey);

// Count in score range
const count = await r.zcount(windowKey, now - windowSeconds, '+inf');

// Get all members with scores
await r.zrange(windowKey, 0, -1, 'WITHSCORES');

// Set TTL
await r.expire(windowKey, windowSeconds + 10);

// Sorted Set Pipeline (atomic sliding window)
const pipe = r.pipeline();
pipe.zadd(windowKey, now, String(now));
pipe.zremrangebyscore(windowKey, 0, now - windowSeconds);
pipe.zcard(windowKey);
pipe.expire(windowKey, windowSeconds + 10);
const res = await pipe.exec();
const requestCount = res[2][1];   // zcard result
```

---

## 9. List Operations

```javascript
await r.lpush('queue', 'item1', 'item2');      // push left
await r.rpush('queue', 'item3');               // push right
await r.lpop('queue');                          // pop left
await r.rpop('queue');                          // pop right
await r.blpop('queue', 5);                     // blocking pop, 5s timeout
// returns: ['queue', 'item1'] | null (timeout)
await r.brpop('queue', 5);
await r.llen('queue');
await r.lrange('queue', 0, -1);               // all items
await r.lindex('queue', 0);                   // item at index
```

---

## 10. Pub/Sub

```javascript
// Publisher (use a separate connection)
const pub = new Redis();
await pub.publish('events:jobs', JSON.stringify({ type: 'done', jobId: jid }));

// Subscriber (dedicated connection — cannot use for other commands)
const sub = new Redis();
await sub.subscribe('events:jobs');
sub.on('message', (channel, message) => {
  const data = JSON.parse(message);
  console.log(channel, data);
});

// Pattern subscribe
await sub.psubscribe('events:*');
sub.on('pmessage', (pattern, channel, message) => {
  console.log(pattern, channel, message);
});

// Unsubscribe
await sub.unsubscribe('events:jobs');
```

---

## 11. Error Handling & Events

```javascript
r.on('connect', () => console.log('Redis connected'));
r.on('ready', () => console.log('Redis ready'));
r.on('error', (err) => console.error('Redis error:', err));
r.on('close', () => console.log('Redis connection closed'));
r.on('reconnecting', () => console.log('Reconnecting...'));

// Per-command error handling
try {
  await r.xgroup('CREATE', 'stream', 'group', '0', 'MKSTREAM');
} catch (e) {
  if (e.message.includes('BUSYGROUP')) {
    // Group already exists — ok
  } else {
    throw e;
  }
}

// Check connection state
r.status   // 'connecting' | 'connect' | 'ready' | 'close' | 'end'
```

---

## 12. ioredis vs redis-py — Field Format Difference

This is the most common ioredis gotcha:

```javascript
// ioredis returns stream fields as FLAT ARRAY, not object:
// Redis: { job_id: "abc", payload: "{...}" }
// ioredis: ["job_id", "abc", "payload", "{...}"]

// Same for hgetall — returns an object, BUT stream entry fields are flat:
await r.hgetall('job:abc');
// → { job_id: 'abc', status: 'pending' }   ← object (OK)

// But xreadgroup entries:
const [entryId, flatFields] = entries[0];
// flatFields = ['job_id', 'abc', 'payload', '{...}']   ← FLAT ARRAY

// Always convert with:
function toObject(arr) {
  const obj = {};
  for (let i = 0; i < arr.length; i += 2) obj[arr[i]] = arr[i+1];
  return obj;
}
```

---

## 13. Job Queue — Full Pattern Reference

```javascript
const Redis = require('ioredis');
const { randomUUID } = require('crypto');

const r = new Redis();
const MAX_RETRY = 2;
const IDLE_MS = 30000;

function toObject(arr) {
  const obj = {};
  for (let i = 0; i < arr.length; i += 2) obj[arr[i]] = arr[i + 1];
  return obj;
}

async function enqueue(jobType, payload) {
  const jobId = randomUUID();
  const pipe = r.pipeline();
  pipe.xadd(`jobs:${jobType}`, '*', 'job_id', jobId, 'payload', JSON.stringify(payload));
  pipe.hset(`job:${jobId}`, 'status', 'pending', 'retries', '0', 'job_type', jobType);
  await pipe.exec();
  return jobId;
}

async function process(jobType, handlerFn) {
  const stream = `jobs:${jobType}`;
  try {
    await r.xgroup('CREATE', stream, 'workers', '0', 'MKSTREAM');
  } catch (e) {
    if (!e.message.includes('BUSYGROUP')) throw e;
  }

  while (true) {
    // Step 1: Crash recovery
    const [_cursor, claimed, _deleted] = await r.xautoclaim(
      stream, 'workers', 'worker-1', IDLE_MS, '0-0', 'COUNT', 10
    );
    let entries = claimed;

    if (!entries.length) {
      // Step 2: Read new entries
      const resp = await r.xreadgroup('GROUP', 'workers', 'worker-1',
        'COUNT', 5, 'BLOCK', 2000, 'STREAMS', stream, '>');
      entries = resp?.[0]?.[1] ?? [];
    }

    for (const [entryId, flatFields] of entries) {
      const data = toObject(flatFields);
      const jobId = data.job_id;
      const retries = parseInt(await r.hget(`job:${jobId}`, 'retries') ?? '0');
      await r.hset(`job:${jobId}`, 'status', 'processing', 'updated_at', String(Date.now()));

      try {
        const result = await handlerFn(JSON.parse(data.payload));
        await r.hset(`job:${jobId}`, 'status', 'done', 'result', JSON.stringify(result));
        await r.xack(stream, 'workers', entryId);
      } catch (e) {
        if (retries < MAX_RETRY) {
          await r.hincrby(`job:${jobId}`, 'retries', 1);
          // Leave in PEL for XAUTOCLAIM to redeliver
        } else {
          await r.hset(`job:${jobId}`, 'status', 'failed', 'error', e.message);
          await r.xack(stream, 'workers', entryId);
        }
      }
    }
  }
}

async function getJobStatus(jobId) {
  return r.hgetall(`job:${jobId}`);
}
```

---

## 14. Common Interview Questions

**Q: What is ioredis's `lazyConnect` option and when should you use it?**
A: By default ioredis connects immediately at construction. `lazyConnect: true` defers connection until the first command. Useful when the Redis connection is optional or when you want to control initialization order in your app startup sequence.

**Q: Why does ioredis return stream fields as a flat array instead of an object?**
A: It's the raw Redis wire format — Redis returns field-value pairs as a flat list. ioredis passes it through to avoid the overhead of converting every response. You must convert manually with a helper function (loop over pairs `i, i+1`). This is different from Python's redis-py which always returns dicts.

**Q: What is the return format of `pipeline.exec()` in ioredis?**
A: An array of `[error, result]` tuples — one per queued command. If a command succeeded, error is null. If it failed, error is an Error object. Always check for errors even when using pipelines.

**Q: How does `r.multi()` differ from `r.pipeline()`?**
A: `r.pipeline()` batches commands for a single round-trip but is NOT atomic (other clients can interleave). `r.multi()` wraps commands in MULTI/EXEC, making them atomic — no interleaving allowed. Use `r.multi()` after `r.watch()` for optimistic locking.

**Q: How do you handle Redis reconnection in ioredis?**
A: ioredis auto-reconnects by default using the `retryStrategy` function. You can customize it to return the number of milliseconds to wait before the next attempt, or return `null`/`false` to stop reconnecting. Commands issued during disconnect are queued and replayed after reconnection (configurable via `enableOfflineQueue`).

**Q: Why does `xreadgroup` return `null` instead of an empty array on timeout?**
A: When the BLOCK timeout expires with no messages, Redis returns a nil bulk string, which ioredis maps to `null`. Always do `const entries = resp?.[0]?.[1] ?? []` to safely default to an empty array.
