# Node.js Interview Questions — Beginner to Advanced

> Covers core Node.js concepts asked in real backend interviews. Each question includes a detailed explanation and code example.

---

## 🟢 BEGINNER

---

### 1. What is Node.js and how does it differ from browser JavaScript?

**Answer:**
Node.js is a **runtime environment** that allows JavaScript to run outside the browser, built on Chrome's V8 engine. It adds server-side capabilities like file system access, networking, and process management.

| Feature | Browser JS | Node.js |
|---------|-----------|---------|
| Environment | Browser | Server / CLI |
| Global object | `window` | `global` (or `globalThis`) |
| DOM/BOM | ✅ | ❌ |
| File system | ❌ | ✅ (`fs` module) |
| Module system | ESM (native) | CJS + ESM |
| HTTP server | ❌ | ✅ (`http` module) |
| `process` object | ❌ | ✅ |

```js
// Node.js specific globals
process.env.NODE_ENV     // environment variables
process.argv             // command-line arguments
process.cwd()            // current working directory
process.exit(0)          // exit process (0 = success)
process.pid              // process ID
__dirname                // absolute path of current file (CommonJS)
__filename               // absolute path of current file

// Node.js has no window, document, or localStorage
```

---

### 2. What is the difference between CommonJS and ES Modules in Node.js?

**Answer:**

| Feature | CommonJS (CJS) | ES Modules (ESM) |
|---------|---------------|-----------------|
| Import syntax | `require()` | `import` |
| Export syntax | `module.exports` | `export` |
| Loading | Synchronous | Asynchronous |
| When resolved | Runtime | Parse time (static) |
| `__dirname` | ✅ Available | ❌ Use `import.meta.url` |
| `.json` import | `require("file.json")` | Needs `assert {type:"json"}` |
| File extension | `.js` / `.cjs` | `.mjs` or `"type":"module"` in package.json |

```js
// CommonJS
const path = require("path");
const { readFile } = require("fs");
const myModule = require("./myModule");

module.exports = { add, subtract };
module.exports = class MyClass {};

// ES Modules (.mjs or package.json "type": "module")
import path from "path";
import { readFile } from "fs/promises";
import myModule from "./myModule.js"; // extension required in ESM

export const add = (a, b) => a + b;
export default class MyClass {}

// __dirname equivalent in ESM
import { fileURLToPath } from "url";
import { dirname } from "path";
const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

// Can mix: require a CJS module from ESM is NOT allowed
// But you can use createRequire
import { createRequire } from "module";
const require = createRequire(import.meta.url);
const cjsModule = require("./legacy.js");
```

---

### 3. What is the `process` object in Node.js?

**Answer:**
`process` is a global object in Node.js that provides information about and control over the current Node.js process. It's an instance of `EventEmitter`.

```js
// Environment
process.env.NODE_ENV        // "development", "production", etc.
process.env.PORT            // custom env variable
process.env.DATABASE_URL    // loaded from .env with dotenv

// Process info
process.pid                 // process ID (number)
process.ppid                // parent process ID
process.version             // Node.js version e.g. "v20.0.0"
process.platform            // "linux", "darwin", "win32"
process.arch                // "x64", "arm64"
process.uptime()            // seconds since process started
process.memoryUsage()       // {rss, heapTotal, heapUsed, external}
process.cpuUsage()          // {user, system} in microseconds

// Working directory & paths
process.cwd()               // current working directory
process.chdir("/tmp")       // change working directory
process.argv                // ["node", "script.js", "--flag", "value"]
process.argv0               // "node"
process.execPath            // absolute path to Node executable
process.execArgv            // Node flags e.g. ["--inspect"]

// I/O streams
process.stdin               // readable stream (input)
process.stdout              // writable stream (output)
process.stderr              // writable stream (error output)
process.stdout.write("hello\n"); // write without newline auto

// Exit
process.exit(0)             // exit successfully
process.exit(1)             // exit with error
process.exitCode = 1        // set code, exit gracefully at end

// Events
process.on("exit", (code) => { /* sync cleanup only */ });
process.on("beforeExit", async () => { /* async ok here */ });
process.on("uncaughtException", (err) => {
  console.error("Unhandled error:", err);
  process.exit(1); // must exit — process is in undefined state
});
process.on("unhandledRejection", (reason, promise) => {
  console.error("Unhandled rejection:", reason);
});
process.on("SIGTERM", () => { /* graceful shutdown */ });
process.on("SIGINT", () => { /* Ctrl+C */ });
```

---

### 4. How do you read and write files in Node.js?

**Answer:**
Node.js provides the `fs` (File System) module with both callback-based, Promise-based (`fs/promises`), and synchronous APIs. Always prefer async methods in production to avoid blocking.

```js
const fs = require("fs");
const fsp = require("fs/promises"); // promise-based

// ❌ Synchronous — blocks the event loop (only ok in startup/scripts)
const data = fs.readFileSync("file.txt", "utf8");
fs.writeFileSync("out.txt", "hello", "utf8");

// ✅ Callback-based (original API)
fs.readFile("file.txt", "utf8", (err, data) => {
  if (err) { console.error(err); return; }
  console.log(data);
});

// ✅ Promise-based (modern, preferred)
async function readFile() {
  try {
    const data = await fsp.readFile("file.txt", "utf8");
    console.log(data);

    await fsp.writeFile("out.txt", "hello\n");         // overwrites
    await fsp.appendFile("out.txt", "world\n");        // appends
    await fsp.copyFile("src.txt", "dest.txt");
    await fsp.rename("old.txt", "new.txt");
    await fsp.unlink("file.txt");                       // delete
    await fsp.mkdir("newdir", { recursive: true });    // create directory
    const files = await fsp.readdir("./");             // list directory
    const stat = await fsp.stat("file.txt");
    stat.size; stat.isFile(); stat.isDirectory();
  } catch (err) {
    console.error(err);
  }
}

// ✅ Streams — for large files (no memory overload)
const readable = fs.createReadStream("large.txt", { encoding: "utf8" });
const writable = fs.createWriteStream("output.txt");

readable.on("data", (chunk) => process.stdout.write(chunk));
readable.on("end", () => console.log("done"));
readable.on("error", (err) => console.error(err));

// Pipe — most efficient way to transfer data
readable.pipe(writable); // reads chunks and writes to output
```

---

### 5. What is `npm` and what is `package.json`?

**Answer:**
- **npm** (Node Package Manager) is the default package manager for Node.js. It manages project dependencies, scripts, and publishing.
- **`package.json`** is the manifest file for a Node.js project — it defines metadata, dependencies, scripts, and configuration.

```json
{
  "name": "my-app",
  "version": "1.0.0",
  "description": "My Node.js app",
  "main": "index.js",
  "type": "module",
  "scripts": {
    "start": "node index.js",
    "dev": "nodemon index.js",
    "test": "jest",
    "build": "tsc"
  },
  "dependencies": {
    "express": "^4.18.2"
  },
  "devDependencies": {
    "jest": "^29.0.0",
    "nodemon": "^3.0.0"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

```bash
# Common npm commands
npm init -y               # create package.json with defaults
npm install express       # install + save to dependencies
npm install -D jest       # install as devDependency
npm install               # install all deps from package.json
npm uninstall express     # remove package
npm update                # update packages
npm run dev               # run custom script
npm start                 # shortcut for "start" script
npm test                  # shortcut for "test" script
npm list                  # list installed packages
npm audit                 # check for security vulnerabilities
npm audit fix             # auto-fix vulnerabilities
npx create-react-app .    # run package without installing globally
```

---

### 6. What is `require` and how does module resolution work?

**Answer:**
`require()` loads a CommonJS module. Node.js follows this resolution order:

1. **Core modules** (`fs`, `path`, `http`) — checked first
2. **File modules** starting with `./`, `../`, `/` — resolved relative to current file
3. **node_modules** — searches up the directory tree
4. Tries extensions: `.js`, `.json`, `.node`

```js
// Core modules (built-in)
const fs = require("fs");
const path = require("path");

// Relative file (starts with ./ or ../)
const utils = require("./utils");         // tries utils.js, utils.json, utils/index.js
const config = require("../config/db");

// node_modules package
const express = require("express");       // looks in node_modules/express

// How require works internally:
// 1. Resolves the file path
// 2. Checks the module cache (require.cache) — returns cached if exists
// 3. Creates a new Module object
// 4. Wraps file in a function: (function(exports, require, module, __filename, __dirname) {})
// 5. Executes the wrapper
// 6. Returns module.exports

// Module caching — same module returns same object
const a = require("./config");
const b = require("./config");
a === b; // true — same cached object

// Invalidate cache (rarely needed)
delete require.cache[require.resolve("./config")];

// exports vs module.exports
exports.add = (a, b) => a + b;      // shorthand for module.exports.add
module.exports = { add, subtract }; // replaces entire exports object
// ❌ Never do: exports = {} — breaks the reference to module.exports
```

---

### 7. What are streams in Node.js?

**Answer:**
Streams are objects that let you read or write data **piece by piece (chunks)** rather than loading everything into memory at once. Essential for large files, network data, and piping.

**Four types:**
- **Readable** — source of data (file read, HTTP request)
- **Writable** — destination (file write, HTTP response)
- **Duplex** — both readable and writable (TCP socket)
- **Transform** — duplex that transforms data (gzip, encryption)

```js
const fs = require("fs");
const zlib = require("zlib");
const { Transform } = require("stream");

// Readable stream
const readable = fs.createReadStream("large.log", {
  encoding: "utf8",
  highWaterMark: 64 * 1024  // 64KB chunks (default 16KB)
});
readable.on("data", chunk => process.stdout.write(chunk));
readable.on("end", () => console.log("Done reading"));
readable.on("error", err => console.error(err));

// Writable stream
const writable = fs.createWriteStream("output.log");
writable.write("first chunk\n");
writable.write("second chunk\n");
writable.end("final chunk\n");
writable.on("finish", () => console.log("Done writing"));

// Pipe — most idiomatic and memory-efficient
fs.createReadStream("input.txt")
  .pipe(zlib.createGzip())        // transform: compress
  .pipe(fs.createWriteStream("output.txt.gz"));

// Custom Transform stream
const uppercaser = new Transform({
  transform(chunk, encoding, callback) {
    this.push(chunk.toString().toUpperCase()); // push transformed chunk
    callback(); // signal done with this chunk
  }
});

fs.createReadStream("input.txt")
  .pipe(uppercaser)
  .pipe(process.stdout);

// stream.pipeline (safer than .pipe — handles errors)
const { pipeline } = require("stream/promises");
await pipeline(
  fs.createReadStream("input.txt"),
  zlib.createGzip(),
  fs.createWriteStream("output.gz")
);

// Backpressure — write returns false when internal buffer is full
writable.on("drain", () => { /* safe to write again */ });
```

---

### 8. What is the `path` module?

**Answer:**
The `path` module provides utilities for working with file and directory paths in a cross-platform way (handles Windows `\` vs Unix `/` differences).

```js
const path = require("path");

// Joining paths (cross-platform safe)
path.join("/home", "user", "docs", "file.txt");  // "/home/user/docs/file.txt"
path.join("dir", "..", "other");                   // "other"

// Resolve — creates absolute path from CWD or given starting point
path.resolve("file.txt");                  // "/current/working/dir/file.txt"
path.resolve("/home", "user", "file.txt"); // "/home/user/file.txt"

// Parse path components
const p = "/home/user/docs/file.txt";
path.dirname(p)   // "/home/user/docs"
path.basename(p)  // "file.txt"
path.extname(p)   // ".txt"
path.basename(p, ".txt") // "file" — without extension

path.parse(p);
// { root: "/", dir: "/home/user/docs", base: "file.txt", ext: ".txt", name: "file" }

path.format({ dir: "/home", base: "file.txt" }); // "/home/file.txt"

// Is absolute?
path.isAbsolute("/home/user")  // true
path.isAbsolute("./local")     // false

// Relative path between two paths
path.relative("/home/user", "/home/user/docs/file.txt"); // "docs/file.txt"

// Separator
path.sep       // "/" on Unix, "\" on Windows
path.delimiter // ":" on Unix, ";" on Windows (used in PATH env var)

// __dirname vs process.cwd()
__dirname    // directory of the CURRENT FILE (fixed)
process.cwd() // current working directory (changes with chdir)
```

---

### 9. What are environment variables and how do you use them in Node.js?

**Answer:**
Environment variables allow configuration to be passed to the application from outside the code — enabling different settings for development, staging, and production without code changes.

```js
// Access via process.env
const PORT = process.env.PORT || 3000;
const DB_URL = process.env.DATABASE_URL;
const NODE_ENV = process.env.NODE_ENV || "development";

// Never hardcode secrets in code
// ❌ Bad
const apiKey = "sk-abc123";

// ✅ Good
const apiKey = process.env.OPENAI_API_KEY;

// Using dotenv package for local development
// npm install dotenv
require("dotenv").config(); // loads .env file into process.env
// or: import "dotenv/config" (ESM)

// .env file (NEVER commit to git)
// PORT=3000
// DATABASE_URL=mongodb://localhost:27017/mydb
// JWT_SECRET=mysecret123

// Validate required env vars at startup
const required = ["DATABASE_URL", "JWT_SECRET", "API_KEY"];
const missing = required.filter(key => !process.env[key]);
if (missing.length > 0) {
  console.error(`Missing required env vars: ${missing.join(", ")}`);
  process.exit(1);
}

// Type coercion (env vars are always strings)
const PORT = parseInt(process.env.PORT, 10);
const DEBUG = process.env.DEBUG === "true"; // string "true" → boolean
const TIMEOUT = Number(process.env.TIMEOUT) || 5000;
```

---

### 10. How do you create a basic HTTP server in Node.js?

**Answer:**

```js
const http = require("http");
const url = require("url");

const server = http.createServer((req, res) => {
  // req = IncomingMessage (readable stream)
  // res = ServerResponse (writable stream)

  const { pathname, query } = url.parse(req.url, true);
  const method = req.method; // GET, POST, PUT, DELETE

  // Route handling
  if (method === "GET" && pathname === "/") {
    res.writeHead(200, { "Content-Type": "text/html" });
    res.end("<h1>Hello World</h1>");

  } else if (method === "GET" && pathname === "/api/users") {
    res.writeHead(200, { "Content-Type": "application/json" });
    res.end(JSON.stringify({ users: [] }));

  } else if (method === "POST" && pathname === "/api/users") {
    let body = "";
    req.on("data", chunk => { body += chunk.toString(); });
    req.on("end", () => {
      const data = JSON.parse(body);
      res.writeHead(201, { "Content-Type": "application/json" });
      res.end(JSON.stringify({ created: data }));
    });

  } else {
    res.writeHead(404, { "Content-Type": "application/json" });
    res.end(JSON.stringify({ error: "Not Found" }));
  }
});

server.listen(3000, "0.0.0.0", () => {
  console.log("Server running on http://localhost:3000");
});

server.on("error", (err) => {
  console.error("Server error:", err);
});

// Graceful shutdown
process.on("SIGTERM", () => {
  server.close(() => {
    console.log("Server closed");
    process.exit(0);
  });
});
```

---

## 🟡 INTERMEDIATE

---

### 11. What is the Node.js Event Loop? How is it different from browser event loop?

**Answer:**
The Node.js event loop is built on **libuv** and has multiple **phases**, each with its own queue. This is more structured than the browser's simpler macro/micro-task model.

**Node.js Event Loop Phases (in order):**
1. **timers** — executes `setTimeout` and `setInterval` callbacks whose delay has elapsed
2. **pending callbacks** — I/O callbacks deferred from previous iteration
3. **idle, prepare** — internal use
4. **poll** — retrieve new I/O events; execute I/O callbacks (the most time is spent here)
5. **check** — `setImmediate` callbacks
6. **close callbacks** — e.g., `socket.on("close", ...)`

**Special queues (run between every phase):**
- `process.nextTick` — highest priority, runs before I/O
- `Promise.then` (microtasks) — runs after nextTick

```js
// Execution order demonstration
console.log("1 - sync");

setTimeout(() => console.log("2 - setTimeout 0"), 0);

setImmediate(() => console.log("3 - setImmediate"));

process.nextTick(() => console.log("4 - nextTick"));

Promise.resolve().then(() => console.log("5 - promise microtask"));

console.log("6 - sync");

// Output order:
// 1 - sync
// 6 - sync
// 4 - nextTick        ← nextTick queue (before I/O phases)
// 5 - promise microtask ← microtask queue
// 2 - setTimeout 0    ← timers phase (or after setImmediate sometimes)
// 3 - setImmediate    ← check phase

// setTimeout vs setImmediate ordering inside I/O callback is deterministic:
fs.readFile("file.txt", () => {
  setTimeout(() => console.log("timeout"), 0);
  setImmediate(() => console.log("immediate")); // always first inside I/O callback
});

// process.nextTick use case: ensure callback runs after current operation
function asyncRead(callback) {
  // Force async even if data is already available
  process.nextTick(() => callback(null, cachedData));
}
```

---

### 12. What is Express.js? How does middleware work?

**Answer:**
Express is the most popular Node.js web framework. Middleware are functions that have access to `req`, `res`, and `next`. They form a pipeline — each middleware can process the request and either respond or pass to the next.

```js
const express = require("express");
const app = express();

// Built-in middleware
app.use(express.json());                    // parse JSON bodies
app.use(express.urlencoded({ extended: true })); // parse form data
app.use(express.static("public"));         // serve static files

// Custom middleware — signature: (req, res, next)
const logger = (req, res, next) => {
  console.log(`${new Date().toISOString()} ${req.method} ${req.url}`);
  next(); // MUST call next() or the request hangs forever
};
app.use(logger); // applies to ALL routes

// Error-handling middleware — 4 parameters (MUST have all 4)
const errorHandler = (err, req, res, next) => {
  console.error(err.stack);
  res.status(err.status || 500).json({
    error: err.message || "Internal Server Error"
  });
};

// Route-specific middleware
const auth = (req, res, next) => {
  const token = req.headers.authorization?.split(" ")[1];
  if (!token) return res.status(401).json({ error: "Unauthorized" });
  try {
    req.user = jwt.verify(token, process.env.JWT_SECRET);
    next();
  } catch { res.status(401).json({ error: "Invalid token" }); }
};

// Routes
app.get("/", (req, res) => {
  res.json({ message: "Hello" });
});

app.get("/users/:id", auth, async (req, res, next) => {
  try {
    const user = await User.findById(req.params.id);
    if (!user) return res.status(404).json({ error: "Not found" });
    res.json(user);
  } catch (err) {
    next(err); // pass to error handler
  }
});

app.post("/users", auth, async (req, res, next) => {
  try {
    const { name, email } = req.body;
    const user = await User.create({ name, email });
    res.status(201).json(user);
  } catch (err) { next(err); }
});

// Router — organize routes by resource
const router = express.Router();
router.get("/", getAllUsers);
router.get("/:id", getUserById);
app.use("/api/users", router);

// Error handler must be LAST
app.use(errorHandler);

app.listen(3000, () => console.log("Server on port 3000"));
```

---

### 13. What is clustering in Node.js? When would you use it?

**Answer:**
Node.js runs on a single thread, so it can only use one CPU core. The `cluster` module allows you to create **child processes** (workers) that share the same server port, enabling use of all available CPU cores.

```js
const cluster = require("cluster");
const os = require("os");
const http = require("http");

const numCPUs = os.cpus().length;

if (cluster.isPrimary) {
  console.log(`Primary process ${process.pid} is running`);

  // Fork workers for each CPU core
  for (let i = 0; i < numCPUs; i++) {
    cluster.fork();
  }

  // Restart crashed workers
  cluster.on("exit", (worker, code, signal) => {
    console.log(`Worker ${worker.process.pid} died (${signal || code}). Restarting...`);
    cluster.fork();
  });

  cluster.on("online", (worker) => {
    console.log(`Worker ${worker.process.pid} is online`);
  });

} else {
  // Worker processes share the same server port
  http.createServer((req, res) => {
    res.end(`Hello from worker ${process.pid}`);
  }).listen(3000);

  console.log(`Worker ${process.pid} started`);
}

// When to use clustering:
// ✅ CPU-bound tasks (computation, image processing)
// ✅ Maximize throughput on multi-core servers
// ❌ Not helpful for I/O-bound (async handles that automatically)
// Alternative: PM2 cluster mode (production recommended)
// pm2 start app.js -i max  // auto-detects and uses all CPUs
```

---

### 14. How do you handle errors in Express.js?

**Answer:**

```js
// Async error wrapper — avoids try/catch in every route
const asyncHandler = fn => (req, res, next) => {
  Promise.resolve(fn(req, res, next)).catch(next);
};

// Custom error class
class AppError extends Error {
  constructor(message, statusCode = 500) {
    super(message);
    this.statusCode = statusCode;
    this.isOperational = true; // vs programming errors
  }
}

// Routes — throw errors or call next(err)
app.get("/users/:id", asyncHandler(async (req, res) => {
  const user = await User.findById(req.params.id);
  if (!user) throw new AppError("User not found", 404);
  res.json(user);
}));

// Global error handler (must be 4-parameter, registered last)
app.use((err, req, res, next) => {
  // Operational errors (known, expected)
  if (err.isOperational) {
    return res.status(err.statusCode).json({
      status: "error",
      message: err.message
    });
  }

  // Programming errors (unknown bugs) — don't expose details
  console.error("Unexpected error:", err);
  res.status(500).json({
    status: "error",
    message: "Something went wrong"
  });
});

// Unhandled routes (404)
app.use((req, res) => {
  res.status(404).json({ error: `Route ${req.url} not found` });
});

// Process-level error handling
process.on("uncaughtException", (err) => {
  console.error("Uncaught Exception:", err);
  process.exit(1); // must restart — process is in unknown state
});

process.on("unhandledRejection", (reason) => {
  console.error("Unhandled Rejection:", reason);
  process.exit(1);
});
```

---

### 15. What is the `EventEmitter` class?

**Answer:**
`EventEmitter` is the core of Node.js's event-driven architecture. Most Node.js core objects (streams, HTTP servers, etc.) extend `EventEmitter`. It implements the **observer/pub-sub pattern**.

```js
const EventEmitter = require("events");

// Using EventEmitter
const emitter = new EventEmitter();

// Subscribe to events
emitter.on("data", (chunk) => console.log("data:", chunk));
emitter.on("data", (chunk) => console.log("also handling data")); // multiple listeners OK

emitter.once("connect", () => console.log("connected!")); // fires only once then auto-removes

// Emit events
emitter.emit("data", "hello");       // triggers all "data" listeners
emitter.emit("connect");             // triggers once listener
emitter.emit("connect");             // fires nothing — once listener removed

// Remove listeners
const handler = (data) => console.log(data);
emitter.on("update", handler);
emitter.off("update", handler);      // remove specific listener
emitter.removeAllListeners("update"); // remove all for event
emitter.removeAllListeners();         // remove everything

// Error events — must have error listener or throws
emitter.on("error", (err) => console.error("Error:", err));
emitter.emit("error", new Error("Something failed")); // safe — caught

// Check listeners
emitter.listenerCount("data");    // number of listeners
emitter.eventNames();             // array of event names with listeners
emitter.getMaxListeners();        // default: 10 (warning if exceeded)
emitter.setMaxListeners(20);      // increase limit

// Extending EventEmitter
class Database extends EventEmitter {
  connect(url) {
    // Simulate async connection
    setTimeout(() => {
      this.emit("connect", { url });
      this.emit("ready");
    }, 100);
  }
  query(sql) {
    try {
      const result = { rows: [] };
      this.emit("query", { sql, result });
      return result;
    } catch (err) {
      this.emit("error", err);
    }
  }
}

const db = new Database();
db.on("connect", ({ url }) => console.log(`Connected to ${url}`));
db.on("ready", () => db.query("SELECT 1"));
db.connect("postgres://localhost/mydb");
```

---

### 16. What is the difference between `setTimeout`, `setImmediate`, and `process.nextTick`?

**Answer:**

| | `process.nextTick` | `Promise.then` | `setImmediate` | `setTimeout(fn,0)` |
|-|-|-|-|-|
| Queue | nextTick queue | microtask queue | check phase | timers phase |
| Priority | Highest | 2nd | After I/O | After I/O |
| When runs | After current op, before I/O | After nextTick queue | End of current loop | Next timer phase |

```js
// All four scheduled at the same time:
setTimeout(() => console.log("A - setTimeout"), 0);
setImmediate(() => console.log("B - setImmediate"));
process.nextTick(() => console.log("C - nextTick"));
Promise.resolve().then(() => console.log("D - promise"));

// Output: C, D, B, A (or C, D, A, B — setTimeout/setImmediate order varies outside I/O)

// Inside I/O callback — setImmediate ALWAYS before setTimeout
require("fs").readFile(__filename, () => {
  setTimeout(() => console.log("timeout"), 0);
  setImmediate(() => console.log("immediate")); // always first here
});

// process.nextTick use cases:
// 1. Ensure callback always async (even if data available)
function getData(cb) {
  if (cache) {
    process.nextTick(() => cb(null, cache)); // consistent async behavior
  } else {
    fetchFromDB(cb);
  }
}

// 2. Emit event after constructor (listeners attached after new)
class Server extends EventEmitter {
  constructor() {
    super();
    process.nextTick(() => this.emit("start")); // give caller time to attach listener
  }
}
const s = new Server();
s.on("start", () => console.log("started!")); // registered before emit fires
```

---

### 17. How do you implement authentication with JWT in Node.js?

**Answer:**

```js
const jwt = require("jsonwebtoken"); // npm install jsonwebtoken
const bcrypt = require("bcryptjs");  // npm install bcryptjs

const SECRET = process.env.JWT_SECRET;
const SALT_ROUNDS = 12;

// Hash password before saving
async function hashPassword(plain) {
  return bcrypt.hash(plain, SALT_ROUNDS);
}

// Verify password
async function verifyPassword(plain, hashed) {
  return bcrypt.compare(plain, hashed);
}

// Generate JWT
function generateToken(payload) {
  return jwt.sign(payload, SECRET, {
    expiresIn: "7d",     // token expires in 7 days
    issuer: "myapp",     // optional claims
    audience: "users"
  });
}

// Verify JWT
function verifyToken(token) {
  return jwt.verify(token, SECRET); // throws if invalid/expired
}

// Login route
app.post("/auth/login", async (req, res, next) => {
  try {
    const { email, password } = req.body;
    const user = await User.findOne({ email });
    if (!user || !await verifyPassword(password, user.passwordHash)) {
      return res.status(401).json({ error: "Invalid credentials" });
    }
    const token = generateToken({ userId: user.id, email: user.email });
    res.json({ token });
  } catch (err) { next(err); }
});

// Auth middleware
const authenticate = (req, res, next) => {
  const authHeader = req.headers.authorization;
  if (!authHeader?.startsWith("Bearer ")) {
    return res.status(401).json({ error: "Missing token" });
  }
  try {
    const token = authHeader.split(" ")[1];
    req.user = verifyToken(token); // decoded payload
    next();
  } catch (err) {
    return res.status(401).json({ error: "Invalid or expired token" });
  }
};

// Protected route
app.get("/profile", authenticate, (req, res) => {
  res.json({ user: req.user });
});

// Refresh token pattern
app.post("/auth/refresh", async (req, res) => {
  const { refreshToken } = req.body;
  const payload = verifyToken(refreshToken);
  const newToken = generateToken({ userId: payload.userId });
  res.json({ token: newToken });
});
```

---

### 18. What is rate limiting and how do you implement it?

**Answer:**
Rate limiting restricts how many requests a client can make in a time window. Prevents abuse, DoS attacks, and API overuse.

```js
const rateLimit = require("express-rate-limit"); // npm install express-rate-limit
const RedisStore = require("rate-limit-redis");   // for distributed systems

// Basic in-memory rate limiter
const limiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 100,                  // max 100 requests per window per IP
  message: { error: "Too many requests, please try again later" },
  standardHeaders: true,     // return rate limit info in headers
  legacyHeaders: false,
  handler: (req, res, next, options) => {
    res.status(429).json({ error: "Rate limit exceeded", retryAfter: options.windowMs });
  }
});
app.use("/api/", limiter);

// Stricter limiter for auth routes
const authLimiter = rateLimit({
  windowMs: 60 * 60 * 1000, // 1 hour
  max: 5,                    // max 5 login attempts per hour
  skipSuccessfulRequests: true // don't count successful logins
});
app.use("/auth/login", authLimiter);

// Custom sliding window rate limiter (manual implementation)
const requestCounts = new Map();
function slidingWindowLimiter(limit, windowMs) {
  return (req, res, next) => {
    const key = req.ip;
    const now = Date.now();
    const windowStart = now - windowMs;

    if (!requestCounts.has(key)) requestCounts.set(key, []);
    const timestamps = requestCounts.get(key).filter(t => t > windowStart);
    timestamps.push(now);
    requestCounts.set(key, timestamps);

    if (timestamps.length > limit) {
      return res.status(429).json({ error: "Rate limit exceeded" });
    }
    next();
  };
}
```

---

## 🔴 ADVANCED

---

### 19. How does Node.js handle CPU-intensive tasks?

**Answer:**
Node.js is single-threaded, so CPU-intensive work blocks the event loop and makes the server unresponsive. Solutions:

```js
// Problem: blocks event loop for ~2 seconds
app.get("/compute", (req, res) => {
  const result = heavyComputation(); // all other requests wait!
  res.json({ result });
});

// Solution 1: Worker Threads (Node.js 12+)
const { Worker, isMainThread, parentPort, workerData } = require("worker_threads");

// main.js
app.get("/compute", (req, res) => {
  const worker = new Worker("./worker.js", {
    workerData: { input: req.query.n }
  });
  worker.on("message", result => res.json({ result }));
  worker.on("error", err => res.status(500).json({ error: err.message }));
  worker.on("exit", code => { if (code !== 0) console.error("Worker exited:", code); });
});

// worker.js
if (!isMainThread) {
  const { input } = workerData;
  const result = heavyComputation(input); // runs in separate thread
  parentPort.postMessage(result);
}

// Solution 2: Worker thread pool
const { StaticPool } = require("node-worker-threads-pool"); // npm package
const pool = new StaticPool({
  size: 4,
  task: "./worker.js"
});
const result = await pool.exec(data);

// Solution 3: Child process
const { fork } = require("child_process");
const child = fork("./heavy-task.js");
child.send({ data: inputData });
child.on("message", result => res.json(result));

// Solution 4: Offload to microservice
// Send to a Python/Rust service optimized for computation
```

---

### 20. What is graceful shutdown and how do you implement it?

**Answer:**
Graceful shutdown ensures in-flight requests complete before the server stops. Critical for zero-downtime deployments and clean process termination (Kubernetes, PM2 restarts, etc.).

```js
const express = require("express");
const app = express();

let isShuttingDown = false;

// Track active connections
const activeConnections = new Set();

const server = app.listen(3000, () => {
  console.log("Server started on port 3000");
});

// Track open connections
server.on("connection", (socket) => {
  activeConnections.add(socket);
  socket.on("close", () => activeConnections.delete(socket));
});

// Health check — load balancers should stop sending traffic
app.get("/health", (req, res) => {
  if (isShuttingDown) {
    return res.status(503).json({ status: "shutting_down" });
  }
  res.json({ status: "ok" });
});

// Graceful shutdown function
async function gracefulShutdown(signal) {
  console.log(`\n${signal} received. Starting graceful shutdown...`);
  isShuttingDown = true;

  // 1. Stop accepting new connections
  server.close(async () => {
    console.log("HTTP server closed");

    try {
      // 2. Close database connections
      await db.end();
      console.log("Database connection closed");

      // 3. Flush message queues
      await messageQueue.close();

      // 4. Final cleanup
      console.log("Graceful shutdown complete");
      process.exit(0);
    } catch (err) {
      console.error("Error during shutdown:", err);
      process.exit(1);
    }
  });

  // Destroy lingering connections
  for (const socket of activeConnections) {
    socket.destroy();
  }

  // Force exit if graceful shutdown takes too long
  setTimeout(() => {
    console.error("Could not close connections in time, forcefully shutting down");
    process.exit(1);
  }, 30000).unref(); // unref prevents this timer from keeping process alive
}

process.on("SIGTERM", () => gracefulShutdown("SIGTERM")); // Docker stop, k8s termination
process.on("SIGINT", () => gracefulShutdown("SIGINT"));   // Ctrl+C
```

---

### 21. What is the `child_process` module?

**Answer:**
`child_process` allows Node.js to spawn sub-processes — run shell commands, other Node.js scripts, or any executable. Four methods: `spawn`, `exec`, `execFile`, `fork`.

```js
const { spawn, exec, execFile, fork } = require("child_process");

// exec — run shell command, buffers output, good for small output
exec("ls -la", (err, stdout, stderr) => {
  if (err) return console.error(err);
  console.log(stdout);
});

// exec as promise
const { promisify } = require("util");
const execAsync = promisify(exec);
const { stdout } = await execAsync("git log --oneline -5");

// spawn — streaming output, better for large output or long-running processes
const ls = spawn("ls", ["-la", "/home"]);
ls.stdout.on("data", data => process.stdout.write(data));
ls.stderr.on("data", data => process.stderr.write(data));
ls.on("close", code => console.log(`Process exited with code ${code}`));

// execFile — like exec but directly runs file (safer, no shell injection risk)
execFile("node", ["--version"], (err, stdout) => console.log(stdout));

// fork — specifically for Node.js child processes, sets up IPC channel
const child = fork("./worker.js", { silent: false });
child.send({ task: "compute", data: 42 }); // send message to child
child.on("message", result => console.log("Result:", result));
child.on("error", err => console.error("Fork error:", err));
child.on("exit", (code, signal) => console.log(`Exited: ${code} ${signal}`));

// worker.js (the forked process)
process.on("message", ({ task, data }) => {
  const result = heavyComputation(data);
  process.send({ result }); // send back to parent
});

// Security: never pass user input directly to exec (shell injection!)
// ❌ exec(`ls ${userInput}`) — dangerous
// ✅ spawn("ls", [userInput]) — spawn with array args is safe
```

---

### 22. What are common Node.js security best practices?

**Answer:**

```js
const helmet = require("helmet");         // npm install helmet
const cors = require("cors");             // npm install cors
const mongoSanitize = require("express-mongo-sanitize");
const xss = require("xss-clean");

// 1. Helmet — sets security HTTP headers
app.use(helmet()); // adds: X-Frame-Options, X-XSS-Protection, CSP, HSTS, etc.

// 2. CORS — control which origins can access your API
app.use(cors({
  origin: ["https://yourdomain.com", "https://app.yourdomain.com"],
  credentials: true,
  methods: ["GET","POST","PUT","DELETE"],
  allowedHeaders: ["Content-Type","Authorization"]
}));

// 3. Sanitize user input — prevent NoSQL injection
app.use(mongoSanitize()); // removes $ and . from req.body, params, query

// 4. Prevent XSS
app.use(xss()); // sanitizes req.body HTML

// 5. Rate limiting (see Q18)

// 6. Limit request body size
app.use(express.json({ limit: "10kb" })); // prevent large payload attacks

// 7. Parameterized queries — prevent SQL injection
// ❌ Never:
db.query(`SELECT * FROM users WHERE id = ${userId}`);
// ✅ Always use parameterized queries:
db.query("SELECT * FROM users WHERE id = $1", [userId]);

// 8. Never expose stack traces in production
if (err.isOperational) {
  res.status(err.statusCode).json({ error: err.message });
} else {
  console.error(err); // log internally
  res.status(500).json({ error: "Internal Server Error" }); // generic to client
}

// 9. Environment variables for secrets
const secret = process.env.JWT_SECRET; // never hardcode

// 10. Dependency security
// npm audit            — check for vulnerabilities
// npm audit fix        — auto-fix
// Use Snyk or Dependabot for ongoing monitoring

// 11. Avoid eval, new Function, child_process with user input
// 12. Set proper file permissions, use principle of least privilege
```

---

### 23. How does Node.js handle memory leaks? How do you detect and fix them?

**Answer:**

```js
// Common memory leak patterns:

// 1. Global variables that grow unboundedly
const globalCache = {}; // grows forever
function leaky(key, value) {
  globalCache[key] = value; // never cleaned up
}
// Fix: use TTL-based cache or WeakMap

// 2. Event listeners not removed
class Connection extends EventEmitter {
  subscribe() {
    // ❌ If subscribe() is called multiple times, listeners pile up
    eventBus.on("update", this.handleUpdate.bind(this));
  }
  // Fix:
  subscribe() {
    this.boundHandler = this.handleUpdate.bind(this);
    eventBus.on("update", this.boundHandler);
  }
  unsubscribe() {
    eventBus.off("update", this.boundHandler);
  }
}

// 3. Closures retaining large data
function createProcessor() {
  const HUGE_DATA = new Array(1000000).fill("x"); // 1M strings
  return function process(item) {
    return HUGE_DATA.includes(item); // HUGE_DATA never GC'd
  };
}
// Fix: only retain what's needed

// 4. Timers not cleared
function startPolling() {
  const id = setInterval(() => fetchData(), 1000);
  return () => clearInterval(id); // return cleanup function
}

// Detection tools:
// --inspect flag + Chrome DevTools memory profiler
node --inspect app.js

// Heap snapshot
const v8 = require("v8");
const heapSnapshot = v8.writeHeapSnapshot(); // write snapshot to file

// Monitor memory
setInterval(() => {
  const { heapUsed, heapTotal } = process.memoryUsage();
  const used = Math.round(heapUsed / 1024 / 1024);
  const total = Math.round(heapTotal / 1024 / 1024);
  if (used > 500) console.warn(`High memory: ${used}MB / ${total}MB`);
}, 30000);

// clinic.js — production profiling
// npm install -g clinic
// clinic doctor -- node app.js
```

---

### 24. How do you scale a Node.js application?

**Answer:**

```
Scaling strategies (from simple to complex):

Vertical scaling: Add more RAM/CPU to existing server
Horizontal scaling: Add more server instances + load balancer

1. Cluster module / PM2 — use all CPU cores
2. Stateless design — store sessions in Redis (not memory)
3. Load balancer — nginx, AWS ALB, distribute requests
4. Caching — Redis for hot data, CDN for static assets
5. Microservices — split into smaller independent services
6. Message queues — decouple heavy async work (Bull, RabbitMQ, Kafka)
7. Database optimization — connection pooling, read replicas, indexes
```

```js
// PM2 cluster mode (easiest way to use all cores)
// pm2 start app.js -i max    # one process per CPU
// pm2 start app.js -i 4      # exactly 4 processes

// Redis for shared state (sessions, cache, rate limiting)
const redis = require("ioredis");
const session = require("express-session");
const RedisStore = require("connect-redis").default;

const redisClient = new redis(process.env.REDIS_URL);
app.use(session({
  store: new RedisStore({ client: redisClient }),
  secret: process.env.SESSION_SECRET,
  resave: false,
  saveUninitialized: false,
  cookie: { secure: true, maxAge: 24 * 60 * 60 * 1000 }
}));

// Job queue with Bull
const Queue = require("bull");
const emailQueue = new Queue("email", process.env.REDIS_URL);

// Producer
emailQueue.add({ to: "user@example.com", subject: "Welcome" });

// Consumer (can run on separate process/server)
emailQueue.process(async (job) => {
  await sendEmail(job.data);
});

// Database connection pooling
const { Pool } = require("pg");
const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
  max: 20,           // max connections in pool
  idleTimeoutMillis: 30000,
  connectionTimeoutMillis: 2000
});
```

---

## 💡 QUICK-FIRE ANSWERS

| Question | Answer |
|----------|--------|
| What is libuv? | C library that provides Node.js's async I/O, thread pool, and event loop. Handles OS-level async operations. |
| What is the thread pool in Node.js? | libuv maintains a thread pool (default 4 threads) for blocking operations like file I/O, DNS, crypto — keeping the event loop free. |
| `__dirname` vs `process.cwd()`? | `__dirname` = directory of the current JS file (always fixed). `process.cwd()` = current working directory when Node was started (can change). |
| What is `nodemon`? | Dev tool that auto-restarts Node.js server on file changes. `npm install -D nodemon` |
| What is REPL in Node.js? | Read-Eval-Print-Loop — the interactive shell. Run `node` with no args to enter it. |
| What is `Buffer`? | Global class for handling binary data. Used with streams, file I/O, crypto. `Buffer.from("hello")`, `buf.toString("utf8")` |
| Difference between `path.join` and `path.resolve`? | `path.join` concatenates segments with OS separator. `path.resolve` builds an absolute path (from CWD if no absolute segment given). |
| What is `os` module? | Provides OS-level info: `os.cpus()`, `os.totalmem()`, `os.freemem()`, `os.platform()`, `os.homedir()`, `os.hostname()` |
| What is `util.promisify`? | Converts callback-style functions to Promise-based. `const readFile = util.promisify(fs.readFile)` |
| How to share data between cluster workers? | Use Redis, a shared database, or the IPC channel. Workers don't share memory. |
