# Express.js — Middleware, Rate Limiting & Request Handling Cheatsheet

---

## 1. Express Overview

Express is a minimal Node.js web framework. Every request goes through a **middleware chain** until a handler sends a response. Middleware functions receive `(req, res, next)` and must either call `next()` to continue or send a response to end the chain.

```bash
npm install express
```

```javascript
const express = require('express');
const app = express();

app.use(express.json());           // parse JSON bodies
app.use(express.urlencoded({ extended: true }));  // parse form data
app.use(express.static('public')); // serve static files

app.listen(3000, () => console.log('Server running on port 3000'));
```

---

## 2. Middleware — How It Works

```
Incoming Request
    ↓
app.use(middleware1)   ← runs first (global)
    ↓
app.use('/api', middleware2)   ← runs for /api/* routes only
    ↓
app.get('/api/users', handler)   ← route handler
    ↓ (must call res.json() or similar to end)
Response sent
```

Middleware executes in **registration order** (top to bottom in your file). If a middleware doesn't call `next()` and doesn't send a response, the request hangs.

---

## 3. Writing Middleware

### Application-level (all routes)
```javascript
// Logging middleware
app.use((req, res, next) => {
  console.log(`${req.method} ${req.path} - ${new Date().toISOString()}`);
  next();   // MUST call next() or send a response
});

// Attach data to req for downstream handlers
app.use((req, res, next) => {
  req.requestId = crypto.randomUUID();
  req.startTime = Date.now();
  next();
});
```

### Route-scoped middleware
```javascript
// Only runs for routes starting with /api
app.use('/api', (req, res, next) => {
  const key = req.headers['x-api-key'];
  if (!key) return res.status(401).json({ error: 'Missing API key' });
  next();
});
```

### Inline middleware (single route)
```javascript
// Multiple middleware functions on one route
app.get('/admin', authMiddleware, adminMiddleware, (req, res) => {
  res.json({ message: 'Welcome admin' });
});

// Array form
app.post('/upload', [authMiddleware, uploadMiddleware], handler);
```

### Error-handling middleware (4 params — MUST have exactly 4)
```javascript
app.use((err, req, res, next) => {
  const statusCode = err.statusCode || 500;
  res.status(statusCode).json({
    error: err.message || 'Internal Server Error',
    ...(process.env.NODE_ENV !== 'production' && { stack: err.stack })
  });
});
// Register AFTER all routes — catches errors passed via next(err)
```

---

## 4. Request Object — Complete Reference

```javascript
// URL & Path
req.path            // '/api/users' (without query string)
req.url             // '/api/users?page=2' (with query string)
req.originalUrl     // full original URL including mount prefix
req.method          // 'GET', 'POST', 'PUT', 'DELETE', 'PATCH'
req.protocol        // 'http' or 'https'
req.hostname        // 'localhost'
req.ip              // client IP (with trust proxy setting)
req.secure          // true if HTTPS

// Params & Query
req.params          // { id: '123' } from '/users/:id'
req.query           // { page: '1', limit: '10' } from ?page=1&limit=10
req.body            // parsed body (requires express.json() middleware)

// Headers
req.headers                            // all headers as lowercase object
req.headers['x-tenant-id']            // specific header (lowercase)
req.get('Content-Type')               // helper — case-insensitive
req.get('X-Tenant-ID')               // works regardless of case

// Cookies (requires cookie-parser middleware)
req.cookies                           // { session_id: 'abc' }
req.signedCookies                     // signed cookies

// State (attached by middleware)
req.user            // set by auth middleware
req.requestId       // set by logging middleware

// Files (requires multer)
req.file            // single uploaded file
req.files           // array of uploaded files
```

---

## 5. Response Object — Complete Reference

```javascript
// Send responses
res.json({ key: 'value' })                         // JSON + Content-Type header
res.send('text')                                   // string → text/html; object → JSON
res.send(Buffer.from('...'))                       // binary
res.sendStatus(204)                               // status + default message ('No Content')
res.status(201).json({ id: 'abc' })              // chainable: set status then send
res.status(429).set('Retry-After', '60').json({ error: 'rate_limited' })

// Redirect
res.redirect('/new-path')                          // 302 Found
res.redirect(301, '/permanent')                   // 301 Moved Permanently

// Headers
res.set('X-Custom', 'value')                     // set header
res.set({ 'X-A': '1', 'X-B': '2' })             // set multiple
res.get('Content-Type')                           // read header
res.removeHeader('X-Powered-By')

// Cookies
res.cookie('session', token, {
  httpOnly: true,      // not accessible via JS
  secure: true,        // HTTPS only
  sameSite: 'strict',  // CSRF protection
  maxAge: 86400000,    // 1 day in ms
  path: '/',
})
res.clearCookie('session')

// Files
res.sendFile(path.join(__dirname, 'public', 'index.html'))
res.download('./report.pdf', 'monthly-report.pdf')  // triggers download

// Streaming
res.setHeader('Content-Type', 'text/event-stream')
res.write('data: hello\n\n')
res.end()

// Check if response was already sent
res.headersSent    // true if headers sent
res.writableEnded  // true if res.end() was called
```

---

## 6. Rate Limiter — Full Implementation

```javascript
const express = require('express');
const { Mutex } = require('async-mutex');   // npm install async-mutex
const config = require('./rate_config.json');

// rate_config.json:
// {
//   "default": { "limit": 100, "window": 60 },
//   "routes": {
//     "/upload":  { "limit": 10, "window": 60 },
//     "/export":  { "limit": 5,  "window": 60 }
//   }
// }

class InMemoryStore {
  constructor() {
    this.data = new Map();   // key → [timestamp, ...]
    this.mutex = new Mutex();
  }

  async recordAndCount(key, window) {
    return this.mutex.runExclusive(() => {
      const now = Date.now() / 1000;
      const arr = this.data.get(key) ?? [];
      arr.push(now);
      // Evict timestamps older than window
      const trimmed = arr.filter(t => t >= now - window);
      this.data.set(key, trimmed);
      return trimmed.length;
    });
  }

  async count(key, window) {
    const now = Date.now() / 1000;
    return (this.data.get(key) ?? []).filter(t => t >= now - window).length;
  }

  allKeys() {
    return [...this.data.keys()];
  }
}

const store = new InMemoryStore();
const app = express();
app.use(express.json());

// Rate-limit middleware
app.use(async (req, res, next) => {
  const tenant = req.headers['x-tenant-id'] ?? 'anonymous';
  const cfg = config.routes?.[req.path] ?? config.default;
  const key = `${tenant}:${req.path}`;

  const count = await store.recordAndCount(key, cfg.window);

  if (count > cfg.limit) {
    return res
      .status(429)
      .set('Retry-After', String(cfg.window))
      .json({ error: 'rate_limited', retry_after: cfg.window });
  }

  // Add rate limit info headers
  res.set('X-RateLimit-Limit', String(cfg.limit));
  res.set('X-RateLimit-Remaining', String(Math.max(0, cfg.limit - count)));
  next();
});

// Metrics endpoint
app.get('/metrics', async (req, res) => {
  const result = {};
  for (const key of store.allKeys()) {
    const [tenant, route] = key.split(':', 2);
    const cfg = config.routes?.[route] ?? config.default;
    result[key] = await store.count(key, cfg.window);
  }
  res.json(result);
});
```

---

## 7. Pluggable Store Pattern (swap in Redis)

```javascript
// Interface both stores implement
class RateLimitStore {
  async recordAndCount(key, window) { throw new Error('Not implemented'); }
  async count(key, window) { throw new Error('Not implemented'); }
}

// Redis store — drop-in replacement
const Redis = require('ioredis');

class RedisStore extends RateLimitStore {
  constructor() {
    super();
    this.r = new Redis();
  }

  async recordAndCount(key, window) {
    const now = Date.now() / 1000;
    const pipe = this.r.pipeline();
    pipe.zadd(key, now, String(now));                    // add current timestamp
    pipe.zremrangebyscore(key, 0, now - window);         // remove old
    pipe.zcard(key);                                     // count remaining
    pipe.expire(key, window + 10);                       // auto-expire key
    const res = await pipe.exec();
    return res[2][1];   // zcard result
  }

  async count(key, window) {
    const now = Date.now() / 1000;
    return this.r.zcount(key, now - window, '+inf');
  }
}

// Swap by changing one line:
// const store = new InMemoryStore();
const store = new RedisStore();
```

---

## 8. Async Error Handling

Express 4 does NOT catch async errors automatically. You must pass errors to `next()`.

```javascript
// Pattern 1: Manual try/catch
app.get('/users/:id', async (req, res, next) => {
  try {
    const user = await User.findById(req.params.id);
    if (!user) throw new AppError('User not found', 404);
    res.json(user);
  } catch (err) {
    next(err);   // pass to error middleware
  }
});

// Pattern 2: asyncHandler wrapper (cleaner)
const asyncHandler = (fn) => (req, res, next) =>
  Promise.resolve(fn(req, res, next)).catch(next);

app.get('/users/:id', asyncHandler(async (req, res) => {
  const user = await User.findById(req.params.id);
  if (!user) throw new AppError('User not found', 404);
  res.json(user);
}));

// Pattern 3: Express 5 (beta) — handles async natively
// app.get('/users', async (req, res) => { ... })  ← no wrapper needed

// Custom AppError
class AppError extends Error {
  constructor(message, statusCode = 500) {
    super(message);
    this.statusCode = statusCode;
    this.isOperational = true;
    Error.captureStackTrace(this, this.constructor);
  }
}

// Global error handler (register last)
app.use((err, req, res, next) => {
  const status = err.statusCode || 500;
  res.status(status).json({
    error: err.message,
    ...(process.env.NODE_ENV !== 'production' && { stack: err.stack })
  });
});
```

---

## 9. Express Router — Modular Routing

```javascript
// routes/users.js
const router = require('express').Router();

router.get('/', getAllUsers);
router.post('/', createUser);
router.get('/:id', getUser);
router.put('/:id', updateUser);
router.delete('/:id', deleteUser);

// Chained route handlers
router.route('/:id')
  .get(getUser)
  .put(updateUser)
  .delete(deleteUser);

module.exports = router;

// main app
app.use('/api/users', require('./routes/users'));
app.use('/api/items', require('./routes/items'));
// → GET /api/users → getAllUsers
// → GET /api/users/123 → getUser
```

---

## 10. async-mutex — Concurrency Control

```bash
npm install async-mutex
```

```javascript
const { Mutex, Semaphore, withTimeout } = require('async-mutex');

// Mutex — one at a time
const mutex = new Mutex();

async function safeUpdate(key, value) {
  return mutex.runExclusive(async () => {
    // Only one caller runs this at a time
    const current = await store.get(key);
    await store.set(key, current + value);
  });
}

// Manual acquire/release
const release = await mutex.acquire();
try {
  // critical section
} finally {
  release();
}

// Check state
mutex.isLocked()   // boolean

// Semaphore — limit N concurrent
const sem = new Semaphore(5);   // allow 5 concurrent

const [value, release] = await sem.acquire();
try {
  await doWork();
} finally {
  release();
}

// Semaphore with runExclusive
await sem.runExclusive(async () => {
  await doWork();
});

// Timeout wrapper — throw if lock not acquired in N ms
const timedMutex = withTimeout(new Mutex(), 5000, new Error('Mutex timeout'));
await timedMutex.runExclusive(async () => {
  await doWork();
});
```

---

## 11. Common HTTP Status Codes for APIs

| Code | Meaning | When to use |
|------|---------|-------------|
| 200 | OK | Successful GET, PUT, PATCH |
| 201 | Created | Successful POST that creates a resource |
| 204 | No Content | Successful DELETE; no response body |
| 400 | Bad Request | Invalid input, missing required fields |
| 401 | Unauthorized | Missing or invalid authentication token |
| 403 | Forbidden | Authenticated but not authorized |
| 404 | Not Found | Resource doesn't exist |
| 409 | Conflict | Resource already exists (duplicate) |
| 422 | Unprocessable Entity | Validation errors on input |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Internal Server Error | Unexpected server error |
| 503 | Service Unavailable | Downstream service down |

---

## 12. Common Interview Questions

**Q: What is the difference between `req.path` and `req.url` and `req.originalUrl`?**
A: `req.path` is just the path portion without query string (`/users`). `req.url` is path + query string (`/users?page=2`), and it's relative to where the middleware is mounted. `req.originalUrl` is the full original URL as received by the server, including the mount prefix — it never changes regardless of where you are in the middleware chain. Use `req.path` for route matching in middleware, `req.originalUrl` for logging.

**Q: Why does Express error middleware need exactly 4 parameters?**
A: Express identifies error-handling middleware by the function signature `(err, req, res, next)`. If you define only 3 parameters, Express treats it as regular middleware and won't pass errors to it. The `err` parameter is what distinguishes it. Always define all 4 even if you don't use `next`.

**Q: What happens if you call `next()` after `res.json()`?**
A: The response is already sent (headers and body). Calling `next()` after will trigger the next middleware, which may try to set headers again — causing a "Cannot set headers after they are sent" error. Always either call `next()` OR send a response, never both. Use `return res.json(...)` to prevent accidentally calling `next()` after.

**Q: How do you make rate limiting work under concurrent requests?**
A: Wrap all read-modify-write operations on the request counter in a mutex (`async-mutex` for in-memory) or use atomic Redis commands (ZADD + ZREMRANGEBYSCORE + ZCARD in a pipeline). Without this, two simultaneous requests could both read count=99 (below limit=100), both increment to 100, and both pass — allowing more requests than the limit.

**Q: What is the difference between `app.use(fn)` and `app.get(path, fn)`?**
A: `app.use(fn)` matches ALL HTTP methods and runs for any path at or below the mount point. `app.get(path, fn)` matches only GET requests at the exact path. Middleware uses `app.use`; route handlers use method-specific functions (`app.get`, `app.post`, etc.).

**Q: Can you add middleware after routes are defined?**
A: Yes, but order matters. Middleware only runs for routes defined AFTER it. Error-handling middleware must always be last (after all routes) so it can catch errors thrown by route handlers. Logger middleware should be first so it captures all requests.
