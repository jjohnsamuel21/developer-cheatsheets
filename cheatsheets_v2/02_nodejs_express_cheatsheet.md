# Node.js & Express.js — Interview Prep Cheatsheet

---

## 1. Node.js Core Concepts

### Event Loop
Node.js is **single-threaded** but handles concurrency via the **event loop** and non-blocking I/O.

```
Call Stack → Node APIs → Callback Queue → Event Loop → Call Stack
```

**Phases of the Event Loop (in order):**
1. `timers` — `setTimeout`, `setInterval` callbacks
2. `pending callbacks` — I/O callbacks deferred to next loop
3. `idle, prepare` — internal use
4. `poll` — retrieve new I/O events; execute I/O callbacks
5. `check` — `setImmediate` callbacks
6. `close callbacks` — e.g., `socket.on('close')`

**Microtasks** (`Promise.then`, `queueMicrotask`, `process.nextTick`) run between each phase — `process.nextTick` runs before other microtasks.

```javascript
console.log('1');
setTimeout(() => console.log('2'), 0);
Promise.resolve().then(() => console.log('3'));
process.nextTick(() => console.log('4'));
console.log('5');
// Output: 1, 5, 4, 3, 2
```

---

## 2. Node.js Built-in Modules

```javascript
// File System
const fs = require('fs');
fs.readFile('./file.txt', 'utf8', (err, data) => { ... });
const data = fs.readFileSync('./file.txt', 'utf8'); // Blocking!

// Promises API
const { readFile, writeFile } = require('fs/promises');
const data = await readFile('./file.txt', 'utf8');

// Path
const path = require('path');
path.join(__dirname, 'public', 'index.html');
path.resolve('./config.json');
path.extname('file.txt');   // '.txt'
path.basename('/foo/bar/baz.html'); // 'baz.html'

// HTTP
const http = require('http');
const server = http.createServer((req, res) => {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ message: 'Hello' }));
});
server.listen(3000);

// OS
const os = require('os');
os.cpus();        // CPU info array
os.totalmem();    // total memory
os.freemem();
os.platform();    // 'linux', 'darwin', 'win32'

// Events
const EventEmitter = require('events');
class MyEmitter extends EventEmitter {}
const emitter = new MyEmitter();
emitter.on('data', (payload) => console.log(payload));
emitter.emit('data', { key: 'value' });

// Streams
const { Readable, Writable, Transform } = require('stream');
const readStream = fs.createReadStream('./big-file.txt');
const writeStream = fs.createWriteStream('./output.txt');
readStream.pipe(writeStream);  // efficient, doesn't load all into memory
```

---

## 3. Modules (CommonJS vs ES Modules)

```javascript
// CommonJS (default in Node.js)
const express = require('express');
module.exports = { myFunction };
module.exports = myFunction;

// ES Modules (package.json: "type": "module" OR .mjs extension)
import express from 'express';
export const myFunction = () => {};
export default myFunction;

// Dynamic import (both systems)
const module = await import('./module.js');
```

---

## 4. Express.js Setup & Basics

```bash
npm install express
```

```javascript
const express = require('express');
const app = express();

// Parse JSON bodies
app.use(express.json());
// Parse URL-encoded bodies (form data)
app.use(express.urlencoded({ extended: true }));
// Serve static files
app.use(express.static('public'));

app.get('/', (req, res) => {
    res.json({ message: 'Hello World' });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log(`Server on port ${PORT}`));
```

---

## 5. Routing

```javascript
// Basic routing
app.get('/users', getUsers);
app.post('/users', createUser);
app.put('/users/:id', updateUser);
app.patch('/users/:id', patchUser);
app.delete('/users/:id', deleteUser);

// Route params
app.get('/users/:id', (req, res) => {
    const { id } = req.params;  // string
    res.json({ id });
});

// Query strings
app.get('/search', (req, res) => {
    const { q, page = 1, limit = 10 } = req.query;
    res.json({ q, page, limit });
});

// Express Router (modular routing)
const router = express.Router();
router.get('/', getAllUsers);
router.post('/', createUser);
router.get('/:id', getUser);
router.put('/:id', updateUser);
router.delete('/:id', deleteUser);

app.use('/api/users', router);

// Route chaining
router.route('/:id')
    .get(getUser)
    .put(updateUser)
    .delete(deleteUser);
```

---

## 6. Middleware

Middleware functions have access to `(req, res, next)`. They execute in order of definition.

```javascript
// Application-level middleware
app.use((req, res, next) => {
    console.log(`${req.method} ${req.url} - ${new Date().toISOString()}`);
    next(); // MUST call next() or send response
});

// Router-level middleware
router.use(authMiddleware);

// Error-handling middleware (4 params)
app.use((err, req, res, next) => {
    console.error(err.stack);
    res.status(500).json({ error: err.message || 'Internal Server Error' });
});

// Built-in middleware
app.use(express.json({ limit: '10mb' }));
app.use(express.static('public', { maxAge: '1d' }));

// Third-party middleware
const cors = require('cors');
const helmet = require('helmet');
const morgan = require('morgan');
const rateLimit = require('express-rate-limit');

app.use(cors({ origin: 'https://yourdomain.com', credentials: true }));
app.use(helmet());   // Security headers
app.use(morgan('combined'));  // Logging

const limiter = rateLimit({ windowMs: 15 * 60 * 1000, max: 100 });
app.use('/api/', limiter);

// Custom auth middleware
const authMiddleware = (req, res, next) => {
    const token = req.headers.authorization?.split(' ')[1];
    if (!token) return res.status(401).json({ error: 'Unauthorized' });
    try {
        req.user = jwt.verify(token, process.env.JWT_SECRET);
        next();
    } catch {
        res.status(403).json({ error: 'Invalid token' });
    }
};
```

---

## 7. Request & Response Objects

```javascript
// req (Request)
req.params          // URL params: /users/:id → req.params.id
req.query           // Query string: ?name=john → req.query.name
req.body            // Request body (after middleware)
req.headers         // Request headers
req.method          // GET, POST, etc.
req.url             // Full URL
req.path            // Path without query
req.ip              // Client IP
req.cookies         // Cookies (with cookie-parser)
req.get('Content-Type')  // Get specific header

// res (Response)
res.json({ data })            // Send JSON (sets Content-Type)
res.send('Hello')             // Send string/buffer/object
res.status(201).json({})      // Status + JSON
res.sendStatus(204)           // Send status with default message
res.redirect('/new-path')     // 302 redirect
res.redirect(301, '/new-path') // Permanent redirect
res.sendFile(path.join(__dirname, 'index.html'))
res.render('view', { data })  // Template engine
res.set('X-Custom-Header', 'value')
res.cookie('token', value, { httpOnly: true, secure: true, maxAge: 86400000 })
res.clearCookie('token')
res.download('./file.pdf')    // File download
res.end()                     // End response without data
```

---

## 8. Error Handling Patterns

```javascript
// Async error wrapper (avoid try-catch everywhere)
const asyncHandler = (fn) => (req, res, next) =>
    Promise.resolve(fn(req, res, next)).catch(next);

app.get('/users/:id', asyncHandler(async (req, res) => {
    const user = await User.findById(req.params.id);
    if (!user) throw new AppError('User not found', 404);
    res.json(user);
}));

// Custom error class
class AppError extends Error {
    constructor(message, statusCode) {
        super(message);
        this.statusCode = statusCode;
        this.isOperational = true;
        Error.captureStackTrace(this, this.constructor);
    }
}

// Global error handler
app.use((err, req, res, next) => {
    const statusCode = err.statusCode || 500;
    const isProduction = process.env.NODE_ENV === 'production';

    res.status(statusCode).json({
        status: 'error',
        message: err.message,
        ...(isProduction ? {} : { stack: err.stack })
    });
});

// Handle 404
app.use((req, res, next) => {
    next(new AppError(`Route ${req.originalUrl} not found`, 404));
});
```

---

## 9. Authentication & JWT

```javascript
const jwt = require('jsonwebtoken');
const bcrypt = require('bcryptjs');

// Hash password
const hashPassword = async (password) => {
    const salt = await bcrypt.genSalt(12);
    return bcrypt.hash(password, salt);
};

// Compare password
const comparePasswords = (password, hash) => bcrypt.compare(password, hash);

// Generate JWT
const generateToken = (userId) => jwt.sign(
    { id: userId },
    process.env.JWT_SECRET,
    { expiresIn: '7d' }
);

// Refresh token pattern
const generateRefreshToken = (userId) => jwt.sign(
    { id: userId },
    process.env.REFRESH_SECRET,
    { expiresIn: '30d' }
);

// Login endpoint
app.post('/auth/login', asyncHandler(async (req, res) => {
    const { email, password } = req.body;
    const user = await User.findOne({ email }).select('+password');
    if (!user || !(await comparePasswords(password, user.password))) {
        throw new AppError('Invalid credentials', 401);
    }
    const token = generateToken(user._id);
    res.cookie('jwt', token, { httpOnly: true, secure: true });
    res.json({ token, user: { id: user._id, email: user.email } });
}));
```

---

## 10. File Uploads with Multer

```javascript
const multer = require('multer');
const path = require('path');

const storage = multer.diskStorage({
    destination: (req, file, cb) => cb(null, 'uploads/'),
    filename: (req, file, cb) => {
        const unique = Date.now() + '-' + Math.round(Math.random() * 1e9);
        cb(null, unique + path.extname(file.originalname));
    }
});

const fileFilter = (req, file, cb) => {
    if (file.mimetype.startsWith('image/')) {
        cb(null, true);
    } else {
        cb(new AppError('Only images allowed', 400), false);
    }
};

const upload = multer({
    storage,
    limits: { fileSize: 5 * 1024 * 1024 }, // 5MB
    fileFilter
});

app.post('/upload', upload.single('photo'), (req, res) => {
    res.json({ filename: req.file.filename });
});

app.post('/upload-many', upload.array('photos', 5), (req, res) => {
    res.json({ files: req.files.map(f => f.filename) });
});
```

---

## 11. Connecting to MongoDB (Mongoose)

```javascript
const mongoose = require('mongoose');

// Connection
await mongoose.connect(process.env.MONGODB_URI, {
    useNewUrlParser: true,
    useUnifiedTopology: true,
});

mongoose.connection.on('connected', () => console.log('MongoDB connected'));
mongoose.connection.on('error', (err) => console.error(err));

// Schema & Model
const userSchema = new mongoose.Schema({
    name: { type: String, required: true, trim: true },
    email: { type: String, required: true, unique: true, lowercase: true },
    password: { type: String, select: false },
    role: { type: String, enum: ['user', 'admin'], default: 'user' },
    createdAt: { type: Date, default: Date.now }
});

// Instance method
userSchema.methods.toJSON = function() {
    const obj = this.toObject();
    delete obj.password;
    return obj;
};

// Pre-save hook
userSchema.pre('save', async function(next) {
    if (!this.isModified('password')) return next();
    this.password = await bcrypt.hash(this.password, 12);
    next();
});

const User = mongoose.model('User', userSchema);
```

---

## 12. Environment Variables & Config

```javascript
// .env file
// DATABASE_URL=mongodb://...
// JWT_SECRET=supersecret
// PORT=3000
// NODE_ENV=production

require('dotenv').config();

// Config module pattern
const config = {
    port: process.env.PORT || 3000,
    dbUri: process.env.DATABASE_URL,
    jwtSecret: process.env.JWT_SECRET,
    env: process.env.NODE_ENV || 'development',
    isProduction: process.env.NODE_ENV === 'production',
};

module.exports = config;
```

---

## 13. WebSockets with Socket.IO

```javascript
const http = require('http');
const { Server } = require('socket.io');

const server = http.createServer(app);
const io = new Server(server, {
    cors: { origin: '*' }
});

io.on('connection', (socket) => {
    console.log('User connected:', socket.id);

    socket.join('room1');  // Join a room

    socket.on('chat:message', (data) => {
        io.to('room1').emit('chat:message', data);   // Broadcast to room
        socket.broadcast.emit('message', data);       // All except sender
        io.emit('message', data);                     // All including sender
    });

    socket.on('disconnect', () => {
        console.log('User disconnected:', socket.id);
    });
});

server.listen(3000);
```

---

## 14. Performance & Clustering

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

## 15. Project Structure (Best Practice)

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

## 16. Common Interview Questions

**Q: What is the event loop and why is Node.js non-blocking?**
A: Node.js uses libuv's event loop to handle async I/O operations (file, network) without blocking the single thread. I/O is delegated to OS-level threads; when complete, callbacks are queued and executed in the event loop.

**Q: Difference between `process.nextTick()` and `setImmediate()`?**
A: `process.nextTick()` fires before the next event loop iteration (before I/O). `setImmediate()` fires in the check phase, after I/O callbacks.

**Q: What are streams and why use them?**
A: Streams process data piece by piece without loading it all into memory. Use for large files, HTTP responses, database results.

**Q: What is middleware in Express?**
A: Functions that have access to req, res, next. Used for logging, auth, body parsing, error handling. Executed in declaration order.

**Q: How do you handle uncaught exceptions in Node.js?**
A: `process.on('uncaughtException', handler)` and `process.on('unhandledRejection', handler)`. Best practice: log and exit gracefully, let process manager restart.

**Q: What is the difference between `require` and `import`?**
A: `require` is CommonJS, synchronous, dynamic. `import` is ES Modules, static, supports tree-shaking. Node.js supports both.

**Q: How would you scale a Node.js app?**
A: Horizontal scaling with cluster module or PM2, load balancer (Nginx), stateless sessions (JWT/Redis), microservices.
