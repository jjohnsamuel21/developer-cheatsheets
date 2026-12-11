# Node.js & Express.js Interview Cheatsheet

> From event loop internals to production-ready REST APIs — everything you need for the interview

---

## 1. Node.js Core — The Event Loop

Node.js is **single-threaded** but handles concurrency through the **event loop** and **non-blocking I/O** via libuv.

```
Event Loop Phases (in order):
┌──────────────────────────┐
│  1. timers               │  ← setTimeout, setInterval callbacks
│  2. pending callbacks    │  ← I/O errors deferred to next loop
│  3. idle, prepare        │  ← internal use
│  4. poll                 │  ← I/O callbacks (fs, net, etc.) — blocks here waiting
│  5. check                │  ← setImmediate callbacks
│  6. close callbacks      │  ← socket.on('close', ...) etc.
└──────────────────────────┘

Between each phase:
  → process.nextTick() queue (all of them)
  → Promise microtask queue (all of them)
```

```js
// Execution order example
console.log("1 - sync");

setTimeout(() => console.log("5 - setTimeout"), 0);

setImmediate(() => console.log("6 - setImmediate"));

Promise.resolve().then(() => console.log("3 - Promise microtask"));

process.nextTick(() => console.log("2 - nextTick"));

console.log("4 - sync end? No — wait...")
// Actually: 1, then sync runs out, then nextTick, then Promise, then setTimeout/setImmediate

// ACTUAL OUTPUT:
// 1 - sync
// 4 - sync end? No — wait...  (this line actually says "4 - sync end")
// 2 - nextTick
// 3 - Promise microtask
// 5 - setTimeout
// 6 - setImmediate

// Key rule: nextTick > Promise microtasks > macrotasks (setTimeout/setImmediate)
```

```js
// process object
process.argv          // ['node', 'script.js', ...args]
process.env           // environment variables
process.cwd()         // current working directory
process.exit(0)       // exit with code 0 (success)
process.pid           // process ID
process.version       // Node version, e.g., 'v20.0.0'
process.memoryUsage() // { rss, heapTotal, heapUsed, external }

// Global objects
global.setTimeout, global.clearTimeout
global.setInterval, global.clearInterval
global.setImmediate, global.clearImmediate
global.process
global.Buffer
global.__filename     // only in CommonJS
global.__dirname      // only in CommonJS
```

---

## 2. Module System

```js
// ── CommonJS (CJS) ──────────────────────────────
// Synchronous, default in Node.js

// Export
module.exports = { greet, add };         // Named exports as object
module.exports = function greet() {};    // Default export (single value)
exports.greet = function() {};           // Shorthand (same as module.exports.greet)
// ⚠️  Never do: exports = {} — breaks the reference to module.exports

// Import
const { greet, add } = require('./utils');
const utils = require('./utils');
const path = require('path');            // Built-in module
const express = require('express');      // node_modules

// Module caching — require() caches on first load
const a = require('./module');   // loads & caches
const b = require('./module');   // returns cached version (same object)
// a === b → true

// __dirname and __filename
console.log(__dirname);   // /absolute/path/to/current/directory
console.log(__filename);  // /absolute/path/to/current/file.js

// ── ES Modules (ESM) ────────────────────────────
// Asynchronous, requires .mjs extension or "type": "module" in package.json

// Export
export const greet = () => {};
export default class MyClass {}

// Import
import { greet } from './utils.js';   // Note: .js extension required in ESM!
import MyClass from './myclass.js';
import * as utils from './utils.js';

// Dynamic import (works in both CJS and ESM)
const module = await import('./heavy-module.js');

// __dirname equivalent in ESM
import { fileURLToPath } from 'url';
import { dirname } from 'path';
const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);
```

---

## 3. npm & package.json

```json
{
  "name": "my-app",
  "version": "1.0.0",
  "main": "index.js",
  "type": "module",
  "scripts": {
    "start": "node index.js",
    "dev": "nodemon index.js",
    "test": "jest --coverage",
    "build": "tsc",
    "lint": "eslint ."
  },
  "dependencies": {
    "express": "^4.18.2"
  },
  "devDependencies": {
    "nodemon": "^3.0.0",
    "jest": "^29.0.0"
  },
  "engines": { "node": ">=18.0.0" }
}
```

```bash
# Semver: MAJOR.MINOR.PATCH
# ^4.18.2 — accepts >=4.18.2 <5.0.0  (minor and patch updates)
# ~4.18.2 — accepts >=4.18.2 <4.19.0 (patch updates only)
# 4.18.2  — exact version only

npm install express            # Add to dependencies
npm install -D jest            # Add to devDependencies
npm install -g nodemon         # Global install
npm ci                         # Clean install from package-lock.json (use in CI)
npm update                     # Update all packages within semver range
npm audit                      # Check for vulnerabilities
npm outdated                   # Show outdated packages
npx create-react-app my-app    # Run a CLI tool without global install
```

---

## 4. Node.js Built-ins

```js
// ── fs (File System) ────────────────────────────
const fs = require('fs');
const fsp = require('fs').promises;  // or: require('fs/promises')

// Sync (blocks event loop — avoid in servers)
const data = fs.readFileSync('./file.txt', 'utf8');
fs.writeFileSync('./out.txt', 'hello');

// Callback (old style)
fs.readFile('./file.txt', 'utf8', (err, data) => {
    if (err) throw err;
    console.log(data);
});

// Promise (preferred)
const data = await fsp.readFile('./file.txt', 'utf8');
await fsp.writeFile('./out.txt', data);
await fsp.mkdir('./newdir', { recursive: true });
await fsp.rename('./old.txt', './new.txt');
const files = await fsp.readdir('./');
const stat = await fsp.stat('./file.txt');  // size, mtime, isDirectory(), etc.
await fsp.unlink('./file.txt');

// ── path ─────────────────────────────────────────
const path = require('path');
path.join('/users', 'alice', 'docs')     // '/users/alice/docs'
path.resolve('src', 'utils.js')         // Absolute path from cwd
path.dirname('/users/alice/file.js')    // '/users/alice'
path.basename('/users/alice/file.js')   // 'file.js'
path.extname('file.js')                 // '.js'
path.parse('/users/alice/file.js')      // { root, dir, base, ext, name }

// ── http ─────────────────────────────────────────
const http = require('http');

const server = http.createServer((req, res) => {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ hello: 'world' }));
});
server.listen(3000, () => console.log('Listening on port 3000'));

// ── EventEmitter ─────────────────────────────────
const { EventEmitter } = require('events');

class MyEmitter extends EventEmitter {}
const emitter = new MyEmitter();

emitter.on('data', (chunk) => console.log('received:', chunk));
emitter.once('connect', () => console.log('connected — fires once'));
emitter.emit('data', 'hello');
emitter.removeListener('data', handler);
emitter.removeAllListeners('data');

// ── Streams ──────────────────────────────────────
const { Readable, Writable, Transform, pipeline } = require('stream');
const { promisify } = require('util');
const pipelineAsync = promisify(pipeline);

// Pipe file through gzip
const zlib = require('zlib');
await pipelineAsync(
    fs.createReadStream('./input.txt'),
    zlib.createGzip(),
    fs.createWriteStream('./output.txt.gz'),
);

// Custom transform stream
class UpperCaseTransform extends Transform {
    _transform(chunk, encoding, callback) {
        this.push(chunk.toString().toUpperCase());
        callback();
    }
}

// ── crypto ────────────────────────────────────────
const crypto = require('crypto');

// Hash
const hash = crypto.createHash('sha256').update('data').digest('hex');

// HMAC
const hmac = crypto.createHmac('sha256', 'secret').update('data').digest('hex');

// Random bytes (for tokens, IDs)
const token = crypto.randomBytes(32).toString('hex');

// UUID
const { randomUUID } = require('crypto');
const id = randomUUID();  // Node 14.17+

// ── child_process ─────────────────────────────────
const { exec, spawn, execFile } = require('child_process');
const { promisify } = require('util');
const execAsync = promisify(exec);

const { stdout } = await execAsync('ls -la');

// spawn — stream output, better for long-running processes
const ls = spawn('ls', ['-la']);
ls.stdout.on('data', (data) => process.stdout.write(data));
ls.on('close', (code) => console.log(`exited with ${code}`));
```

---

## 5. Express Basics

```js
const express = require('express');
const app = express();

// Built-in middleware
app.use(express.json());                        // Parse JSON bodies
app.use(express.urlencoded({ extended: true })); // Parse form data
app.use(express.static('public'));              // Serve static files

// Routing
app.get('/users', handler);
app.post('/users', handler);
app.put('/users/:id', handler);
app.patch('/users/:id', handler);
app.delete('/users/:id', handler);
app.all('/users', handler);     // All HTTP methods

// Request object
app.get('/users/:id', (req, res) => {
    req.params.id           // Path params: /users/42 → "42"
    req.query.search        // Query string: ?search=foo → "foo"
    req.body.name           // JSON/form body (requires middleware)
    req.headers['x-api-key'] // Request headers
    req.method              // "GET", "POST", etc.
    req.url                 // "/users/42?q=foo"
    req.path                // "/users/42"
    req.ip                  // Client IP
    req.cookies             // Requires cookie-parser middleware
});

// Response object
app.get('/example', (req, res) => {
    res.status(200).json({ message: 'ok' });
    res.send('plain text');
    res.sendFile('/absolute/path/to/file.html');
    res.redirect(301, '/new-path');
    res.set('X-Custom-Header', 'value');
    res.cookie('token', 'abc123', { httpOnly: true, maxAge: 3600000 });
    res.clearCookie('token');
    res.end();          // No body
});

// Start server with graceful shutdown
const server = app.listen(3000, () => console.log('Server on port 3000'));

process.on('SIGTERM', () => {
    server.close(() => {
        console.log('Server closed gracefully');
        process.exit(0);
    });
});
```

---

## 6. Middleware

```js
// Middleware signature: (req, res, next) => void
// Must call next() or send a response — otherwise request hangs

// Application-level middleware
app.use((req, res, next) => {
    console.log(`${req.method} ${req.path}`);
    next();   // Pass to next middleware/route
});

// Route-level middleware
app.get('/protected', authenticate, authorize('admin'), handler);

// Async middleware wrapper — prevents unhandled rejections
const asyncHandler = (fn) => (req, res, next) =>
    Promise.resolve(fn(req, res, next)).catch(next);

// Request logger
const logger = (req, res, next) => {
    const start = Date.now();
    res.on('finish', () => {
        console.log(`${req.method} ${req.path} ${res.statusCode} ${Date.now() - start}ms`);
    });
    next();
};

// Auth middleware
const authenticate = asyncHandler(async (req, res, next) => {
    const token = req.headers.authorization?.split(' ')[1];
    if (!token) return res.status(401).json({ error: 'No token' });

    const payload = jwt.verify(token, process.env.JWT_SECRET);
    req.user = await User.findById(payload.sub);
    if (!req.user) return res.status(401).json({ error: 'User not found' });
    next();
});

// Role-based authorization
const authorize = (...roles) => (req, res, next) => {
    if (!roles.includes(req.user.role)) {
        return res.status(403).json({ error: 'Forbidden' });
    }
    next();
};

// Error middleware — MUST have 4 parameters
app.use((err, req, res, next) => {
    console.error(err.stack);
    res.status(err.statusCode || 500).json({
        error: err.message || 'Internal server error',
    });
});
// ⚠️ Error middleware must be registered LAST, after all routes
```

---

## 7. Router

```js
// routes/users.js
const router = require('express').Router();

// Middleware specific to this router
router.use(authenticate);

router.get('/', asyncHandler(async (req, res) => {
    const users = await User.findAll({ limit: req.query.limit || 10 });
    res.json(users);
}));

router.get('/:id', asyncHandler(async (req, res) => {
    const user = await User.findById(req.params.id);
    if (!user) throw new AppError('User not found', 404);
    res.json(user);
}));

router.post('/', validate(createUserSchema), asyncHandler(async (req, res) => {
    const user = await User.create(req.body);
    res.status(201).json(user);
}));

router.route('/:id')
    .put(asyncHandler(updateUser))
    .delete(asyncHandler(deleteUser));

module.exports = router;

// main.js — mount routers
app.use('/api/v1/users', require('./routes/users'));
app.use('/api/v1/posts', require('./routes/posts'));
app.use('/api/v1/auth', require('./routes/auth'));
```

---

## 8. Error Handling

```js
// Custom error class
class AppError extends Error {
    constructor(message, statusCode, code) {
        super(message);
        this.statusCode = statusCode;
        this.code = code || 'APP_ERROR';
        this.isOperational = true;  // Distinguish from programmer errors
        Error.captureStackTrace(this, this.constructor);
    }
}

// Specific error types
class NotFoundError extends AppError {
    constructor(resource) {
        super(`${resource} not found`, 404, 'NOT_FOUND');
    }
}

class ValidationError extends AppError {
    constructor(message) {
        super(message, 400, 'VALIDATION_ERROR');
    }
}

// Global error handler middleware
const errorHandler = (err, req, res, next) => {
    // Mongoose validation error
    if (err.name === 'ValidationError') {
        return res.status(400).json({
            error: 'VALIDATION_ERROR',
            details: Object.values(err.errors).map(e => e.message),
        });
    }

    // Mongoose duplicate key
    if (err.code === 11000) {
        const field = Object.keys(err.keyValue)[0];
        return res.status(409).json({
            error: 'DUPLICATE_ERROR',
            message: `${field} already exists`,
        });
    }

    // JWT errors
    if (err.name === 'JsonWebTokenError') {
        return res.status(401).json({ error: 'INVALID_TOKEN' });
    }

    // Operational errors (safe to expose)
    if (err.isOperational) {
        return res.status(err.statusCode).json({
            error: err.code,
            message: err.message,
        });
    }

    // Programmer errors (don't leak details)
    console.error('UNHANDLED ERROR:', err);
    res.status(500).json({ error: 'INTERNAL_ERROR', message: 'Something went wrong' });
};

app.use(errorHandler); // Register last

// Handle unhandled rejections (outside Express)
process.on('unhandledRejection', (reason, promise) => {
    console.error('Unhandled Rejection at:', promise, 'reason:', reason);
    process.exit(1); // Let process manager restart
});

process.on('uncaughtException', (err) => {
    console.error('Uncaught Exception:', err);
    process.exit(1);
});
```

---

## 9. Authentication — JWT & bcrypt

```js
// npm install jsonwebtoken bcryptjs cookie-parser

const jwt = require('jsonwebtoken');
const bcrypt = require('bcryptjs');

const JWT_SECRET = process.env.JWT_SECRET;   // Min 32 chars
const JWT_EXPIRES = '15m';                   // Access token short-lived
const REFRESH_EXPIRES = '7d';

// Hash password
async function hashPassword(password) {
    const salt = await bcrypt.genSalt(12);   // 12 rounds — balance security/speed
    return bcrypt.hash(password, salt);
}

async function verifyPassword(plain, hashed) {
    return bcrypt.compare(plain, hashed);
}

// Create tokens
function createAccessToken(userId) {
    return jwt.sign({ sub: userId }, JWT_SECRET, { expiresIn: JWT_EXPIRES });
}

function createRefreshToken(userId) {
    return jwt.sign({ sub: userId }, process.env.REFRESH_SECRET, { expiresIn: REFRESH_EXPIRES });
}

// Login route
app.post('/auth/login', asyncHandler(async (req, res) => {
    const { email, password } = req.body;

    const user = await User.findOne({ email }).select('+password'); // Include hidden field
    if (!user || !(await verifyPassword(password, user.password))) {
        throw new AppError('Invalid email or password', 401);
    }

    const accessToken = createAccessToken(user._id);
    const refreshToken = createRefreshToken(user._id);

    // Store refresh token in httpOnly cookie (more secure than localStorage)
    res.cookie('refreshToken', refreshToken, {
        httpOnly: true,
        secure: process.env.NODE_ENV === 'production',
        sameSite: 'strict',
        maxAge: 7 * 24 * 60 * 60 * 1000,  // 7 days
    });

    res.json({ accessToken, user: { id: user._id, email: user.email } });
}));

// Refresh access token
app.post('/auth/refresh', asyncHandler(async (req, res) => {
    const token = req.cookies.refreshToken;
    if (!token) throw new AppError('No refresh token', 401);

    const payload = jwt.verify(token, process.env.REFRESH_SECRET);
    const user = await User.findById(payload.sub);
    if (!user) throw new AppError('User not found', 401);

    res.json({ accessToken: createAccessToken(user._id) });
}));
```

---

## 10. Database Patterns — Mongoose

```js
// npm install mongoose

const mongoose = require('mongoose');

// Connection with options
await mongoose.connect(process.env.MONGODB_URI, {
    maxPoolSize: 10,          // Connection pool
    serverSelectionTimeoutMS: 5000,
    socketTimeoutMS: 45000,
});

// Schema definition
const userSchema = new mongoose.Schema({
    email: {
        type: String,
        required: [true, 'Email is required'],
        unique: true,
        lowercase: true,
        trim: true,
        match: [/\S+@\S+\.\S+/, 'Invalid email'],
    },
    name: { type: String, required: true, minlength: 2, maxlength: 50 },
    password: { type: String, required: true, select: false },  // Hidden by default
    role: { type: String, enum: ['user', 'admin'], default: 'user' },
    createdAt: { type: Date, default: Date.now },
    posts: [{ type: mongoose.Schema.Types.ObjectId, ref: 'Post' }],
}, {
    timestamps: true,    // Auto createdAt/updatedAt
    toJSON: { virtuals: true },
    toObject: { virtuals: true },
});

// Indexes
userSchema.index({ email: 1 }, { unique: true });
userSchema.index({ role: 1, createdAt: -1 });

// Virtual fields
userSchema.virtual('fullProfile').get(function() {
    return `${this.name} <${this.email}>`;
});

// Instance methods
userSchema.methods.toPublicJSON = function() {
    return { id: this._id, name: this.name, email: this.email };
};

// Static methods
userSchema.statics.findByEmail = function(email) {
    return this.findOne({ email: email.toLowerCase() });
};

// Pre-save hook (middleware)
userSchema.pre('save', async function(next) {
    if (!this.isModified('password')) return next();
    this.password = await bcrypt.hash(this.password, 12);
    next();
});

// Post-save hook
userSchema.post('save', function(doc) {
    console.log(`User ${doc.email} saved`);
});

const User = mongoose.model('User', userSchema);

// CRUD operations
const user = await User.create({ email: 'a@a.com', name: 'Alice', password: 'pass' });

const users = await User
    .find({ role: 'user' })
    .select('name email -_id')    // Include name, email; exclude _id
    .sort({ createdAt: -1 })
    .skip(0)
    .limit(10)
    .lean();                      // Returns plain JS objects (faster, no Mongoose methods)

const user = await User.findById(id).populate('posts', 'title createdAt');

await User.findByIdAndUpdate(id, { name: 'Bob' }, { new: true, runValidators: true });
await User.findByIdAndDelete(id);

// Transactions
const session = await mongoose.startSession();
session.startTransaction();
try {
    await User.create([{ email: 'a@b.com', name: 'A' }], { session });
    await Post.deleteMany({ userId: id }, { session });
    await session.commitTransaction();
} catch (err) {
    await session.abortTransaction();
    throw err;
} finally {
    session.endSession();
}
```

---

## 11. REST API Design

```js
// Resource naming: nouns, plural, hierarchical
GET    /api/v1/users           → List users
POST   /api/v1/users           → Create user
GET    /api/v1/users/:id       → Get user
PUT    /api/v1/users/:id       → Full update
PATCH  /api/v1/users/:id       → Partial update
DELETE /api/v1/users/:id       → Delete user
GET    /api/v1/users/:id/posts → User's posts (sub-resource)

// Status codes
200 OK              → GET/PUT/PATCH success
201 Created         → POST success (include Location header)
204 No Content      → DELETE success
400 Bad Request     → Invalid input
401 Unauthorized    → Not authenticated
403 Forbidden       → Authenticated but not authorized
404 Not Found       → Resource doesn't exist
409 Conflict        → Duplicate resource
422 Unprocessable   → Validation error
429 Too Many Req    → Rate limited
500 Server Error    → Unexpected error

// Pagination
GET /users?page=2&limit=20                     // Page-based
GET /users?cursor=eyJpZCI6MTAwfQ&limit=20      // Cursor-based (better for large datasets)

const paginate = asyncHandler(async (req, res) => {
    const page = parseInt(req.query.page) || 1;
    const limit = Math.min(parseInt(req.query.limit) || 10, 100);
    const skip = (page - 1) * limit;

    const [data, total] = await Promise.all([
        User.find().skip(skip).limit(limit).lean(),
        User.countDocuments(),
    ]);

    res.json({
        data,
        pagination: {
            page,
            limit,
            total,
            pages: Math.ceil(total / limit),
            hasNext: page * limit < total,
        },
    });
});

// Filtering and sorting
GET /users?role=admin&sort=-createdAt&fields=name,email

const { role, sort, fields } = req.query;
let query = User.find();
if (role) query = query.where({ role });
if (sort) query = query.sort(sort.replace(',', ' '));
if (fields) query = query.select(fields.replace(',', ' '));
```

---

## 12. Validation

```js
// Option 1: express-validator
const { body, param, query, validationResult } = require('express-validator');

const validateCreateUser = [
    body('email').isEmail().normalizeEmail(),
    body('name').trim().isLength({ min: 2, max: 50 }),
    body('password').isLength({ min: 8 }).matches(/[A-Z]/),
    body('age').optional().isInt({ min: 0, max: 150 }),
];

const validate = (req, res, next) => {
    const errors = validationResult(req);
    if (!errors.isEmpty()) {
        return res.status(422).json({ errors: errors.array() });
    }
    next();
};

app.post('/users', validateCreateUser, validate, asyncHandler(createUser));

// Option 2: Joi
const Joi = require('joi');

const createUserSchema = Joi.object({
    email: Joi.string().email().required(),
    name: Joi.string().min(2).max(50).required(),
    password: Joi.string().min(8).pattern(/[A-Z]/).required(),
    age: Joi.number().integer().min(0).max(150),
});

const validateJoi = (schema) => (req, res, next) => {
    const { error, value } = schema.validate(req.body, { abortEarly: false });
    if (error) {
        return res.status(422).json({
            errors: error.details.map(d => ({ field: d.path.join('.'), message: d.message }))
        });
    }
    req.body = value;  // Use sanitized values
    next();
};

app.post('/users', validateJoi(createUserSchema), createUser);
```

---

## 13. File Upload — multer

```js
const multer = require('multer');
const path = require('path');

// Disk storage
const storage = multer.diskStorage({
    destination: (req, file, cb) => cb(null, 'uploads/'),
    filename: (req, file, cb) => {
        const uniqueName = `${Date.now()}-${Math.round(Math.random() * 1e9)}${path.extname(file.originalname)}`;
        cb(null, uniqueName);
    },
});

// File filter
const fileFilter = (req, file, cb) => {
    const allowedTypes = ['image/jpeg', 'image/png', 'image/webp'];
    if (allowedTypes.includes(file.mimetype)) {
        cb(null, true);   // Accept
    } else {
        cb(new AppError('Invalid file type', 400), false);  // Reject
    }
};

const upload = multer({
    storage,
    fileFilter,
    limits: { fileSize: 5 * 1024 * 1024 },  // 5MB
});

// Routes
app.post('/upload/avatar', upload.single('avatar'), (req, res) => {
    // req.file: { fieldname, originalname, mimetype, size, path, filename }
    res.json({ url: `/uploads/${req.file.filename}` });
});

app.post('/upload/gallery', upload.array('photos', 10), (req, res) => {
    // req.files: array of file objects
    const urls = req.files.map(f => `/uploads/${f.filename}`);
    res.json({ urls });
});

// S3 upload pattern
const { S3Client, PutObjectCommand } = require('@aws-sdk/client-s3');
const multerS3 = require('multer-s3');

const s3 = new S3Client({ region: 'us-east-1' });
const uploadS3 = multer({
    storage: multerS3({
        s3,
        bucket: 'my-bucket',
        key: (req, file, cb) => cb(null, `uploads/${Date.now()}-${file.originalname}`),
        contentType: multerS3.AUTO_CONTENT_TYPE,
    }),
    limits: { fileSize: 10 * 1024 * 1024 },
});

app.post('/upload/s3', uploadS3.single('file'), (req, res) => {
    res.json({ url: req.file.location });  // S3 URL
});
```

---

## 14. WebSockets — Socket.io

```js
// npm install socket.io

const express = require('express');
const { createServer } = require('http');
const { Server } = require('socket.io');

const app = express();
const httpServer = createServer(app);
const io = new Server(httpServer, {
    cors: { origin: 'http://localhost:3000', credentials: true },
    pingTimeout: 60000,
});

// Auth middleware for socket connections
io.use(async (socket, next) => {
    const token = socket.handshake.auth.token;
    try {
        const payload = jwt.verify(token, process.env.JWT_SECRET);
        socket.userId = payload.sub;
        next();
    } catch (err) {
        next(new Error('Authentication error'));
    }
});

io.on('connection', (socket) => {
    console.log(`User ${socket.userId} connected: ${socket.id}`);

    // Join a room
    socket.on('join:room', (roomId) => {
        socket.join(roomId);
        socket.to(roomId).emit('user:joined', { userId: socket.userId });
    });

    // Handle chat message
    socket.on('message:send', async ({ roomId, text }) => {
        const message = await Message.create({ userId: socket.userId, roomId, text });

        // Broadcast to room (including sender)
        io.to(roomId).emit('message:receive', message);
    });

    // Private message
    socket.on('message:private', ({ toUserId, text }) => {
        socket.to(toUserId).emit('message:private', { fromUserId: socket.userId, text });
    });

    socket.on('disconnect', (reason) => {
        console.log(`User ${socket.userId} disconnected: ${reason}`);
    });
});

// Client-side
const socket = io('http://localhost:3000', { auth: { token: 'jwt-here' } });
socket.emit('join:room', 'room-123');
socket.on('message:receive', (msg) => console.log(msg));

httpServer.listen(3000);
```

---

## 15. Security

```js
// npm install helmet cors express-rate-limit

const helmet = require('helmet');
const cors = require('cors');
const rateLimit = require('express-rate-limit');

// Security headers
app.use(helmet({
    contentSecurityPolicy: {
        directives: {
            defaultSrc: ["'self'"],
            scriptSrc: ["'self'"],
        },
    },
}));

// CORS
app.use(cors({
    origin: (origin, callback) => {
        const whitelist = ['https://myapp.com', 'https://admin.myapp.com'];
        if (!origin || whitelist.includes(origin)) callback(null, true);
        else callback(new Error('Not allowed by CORS'));
    },
    credentials: true,
    methods: ['GET', 'POST', 'PUT', 'DELETE'],
    allowedHeaders: ['Content-Type', 'Authorization'],
}));

// Rate limiting
const limiter = rateLimit({
    windowMs: 15 * 60 * 1000,  // 15 minutes
    max: 100,                   // 100 requests per window
    standardHeaders: true,
    message: { error: 'Too many requests' },
});

// Strict limit for auth endpoints
const authLimiter = rateLimit({
    windowMs: 15 * 60 * 1000,
    max: 5,
    skipSuccessfulRequests: true,
});

app.use('/api/', limiter);
app.use('/api/auth/', authLimiter);

// Prevent NoSQL injection in MongoDB
const mongoSanitize = require('express-mongo-sanitize');
app.use(mongoSanitize());  // Removes $ and . from user input

// Prevent XSS
const xss = require('xss-clean');
app.use(xss());

// SQL injection prevention (parameterized queries)
// NEVER do: `SELECT * FROM users WHERE id = ${req.params.id}`
// ALWAYS do:
const { rows } = await db.query('SELECT * FROM users WHERE id = $1', [req.params.id]);
```

---

## 16. Testing with Jest & Supertest

```js
// npm install -D jest supertest @types/jest

// user.test.js
const request = require('supertest');
const mongoose = require('mongoose');
const app = require('../app');

let server;

beforeAll(async () => {
    await mongoose.connect(process.env.MONGODB_TEST_URI);
    server = app.listen(0);  // Random port for tests
});

afterAll(async () => {
    await mongoose.connection.dropDatabase();
    await mongoose.disconnect();
    server.close();
});

beforeEach(async () => {
    await User.deleteMany({});  // Clean slate
});

describe('POST /api/users', () => {
    test('creates a user with valid data', async () => {
        const res = await request(app)
            .post('/api/users')
            .send({ email: 'test@test.com', name: 'Test', password: 'Password1' })
            .expect(201);

        expect(res.body.email).toBe('test@test.com');
        expect(res.body.password).toBeUndefined();  // Should not be in response
    });

    test('returns 422 for invalid email', async () => {
        const res = await request(app)
            .post('/api/users')
            .send({ email: 'not-an-email', name: 'Test', password: 'Password1' })
            .expect(422);

        expect(res.body.errors).toBeDefined();
    });
});

// Auth helper for tests
async function loginAndGetToken() {
    await User.create({ email: 'a@test.com', name: 'Admin', password: 'Password1', role: 'admin' });
    const res = await request(app)
        .post('/api/auth/login')
        .send({ email: 'a@test.com', password: 'Password1' });
    return res.body.accessToken;
}

test('GET /api/admin requires admin role', async () => {
    const token = await loginAndGetToken();
    await request(app)
        .get('/api/admin')
        .set('Authorization', `Bearer ${token}`)
        .expect(200);
});

// Mocking
jest.mock('../services/email', () => ({
    sendWelcomeEmail: jest.fn().mockResolvedValue(true),
}));

const emailService = require('../services/email');

test('sends welcome email on registration', async () => {
    await request(app).post('/api/users').send({...});
    expect(emailService.sendWelcomeEmail).toHaveBeenCalledWith('test@test.com');
});
```

---

## 17. Performance — Clustering & Caching

```js
// cluster.js — use all CPU cores
const cluster = require('cluster');
const os = require('os');

if (cluster.isPrimary) {
    const numCPUs = os.cpus().length;
    console.log(`Primary ${process.pid} is running`);

    for (let i = 0; i < numCPUs; i++) {
        cluster.fork();
    }

    cluster.on('exit', (worker, code, signal) => {
        console.log(`Worker ${worker.process.pid} died`);
        cluster.fork();  // Restart dead workers
    });
} else {
    require('./app').listen(3000);
    console.log(`Worker ${process.pid} started`);
}

// Cache-aside pattern with Redis
const Redis = require('ioredis');
const redis = new Redis(process.env.REDIS_URL);

const CACHE_TTL = 300; // 5 minutes

const cacheMiddleware = (keyFn, ttl = CACHE_TTL) => asyncHandler(async (req, res, next) => {
    const key = keyFn(req);
    const cached = await redis.get(key);

    if (cached) {
        res.set('X-Cache', 'HIT');
        return res.json(JSON.parse(cached));
    }

    res.sendResponse = res.json;
    res.json = async (data) => {
        await redis.setex(key, ttl, JSON.stringify(data));
        res.set('X-Cache', 'MISS');
        res.sendResponse(data);
    };

    next();
});

app.get('/users/:id',
    cacheMiddleware(req => `user:${req.params.id}`),
    asyncHandler(getUser)
);

// Parallel async operations
app.get('/dashboard', asyncHandler(async (req, res) => {
    const [users, posts, stats] = await Promise.all([
        User.find().limit(5),
        Post.find().limit(5),
        getStats(),
    ]);
    res.json({ users, posts, stats });
}));
```

---

## 18. Streams — Large Data Processing

```js
const { Transform } = require('stream');
const { pipeline } = require('stream/promises');
const csv = require('csv-parser');

// Stream large CSV instead of loading into memory
app.get('/export', asyncHandler(async (req, res) => {
    res.setHeader('Content-Type', 'text/csv');
    res.setHeader('Content-Disposition', 'attachment; filename=export.csv');

    const cursor = User.find().lean().cursor();  // MongoDB cursor as stream

    await pipeline(
        cursor,
        new Transform({
            objectMode: true,
            transform(user, enc, cb) {
                cb(null, `${user.id},${user.name},${user.email}\n`);
            },
            flush(cb) {
                this.push('id,name,email\n');  // Header at start
                cb();
            }
        }),
        res
    );
}));

// Process large file upload
app.post('/import', upload.single('csv'), asyncHandler(async (req, res) => {
    const results = [];

    await pipeline(
        fs.createReadStream(req.file.path),
        csv(),
        new Transform({
            objectMode: true,
            async transform(row, enc, cb) {
                await User.create(row);  // Insert each row
                cb();
            }
        }),
        // Writable sink
        new Writable({
            objectMode: true,
            write(chunk, enc, cb) { cb(); }
        })
    );

    res.json({ message: 'Import complete' });
}));
```

---

## 19. Environment & Config

```js
// config.js — centralized config with validation
require('dotenv').config();

const config = {
    port: parseInt(process.env.PORT || '3000'),
    nodeEnv: process.env.NODE_ENV || 'development',
    db: {
        uri: process.env.MONGODB_URI,
        poolSize: parseInt(process.env.DB_POOL_SIZE || '10'),
    },
    jwt: {
        secret: process.env.JWT_SECRET,
        accessExpires: process.env.JWT_ACCESS_EXPIRES || '15m',
        refreshExpires: process.env.JWT_REFRESH_EXPIRES || '7d',
    },
    redis: {
        url: process.env.REDIS_URL || 'redis://localhost:6379',
    },
};

// Validate required config at startup
const required = ['MONGODB_URI', 'JWT_SECRET', 'JWT_REFRESH_SECRET'];
const missing = required.filter(key => !process.env[key]);
if (missing.length > 0) {
    throw new Error(`Missing required environment variables: ${missing.join(', ')}`);
}

module.exports = config;
```

---

## 20. Interview Q&A

**Q: What is the Node.js event loop?**
> Node.js uses a single thread with an event loop to handle concurrency. The loop has phases: timers → pending callbacks → poll → check → close. Between each phase, all `process.nextTick()` and Promise microtask callbacks are drained first. This allows non-blocking I/O without threads.

**Q: `process.nextTick` vs `setImmediate` vs `Promise.then`?**
> Execution order: `process.nextTick` → `Promise.then` (microtasks) → `setImmediate` (check phase). `nextTick` fires before I/O callbacks even in the current phase; `setImmediate` fires in the next iteration of the event loop.

**Q: Why should you avoid sync methods in Express routes?**
> `fs.readFileSync`, `JSON.parse` of huge strings, etc. block the event loop — all other requests wait. Node.js is single-threaded; blocking code prevents serving any requests. Use async alternatives and await them.

**Q: cluster vs worker_threads?**
> `cluster` creates multiple Node.js processes (separate memory, separate event loops) — good for scaling HTTP servers across CPU cores. `worker_threads` creates threads sharing memory — good for CPU-bound tasks (image processing, compression) within one process.

**Q: How does Express error handling work?**
> Middleware with 4 parameters `(err, req, res, next)` is the error handler. Call `next(error)` from any middleware/route to skip to the error handler. For async routes, wrap in `asyncHandler` or use `try/catch` with `next(err)`.

**Q: What is middleware order and why does it matter?**
> Express processes middleware in registration order. CORS must come before routes. Auth middleware must come before protected routes. Error middleware must come last. Calling `next()` passes to the next middleware; not calling it hangs the request.

**Q: How to prevent memory leaks in Node.js?**
> Use `--max-old-space-size` flag, monitor with `process.memoryUsage()`, use WeakMap/WeakRef for caches, clean up event listeners (`emitter.removeListener`), close DB connections and streams properly, use `clinic.js` or `0x` to profile.


---

<!-- Merged unique sections from v2 -->

## Performance & Clustering

```javascript
const cluster = require('cluster');
const os = require('os');

if (cluster.isMaster) {
    const numCPUs = os.cpus().length;
    for (let i = 0; i < numCPUs; i++) {
        cluster.fork();
    }
    cluster.on('exit', (worker) => {
        console.log(`Worker ${worker.process.pid} died, restarting...`);
        cluster.fork();
    });
} else {
    // Each worker runs express
    app.listen(3000);
}

// PM2 (preferred over manual clustering)
// pm2 start app.js -i max   (auto cluster)
// pm2 start app.js --watch
// pm2 logs, pm2 status, pm2 restart all
```

---

## Project Structure (Best Practice)

```
project/
├── src/
│   ├── config/         ← DB, env config
│   ├── controllers/    ← Route handlers (thin)
│   ├── services/       ← Business logic
│   ├── models/         ← Database models
│   ├── routes/         ← Express routers
│   ├── middleware/     ← Auth, error handlers
│   ├── utils/          ← Helper functions
│   └── app.js          ← Express app setup
├── tests/
├── .env
├── .env.example
├── package.json
└── server.js           ← HTTP server entry point
```

---
