# node-fetch + crypto + better-sqlite3 (Node.js) — Webhook Delivery Cheatsheet

---

## 1. node-fetch — HTTP Client

**node-fetch** brings the browser `fetch` API to Node.js. Starting from Node.js 18+, `fetch` is built in globally — no package needed.

```bash
# For Node < 18
npm install node-fetch   # v3 is ESM-only; use v2 for CommonJS
npm install node-fetch@2  # CommonJS compatible
```

```javascript
// CommonJS (node-fetch v2)
const fetch = require('node-fetch');

// ESM (node-fetch v3 or Node 18+ built-in)
import fetch from 'node-fetch';

// Node 18+ built-in — no import needed
// fetch('...') works globally
```

---

## 2. Basic Requests

```javascript
// GET
const res = await fetch('https://api.example.com/users');

// POST with JSON
const res = await fetch('https://api.example.com/users', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ name: 'Alice' }),
});

// POST with raw bytes (webhook delivery)
const body = Buffer.from(JSON.stringify(payload));   // raw bytes
const res = await fetch(url, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'X-Signature': signature,
  },
  body,   // Buffer — sent as-is
});

// Other methods
await fetch(url, { method: 'PUT', body: JSON.stringify(data), headers: {...} });
await fetch(url, { method: 'DELETE' });
await fetch(url, { method: 'PATCH', body: JSON.stringify(partial), headers: {...} });
```

---

## 3. fetch() Options — Full Reference

```javascript
const res = await fetch(url, {
  method: 'POST',         // 'GET'(default), 'POST', 'PUT', 'DELETE', 'PATCH', 'HEAD'
  headers: {              // request headers object
    'Content-Type': 'application/json',
    'Authorization': 'Bearer token',
    'X-Custom-Header': 'value',
  },
  body: '...',            // string | Buffer | ReadableStream | FormData | URLSearchParams
  signal: controller.signal,  // AbortController signal for timeout/cancel
  redirect: 'follow',    // 'follow'(default), 'error', 'manual'
  compress: true,         // gzip decompress response (node-fetch specific)
  timeout: 0,             // ms (node-fetch v2 only; use AbortController for v3/built-in)
  size: 0,                // max response size bytes (0 = unlimited; node-fetch specific)
});
```

---

## 4. Response Object — Complete Reference

```javascript
const res = await fetch(url);

// Status
res.status          // 200, 404, 429, 500 etc.
res.statusText      // 'OK', 'Not Found', etc.
res.ok              // true if status 200-299
res.redirected      // true if response was redirected
res.url             // final URL (after redirects)
res.type            // 'basic', 'cors', 'opaque'

// Headers
res.headers                              // Headers object
res.headers.get('content-type')         // specific header value | null
res.headers.has('x-rate-limit')         // boolean
res.headers.entries()                   // iterator of [name, value] pairs
[...res.headers]                        // array of [name, value] pairs

// Body (can only read once — choose one method)
const text = await res.text();          // body as string
const json = await res.json();          // parse JSON body
const buf  = await res.buffer();        // body as Buffer (node-fetch specific)
const blob = await res.blob();          // body as Blob
const form = await res.formData();      // parse multipart form
// For Node 18+ built-in fetch: use res.arrayBuffer() instead of res.buffer()
const ab   = await res.arrayBuffer();   // body as ArrayBuffer
const buf2 = Buffer.from(ab);          // convert to Buffer

// Stream
res.body   // ReadableStream — use for large responses
res.body.pipe(fs.createWriteStream('output.txt'));
```

---

## 5. Timeout with AbortController

node-fetch v3 and Node 18+ built-in do not have a `timeout` option — use `AbortController`.

```javascript
// Method 1: AbortController + setTimeout
async function fetchWithTimeout(url, options = {}, timeoutMs = 10000) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const res = await fetch(url, { ...options, signal: controller.signal });
    return res;
  } catch (err) {
    if (err.name === 'AbortError') {
      throw new Error(`Request timed out after ${timeoutMs}ms`);
    }
    throw err;
  } finally {
    clearTimeout(timer);
  }
}

// Method 2: AbortSignal.timeout() — Node 17.3+
const res = await fetch(url, {
  signal: AbortSignal.timeout(10000)   // abort after 10s
});
// Throws DOMException with name 'TimeoutError' on timeout
```

---

## 6. Error Handling

```javascript
async function safePost(url, body, headers) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 10000);

  try {
    const res = await fetch(url, {
      method: 'POST',
      body,
      headers,
      signal: controller.signal,
    });

    // fetch() does NOT throw on HTTP errors (4xx/5xx) — check res.ok
    if (!res.ok) {
      return { status: 'failed', code: res.status, error: `HTTP ${res.status}` };
    }

    return { status: 'success', code: res.status };

  } catch (err) {
    if (err.name === 'AbortError') {
      return { status: 'failed', code: null, error: 'timeout' };
    }
    // Network errors: DNS failure, ECONNREFUSED, ECONNRESET, etc.
    return { status: 'failed', code: null, error: err.message };
  } finally {
    clearTimeout(timer);
  }
}

// Key insight: fetch() throws ONLY on network errors — not on 4xx/5xx
// Always check res.ok or res.status
```

---

## 7. HMAC-SHA256 Signing — Node.js crypto

The `crypto` module is built into Node.js — no install needed.

```javascript
const crypto = require('crypto');

// Sign a payload
function signPayload(secret, payloadBuffer) {
  return crypto
    .createHmac('sha256', secret)    // algorithm + key
    .update(payloadBuffer)           // feed in the data (Buffer or string)
    .digest('hex');                  // output as hex string (64 chars)
}

// Usage
const payload = { event_type: 'user.created', data: { id: 'abc' } };
const body = Buffer.from(JSON.stringify(payload));   // control exact bytes
const signature = signPayload('my-secret-key', body);

const headers = {
  'Content-Type': 'application/json',
  'X-Signature': signature,
};

const res = await fetch(endpointUrl, { method: 'POST', body, headers });
```

### Verify on receiver side
```javascript
function verifySignature(secret, bodyBuffer, receivedSig) {
  const expected = signPayload(secret, bodyBuffer);
  // MUST use timingSafeEqual — plain === is vulnerable to timing attacks
  return crypto.timingSafeEqual(
    Buffer.from(expected, 'hex'),
    Buffer.from(receivedSig, 'hex')
  );
}

// Express webhook receiver
app.post('/webhook', express.raw({ type: '*/*' }), (req, res) => {
  // req.body is a Buffer when using express.raw()
  const sig = req.headers['x-signature'];
  if (!verifySignature(WEBHOOK_SECRET, req.body, sig)) {
    return res.status(401).json({ error: 'Invalid signature' });
  }
  const event = JSON.parse(req.body.toString());
  // process event...
  res.json({ ok: true });
});
```

---

## 8. crypto Module — Full Reference

```javascript
const crypto = require('crypto');

// HMAC
crypto.createHmac('sha256', key).update(data).digest('hex')      // hex string
crypto.createHmac('sha256', key).update(data).digest('base64')   // base64 string
crypto.createHmac('sha256', key).update(data).digest()           // Buffer

// Hashing (no key — integrity only, not authentication)
crypto.createHash('sha256').update(data).digest('hex')
crypto.createHash('md5').update(data).digest('hex')

// Random bytes
crypto.randomBytes(32)                    // Buffer of 32 random bytes
crypto.randomBytes(32).toString('hex')    // hex string (64 chars)
crypto.randomBytes(32).toString('base64') // base64 string

// UUID (Node 14.17+)
const { randomUUID } = require('crypto');
randomUUID()   // '550e8400-e29b-41d4-a716-446655440000'

// Constant-time comparison (prevent timing attacks)
crypto.timingSafeEqual(bufferA, bufferB)   // both must be same length!
// throws if lengths differ — always check length first:
function safeCompare(a, b) {
  const bufA = Buffer.from(a);
  const bufB = Buffer.from(b);
  if (bufA.length !== bufB.length) return false;
  return crypto.timingSafeEqual(bufA, bufB);
}

// Encryption (AES-256-GCM)
const key = crypto.randomBytes(32);    // 256-bit key
const iv  = crypto.randomBytes(12);   // 96-bit IV for GCM

const cipher = crypto.createCipheriv('aes-256-gcm', key, iv);
let encrypted = cipher.update('secret data', 'utf8', 'hex');
encrypted += cipher.final('hex');
const tag = cipher.getAuthTag();   // authentication tag

const decipher = crypto.createDecipheriv('aes-256-gcm', key, iv);
decipher.setAuthTag(tag);
let decrypted = decipher.update(encrypted, 'hex', 'utf8');
decrypted += decipher.final('utf8');

// Supported algorithms
crypto.getHashes()      // list all hash algorithms: sha256, sha512, md5, ...
crypto.getCiphers()     // list all cipher algorithms
```

---

## 9. better-sqlite3 — Synchronous SQLite

**better-sqlite3** is the preferred Node.js SQLite driver because it's **synchronous** (no callback/promise hell), high-performance, and supports full SQL including transactions.

```bash
npm install better-sqlite3
```

```javascript
const Database = require('better-sqlite3');

// Open (creates file if not exists)
const db = new Database('webhooks.db');
const db = new Database('webhooks.db', { verbose: console.log });  // log all SQL
const db = new Database(':memory:');   // in-memory database

// Close
db.close();
```

---

## 10. better-sqlite3 — Complete API

### Setup & DDL
```javascript
// Execute multiple statements (DDL, setup)
db.exec(`
  CREATE TABLE IF NOT EXISTS endpoints (
    id TEXT PRIMARY KEY,
    url TEXT NOT NULL,
    secret TEXT NOT NULL,
    event_types TEXT NOT NULL,
    created_at REAL
  );
  CREATE TABLE IF NOT EXISTS delivery_log (
    id TEXT PRIMARY KEY,
    endpoint_id TEXT,
    event_type TEXT,
    attempt INTEGER DEFAULT 0,
    status TEXT,
    http_code INTEGER,
    error TEXT,
    attempted_at REAL
  );
  CREATE INDEX IF NOT EXISTS idx_log_endpoint ON delivery_log(endpoint_id);
`);
```

### Prepared Statements (preferred — fast and safe)
```javascript
// Prepare once, run many times (prevents SQL injection)
const insertEndpoint = db.prepare(
  'INSERT INTO endpoints VALUES (?, ?, ?, ?, ?)'
);
const insertLog = db.prepare(
  'INSERT INTO delivery_log VALUES (?, ?, ?, ?, ?, ?, ?, ?)'
);
const getEndpoints = db.prepare('SELECT * FROM endpoints');
const getLog = db.prepare(
  'SELECT * FROM delivery_log WHERE endpoint_id = ? ORDER BY attempted_at DESC LIMIT 50'
);

// Named parameters (cleaner for many fields)
const insert = db.prepare(`
  INSERT INTO endpoints (id, url, secret, event_types, created_at)
  VALUES (@id, @url, @secret, @event_types, @created_at)
`);
insert.run({ id: uuid, url: 'https://...', secret: 'abc', event_types: '[]', created_at: Date.now()/1000 });
```

### .run() — INSERT, UPDATE, DELETE
```javascript
const result = insertEndpoint.run(id, url, secret, JSON.stringify(types), Date.now()/1000);
// result: { changes: 1, lastInsertRowid: 1 }
result.changes          // number of rows affected
result.lastInsertRowid  // row ID of last insert
```

### .get() — Single row
```javascript
const endpoint = db.prepare('SELECT * FROM endpoints WHERE id = ?').get(id);
// Returns: { id: '...', url: '...', secret: '...', event_types: '...', created_at: ... }
// Returns: undefined if not found
if (!endpoint) throw new Error('Endpoint not found');
```

### .all() — All matching rows
```javascript
const rows = db.prepare('SELECT * FROM endpoints').all();
// Returns: array of row objects (empty array if none)

const logs = getLog.all(endpointId);
// Each row is a plain object: { id, endpoint_id, attempt, status, http_code, ... }
```

### .iterate() — Row-by-row (large results)
```javascript
const stmt = db.prepare('SELECT * FROM delivery_log');
for (const row of stmt.iterate()) {
  console.log(row.status);   // process one row at a time
}
```

### Transactions
```javascript
// Wrap multiple writes in a transaction (all succeed or all fail)
const transferFunds = db.transaction((fromId, toId, amount) => {
  db.prepare('UPDATE accounts SET balance = balance - ? WHERE id = ?').run(amount, fromId);
  db.prepare('UPDATE accounts SET balance = balance + ? WHERE id = ?').run(amount, toId);
});

transferFunds('acc1', 'acc2', 100);  // atomic

// Nested transactions (savepoints)
const outer = db.transaction(() => {
  const inner = db.transaction(() => {
    db.prepare('INSERT INTO log VALUES (?)').run('inner');
  });
  inner();   // savepoint
  db.prepare('INSERT INTO log VALUES (?)').run('outer');
});
outer();
```

### Pragmas — Configure SQLite behavior
```javascript
db.pragma('journal_mode = WAL');        // better concurrent read performance
db.pragma('foreign_keys = ON');         // enforce FK constraints
db.pragma('synchronous = NORMAL');      // balance between safety and speed
db.pragma('cache_size = -64000');       // 64MB cache
db.pragma('temp_store = MEMORY');       // temp tables in memory

// Read pragma value
const mode = db.pragma('journal_mode', { simple: true });  // 'wal'
```

---

## 11. Webhook Delivery Engine — Full Implementation

```javascript
const { randomUUID } = require('crypto');
const crypto = require('crypto');
const Database = require('better-sqlite3');

const db = new Database('webhooks.db');
db.pragma('journal_mode = WAL');
db.exec(`
  CREATE TABLE IF NOT EXISTS endpoints (id TEXT PRIMARY KEY, url TEXT, secret TEXT, event_types TEXT, created_at REAL);
  CREATE TABLE IF NOT EXISTS delivery_log (id TEXT PRIMARY KEY, endpoint_id TEXT, event_type TEXT, attempt INTEGER, status TEXT, http_code INTEGER, error TEXT, attempted_at REAL);
`);

const DELAYS = [10, 30, 120, 600];
const delay = ms => new Promise(r => setTimeout(r, ms));

function signPayload(secret, buffer) {
  return crypto.createHmac('sha256', secret).update(buffer).digest('hex');
}

// Prepared statements (defined once, reused)
const stmts = {
  insertEndpoint: db.prepare('INSERT INTO endpoints VALUES (?,?,?,?,?)'),
  allEndpoints:   db.prepare('SELECT * FROM endpoints'),
  insertLog:      db.prepare('INSERT INTO delivery_log VALUES (?,?,?,?,?,?,?,?)'),
  updateStatus:   db.prepare("UPDATE delivery_log SET status=? WHERE endpoint_id=? ORDER BY attempted_at DESC LIMIT 1"),
  getLog:         db.prepare('SELECT * FROM delivery_log WHERE endpoint_id=? ORDER BY attempted_at DESC LIMIT 50'),
};

function registerEndpoint(url, secret, eventTypes) {
  const id = randomUUID();
  stmts.insertEndpoint.run(id, url, secret, JSON.stringify(eventTypes), Date.now() / 1000);
  return id;
}

async function deliverOnce(endpoint, body) {
  const sig = signPayload(endpoint.secret, body);
  try {
    const res = await fetch(endpoint.url, {
      method: 'POST',
      body,
      headers: { 'Content-Type': 'application/json', 'X-Signature': sig },
      signal: AbortSignal.timeout(10000),
    });
    return { status: res.ok ? 'success' : 'failed', code: res.status, error: null };
  } catch (err) {
    return { status: 'failed', code: null, error: err.message };
  }
}

async function deliverWithRetry(endpoint, body, eventType) {
  for (let attempt = 0; attempt <= DELAYS.length; attempt++) {
    const { status, code, error } = await deliverOnce(endpoint, body);
    const isFinal = attempt === DELAYS.length;
    const finalStatus = status === 'success' ? 'success' : (isFinal ? 'permanently_failed' : 'failed');

    stmts.insertLog.run(randomUUID(), endpoint.id, eventType, attempt, finalStatus, code, error, Date.now() / 1000);

    if (status === 'success' || isFinal) return;
    await delay(DELAYS[attempt] * 1000);
  }
}

async function publishEvent(eventType, payload) {
  const body = Buffer.from(JSON.stringify({ event_type: eventType, payload }));
  const endpoints = stmts.allEndpoints.all()
    .map(r => ({ ...r, event_types: JSON.parse(r.event_types) }))
    .filter(ep => ep.event_types.includes(eventType));

  await Promise.allSettled(endpoints.map(ep => deliverWithRetry(ep, body, eventType)));
}

function deliveryLog(endpointId) {
  return stmts.getLog.all(endpointId);
}

module.exports = { registerEndpoint, publishEvent, deliveryLog };
```

---

## 12. Promise.allSettled() vs Promise.all()

```javascript
// Promise.all — fails fast
await Promise.all([deliver(ep1), deliver(ep2), deliver(ep3)]);
// If deliver(ep2) throws → ep3 delivery is cancelled/undefined
// WRONG for fan-out: one failing endpoint cancels others

// Promise.allSettled — always waits for all
const results = await Promise.allSettled([deliver(ep1), deliver(ep2), deliver(ep3)]);
// All 3 run to completion regardless of failures
// results: [
//   { status: 'fulfilled', value: ... },
//   { status: 'rejected',  reason: Error(...) },
//   { status: 'fulfilled', value: ... },
// ]
for (const r of results) {
  if (r.status === 'rejected') console.error('Delivery failed:', r.reason);
}
```

---

## 13. Common Interview Questions

**Q: Why does `fetch()` not throw on 404 or 500 responses?**
A: `fetch()` only throws on network errors (DNS failure, connection refused, timeout, etc.) — situations where no HTTP response was received. A 404 or 500 IS a valid HTTP response — the server responded, just with an error code. Always check `res.ok` (true for 2xx) or `res.status` explicitly.

**Q: What is the difference between `body: JSON.stringify(obj)` and `body: Buffer.from(JSON.stringify(obj))`?**
A: For webhook signing, you MUST use the Buffer form. You compute HMAC over the exact bytes being sent. If you pass a string, different encodings or serialization differences could cause a signature mismatch. Using `Buffer.from(json)` gives you explicit control over the exact bytes for both signing and transmission.

**Q: Why must `timingSafeEqual` buffers be the same length?**
A: `crypto.timingSafeEqual` throws a `RangeError` if the buffers have different lengths. Always check lengths are equal first — if they differ, you already know the signatures don't match and can return `false` without calling `timingSafeEqual`. Never use `===` to compare signatures.

**Q: Why is better-sqlite3 synchronous while most Node.js DB drivers are async?**
A: SQLite is an embedded database (a file), not a separate network process. SQLite operations complete in microseconds without network round-trips, so the overhead of async/await + callback machinery exceeds the I/O time. Synchronous access is actually faster here. For network databases (PostgreSQL, MySQL), async is essential to avoid blocking the event loop.

**Q: What does `db.pragma('journal_mode = WAL')` do?**
A: WAL (Write-Ahead Logging) mode allows concurrent readers while a writer is active. In default journal mode, writes block all reads. WAL lets multiple readers and one writer run simultaneously — important for web servers where many requests may read the DB while a delivery is writing logs.

**Q: How does `Promise.allSettled` ensure all webhook endpoints receive delivery attempts?**
A: `Promise.allSettled` always waits for every promise to finish — fulfilled or rejected — without cancelling others. `Promise.all` short-circuits on the first rejection. For fan-out webhook delivery, a crash or timeout delivering to endpoint A should never prevent delivery to endpoints B and C. `allSettled` is the correct choice anytime all items must be attempted regardless of individual failures.
