# asyncio (Python) — Cheatsheet

---

## 1. What is asyncio?

**asyncio** is Python's standard library for writing concurrent code using the **async/await** syntax. It runs on a single thread using a cooperative event loop — coroutines voluntarily yield control when waiting on I/O, allowing other coroutines to run in the meantime.

**When to use asyncio:**
- I/O-bound work: database queries, HTTP requests, Redis, file reads
- High-concurrency servers: handling thousands of connections simultaneously

**When NOT to use asyncio:**
- CPU-bound work (use `multiprocessing` or `concurrent.futures.ProcessPoolExecutor`)
- Blocking libraries that don't support async (use `run_in_executor` to offload to a thread)

---

## 2. Core Syntax

```python
import asyncio

# Define a coroutine
async def fetch_data():
    await asyncio.sleep(1)   # non-blocking wait
    return {"data": "value"}

# Run the event loop
asyncio.run(fetch_data())   # Python 3.7+ — creates and runs event loop, then closes it
```

---

## 3. async def / await

```python
async def my_coroutine():
    result = await some_other_coroutine()   # suspend here, let others run
    return result

# Rules:
# - "await" can only be used inside "async def"
# - You can only await: coroutines, Tasks, Futures, and objects with __await__
# - Calling async_fn() does NOT run it — it returns a coroutine object
# - You must await it or wrap it in a Task

coro = fetch_data()     # does nothing yet
result = await coro     # now it runs

# Equivalent one-liner
result = await fetch_data()
```

---

## 4. asyncio.run()

```python
# Entry point — creates event loop, runs coroutine, closes loop
asyncio.run(main())

# Do NOT use asyncio.run() inside an already-running loop (e.g., Jupyter)
# In Jupyter: await main()  or  nest_asyncio.apply()

# Do NOT create multiple asyncio.run() calls — they each create separate loops
```

---

## 5. asyncio.gather() — Run Concurrently

```python
import asyncio

async def task(n):
    await asyncio.sleep(n)
    return n * 2

# Run all concurrently — returns when ALL complete
results = await asyncio.gather(task(1), task(2), task(3))
# results: [2, 4, 6]  (in submission order, regardless of completion order)

# Don't cancel others if one fails (default: first exception cancels rest)
results = await asyncio.gather(task(1), task(2), task(3), return_exceptions=True)
# results: [2, 4, 6]  or  [2, SomeException(...), 6]
# return_exceptions=True: exceptions become return values, not raised

# Unpack from a list
tasks = [task(i) for i in range(5)]
results = await asyncio.gather(*tasks, return_exceptions=True)

# Fan-out pattern (webhook delivery)
await asyncio.gather(
    *[deliver(endpoint, body) for endpoint in endpoints],
    return_exceptions=True   # one slow/failing endpoint doesn't block others
)
```

---

## 6. asyncio.create_task() — Fire and Forget

```python
# Creates a Task — schedules coroutine to run ASAP, continues current coroutine
task = asyncio.create_task(some_coroutine())

# Task runs in the background; you can await it later
result = await task

# Or just let it run without waiting (fire-and-forget)
asyncio.create_task(send_notification(user_id))
# Continue immediately — notification sends in background

# Naming tasks (Python 3.8+) for debugging
task = asyncio.create_task(fetch_user(id), name=f"fetch-user-{id}")

# Cancel a task
task.cancel()
try:
    await task
except asyncio.CancelledError:
    pass   # task was cancelled

# Check task state
task.done()       # True if finished (success, exception, or cancelled)
task.cancelled()  # True if cancelled
task.exception()  # returns exception if task raised one
task.result()     # returns result or re-raises exception
```

---

## 7. asyncio.sleep() — Non-Blocking Wait

```python
# Non-blocking — yields control to event loop during the wait
await asyncio.sleep(1)         # wait 1 second
await asyncio.sleep(0)         # yield control immediately (next iteration)
await asyncio.sleep(0.5)       # wait 500ms

# Use for exponential backoff in retry loops
DELAYS = [10, 30, 120, 600]   # seconds

async def deliver_with_retry(endpoint, body, attempt=0):
    try:
        await send_webhook(endpoint, body)
    except Exception:
        if attempt < len(DELAYS):
            await asyncio.sleep(DELAYS[attempt])
            await deliver_with_retry(endpoint, body, attempt + 1)
        else:
            mark_failed(endpoint.id)

# NEVER use time.sleep() inside async code — it blocks the entire event loop
# time.sleep(1)         ← WRONG: blocks everything
# await asyncio.sleep(1) ← CORRECT: only suspends current coroutine
```

---

## 8. asyncio.Lock() — Mutual Exclusion

```python
import asyncio

lock = asyncio.Lock()

async def update_shared_data(key, value):
    async with lock:
        # Only one coroutine runs this block at a time
        data = await read_data(key)
        data[key] = value
        await write_data(data)

# Manual acquire/release (use context manager instead when possible)
await lock.acquire()
try:
    # critical section
    pass
finally:
    lock.release()

# Check if locked
lock.locked()   # True/False

# In a class (rate limiter pattern)
class InMemoryStore:
    def __init__(self):
        self._lock = asyncio.Lock()
        self._data = {}

    async def record_and_count(self, key, window):
        async with self._lock:
            # Thread-safe operation on self._data
            ...
```

**Important:** `asyncio.Lock` is NOT thread-safe. If you mix threads and asyncio, use `threading.Lock` for thread safety or `asyncio.Lock` only within async code.

---

## 9. asyncio.Semaphore() — Limit Concurrency

```python
sem = asyncio.Semaphore(5)   # allow max 5 concurrent coroutines

async def fetch_with_limit(url):
    async with sem:
        return await http_client.get(url)

# Useful for rate-limiting parallel outbound requests
async def fetch_all(urls):
    sem = asyncio.Semaphore(10)   # max 10 concurrent
    async def fetch_one(url):
        async with sem:
            return await client.get(url)
    return await asyncio.gather(*[fetch_one(url) for url in urls])
```

---

## 10. asyncio.wait_for() — Add Timeout

```python
# Raises asyncio.TimeoutError if coroutine doesn't complete in time
try:
    result = await asyncio.wait_for(fetch_data(), timeout=10.0)
except asyncio.TimeoutError:
    print("Timed out!")

# Used in HTTP client wrappers
async def safe_post(url, body, timeout=10):
    try:
        return await asyncio.wait_for(client.post(url, content=body), timeout=timeout)
    except asyncio.TimeoutError:
        return None
```

---

## 11. asyncio.wait() — Fine-Grained Control

```python
import asyncio

tasks = [asyncio.create_task(work(i)) for i in range(5)]

# Wait for ALL to complete
done, pending = await asyncio.wait(tasks, return_when=asyncio.ALL_COMPLETED)

# Return as soon as FIRST completes
done, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)

# Return on FIRST exception
done, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_EXCEPTION)

# With timeout
done, pending = await asyncio.wait(tasks, timeout=5.0)
# Pending tasks are NOT cancelled — you must cancel manually
for t in pending:
    t.cancel()

# Unlike gather, wait() returns Sets — no guaranteed order
for task in done:
    result = task.result()
```

---

## 12. asyncio.Queue() — Producer/Consumer

```python
queue = asyncio.Queue(maxsize=0)   # 0 = unlimited

# Producer
async def producer(queue):
    for i in range(10):
        await queue.put(i)          # blocks if queue is full (maxsize > 0)
    await queue.put(None)           # sentinel to signal done

# Consumer
async def consumer(queue):
    while True:
        item = await queue.get()    # blocks until item available
        if item is None:
            break
        await process(item)
        queue.task_done()           # signal item processed

# Run together
await asyncio.gather(producer(queue), consumer(queue))

# Queue API
queue.qsize()       # current size
queue.empty()       # True if empty
queue.full()        # True if full
queue.put_nowait(x) # non-blocking put; raises QueueFull if full
queue.get_nowait()  # non-blocking get; raises QueueEmpty if empty
await queue.join()  # wait until all items have been task_done()'d
```

---

## 13. asyncio.Event() — Signal Between Coroutines

```python
event = asyncio.Event()

async def waiter():
    await event.wait()   # blocks until event is set
    print("Event triggered!")

async def setter():
    await asyncio.sleep(2)
    event.set()          # unblocks all waiters

asyncio.gather(waiter(), setter())

# Methods
event.set()      # set the flag — unblocks all waiting coroutines
event.clear()    # reset the flag
event.is_set()   # True/False
await event.wait()  # wait until set (returns immediately if already set)
```

---

## 14. asyncio with Context Managers

```python
# Async context manager — for resources that need async open/close
class AsyncDBConnection:
    async def __aenter__(self):
        self.conn = await db.connect()
        return self.conn

    async def __aexit__(self, exc_type, exc, tb):
        await self.conn.close()

async with AsyncDBConnection() as conn:
    result = await conn.query("SELECT 1")

# asynccontextmanager shorthand
from contextlib import asynccontextmanager

@asynccontextmanager
async def get_db():
    conn = await db.connect()
    try:
        yield conn
    finally:
        await conn.close()

async with get_db() as db:
    ...
```

---

## 15. Running Blocking Code in asyncio

```python
import asyncio
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

# Run a blocking function without freezing the event loop
loop = asyncio.get_event_loop()

# I/O-bound blocking (e.g., sync database driver) — use thread pool
result = await loop.run_in_executor(None, blocking_io_fn, arg1, arg2)

# CPU-bound blocking (e.g., data processing) — use process pool
executor = ProcessPoolExecutor()
result = await loop.run_in_executor(executor, cpu_bound_fn, arg1)

# Modern style (Python 3.9+)
result = await asyncio.to_thread(blocking_fn, arg1, arg2)
```

---

## 16. asyncio.TaskGroup (Python 3.11+)

```python
# Cleaner alternative to gather — cancels all tasks if one fails
async with asyncio.TaskGroup() as tg:
    task1 = tg.create_task(coroutine1())
    task2 = tg.create_task(coroutine2())
    task3 = tg.create_task(coroutine3())
# All tasks complete before exiting the block
# If one raises: all others are cancelled, exception propagates
```

---

## 17. Common Patterns

### Retry with exponential backoff
```python
DELAYS = [10, 30, 120, 600]

async def with_retry(fn, *args, max_attempts=5):
    for attempt in range(max_attempts):
        try:
            return await fn(*args)
        except Exception as e:
            if attempt == max_attempts - 1:
                raise
            await asyncio.sleep(DELAYS[attempt])
```

### Worker pool pattern
```python
async def worker(queue, handler):
    while True:
        job = await queue.get()
        if job is None:
            break
        try:
            await handler(job)
        except Exception as e:
            print(f"Job failed: {e}")
        finally:
            queue.task_done()

async def run_pool(jobs, handler, num_workers=5):
    queue = asyncio.Queue()
    workers = [asyncio.create_task(worker(queue, handler)) for _ in range(num_workers)]
    for job in jobs:
        await queue.put(job)
    for _ in workers:
        await queue.put(None)  # sentinels
    await asyncio.gather(*workers)
```

---

## 18. Debugging asyncio

```python
# Enable debug mode — warns about slow callbacks, misused coroutines
asyncio.run(main(), debug=True)

# Or via environment variable
# PYTHONASYNCIODEBUG=1 python app.py

# Detect blocking calls in event loop (warns if callback takes > 100ms)
loop = asyncio.get_event_loop()
loop.set_debug(True)
loop.slow_callback_duration = 0.1  # seconds

# Get all running tasks
asyncio.all_tasks()

# Get the current task
asyncio.current_task()

# Print task name for debugging
asyncio.create_task(my_coro(), name="my-descriptive-task-name")
```

---

## 19. Common Interview Questions

**Q: What is the difference between `asyncio.gather()` and `asyncio.wait()`?**
A: `gather()` takes coroutines or futures, returns results in submission order, and raises on first exception by default (unless `return_exceptions=True`). `wait()` takes Tasks, returns sets (unordered), gives fine-grained control via `return_when` flags (FIRST_COMPLETED, FIRST_EXCEPTION, ALL_COMPLETED), and does NOT cancel pending tasks on timeout — you must cancel manually.

**Q: What happens if you call `time.sleep()` in an async function?**
A: It blocks the entire event loop — no other coroutine can run during that time. Always use `await asyncio.sleep()` in async code. If you must call a blocking function, offload it with `await asyncio.to_thread(fn)` or `loop.run_in_executor(None, fn)`.

**Q: What is the difference between a coroutine and a Task?**
A: A coroutine is just a function defined with `async def` — calling it returns a coroutine object that does nothing until awaited. A Task wraps a coroutine and schedules it to run on the event loop immediately (via `asyncio.create_task()`). Tasks run concurrently; plain coroutines run sequentially unless you explicitly gather or create tasks from them.

**Q: Why is `asyncio.Lock()` not thread-safe?**
A: It's designed for cooperative multitasking within a single thread. Multiple OS threads running asyncio loops simultaneously can still race on the lock internals. Use `threading.Lock` if mixing threads, or run each thread with its own event loop and use a `threading.Queue` to communicate between them.

**Q: What does `return_exceptions=True` do in gather()?**
A: Without it, the first exception raised by any coroutine immediately propagates to the `gather()` call and the other tasks are cancelled. With `return_exceptions=True`, exceptions are caught and returned as values in the results list alongside normal results — none of the other coroutines are cancelled. Essential for fan-out patterns (webhook delivery, parallel HTTP requests) where one failure must not block the others.

**Q: How does `asyncio.Semaphore` help with rate limiting outbound requests?**
A: A Semaphore with value N allows at most N coroutines to hold it simultaneously. Wrap each outbound call in `async with sem:` and set the semaphore to your desired concurrency cap. Useful for respecting external API rate limits or avoiding overwhelming downstream services.
