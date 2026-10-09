# 🐍 Python Learning Plan — Phase 5: Concurrency & Performance

> Study notes for **Lessons 84 – 99**. Every lesson number matches its topic number in the Master Curriculum Index, so Lesson 84 is index topic #84, Lesson 85 is #85, and so on.
>
> These notes are written to be read slowly. Each lesson builds the idea step by step, shows the code, explains *why* it behaves that way, walks through the edge cases, and ends with a checkpoint so you can test yourself.

---

## 📖 How to Study This File

1. **Read one lesson at a time, in order.** Lessons 84–86 are the *mental model*: processes, threads, the GIL, and the difference between waiting and computing. Everything after them depends on it. Lessons 90–98 are one continuous `asyncio` story.
2. **Predict before you read the answer.** Whenever a lesson says *"Take a moment and predict it"*, stop and actually do it. Concurrency bugs are the most counter-intuitive bugs in programming, and being wrong on paper is much cheaper than being wrong in production.
3. **Run the code yourself.** Save a snippet as `test.py` and run it from CMD:

   ```bat
   python test.py
   ```

   For a one-liner, use double quotes on the outside in CMD:

   ```bat
   python -c "import os; print(os.cpu_count())"
   ```

4. **Always put process-creating code behind the `__main__` guard.** On Windows, `multiprocessing` and `ProcessPoolExecutor` start child processes by re-importing your script (Phase 3, Lesson 61). Every multi-process example in this file follows that rule.
5. **Timings are examples, not promises.** Every timing shown was measured on one small 2-core Linux machine. Your Windows laptop will give different numbers. What matters is the **shape** of the result ("about 4× faster", "no faster at all"), not the exact seconds. Run the examples and compare.
6. **Use the checkpoints.** Each lesson ends with questions. Try them first, then open the *Show answers* block.
7. **Tick the exit checklist** at the end of the file once you can explain each item out loud.

> **A note on Python versions.** Every output shown in these notes was produced by running the code on **Python 3.13**. A few features need a recent version and are marked, for example `asyncio.TaskGroup` and `asyncio.timeout` (**3.11+**). Exact wording of warnings and error messages can differ between versions. Where that matters, the lesson says so.

> **A note on commands.** Everything you type in a terminal is given as **Windows CMD**. If a command is only for PowerShell, it is labelled **PowerShell** explicitly.

> **A note on the operating system.** The machine used to produce the outputs runs Linux, where `multiprocessing` normally *forks* new processes. Windows (and macOS) *spawn* them. I ran the multi-process examples under both start methods to check the behaviour, and the lessons point out every place where the two differ. Windows-only details (such as the `tasklist` command, or the default event loop) are stated from the documented behaviour rather than run here.

---

## 🧰 What You Need from Earlier Phases

| Idea | Where | Why Phase 5 needs it |
|------|-------|----------------------|
| Functions as objects, closures, `*args` / `**kwargs` | Phase 1, Lessons 2, 3, 5 | You will pass functions and arguments into threads, processes and tasks |
| Iterators and generators, `yield`, `send()` | Phase 3, Lessons 46–49 | A coroutine is a close cousin of a generator (Lesson 92) |
| Context managers and `with` | Phase 3, Lessons 50–52 | Locks, pools and `asyncio` use `with` / `async with` for cleanup |
| Exceptions, `try/finally`, chaining | Phase 3, Lessons 53–58 | Errors inside workers must be captured, transported and re-raised |
| `if __name__ == "__main__":` and Windows `multiprocessing` | Phase 3, Lesson 61 | Mandatory for every process example here |
| Reference counting | Phase 2, Lesson 28 | The GIL exists to protect it (Lesson 85) |
| Logging | Phase 3, Lesson 64 | `print` from many threads gets jumbled; `logging` is thread-safe |
| `functools.partial`, `lru_cache` | Phase 4, Lesson 77 | Passing arguments to workers, and caching in Lesson 99 |
| `collections.deque`, `Counter`, `defaultdict` | Phase 4, Lesson 79 | Queues and result collection |
| `datetime`, `pathlib`, `json` | Phase 4, Lessons 80–82 | Realistic example workloads |
| Type hints, `Protocol`, generics | Phase 4, Lessons 65–71 | `Awaitable`, `Callable` and typed task results |

---

## 🗺️ Phase 5 Roadmap

```text
Phase 4 (type hints, dataclasses, enums, functools, itertools, datetime, pathlib, json, re)
        ↓
PART 1 — The mental model                                      Lessons 84 – 86
   processes vs threads → the GIL → CPU-bound vs I/O-bound
        ↓
PART 2 — Classic concurrency (blocking style)                  Lessons 87 – 89
   threading → multiprocessing → concurrent.futures
        ↓
PART 3 — Cooperative concurrency (async style)                 Lessons 90 – 98
   asyncio → async / await → coroutines → tasks → the event loop
   → async generators → async context managers
   → common mistakes → when async actually helps
        ↓
PART 4 — Making code faster                                    Lesson 99
   measure first → profile → right data structure → fewer operations
        ↓
Phase 6 → Pydantic, FastAPI and the production stack
```

---

## ✅ Phase 5 Progress Tracker

**Legend:** ✅ Studied · 🟡 In progress · ⬜ Not started

Update the status column as you finish each lesson.

| Lesson | Topic                                  | Status | Builds on                                          |
|:------:|----------------------------------------|:------:|----------------------------------------------------|
| 84     | Processes vs threads                   | ⬜ | Phase 1–4 (basics)                                 |
| 85     | The GIL                                | ⬜ | 84                                                 |
| 86     | CPU-bound vs I/O-bound                 | ⬜ | 84, 85                                             |
| 87     | `threading`                            | ⬜ | 84–86, Phase 3 Lessons 50–52                       |
| 88     | `multiprocessing`                      | 🟡 | 84–86, Phase 3 Lesson 61 (the `__main__` guard)    |
| 89     | `concurrent.futures`                   | ⬜ | 87, 88                                             |
| 90     | `asyncio`                              | ⬜ | 84–86, 89                                          |
| 91     | `async` / `await`                      | ⬜ | 90, Phase 3 Lessons 46–47                          |
| 92     | Coroutines                             | ⬜ | 91, Phase 3 Lesson 47 (`send`)                     |
| 93     | Tasks                                  | ⬜ | 91, 92                                             |
| 94     | The event loop                         | ⬜ | 92, 93                                             |
| 95     | Async generators                       | ⬜ | 91, Phase 3 Lessons 46–49                          |
| 96     | Async context managers                 | ⬜ | 91, Phase 3 Lessons 50–52                          |
| 97     | Common async mistakes                  | ⬜ | 90–96                                              |
| 98     | When async actually helps              | ⬜ | 84–97                                              |
| 99     | Python performance fundamentals        | ⬜ | Phase 4 Lessons 77–79, 84–98                       |

> Topic 88 is marked 🟡 because Phase 3 (Lesson 61) already showed why `multiprocessing` needs the `__main__` guard on Windows. Phase 5 teaches the rest.

---

# Lesson 84 — Processes vs Threads

Your program does one thing at a time. That is fine until it has to call 50 SAP functions that each take two seconds, or crunch a million rows, or serve 1,000 users. Then you want it to do **many things at once**, and you meet a whole new vocabulary: process, thread, concurrent, parallel, async.

This lesson builds the vocabulary and a picture you can carry through the whole phase. No clever code yet. The picture is the point.

---

## 1. An analogy: kitchens and cooks

Imagine a restaurant.

- A **process** is a whole **kitchen**: its own stove, its own fridge, its own pantry, its own staff. Two kitchens cannot grab ingredients from each other's fridge. If one kitchen burns down, the other keeps running.
- A **thread** is a **cook inside one kitchen**. All the cooks share the same fridge and pantry. Sharing makes teamwork cheap, but if two cooks reach for the last egg at the same moment, you have a problem.

```text
 PROCESS A (a kitchen)                    PROCESS B (another kitchen)
 ┌─────────────────────────────┐          ┌─────────────────────────────┐
 │  shared memory (the fridge) │          │  its own memory             │
 │                             │          │                             │
 │  thread 1   thread 2        │          │  thread 1                   │
 │  (cook)     (cook)          │          │  (cook)                     │
 └─────────────────────────────┘          └─────────────────────────────┘
        threads SHARE memory                 processes DO NOT share memory
```

A running Python program is **one process with one thread** (the *main thread*). Everything you have written so far ran inside that single cook in that single kitchen.

---

## 2. What the operating system sees

```python
import os, threading

print("process id:", os.getpid())                    # a number the OS gave this process
print("thread:", threading.current_thread().name)    # MainThread
print("is main thread:", threading.main_thread() is threading.current_thread())
```

Output (your process id will differ):

```text
process id: 12345
thread: MainThread
is main thread: True
```

On Windows you can see your Python processes from CMD:

```bat
tasklist /fi "imagename eq python.exe"
```

or open **Task Manager** (`Ctrl+Shift+Esc`) and look at the *Details* tab. Each Python process appears as a separate `python.exe` row with its own **PID** (process id) and its own memory figure. Threads do **not** appear as separate rows, because they live inside their process.

| | **Process** | **Thread** |
|---|---|---|
| Memory | its own private memory | **shared** with the other threads of the same process |
| Created by | `multiprocessing`, `subprocess`, `ProcessPoolExecutor` | `threading`, `ThreadPoolExecutor` |
| Start-up cost | heavier (milliseconds, a whole new Python interpreter) | lighter (a fraction of a millisecond) |
| Crash | one process dying does not take down the others | an unhandled crash in native code can take down the whole process |
| Talking to each other | must **send** data (pipes, queues, files): copied/serialised | just read and write the same objects (and protect them with locks) |
| Can use several CPU cores at once in Python? | **Yes** | **Not for Python code** (the GIL, Lesson 85) |

---

## 3. The key difference, proved in code

**Take a moment and predict it.** A dictionary lives in the main program. One thread and one process each add to it. What will the main program see afterwards?

```python
import threading
import multiprocessing as mp

data = {"n": 0}

def bump_thread():
    data["n"] += 1

def bump_process(q):
    data["n"] += 100
    q.put(data["n"])          # report what the child sees

if __name__ == "__main__":
    t = threading.Thread(target=bump_thread)
    t.start(); t.join()
    print("after thread:", data)

    q = mp.Queue()
    p = mp.Process(target=bump_process, args=(q,))
    p.start()
    print("child saw:", q.get())
    p.join()
    print("parent after process:", data)
```

Output:

```text
after thread: {'n': 1}
child saw: 101
parent after process: {'n': 1}
```

- The **thread** changed the one shared dictionary. The main program saw `n = 1`.
- The **process** received its *own copy* of the program's memory. It changed its copy to 101 and reported that. The parent's dictionary is still `n = 1`. The child's change simply vanished when the child exited.

```text
 THREAD                                   PROCESS

 main ──┐                                 main            child
        ├── data ◄── thread edits it      data ──copy──► data'   ← the child edits THIS
        │                                 (unchanged)           (invisible to main)
 sees the change
```

This one experiment is the whole difference. It also tells you why:

- threads are *convenient* (shared objects, no copying) but *dangerous* (everyone can change everything at once, Lesson 87), and
- processes are *safe* (isolated) but *awkward* (every piece of data must be sent across, Lesson 88).

---

## 4. Start-up cost

Starting something new is not free:

```python
import threading, time
import multiprocessing as mp

if __name__ == "__main__":
    t0 = time.perf_counter()
    t = threading.Thread(target=lambda: None); t.start(); t.join()
    print(f"thread start+join:  {1000 * (time.perf_counter() - t0):.2f} ms")

    t0 = time.perf_counter()
    p = mp.Process(target=lambda: None); p.start(); p.join()
    print(f"process start+join: {1000 * (time.perf_counter() - t0):.2f} ms")
```

On the test machine:

```text
thread start+join:  0.22 ms
process start+join: 2.80 ms
```

A process is roughly **ten times or more** heavier to start. On Windows the gap is wider still, because Windows must launch a brand-new Python interpreter and re-import your modules for every process (the *spawn* method, Lesson 88). The practical rule: **start a handful of long-lived workers, not thousands of short-lived ones.**

---

## 5. Concurrent is not the same as parallel

These two words are used loosely, so let us pin them down.

- **Concurrency** is about *structure*: several tasks are **in progress** during the same period. They might take turns on a single core.
- **Parallelism** is about *simultaneous execution*: several tasks are literally **running at the same instant** on different cores.

```text
 CONCURRENT but not parallel (one cook, juggling two dishes)

   time ─►  [A][A][B][A][B][B][A][B]
            ▲ one worker switches between tasks

 PARALLEL (two cooks, one dish each)

   cook 1:  [A][A][A][A]
   cook 2:  [B][B][B][B]
            ▲ truly at the same time
```

Why does this matter? Because Python gives you **three different tools**, and each one gives you a different combination:

| Tool | Runs tasks… | Parallel on several cores for Python code? | Switching is decided by |
|------|-------------|:------------------------------------------:|-------------------------|
| **`threading`** (Lesson 87) | concurrently, in one process | ❌ no (the GIL, Lesson 85) | the operating system, at *any* moment (**preemptive**) |
| **`multiprocessing`** (Lesson 88) | in parallel, in separate processes | ✅ yes | the operating system |
| **`asyncio`** (Lessons 90–98) | concurrently, in one thread | ❌ no | **you**, at every `await` (**cooperative**) |

Keep that table. The next two lessons explain *why* the middle column looks the way it does, and the rest of the phase teaches each tool in turn.

---

## 6. Preemptive vs cooperative: who decides when to switch?

- **Preemptive** multitasking: an outside referee (the OS) can **interrupt** a task at almost any moment and hand the CPU to another. Tasks do not have to cooperate. Threads and processes work this way. The cost: a task can be interrupted in the *middle* of an update, so shared data needs protection.
- **Cooperative** multitasking: a task keeps the CPU **until it politely says "I am waiting, someone else go ahead"**. `asyncio` works this way, with `await` as the polite phrase. The benefit: you know exactly where switches can happen. The cost: one task that never yields freezes everybody.

```text
 PREEMPTIVE (threads)                      COOPERATIVE (asyncio)

 task A ████▒▒▒▒████▒▒▒▒                  task A ██████──────██████
 task B ▒▒▒▒████▒▒▒▒████                  task B ──────██████
        ▲ OS yanks the CPU away                  ▲ A chooses to pause (await)
```

---

## 7. A first look at why sharing is dangerous

Two cooks, one egg. The thread version of that problem is called a **race condition**: the result depends on the unlucky timing of who runs when. Here is the shape (Lesson 87 makes it real and fixes it):

```text
 counter is 5

 thread 1: reads 5            thread 2: reads 5
 thread 1: computes 6         thread 2: computes 6
 thread 1: writes 6           thread 2: writes 6

 two increments happened, counter is 6 instead of 7   ← a lost update
```

Processes are immune to this particular problem simply because they do not share memory. That is a genuine advantage of processes, bought at the price of copying data around.

---

## 8. How processes and threads talk to each other

| Between… | Typical tools |
|----------|---------------|
| threads | shared objects + `Lock`, `queue.Queue`, `Event` (Lesson 87) |
| processes | `multiprocessing.Queue`, `Pipe`, shared `Value`/`Array`, `Manager` (Lesson 88); or files, sockets, databases |
| async tasks | `asyncio.Queue`, `Event`, `Lock` (Lesson 98 and Lessons 93–97) |

A guideline that will save you pain: **prefer passing messages (queues) over sharing state with locks.** Each worker owns its data; results travel through a queue. Most of the pain of concurrency comes from shared *mutable* state.

---

## 9. A first decision guide

Do not memorise this yet, just see the shape. Lesson 86 and Lesson 98 refine it.

```text
 Is the work mostly WAITING (network, disk, database, SAP calls)?
     │
     ├── yes ──► many tasks?  few/moderate → threads (or a thread pool)
     │                        thousands    → asyncio
     │
     └── no, it is mostly COMPUTING (maths, parsing, compression, crypto)
              └──────────────► separate processes
```

---

## ✅ Takeaways

- A **process** is an isolated program instance with its own memory; a **thread** is a unit of execution inside a process that **shares** its memory.
- A normal Python program is one process with one (main) thread.
- Threads see each other's changes; a child process works on a **copy** and its changes never reach the parent.
- Processes are heavier to start (roughly ten times or more) and must exchange data by sending it; threads are light but share mutable state, which causes race conditions.
- **Concurrency** is about structure (many tasks in progress); **parallelism** is about literally running at the same time on several cores.
- Python's three tools: `threading` (preemptive, concurrent), `multiprocessing` (parallel), `asyncio` (cooperative, concurrent, single thread).
- Prefer passing messages over sharing mutable state.

---

## 🎯 Checkpoint 84

**Q1**

```python
import threading

items = []

def add():
    items.append("x")

t = threading.Thread(target=add)
t.start()
t.join()
print(items)
```

**Q2**

```python
import multiprocessing as mp

items = []

def add():
    items.append("x")

if __name__ == "__main__":
    p = mp.Process(target=add)
    p.start()
    p.join()
    print(items)
```

**Q3 — explain in words:** A script needs to download 200 files from a server. Based only on what you know so far, would you try threads or processes first? Why?

**Q4 — explain in words:** What is the difference between concurrency and parallelism? Give an example of something concurrent but not parallel.

**Q5 — explain in words:** Name two advantages of processes over threads and two advantages of threads over processes.

**Q6 — explain in words:** What does *preemptive* mean, and why does it make shared data dangerous?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
['x']
```

The thread shares the program's memory, so the main thread sees the appended item.

**Q2**

```text
[]
```

The child process appended to its own copy of `items`. The parent's list is untouched.

**Q3**

Threads (or `asyncio`). Downloading is mostly **waiting** on the network, so many downloads can be in progress while each one waits. Threads are light, share memory, and are enough for 200 waits. Processes would work but cost more to start and add no benefit for pure waiting.

**Q4**

Concurrency means several tasks are in progress during the same period (their execution may be interleaved); parallelism means they run at the same instant on different cores. One cook juggling two dishes, or one `asyncio` event loop switching between tasks, is concurrent without being parallel.

**Q5**

Processes: (1) real parallelism on several cores for Python code, (2) isolation: no shared state to corrupt, and one crashing does not take down the others. Threads: (1) cheap to start, (2) share memory so passing data is easy and needs no copying or serialisation.

**Q6**

Preemptive means the operating system can interrupt a thread at nearly any moment and run another. If the interrupted thread was halfway through updating a shared value, another thread can see or overwrite the half-finished state, which causes race conditions and lost updates.

</details>

**Next: Lesson 85 — The GIL. The one rule that explains why Python threads do not speed up your calculations.**

---

# Lesson 85 — The GIL

You have just learned that threads share memory, are cheap, and run concurrently. So surely, if a calculation takes 10 seconds, splitting it between 2 threads on a 2-core machine finishes in 5?

In Python, **no**. This lesson explains why, and, more usefully, exactly when it does *not* apply.

---

## 1. Take a moment and predict it

```python
import threading, time

def cpu(n=3_000_000):
    s = 0
    for i in range(n):
        s += i * i
    return s

# A: two calls, one after another
t0 = time.perf_counter()
cpu(); cpu()
print("sequential:", round(time.perf_counter() - t0, 2))

# B: two threads
t0 = time.perf_counter()
threads = [threading.Thread(target=cpu) for _ in range(2)]
for t in threads: t.start()
for t in threads: t.join()
print("2 threads: ", round(time.perf_counter() - t0, 2))
```

Measured on a 2-core machine:

```text
sequential: 0.34
2 threads:  0.32
```

Two threads, two cores, and **no speed-up at all**. The calculation did not run in parallel. Some older Python versions are even *slower* with threads here because of the cost of fighting over the lock described below.

For comparison, two **processes** doing the same work:

```text
2 processes: 0.16
```

Half the time. That is real parallelism. So something stops threads but not processes.

---

## 2. What the GIL is

The **Global Interpreter Lock (GIL)** is a lock inside the standard CPython interpreter. The rule it enforces:

> **Only one thread at a time may execute Python bytecode** within a process.

```text
 thread 1: ██████████░░░░░░░░░░██████████░░░░░░
 thread 2: ░░░░░░░░░░██████████░░░░░░░░░░██████
                      ▲ the GIL is passed back and forth
           only ONE thread holds it at any instant

 █ = running Python code   ░ = waiting for the GIL
```

Even with 16 cores, one process runs Python code on **one core at a time**. Threads still take turns, so the program stays *concurrent*, but it is not *parallel*.

(Say "CPython" when you want to be exact. CPython is the standard interpreter you download from python.org. Other implementations, such as Jython, do not have a GIL, and see section 9 for a new CPython build option.)

---

## 3. Why does it exist?

CPython tracks the lifetime of every object with a **reference count**: a small integer saying how many names point at the object. When the count reaches zero, the object is freed.

```python
import sys
x = []
print(sys.getrefcount(x))   # 2 (the name x, plus the temporary argument)
y = x
print(sys.getrefcount(x))   # 3
```

If two threads changed a reference count at the same time without protection, the count could end up wrong, causing either memory that is never freed (a leak) or memory freed too early (a crash). The simplest, fastest-for-one-thread solution was **one big lock** around the interpreter: the GIL. It also keeps many internal structures (lists, dicts) from being corrupted by simultaneous access.

The trade-off, made decades ago, was: simple and fast for single-threaded programs, at the cost of no CPU parallelism with threads.

---

## 4. The GIL is released while waiting

Here is the part that makes threads *very* useful in practice. A thread **releases the GIL whenever it waits** on the outside world:

- `time.sleep()`
- reading or writing files and sockets
- waiting for a network response (HTTP calls, database queries, SAP RFC calls)
- many operations inside C libraries (large compression, hashing, NumPy maths, and so on)

While one thread waits, others can run Python code. So for **waiting**, threads do overlap:

```python
import threading, time

def io():
    time.sleep(0.5)         # pretend this is a network call

t0 = time.perf_counter()
for _ in range(4): io()
print("sequential 4 waits:", round(time.perf_counter() - t0, 2))

t0 = time.perf_counter()
threads = [threading.Thread(target=io) for _ in range(4)]
for t in threads: t.start()
for t in threads: t.join()
print("4 threads, 4 waits:", round(time.perf_counter() - t0, 2))
```

Output:

```text
sequential 4 waits: 2.0
4 threads, 4 waits: 0.5
```

Four times faster, even with the GIL, because nobody was *computing*; they were all waiting. This is the single most important consequence:

| Workload | Threads help? | Why |
|----------|:-------------:|-----|
| Waiting (network, disk, database, `sleep`) | ✅ **Yes**, a lot | the GIL is released while waiting |
| Computing in pure Python (loops, parsing, maths) | ❌ **No** | only one thread can run Python code at a time |

---

## 5. How threads take turns: the switch interval

If a thread never waits, how does another one get a turn? The interpreter asks the running thread to give up the GIL after a fixed interval:

```python
import sys
print(sys.getswitchinterval())     # 0.005  (5 milliseconds)
```

Every 5 ms, a thread that is holding the GIL may be asked to release it. The switch can happen between bytecode instructions, which is the cause of the next surprise.

---

## 6. The GIL does NOT make your code thread-safe

A very common myth: *"Python has a GIL, so I do not need locks."* Wrong. The GIL protects the **interpreter's internals**, not **your logic**.

Look at what `counter += 1` really is:

```python
import dis

counter = 0
def f():
    global counter
    counter += 1

dis.dis(f)
```

```text
  4           RESUME                   0

  6           LOAD_GLOBAL              0 (counter)
              LOAD_CONST               1 (1)
              BINARY_OP               13 (+=)
              STORE_GLOBAL             0 (counter)
              RETURN_CONST             0 (None)
```

(The exact opcode names and numbers differ between Python versions.) The interesting part is the middle:

```text
  LOAD_GLOBAL  counter     ← 1. read the current value
  LOAD_CONST   1
  BINARY_OP    +=          ← 2. add
  STORE_GLOBAL counter     ← 3. write the result back
```

Three steps. A thread switch can land between any two of them. Two threads can both read the old value, both add one, and both write the same result, so **one increment is lost**.

Making the race visible. This version yields the GIL on purpose between the read and the write:

```python
import threading, time

counter = 0

def inc_slow(n):
    global counter
    for _ in range(n):
        tmp = counter
        time.sleep(0)         # give another thread a chance to run
        counter = tmp + 1

threads = [threading.Thread(target=inc_slow, args=(1000,)) for _ in range(4)]
for t in threads: t.start()
for t in threads: t.join()
print("expected 4000, got", counter)
```

A typical result (it varies from run to run):

```text
expected 4000, got 1002
```

Over 3,000 increments were silently lost. Lesson 87 fixes this with a `Lock`.

> **Honest caveat.** A *plain* `counter += 1` in a tight loop across four threads often produces the correct total on recent CPython versions. I ran exactly that three times, with 4,000,000 increments each, and got 4,000,000 every time. That is **luck of timing and of how the current interpreter schedules switches**, not a guarantee. It can fail on another version, another machine, or when the loop body changes. Code that is only correct "when you are lucky" is a bug waiting for production. Use a lock.

Some single operations are safe in practice (a lone `list.append(x)` or `dict[key] = value` is one step inside CPython), but that is an **implementation detail**. The moment you do *read, decide, write* with several steps, you need a lock.

---

## 7. What actually releases the GIL, and what does not

| Releases the GIL (others can run) | Holds the GIL (blocks others) |
|-----------------------------------|-------------------------------|
| `time.sleep`, `socket` / file I/O, waiting on a `Queue` | any pure-Python loop or function |
| waiting for a lock or for a subprocess | string/list/dict operations written in C (short ones) |
| large NumPy / compression / hashing calls (the C code lets go) | JSON parsing and regex matching in the standard library (they hold the GIL while they run) |

So "threads do not help CPU work" is true for **pure Python code**. If your heavy lifting happens inside a C library that releases the GIL (NumPy, many image or crypto libraries), threads can run those parts in parallel.

---

## 8. What to do about CPU-bound work

| Option | Idea | Cost |
|--------|------|------|
| **`multiprocessing`** / `ProcessPoolExecutor` | each process has its **own** interpreter and its **own** GIL | start-up time; data must be sent between processes |
| **A C-backed library** (NumPy, pandas, etc.) | the heavy loop runs in compiled code, often releasing the GIL | an extra dependency |
| **Better algorithm / data structure** | do less work (Lesson 99) | thinking time (often the biggest win!) |
| Rewrite hot code in a compiled language (Cython, Rust, C) | no GIL inside your compiled code | more tooling |

Rule of thumb: **processes for CPU, threads (or asyncio) for waiting.**

---

## 9. The GIL's future: free-threaded Python

Since Python 3.13 there is an **experimental** build of CPython (the "free-threaded" build, PEP 703) that can run **without the GIL**, letting Python threads use several cores. In later versions it moves toward being an officially supported build option. Key points, stated carefully because this area is changing quickly:

- It is a **separate, optional build**, not the interpreter you normally install. The standard build keeps the GIL.
- Single-threaded code can run somewhat slower on it, and some extension packages may not support it yet.
- You can check which you have (3.13+):

  ```python
  import sys
  print(sys._is_gil_enabled())      # True on a normal build
  ```

- **Removing the GIL does not remove the need for locks.** `counter += 1` is still three steps. Races become *more* likely, not less. Everything you learn in Lesson 87 stays relevant.

For now, assume the GIL is there, but design your code (isolated workers, queues) so it would also behave on a free-threaded build.

---

## 10. Myth check

| Myth | Reality |
|------|---------|
| "Threads in Python are useless." | They are excellent for **waiting** (network, disk, SAP calls). |
| "The GIL makes my code thread-safe." | It protects the interpreter, not your multi-step logic. Use locks. |
| "Adding threads will speed up my loop." | Not for pure-Python CPU work. |
| "The GIL is a Python language rule." | It is a CPython implementation detail. |
| "`multiprocessing` also has the GIL problem." | Each process has its own GIL, so processes run in parallel. |

---

## ✅ Takeaways

- The **GIL** lets only one thread run Python bytecode at a time in a CPython process.
- It exists to keep reference counting and interpreter internals safe, and it keeps single-threaded code fast and simple.
- Threads **do** overlap while waiting (I/O, `sleep`), because waiting releases the GIL: 4 waits of 0.5 s take about 0.5 s with threads.
- Threads do **not** speed up pure-Python CPU work (0.34 s sequential vs 0.32 s with two threads), while two processes did it in 0.16 s.
- The GIL does **not** make multi-step operations atomic. `counter += 1` is read, add, write; races lose updates. Use locks.
- For CPU-bound work: processes, C-backed libraries, or a better algorithm.
- Free-threaded CPython builds are experimental/optional and still need locks.

---

## 🎯 Checkpoint 85

**Q1**

On a machine with 4 cores, you run a pure-Python loop that takes 8 seconds. You split the work evenly across 4 threads. Roughly how long will it take? What if you use 4 processes instead?

**Q2**

```python
import threading, time

def work():
    time.sleep(1)

t0 = time.perf_counter()
ts = [threading.Thread(target=work) for _ in range(3)]
for t in ts: t.start()
for t in ts: t.join()
print(round(time.perf_counter() - t0))
```

**Q3**

```python
import sys
print(sys.getswitchinterval())
```

**Q4 — explain in words:** Why does `time.sleep` allow other threads to run but a long `for` loop does not?

**Q5 — explain in words:** A colleague says, "We use threads, but Python has a GIL, so our shared counter is automatically safe." What is wrong with that statement? What would you do?

**Q6 — explain in words:** Each process has its own GIL. Why does that make `multiprocessing` able to use all cores?

**Q7 — explain in words:** If Python were free-threaded (no GIL), would you still need locks? Why?

<details>
<summary><b>Show answers</b></summary>

**Q1**

With 4 threads: still about **8 seconds** (possibly a little more), because only one thread runs Python bytecode at a time. With 4 processes: roughly **2 seconds** plus start-up and data-transfer overhead, because each process has its own GIL and can occupy its own core.

**Q2**

```text
1
```

All three threads wait at the same time (the GIL is released while sleeping), so the total is about one second, not three.

**Q3**

```text
0.005
```

**Q4**

`time.sleep` is waiting on the outside world, so the thread releases the GIL while it waits and other threads can run. A long `for` loop is executing Python bytecode continuously and holds the GIL; other threads only get a turn when the interpreter forces a switch every 5 ms, and still cannot run at the same instant.

**Q5**

The GIL only protects the interpreter's internal data. A multi-step update such as `counter += 1` (read, add, write) can be interrupted between steps, so increments can be lost. Protect the update with a `threading.Lock` (or avoid sharing, for example by having each worker keep its own count and combining results at the end).

**Q6**

Each process runs its own interpreter with its own GIL, so two processes can execute Python bytecode at the same instant on different cores.

**Q7**

Yes. Removing the GIL does not make multi-step operations atomic: two threads can still read the same value and both write back an increment. Without a GIL these races can be even more frequent, so locks (or message passing) remain necessary.

</details>

**Next: Lesson 86 — CPU-bound vs I/O-bound. How to look at a slow program and know whether it is computing or waiting.**

---

# Lesson 86 — CPU-bound vs I/O-bound

Before choosing threads, processes, or `asyncio`, you have to answer one question about your program:

> **Where does the time go: computing, or waiting?**

Pick the wrong tool and you add complexity and gain nothing (or even go slower). This lesson teaches you to answer that question confidently, and with a measurement, not a guess.

---

## 1. The two kinds of slow

```text
 CPU-BOUND                                   I/O-BOUND
 (limited by processor speed)                (limited by waiting for something outside)

 ██████████████████████████████              ██░░░░░░░░░░░░░░░░██░░░░░░░░░░░░░░░░██
 the CPU is busy the whole time              the CPU is idle most of the time
 a faster CPU = a faster program             a faster CPU = same speed!
                                             (the network / disk / database is the limit)

 █ = computing   ░ = waiting
```

| | **CPU-bound** | **I/O-bound** |
|---|---|---|
| The program is slow because… | it is doing a lot of calculation | it is waiting for something |
| Typical examples | crunching numbers, parsing huge files, image processing, compression, encryption, big regex jobs, sorting millions of rows | HTTP/API calls, database queries, SAP RFC calls, reading from disk or network, waiting for user input, `time.sleep` |
| CPU usage while running | **near 100 %** of a core | **low** (mostly idle) |
| Best tool in Python | **processes** (Lesson 88) | **threads** (87) or **asyncio** (90+) |
| Adding more threads | no help (GIL) | big help |
| Adding more processes | big help (up to the core count) | works but wasteful |

(Terminology: *I/O* means input/output, meaning anything that leaves the CPU and talks to the outside world.)

---

## 2. Your own work, classified

You build things around SAP and agentic AI. Think about where the time goes:

| Task | Kind |
|------|------|
| Calling an SAP function module over RFC | I/O-bound (network and SAP's response time) |
| Calling an LLM API and waiting for the answer | I/O-bound |
| Querying MongoDB or PostgreSQL | I/O-bound |
| Reading 1,000 small files | I/O-bound |
| Parsing a 2 GB log with regexes | CPU-bound |
| Computing embeddings locally, hashing, compressing, encrypting | CPU-bound |
| Transforming a million records in pure Python | CPU-bound |
| Embedding calls to a remote API | I/O-bound (the remote server computes, you wait) |

A typical backend is **almost all I/O-bound**, which is why `asyncio` and threads are so common there.

---

## 3. Measuring instead of guessing

Python gives you two clocks, and comparing them is the cleanest test:

- `time.perf_counter()`: **wall-clock** time, like a stopwatch on the wall.
- `time.process_time()`: **CPU time** actually used by your process: only the time the CPU spent *running your code*.

```python
import time

def measure(label, fn):
    w0, c0 = time.perf_counter(), time.process_time()
    fn()
    wall = time.perf_counter() - w0
    cpu = time.process_time() - c0
    print(f"{label:8} wall {wall:.2f}s   cpu {cpu:.2f}s   cpu/wall {cpu / wall:.2f}")

measure("sleep",   lambda: time.sleep(0.3))
measure("compute", lambda: sum(i * i for i in range(1_000_000)))
```

Output:

```text
sleep    wall 0.30s   cpu 0.00s   cpu/wall 0.00
compute  wall 0.05s   cpu 0.05s   cpu/wall 1.00
```

The **cpu/wall ratio** tells the story:

| Ratio | Meaning |
|-------|---------|
| near **0** | the program is almost entirely **waiting** (I/O-bound) |
| near **1** | the program is almost entirely **computing** (CPU-bound) |
| in between | **mixed**: some of each |

This is the cheapest diagnostic in the book. Run your slow function under both clocks and you know which family you are in.

(One caution: `process_time` counts CPU time summed across the threads of the process. For code that already uses several processes, measure inside a worker or use a profiler, Lesson 99.)

---

## 4. Other ways to tell

- **Task Manager** (`Ctrl+Shift+Esc`), *Details* tab: watch the `python.exe` row. A CPU-bound script pegs one core (about 100 divided by the number of cores per cent in the overall view); an I/O-bound script sits near zero.
- **Resource Monitor** (`resmon` in the Windows Run box) shows disk and network activity per process.
- **Count your cores** in CMD:

  ```bat
  echo %NUMBER_OF_PROCESSORS%
  ```

  or in Python: `os.cpu_count()`.
- **A profiler** (Lesson 99) shows which functions take time, and whether the time is inside your code or inside calls such as `socket.recv`.
- **Try it with a fake delay.** If replacing the slow call with `time.sleep(1)` makes the program take about the same time, it was waiting.

---

## 5. Mixed workloads

Real programs are often both. Example: fetch 100 pages, then parse each with heavy regexes.

```text
  fetch fetch fetch ... fetch  →  parse parse parse ... parse
  └──── I/O-bound ────────┘      └────── CPU-bound ───────┘
     threads / asyncio              processes
```

The usual structure is a **pipeline**: an I/O stage using threads or `asyncio` feeds work into a CPU stage using a process pool (Lesson 98 shows how). Do not force one tool onto both halves.

---

## 6. Amdahl's law: why 8 cores rarely means 8× faster

Speeding up part of a program only helps the part you sped up. If 20 % of your program is sequential (cannot be split), then even with infinite cores the best speed-up is 5×.

```text
 Total time = sequential part + parallel part

 10 s = 2 s (must run alone) + 8 s (can be split across workers)

 with 4 workers:   2 s + 8/4 s = 4 s    (2.5× faster, not 4×)
 with 100 workers: 2 s + 8/100 s = 2.08 s  (4.8× faster, not 100×)
```

Add the extra costs that are real: starting workers, sending data to them, collecting results. This is why small tasks often get **slower** when parallelised. Parallelism pays off when each unit of work is **big enough** to outweigh the overhead of handing it out.

A quick check from earlier in the phase: for 4 CPU jobs on 2 cores, the process pool took about 0.25 s against 0.42 s sequential: faster, but not 2× once start-up and result passing are included.

---

## 7. Choosing: a decision table

| Situation | Reach for |
|-----------|-----------|
| A few dozen waits (API calls, files, SAP calls) | `ThreadPoolExecutor` (Lesson 89) |
| Thousands of waits, or a server holding many open connections | `asyncio` (Lessons 90–98) |
| Heavy pure-Python calculation on many independent items | `ProcessPoolExecutor` / `multiprocessing.Pool` |
| Heavy numeric work on arrays | a C-backed library (NumPy etc.), maybe plus processes |
| One huge sequential computation that cannot be split | a better algorithm (Lesson 99), or a compiled extension |
| Not sure | **measure first** (section 3), then decide |

---

## 8. Two classic mistakes

1. **Using threads to speed up number-crunching.** No gain (Lesson 85). Use processes.
2. **Using processes to speed up network calls.** Works, but each process costs memory and start-up time; threads or `asyncio` do the same job much more cheaply.

---

## ✅ Takeaways

- **CPU-bound** programs are limited by computation; **I/O-bound** programs are limited by waiting on the outside world.
- Compare `time.perf_counter()` (wall) with `time.process_time()` (CPU): a ratio near 0 means waiting, near 1 means computing.
- I/O-bound work: threads or `asyncio`. CPU-bound pure-Python work: processes (or a C-backed library, or a better algorithm).
- Real programs are often mixed; build a pipeline with the right tool for each stage.
- Parallel speed-up is limited by the sequential part (Amdahl's law) and by overhead; small tasks may get slower when parallelised.
- Always **measure** before choosing a concurrency tool.

---

## 🎯 Checkpoint 86

**Q1 — classify each as CPU-bound or I/O-bound**

a) calling an LLM API for each of 500 documents  
b) computing SHA-256 hashes of 500 large files in pure Python loops  
c) downloading 50 images  
d) resizing 50 images that are already on disk  
e) running 200 SQL queries one by one

**Q2**

```python
import time

w0, c0 = time.perf_counter(), time.process_time()
time.sleep(0.2)
wall = time.perf_counter() - w0
cpu = time.process_time() - c0
print(wall > 0.19, cpu < 0.05)
```

**Q3 — explain in words:** A script takes 30 seconds. Task Manager shows its `python.exe` sitting at 1–2 % CPU for the whole time. Which family is it, and which tool do you try first?

**Q4 — explain in words:** Why can parallelising a task make it *slower*?

**Q5 — explain in words:** 25 % of a program must run sequentially. What is the maximum possible speed-up, even with unlimited workers?

**Q6 — explain in words:** Describe a pipeline for "fetch 100 web pages, then run a heavy parse on each" and say which tool fits each stage.

<details>
<summary><b>Show answers</b></summary>

**Q1**

a) I/O-bound (waiting on a remote service). b) CPU-bound. c) I/O-bound. d) CPU-bound. e) I/O-bound (waiting on the database).

**Q2**

```text
True True
```

`sleep` takes about 0.2 s of wall-clock time but almost no CPU time.

**Q3**

I/O-bound: the process is mostly waiting. Try threads (a thread pool) or `asyncio` to overlap the waits. Processes would not help.

**Q4**

Parallelism has overhead: starting workers, serialising and sending data to them, collecting results, and coordinating. If each task is small, the overhead can exceed the time saved. Part of the program may also be sequential (Amdahl's law).

**Q5**

4×, because 25 % stays sequential: at best the remaining 75 % shrinks to nothing, so total time ≥ 25 % of the original.

**Q6**

Stage 1 (fetching) is I/O-bound: use threads or `asyncio` to overlap the waits. Stage 2 (parsing) is CPU-bound: feed the downloaded pages to a process pool so the parsing uses several cores. A queue or an `asyncio` `run_in_executor` call connects the stages.

</details>

**Next: Lesson 87 — `threading`. Putting threads to work: starting them, protecting shared data, and shutting them down cleanly.**

# Lesson 87 — `threading`

Time to put threads to work. `threading` is the standard-library module for running several pieces of your program **concurrently inside one process**. It is the right tool when your program spends its time **waiting**: SAP calls, HTTP requests, database queries, file downloads.

This lesson has more moving parts than the last three, so it goes in layers: first the basics (start, join, arguments), then what goes wrong (errors, races), then the tools that fix it (locks, events, queues), then the tidy way to shut everything down.

---

## 1. The smallest thread

```python
import threading

def say(msg, times=1):
    for _ in range(times):
        print(msg, "from", threading.current_thread().name)

t = threading.Thread(target=say, args=("hi",), kwargs={"times": 2}, name="worker-1")
print(t.name, t.is_alive(), t.daemon, t.ident)   # before starting
t.start()                                         # begin running
t.join()                                          # wait until it finishes
print(t.is_alive(), t.ident is not None)          # after finishing
```

Output:

```text
worker-1 False False None
hi from worker-1
hi from worker-1
False True
```

Walk through it:

| Step | What it does |
|------|--------------|
| `Thread(target=say, ...)` | **Creates** the thread object. Nothing runs yet. `target` is the function to run (the function itself, *not* a call). |
| `args=(...)`, `kwargs={...}` | The arguments passed to `target`. `args` must be a **tuple**. |
| `name="worker-1"` | A label that shows up in logs and tracebacks. Give your threads names. |
| `t.start()` | Asks the OS to start the thread. Returns immediately; the thread runs "on the side". |
| `t.join()` | The **caller waits** until the thread has finished. |
| `t.ident` | The thread's identifier. It is `None` until the thread starts. |

```text
 main thread:  ──────── start() ─────────────── join() ────────►
                          │                      ▲
 worker-1:                └─── say() runs ───────┘ done
```

### ⚠️ Trap: pass the function, do not call it

```python
import threading

def hello():
    print("hello from", threading.current_thread().name)

t = threading.Thread(target=hello())    # ❌ calls hello() RIGHT NOW in the main thread
t.start(); t.join()
```

```text
hello from MainThread
```

`hello()` ran immediately in the **main** thread, returned `None`, and `target=None` means "this thread does nothing". Write `target=hello` (no parentheses).

### ⚠️ Trap: a thread can only be started once

```python
import threading

t = threading.Thread(target=lambda: None)
t.start(); t.join()
try:
    t.start()
except RuntimeError as e:
    print(e)
```

```text
threads can only be started once
```

Create a fresh `Thread` object for every run.

---

## 2. Many threads: the standard shape

Almost every threaded program has the same shape: **create all, start all, join all.**

```python
import threading

results = []

def work(i):
    results.append(i * i)

threads = [threading.Thread(target=work, args=(i,)) for i in range(5)]
for t in threads: t.start()
for t in threads: t.join()
print(sorted(results))
```

```text
[0, 1, 4, 9, 16]
```

Why `sorted`? Because the threads finish in whatever order the OS schedules them. **Never rely on completion order** unless you enforce one.

Why two separate loops, rather than `start(); join()` together in one loop? Because `join()` waits. Joining inside the start loop would run the threads **one after another** and destroy the concurrency.

```text
 ❌ start, join, start, join          ✅ start, start, start, join, join, join
   ──A──┐                               ──A───────┐
        ──B──┐                          ──B───────┤
             ──C──                      ──C───────┘
   total = A + B + C                    total = max(A, B, C)
```

### ⚠️ Trap: `lambda` in a loop

```python
import threading

out = []
ts = [threading.Thread(target=lambda: out.append(i)) for i in range(3)]
for t in ts: t.start()
for t in ts: t.join()
print("lambda in loop:", sorted(out))

out = []
ts = [threading.Thread(target=lambda i=i: out.append(i)) for i in range(3)]
for t in ts: t.start()
for t in ts: t.join()
print("fixed:", sorted(out))
```

```text
lambda in loop: [2, 2, 2]
fixed: [0, 1, 2]
```

This is the late-binding closure trap from Phase 1 (Lesson 5): the lambda looks up `i` when it **runs**, by which time the loop has finished and `i` is `2`. Pass values through `args=`, or bind with a default argument (`lambda i=i: ...`).

---

## 3. A realistic example: parallel "RFC" calls

Suppose you must call four SAP function modules, each taking a few tenths of a second. (`fake_rfc` here just sleeps; in real life it would be a network round-trip.)

```python
import threading, time

def fake_rfc(name, delay):
    time.sleep(delay)                 # pretend: network + SAP processing time
    return f"{name}: done in {delay:.1f}s"

calls = [("BAPI_USER_GET_DETAIL", 0.3), ("BAPI_MATERIAL_GETLIST", 0.5),
         ("RFC_READ_TABLE", 0.4), ("BAPI_PO_GETDETAIL", 0.2)]

results = {}
results_lock = threading.Lock()

def worker(name, delay):
    out = fake_rfc(name, delay)
    with results_lock:
        results[name] = out

t0 = time.perf_counter()
threads = [threading.Thread(target=worker, args=c) for c in calls]
for t in threads: t.start()
for t in threads: t.join()
print(f"total {time.perf_counter() - t0:.1f}s (sequential would be {sum(d for _, d in calls):.1f}s)")
for name in sorted(results): print(results[name])
```

```text
total 0.5s (sequential would be 1.4s)
BAPI_MATERIAL_GETLIST: done in 0.5s
BAPI_PO_GETDETAIL: done in 0.2s
BAPI_USER_GET_DETAIL: done in 0.3s
RFC_READ_TABLE: done in 0.4s
```

The total is the **longest single call** (0.5 s), not the sum (1.4 s). That is the whole promise of threads for waiting work. The `Lock` around the dictionary write is explained in section 6. (Strictly, a single `dict[key] = value` is safe in CPython, but the habit of locking shared writes is worth building.)

> **Real-world caution.** Fire 500 simultaneous calls at a real SAP system and you may overload it or hit a connection limit. Production code limits concurrency (a pool with a fixed number of workers, Lesson 89, or a semaphore, section 10). More threads is not always better.

---

## 4. Threads and exceptions

An exception inside a thread **does not travel back to the code that started it**.

```python
import threading

def boom():
    raise ValueError("bad thing")

t = threading.Thread(target=boom, name="boomer")
t.start(); t.join()
print("main continues")
```

```text
Exception in thread boomer:
Traceback (most recent call last):
  File "...threading.py", line 1044, in _bootstrap_inner
    self.run()
  ...
ValueError: bad thing
main continues
```

The thread dies, the traceback is printed to stderr (on Python 3.13 the first line reads `Exception in thread boomer:` because we gave it a name; an unnamed thread shows `Thread-1 (boom)`), and the main thread carries on as if nothing happened. `join()` does **not** re-raise. If you do not read stderr, you will never know.

### Capturing the error

Option 1: catch inside the thread and store the problem:

```python
import threading

class Job(threading.Thread):
    def __init__(self, n):
        super().__init__(name=f"job-{n}")
        self.n = n
        self.result = None
        self.error = None

    def run(self):                           # this is what the thread executes
        try:
            if self.n == 2:
                raise ValueError("bad 2")
            self.result = self.n * 2
        except Exception as e:
            self.error = e

jobs = [Job(n) for n in range(4)]
for j in jobs: j.start()
for j in jobs: j.join()
for j in jobs: print(j.name, j.result, repr(j.error))
```

```text
job-0 0 None
job-1 2 None
job-2 None ValueError('bad 2')
job-3 6 None
```

Subclassing `Thread` and overriding `run()` is an alternative to passing `target=`. It is handy when the thread needs to keep state (here `result` and `error`).

Option 2: install a global hook, `threading.excepthook`, that is called for every uncaught thread exception:

```python
import threading

seen = []
threading.excepthook = lambda args: seen.append(
    (args.thread.name, args.exc_type.__name__, str(args.exc_value)))

def boom(): raise ValueError("bad thing")
t = threading.Thread(target=boom, name="boomer2"); t.start(); t.join()
print(seen)
threading.excepthook = threading.__excepthook__     # restore the default
```

```text
[('boomer2', 'ValueError', 'bad thing')]
```

The hook is the right place to send thread crashes to your logging system.

Option 3 (the cleanest): use `ThreadPoolExecutor` (Lesson 89), whose `Future.result()` **re-raises** the exception in the caller.

---

## 5. `join(timeout)`, `is_alive()` and enumerating threads

```python
import threading, time

t = threading.Thread(target=time.sleep, args=(0.3,))
t.start()
t.join(0.05)                            # wait at most 0.05 s
print("alive after short join:", t.is_alive())
t.join()                                # now wait fully
print("active:", threading.active_count(), [x.name for x in threading.enumerate()])
```

```text
alive after short join: True
active: 1 ['MainThread']
```

`join(timeout)` **does not tell you whether it timed out**: it simply returns. Check `is_alive()` afterwards. And **a thread cannot be killed from outside**: there is no `t.kill()`. To stop a thread you must ask it to stop (section 8) and let it exit by itself.

---

## 6. Locks: protecting shared data

Remember the lost-update race from Lesson 85? Here is the fix.

```python
import threading, time

counter = 0
lock = threading.Lock()

def inc_safe(n):
    global counter
    for _ in range(n):
        with lock:                    # only one thread at a time may run this block
            tmp = counter
            time.sleep(0)             # try to provoke a switch, it cannot matter now
            counter = tmp + 1

threads = [threading.Thread(target=inc_safe, args=(1000,)) for _ in range(4)]
for t in threads: t.start()
for t in threads: t.join()
print("expected 4000, got", counter)
```

```text
expected 4000, got 4000
```

The unsafe version (Lesson 85) lost thousands of updates. Wrapping the read-modify-write in `with lock:` makes it **atomic with respect to other threads that use the same lock**.

```text
 thread 1:  [acquire]──read──write──[release]
 thread 2:             waits ...............[acquire]──read──write──[release]
```

### The Lock API

```python
import threading

lock = threading.Lock()
print(lock.acquire(), lock.acquire(blocking=False), lock.locked())
lock.release()
print(lock.locked())
try:
    lock.release()
except RuntimeError as e:
    print("release unlocked:", e)
print(lock.acquire(timeout=0.05))     # free: gets it
print(lock.acquire(timeout=0.05))     # already held: gives up after 0.05 s
lock.release()
```

```text
True False True
False
release unlocked: release unlocked lock
True
False
```

| Call | Meaning |
|------|---------|
| `lock.acquire()` | take the lock, **wait** until it is free; returns `True` |
| `lock.acquire(blocking=False)` | try once; returns `True`/`False` immediately |
| `lock.acquire(timeout=s)` | wait at most `s` seconds; returns `True`/`False` |
| `lock.release()` | give it back; releasing an unlocked lock is a `RuntimeError` |
| `lock.locked()` | is it held right now? (a snapshot, not a guarantee) |
| `with lock:` | acquire on entry, **release on exit even if an exception happens** |

**Always prefer `with lock:`** over manual `acquire()` / `release()`. This is the context-manager guarantee from Phase 3 (Lessons 50–52):

```python
import threading
l2 = threading.Lock()
try:
    with l2:
        raise KeyError("x")
except KeyError:
    print("lock released after error:", not l2.locked())
```

```text
lock released after error: True
```

### ⚠️ Trap: a plain `Lock` is not re-entrant

If a thread that already holds a `Lock` tries to acquire it again, it **waits for itself forever**: a deadlock with just one thread. (I show it with a timeout so that the example ends instead of hanging.)

```python
import threading

lock = threading.Lock()
with lock:
    print("second acquire succeeded?", lock.acquire(timeout=0.1))
```

```text
second acquire succeeded? False
```

Without the timeout, that second `acquire()` would hang the program. When a function that holds the lock calls another that also takes it, use an **`RLock`** ("re-entrant lock"), which lets the same thread acquire it several times:

```python
import threading

r = threading.RLock()
with r:
    with r:
        print("rlock reentrant ok")
```

```text
rlock reentrant ok
```

### ⚠️ Deadlock: two locks, opposite order

```text
 thread 1: holds A, wants B
 thread 2: holds B, wants A       → both wait forever
```

Demonstration made safe with timeouts (without the timeouts this would simply hang):

```python
import threading, time

a, b = threading.Lock(), threading.Lock()
res = []

def w1():
    with a:
        time.sleep(0.1)
        got = b.acquire(timeout=0.3)
        res.append(("w1", got))
        if got: b.release()

def w2():
    with b:
        time.sleep(0.1)
        got = a.acquire(timeout=0.3)
        res.append(("w2", got))
        if got: a.release()

ts = [threading.Thread(target=w1), threading.Thread(target=w2)]
for x in ts: x.start()
for x in ts: x.join()
print(sorted(res))
```

A typical result (which side times out first varies from run to run, and at least one of them must fail):

```text
[('w1', False), ('w2', True)]
```

Both workers were stuck waiting for the other. The first to give up (`w1`) released `a` on leaving its `with`, which let `w2` through. Prevent deadlocks by:

1. **Always acquiring multiple locks in the same global order** (for example, sorted by name).
2. Holding locks for as short a time as possible.
3. Never calling unknown code (callbacks) while holding a lock.
4. Or avoiding shared state entirely with queues (section 9).

---

## 7. `Event`: a flag threads can wait on

An `Event` is a boolean flag with a **blocking wait**. One thread sets it; others wake up.

```python
import threading, time

ev = threading.Event()

def waiter():
    ok = ev.wait(timeout=2)           # blocks until set() or 2 s pass
    print("waiter got", ok)

t = threading.Thread(target=waiter)
t.start()
time.sleep(0.05)
print("is_set:", ev.is_set())
ev.set()                              # wake the waiter
t.join()
ev.clear()                            # back to "not set"
print("after clear:", ev.is_set())
```

```text
is_set: False
waiter got True
after clear: False
```

`ev.wait(timeout)` returns `True` if the event was set, `False` if the timeout expired.

---

## 8. Stopping a thread cleanly: the stop-flag pattern

You cannot kill a thread. Instead, give it a flag to check, and let it exit on its own:

```python
import threading, time

stop = threading.Event()
ticks = []

def ticker():
    while not stop.is_set():
        ticks.append(1)
        stop.wait(0.02)               # sleeps 0.02 s, but wakes IMMEDIATELY if stop is set

t = threading.Thread(target=ticker)
t.start()
time.sleep(0.11)
stop.set()                            # ask it to stop
t.join()                              # wait for it to finish its current step
print("ran several times:", len(ticks) >= 3)
```

```text
ran several times: True
```

Notice `stop.wait(0.02)` instead of `time.sleep(0.02)`: a plain sleep would keep the thread asleep for the whole interval before it noticed the flag; `Event.wait` returns the moment `set()` is called. This is the idiom for background loops (heartbeats, pollers).

### Daemon threads

```python
import threading, time

def forever():
    while True:
        time.sleep(1)

d = threading.Thread(target=forever, daemon=True)
d.start()
print("daemon:", d.daemon)
```

```text
daemon: True
```

A **daemon thread** does not stop the program from exiting: when only daemon threads remain, Python quits and they are killed abruptly (no `finally`, no flushing). Non-daemon threads (the default) keep the program alive until they finish. Use daemons only for work that is safe to abandon (a background monitor), and never for anything that writes files or databases.

---

## 9. `queue.Queue`: the safest way to share work

A `queue.Queue` is **already thread-safe**: its internal locking is done for you. The producer/consumer pattern uses it to pass work and results between threads without any shared mutable state.

```python
import threading, queue

q = queue.Queue(maxsize=3)         # at most 3 waiting items (back-pressure)
out = []

def producer():
    for i in range(5):
        q.put(i)                   # blocks if the queue is full
    q.put(None)                    # sentinel: "no more work"

def consumer():
    while (item := q.get()) is not None:
        out.append(item * 10)
        q.task_done()
    q.task_done()

p = threading.Thread(target=producer)
c = threading.Thread(target=consumer)
p.start(); c.start()
p.join(); c.join()
q.join()                           # returns when every item has been task_done()
print(out)
```

```text
[0, 10, 20, 30, 40]
```

```text
 producer ──put──► [ queue, max 3 ] ──get──► consumer
                    blocks when full          blocks when empty
```

| Method | Meaning |
|--------|---------|
| `put(x)` | add; **waits** if the queue is full (when `maxsize` > 0) |
| `get()` | remove and return; **waits** if empty |
| `put_nowait(x)` / `get_nowait()` | do not wait; raise `queue.Full` / `queue.Empty` |
| `get(timeout=s)` | wait at most `s` seconds, then raise `queue.Empty` |
| `task_done()` | called by the consumer: "I finished one item" |
| `join()` | block until every item that was `put` has been marked `task_done` |
| `qsize()` | approximate size (unreliable with several threads) |

```python
import queue

try:
    queue.Queue().get_nowait()
except queue.Empty:
    print("Empty")

q1 = queue.Queue(1)
q1.put(1)
try:
    q1.put_nowait(2)
except queue.Full:
    print("Full")

try:
    queue.Queue().get(timeout=0.05)
except queue.Empty:
    print("get timeout -> Empty")
```

```text
Empty
Full
get timeout -> Empty
```

Two sibling classes change the order of removal:

```python
import queue

pq = queue.PriorityQueue()
for x in [(3, "c"), (1, "a"), (2, "b")]: pq.put(x)
print([pq.get() for _ in range(3)])      # smallest first

lq = queue.LifoQueue()
for i in range(3): lq.put(i)
print([lq.get() for _ in range(3)])      # last in, first out (a stack)
```

```text
[(1, 'a'), (2, 'b'), (3, 'c')]
[2, 1, 0]
```

### The "sentinel" and several consumers

With **one** consumer, one `None` stops it. With `N` consumers, put `N` sentinels, one per consumer, or each consumer must re-put the sentinel for the next.

### ⚠️ Trap: forgetting `task_done()`

`q.join()` waits until `task_done()` has been called once for every `put`. If a consumer forgets (or dies by an exception before calling it), `q.join()` **hangs forever**. Put `task_done()` in a `finally:` block.

---

## 10. Limiting concurrency: `Semaphore`

A `Semaphore(n)` lets at most `n` threads into a block at once. It is a lock that counts.

```python
import threading, time

sem = threading.Semaphore(2)
active = 0
peak = 0
m = threading.Lock()

def limited():
    global active, peak
    with sem:                              # at most 2 threads in here
        with m:
            active += 1
            peak = max(peak, active)
        time.sleep(0.05)
        with m:
            active -= 1

ts = [threading.Thread(target=limited) for _ in range(6)]
for x in ts: x.start()
for x in ts: x.join()
print("peak concurrent:", peak)
```

```text
peak concurrent: 2
```

Six threads were started, but only two were ever inside the block at the same time. This is the right tool for "no more than 5 connections to SAP at once".

---

## 11. `Condition` and `Barrier` (the rarer tools)

`Condition` lets a thread wait until **some state becomes true**, instead of polling in a loop:

```python
import threading, time

cond = threading.Condition()
items = []

def consume():
    with cond:
        cond.wait_for(lambda: len(items) >= 2)     # sleeps until the lambda is True
        print("consumed", items)

t = threading.Thread(target=consume)
t.start()
for i in range(2):
    time.sleep(0.03)
    with cond:
        items.append(i)
        cond.notify()                              # wake the waiter to re-check
t.join()
```

```text
consumed [0, 1]
```

`Barrier(n)` makes `n` threads wait for each other at a meeting point:

```python
import threading, time

bar = threading.Barrier(3)
order = []

def runner(i):
    time.sleep(i * 0.03)
    order.append(f"before{i}")
    bar.wait()                              # blocks until all 3 have arrived
    order.append(f"after{i}")

ts = [threading.Thread(target=runner, args=(i,)) for i in range(3)]
for x in ts: x.start()
for x in ts: x.join()
print(order[:3], sorted(order[3:]))
```

```text
['before0', 'before1', 'before2'] ['after0', 'after1', 'after2']
```

All three `before` entries come first because nobody passes the barrier until everyone has arrived. You will rarely need these two. A queue solves most coordination problems more simply.

---

## 12. `threading.local` and `Timer`

Thread-local storage gives each thread its **own private value** under the same name:

```python
import threading, time

loc = threading.local()
res = {}

def setloc(v):
    loc.v = v                               # each thread sets ITS OWN loc.v
    time.sleep(0.02)
    res[threading.current_thread().name] = loc.v

ts = [threading.Thread(target=setloc, args=(i,), name=f"t{i}") for i in range(3)]
for x in ts: x.start()
for x in ts: x.join()
print(dict(sorted(res.items())))
```

```text
{'t0': 0, 't1': 1, 't2': 2}
```

(Typical use: one database connection per thread, because many connection objects must not be shared.)

`Timer` runs a function once after a delay:

```python
import threading

tm = threading.Timer(0.05, lambda: print("timer fired"))
tm.start()
tm.join()
```

```text
timer fired
```

---

## 13. Printing and logging from threads

`print` from several threads can interleave mid-line, because a line is written in pieces. Use the `logging` module (Phase 3, Lesson 64): it is thread-safe, and `%(threadName)s` in the format string tells you who wrote each line:

```python
import logging
logging.basicConfig(level=logging.INFO,
                    format="%(threadName)s %(levelname)s %(message)s")
```

---

## 14. Summary: which primitive for which problem

| Problem | Tool |
|---------|------|
| Protect a shared value during read-modify-write | `Lock` (`with lock:`) |
| Same thread needs to re-take the lock | `RLock` |
| Signal "something happened" / ask a thread to stop | `Event` |
| Pass work or results between threads | `queue.Queue` (**the default choice**) |
| Allow at most N threads into a section | `Semaphore(N)` |
| Wait until a condition on shared state is true | `Condition` |
| Make N threads rendezvous | `Barrier` |
| Per-thread private state | `threading.local` |
| Run something later | `Timer` |

---

## ✅ Takeaways

- `Thread(target=fn, args=(...))` creates; `start()` runs; `join()` waits. Create all, start all, then join all.
- Pass the function (`target=fn`), never the call (`target=fn()`). `args` is a tuple. A thread can only be started once.
- Threads finish in **unpredictable order**; never rely on it.
- An exception in a thread does **not** reach the caller. Capture it (try/except, `excepthook`) or use a `ThreadPoolExecutor` (Lesson 89).
- Protect read-modify-write on shared data with `with lock:`. A plain `Lock` is not re-entrant (use `RLock`); locks acquired in inconsistent order cause deadlock.
- You cannot kill a thread: ask it to stop with an `Event` flag, and use `Event.wait(t)` rather than `sleep(t)`.
- `queue.Queue` is thread-safe and the cleanest way to pass work; remember `task_done()` in a `finally`.
- `Semaphore(n)` limits concurrency; `Condition`, `Barrier`, `local`, `Timer` cover the rarer cases.
- Daemon threads are killed abruptly at exit; do not use them for work that must finish.

---

## 🎯 Checkpoint 87

**Q1**

```python
import threading

def f(x):
    print("got", x)

t = threading.Thread(target=f(5))
t.start()
t.join()
print("end")
```

**Q2**

```python
import threading

done = []
threads = [threading.Thread(target=lambda: done.append(k)) for k in range(3)]
for t in threads: t.start()
for t in threads: t.join()
print(sorted(done))
```

**Q3**

```python
import threading

def boom():
    raise RuntimeError("oops")

t = threading.Thread(target=boom)
t.start()
t.join()
print("after join")
```

Does `join()` raise? What gets printed besides `after join`, and where?

**Q4**

```python
import threading

lock = threading.Lock()
with lock:
    print(lock.acquire(blocking=False))
print(lock.locked())
```

**Q5**

```python
import queue

q = queue.Queue()
q.put("a"); q.put("b")
print(q.get(), q.qsize())
try:
    q.get_nowait(); q.get_nowait()
except queue.Empty:
    print("empty")
```

**Q6 — explain in words:** Why is it a mistake to write `for t in threads: t.start(); t.join()` as one loop?

**Q7 — explain in words:** Give two ways to stop a thread that loops forever, and explain why `time.sleep(1)` inside it is worse than `stop_event.wait(1)`.

**Q8 — explain in words:** What causes a deadlock with two locks, and what is the simplest rule that prevents it?

**Q9 — explain in words:** When would you choose a `Queue` over a `Lock` with a shared list?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
got 5
end
```

`f(5)` is called immediately in the main thread (printing `got 5`) and returns `None`, so the thread's target is `None` and it does nothing. The bug is `target=f(5)`; it should be `target=f, args=(5,)`.

**Q2**

```text
[2, 2, 2]
```

Late binding: every lambda reads `k` after the comprehension is finished, when `k` is 2. Fix with `lambda k=k: done.append(k)` or `args=`.

**Q3**

`join()` does not raise. The traceback is printed to **stderr** by the thread machinery (`Exception in thread Thread-1 (boom): ... RuntimeError: oops`), then `after join` is printed. The exception never reaches the main thread.

**Q4**

```text
False
False
```

A plain `Lock` is already held by this thread, so the non-blocking acquire fails and returns `False` (it is not re-entrant). After the `with` block ends the lock has been released, so `locked()` is `False`.

**Q5**

```text
a 1
empty
```

`q.get()` returns `"a"` (FIFO); one item remains, so `qsize()` is 1. The first `get_nowait()` takes `"b"`, the second finds the queue empty and raises `queue.Empty`.

**Q6**

`join()` blocks until that thread finishes, so the loop would wait for thread 1 to complete before even starting thread 2. The threads would run one after another and you lose all concurrency. Start every thread first, then join them all.

**Q7**

(1) Give the thread a stop `Event` (or other flag) that the loop checks and that the main thread sets, then `join()`. (2) Make it a daemon so the interpreter can exit without waiting (only if abrupt termination is acceptable); there is no way to kill it directly. `time.sleep(1)` keeps the thread asleep for the whole second even if the stop flag is set at once, delaying shutdown by up to a second; `stop_event.wait(1)` returns immediately when the event is set.

**Q8**

Thread 1 holds lock A and waits for B while thread 2 holds B and waits for A, so neither can ever proceed. The simplest prevention is to always acquire locks in the same global order everywhere (and hold them briefly); alternatively use timeouts or avoid shared state with queues.

**Q9**

When threads are passing work or results from one to another (producer/consumer). The queue handles all the locking and blocking, supports back-pressure with `maxsize`, and avoids bugs from forgotten locks. A lock with a shared list is better when many threads must read and modify the same structure in place.

</details>

**Next: Lesson 88 — `multiprocessing`. Escaping the GIL with separate processes, and the new problems that isolation creates.**

---

# Lesson 88 — `multiprocessing`

Threads cannot speed up CPU-bound Python (Lesson 85). Processes can, because each has its own interpreter and its own GIL. `multiprocessing` is the standard-library module with an API deliberately similar to `threading`, so a lot of this will feel familiar. The new complication is the one you saw in Lesson 84: **processes do not share memory**.

---

## 1. The smallest process

```python
import multiprocessing as mp

def square(x):
    print("child computing", x * x)

if __name__ == "__main__":                 # ← MANDATORY on Windows
    p = mp.Process(target=square, args=(3,), name="calc")
    print(p.name, p.is_alive(), p.exitcode, p.pid)
    p.start()
    p.join()
    print(p.exitcode, p.is_alive())
```

```text
calc False None None
child computing 9
0 False
```

| Attribute | Meaning |
|-----------|---------|
| `p.pid` | the OS process id (`None` until started) |
| `p.exitcode` | `None` while running/not started; `0` = success; positive = an exception or `sys.exit(n)`; **negative = killed by signal** |
| `p.is_alive()` | still running? |
| `p.terminate()` | forcibly stop it (signal on Linux, `TerminateProcess` on Windows). Unclean: no `finally` blocks run in the child |
| `p.kill()` | like terminate but harsher on Linux |
| `p.daemon` | daemon processes are terminated when the parent exits |

```python
import multiprocessing as mp, time

def fail(x):
    raise ValueError(f"bad {x}")

if __name__ == "__main__":
    p = mp.Process(target=fail, args=(3,)); p.start(); p.join()
    print("exitcode after exception:", p.exitcode)      # 1, and a traceback was printed to stderr

    p = mp.Process(target=time.sleep, args=(30,)); p.start()
    p.terminate(); p.join()
    print("exitcode after terminate:", p.exitcode)      # -15 on Linux (killed by signal 15)
```

```text
exitcode after exception: 1
exitcode after terminate: -15
```

(The `-15` means "killed by signal 15" on Linux/macOS. Windows has no signals, so check the exact `exitcode` there rather than assuming `-15`. The point to remember: non-zero means failure, and an exception inside a child **never reaches the parent**, exactly like threads.)

---

## 2. The `__main__` guard, one more time

You met this in Phase 3 (Lesson 61). It is worth restating because it is the most common `multiprocessing` failure on Windows.

On **Windows** (and macOS), each new process starts a fresh Python interpreter that **imports your script again** to find the function to run. If your process-creating code is at the top level, the re-import runs it again, which would start more processes, which re-import... Python detects this and raises a `RuntimeError`. The guard makes the creation happen **only in the real main process**:

```python
import multiprocessing as mp

def work(x):
    return x * x

if __name__ == "__main__":        # only the parent executes this block
    with mp.Pool(2) as pool:
        print(pool.map(work, [1, 2, 3]))
```

Rule: **anything that creates processes belongs under `if __name__ == "__main__":`.** Function definitions go above, at module level, so the child can import them.

---

## 3. Start methods: `fork`, `spawn`, `forkserver`

How does the new process come into existence? There are three ways, and the difference explains many "works on Linux, breaks on Windows" bugs.

| Method | How it starts | Availability | Notes |
|--------|---------------|--------------|-------|
| **`fork`** | the OS **copies** the running parent process | Linux/Unix | fast; the child inherits everything already in memory. Not available on Windows. Can be unsafe if the parent has threads |
| **`spawn`** | starts a **brand-new** Python interpreter that imports your module and then runs the target | **Windows (always)**, macOS (default) | slower; the child sees only what it imports and what you send it |
| **`forkserver`** | a helper server process forks clean children on request | Unix | a safer middle ground |

```python
import multiprocessing as mp
print(mp.get_start_method())
print(mp.get_all_start_methods())
```

On the Linux test machine:

```text
fork
['fork', 'spawn', 'forkserver']
```

On Windows you would see `spawn` and `['spawn']`. The default start method has changed between Python versions on some platforms (a move away from `fork` on Linux is under way in newer releases), so **write code that works under `spawn`**, because then it works everywhere.

### What "spawn" means in practice

```python
import multiprocessing as mp

print("module-level code runs in:", mp.current_process().name)

def work(x):
    return x * x

if __name__ == "__main__":
    mp.set_start_method("spawn")          # what Windows always does
    with mp.Pool(2) as pool:
        print(pool.map(work, [1, 2, 3]))
```

Output (the exact order and number of the `SpawnPoolWorker` lines depends on timing):

```text
module-level code runs in: MainProcess
module-level code runs in: SpawnPoolWorker-1
[1, 4, 9]
```

The top-level `print` ran **again** inside the worker: each spawned worker imported the script. Under `fork` that line appears only once, because nothing is re-imported.

Consequences to design around:

1. **Module-level code runs in every worker.** Keep top-level code cheap and free of side effects: put it behind the guard or in functions.
2. **The child does not inherit your variables.** Anything it needs must be passed as an argument (or re-created on import).
3. **Everything you send must be picklable** (next section).

`set_start_method` can be called **only once** per program, and only in the `__main__` block. For code that must not disturb global settings, use a context: `ctx = mp.get_context("spawn")`, then `ctx.Pool()`, `ctx.Process()`, and so on.

---

## 4. Pickling: the price of isolation

Different processes cannot pass Python objects directly. Everything sent between them (function arguments, return values) is **pickled** (serialised to bytes), transmitted, and **unpickled** on the other side.

```python
import pickle
print(len(pickle.dumps(list(range(1000)))), "bytes for a list of 1000 ints")
```

```text
2760 bytes for a list of 1000 ints
```

Three practical consequences:

**(a) Data is copied.** Large arguments are expensive to ship. If each task needs a 500 MB table, ship it once (initializer, section 6) or pass a *filename* and let the worker load it.

**(b) The function must be importable by name.** Pickle sends a function as "module + name", not as code. So the function must be defined at module top level:

```python
import multiprocessing as mp

if __name__ == "__main__":
    with mp.Pool(1) as pool:
        try:
            pool.map(lambda x: x, [1])
        except Exception as e:
            print(type(e).__name__)
            print(str(e).rsplit(":", 1)[1].strip())    # the part after the memory address
```

```text
PicklingError
attribute lookup <lambda> on __main__ failed
```

(The full message begins `Can't pickle <function <lambda> at 0x...>:` with a memory address that differs on every run, so the snippet prints only the stable ending.) Lambdas, nested functions and methods defined inside other functions cannot be pickled by name. Use a normal top-level `def`.

**(c) Some objects cannot be pickled at all**: open files, sockets, database connections, locks, generators.

```python
import multiprocessing as mp

def f(x): return x

if __name__ == "__main__":
    with mp.Pool(1) as pool:
        for bad in (open(__file__), (i for i in range(3))):
            try:
                pool.map(f, [bad])
            except Exception as e:
                print(type(e).__name__, "-", e)
```

```text
TypeError - cannot pickle 'TextIOWrapper' instances
TypeError - cannot pickle 'generator' object
```

Instances of your own classes pickle fine as long as the class is importable and its attributes are picklable. When you hit one of these errors, the fix is almost always to send **plain data** (strings, numbers, lists, dicts) and recreate the heavy object (connection, client) *inside* the worker.

---

## 5. `Pool`: the everyday tool

For "run this function over many inputs", you rarely create `Process` objects by hand. A `Pool` keeps N worker processes alive and feeds them tasks.

```python
import multiprocessing as mp

def square(x): return x * x
def add(a, b): return a + b

if __name__ == "__main__":
    with mp.Pool(2) as pool:                       # 2 worker processes
        print(pool.map(square, range(6)))          # ordered results
        print(pool.starmap(add, [(1, 2), (3, 4)])) # each tuple is unpacked as arguments
        print(list(pool.imap(square, range(4))))   # lazy, in order
        print(sorted(pool.imap_unordered(square, range(4))))   # lazy, completion order
        r = pool.apply_async(square, (7,))         # one call, returns immediately
        print(r.get(timeout=5), r.ready(), r.successful())
```

```text
[0, 1, 4, 9, 16, 25]
[3, 7]
[0, 1, 4, 9]
[0, 1, 4, 9]
49 True True
```

| Method | Behaviour |
|--------|-----------|
| `map(f, items)` | blocks; returns a list **in input order** |
| `starmap(f, tuples)` | like `map` but unpacks each tuple into `f(*t)` |
| `imap(f, items)` | returns an iterator; results arrive **in order** as they are ready |
| `imap_unordered(f, items)` | iterator; results arrive in **completion order** (fastest first) |
| `apply_async(f, args)` | submit one call; returns an `AsyncResult` (`.get(timeout)`, `.ready()`, `.successful()`) |

With `with mp.Pool(...) as pool:`, leaving the block calls `pool.terminate()` (not a graceful `close()`/`join()`). That is fine as long as you have already collected the results (as above, since `map` blocks), but with `apply_async` always call `.get()` **before** leaving the block.

### How many workers?

`mp.Pool()` with no argument uses `os.cpu_count()`. For CPU-bound work, **one worker per core** is usually the sweet spot; more just adds overhead.

```python
import os
print(os.cpu_count())
```

On Windows CMD you can also see it with `echo %NUMBER_OF_PROCESSORS%`.

### A real speed-up

Counting primes in four ranges, sequentially and with a pool:

```python
import multiprocessing as mp
import time

def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def count_primes(bounds):
    lo, hi = bounds
    return sum(1 for n in range(lo, hi) if is_prime(n))

if __name__ == "__main__":
    chunks = [(i, i + 50_000) for i in range(0, 200_000, 50_000)]

    t0 = time.perf_counter()
    seq = sum(count_primes(c) for c in chunks)
    t_seq = time.perf_counter() - t0

    t0 = time.perf_counter()
    with mp.Pool() as pool:
        par = sum(pool.map(count_primes, chunks))
    t_par = time.perf_counter() - t0

    print("same answer:", seq == par, seq)
    print(f"sequential {t_seq:.2f}s, pool {t_par:.2f}s, speed-up {t_seq / t_par:.1f}x")
```

On the 2-core test machine:

```text
same answer: True 17984
sequential 0.47s, pool 0.30s, speed-up 1.5x
```

Between 1.5× and 1.7× on 2 cores in my runs (it varies a little): not quite 2× because of start-up and result passing (Amdahl, Lesson 86). Note also the **design**: the work is split into a few *big* chunks that each take a while, which is what makes processes worthwhile. Sending 200,000 individual tiny tasks would drown in pickling overhead.

### `chunksize`

For `map` over many small items, `chunksize` ships items to workers in batches instead of one at a time:

```python
pool.map(square, range(10), chunksize=5)
```

Larger chunks mean less communication overhead but less even load balancing.

### Errors in workers

An exception raised in a worker is pickled and **re-raised in the parent** when you collect the result:

```python
import multiprocessing as mp

def fail(x):
    if x == 3:
        raise ValueError(f"bad {x}")
    return x

if __name__ == "__main__":
    with mp.Pool(2) as pool:
        try:
            pool.map(fail, range(5))
        except ValueError as e:
            print("pool error:", type(e).__name__, e)
```

```text
pool error: ValueError bad 3
```

This is much friendlier than raw `Process`, where the exception just prints in the child. (With `map`, one failure raises and you lose the other results. With `apply_async` or `ProcessPoolExecutor`, Lesson 89, you can capture each result or error separately.)

### Timing: tasks are queued

```python
import multiprocessing as mp, time

def slow(x):
    time.sleep(0.2)
    return x

if __name__ == "__main__":
    with mp.Pool(2) as pool:
        t0 = time.perf_counter()
        pool.map(slow, range(4))
        print(f"4 tasks of 0.2s on 2 workers: {time.perf_counter() - t0:.1f}s")
```

```text
4 tasks of 0.2s on 2 workers: 0.4s
```

Four tasks, two workers: two "rounds" of 0.2 s.

---

## 6. Per-worker setup: `initializer`

If every worker needs an expensive setup (load a model, open a connection, read a lookup table), do it **once per worker**, not once per task:

```python
import multiprocessing as mp

TAG = None

def init_worker(tag):
    global TAG
    TAG = tag                    # runs once in each worker at start-up

def get_tag(_):
    return TAG

if __name__ == "__main__":
    with mp.Pool(2, initializer=init_worker, initargs=("T",)) as pool:
        print(pool.map(get_tag, range(3)))
```

```text
['T', 'T', 'T']
```

---

## 7. Sharing data between processes

Since memory is not shared, `multiprocessing` provides explicit channels. Prefer the first two; reach for shared memory only if you must.

### (a) Results through the return value, the simplest and best

Return data from the worker and let the pool bring it back. Nothing to synchronise.

### (b) `mp.Queue`: message passing

```python
import multiprocessing as mp

def work(q, n):
    q.put(n * 2)

if __name__ == "__main__":
    q = mp.Queue()
    ps = [mp.Process(target=work, args=(q, i)) for i in range(3)]
    for p in ps: p.start()
    print(sorted(q.get() for _ in range(3)))     # read BEFORE joining
    for p in ps: p.join()
```

```text
[0, 2, 4]
```

⚠️ Read from the queue **before** `join()`. A child that has put a large item may not exit until the data has been consumed, so joining first can deadlock.

### (c) `mp.Pipe`: a two-way channel between exactly two processes

```python
import multiprocessing as mp

def child(conn):
    conn.send("hello from child")
    print("child got", conn.recv())
    conn.close()

if __name__ == "__main__":
    a, b = mp.Pipe()
    p = mp.Process(target=child, args=(b,))
    p.start()
    print(a.recv())
    a.send("ack")
    p.join()
```

```text
hello from child
child got ack
```

### (d) Shared memory: `Value` and `Array`

A `Value` is one number in shared memory; an `Array` is a fixed-size array. And **the race condition returns**, because now memory really *is* shared:

```python
import multiprocessing as mp

def incr(val, lock, n):
    for _ in range(n):
        with lock:
            val.value += 1

def incr_nolock(val, n):
    for _ in range(n):
        val.value += 1

if __name__ == "__main__":
    v = mp.Value("i", 0)              # "i" = C int; its own lock exists, but += is NOT atomic
    lk = mp.Lock()
    ps = [mp.Process(target=incr, args=(v, lk, 2000)) for _ in range(2)]
    for p in ps: p.start()
    for p in ps: p.join()
    print("with lock:", v.value)

    v2 = mp.Value("i", 0, lock=False)
    ps = [mp.Process(target=incr_nolock, args=(v2, 20000)) for _ in range(2)]
    for p in ps: p.start()
    for p in ps: p.join()
    print("without lock (expected 40000):", v2.value)
```

```text
with lock: 4000
without lock (expected 40000): 27384
```

The second number varies from run to run (I saw 29090, 26909, 28349 and 27384 on different runs) but was always well below 40,000: lost updates, as in Lesson 85. Use `mp.Lock` around read-modify-write.

```python
import multiprocessing as mp

def fill(arr):
    for i in range(len(arr)):
        arr[i] = i * i

if __name__ == "__main__":
    arr = mp.Array("i", 5)            # five C ints, all zero
    p = mp.Process(target=fill, args=(arr,)); p.start(); p.join()
    print(list(arr))
```

```text
[0, 1, 4, 9, 16]
```

### (e) `mp.Manager`: shared Python objects through a server process

```python
import multiprocessing as mp

def child(d, l):
    d["k"] = "set by child"
    l.append(1)

if __name__ == "__main__":
    with mp.Manager() as m:
        d = m.dict()
        l = m.list()
        p = mp.Process(target=child, args=(d, l)); p.start(); p.join()
        print(dict(d), list(l))
```

```text
{'k': 'set by child'} [1]
```

A `Manager` runs a small server process holding the real dict/list; proxies talk to it. It is flexible but **slow** (every access is inter-process communication). Use it for small amounts of coordination data, not heavy traffic.

### Plain globals are NOT shared

```python
import multiprocessing as mp

counter = 0

def child_global():
    global counter
    counter += 1

if __name__ == "__main__":
    p = mp.Process(target=child_global); p.start(); p.join()
    print("parent counter:", counter)
```

```text
parent counter: 0
```

The child's change disappeared with the child (Lesson 84 again).

| Mechanism | Best for | Speed |
|-----------|----------|-------|
| return values from a `Pool` | the normal case | fast |
| `mp.Queue` | streams of messages/results | good |
| `mp.Pipe` | exactly two endpoints | good |
| `Value` / `Array` (+ `Lock`) | a few numbers or a fixed array | fastest, but you must lock |
| `shared_memory` module | big numeric buffers (advanced) | fastest for large data |
| `Manager` | small shared dict/list for coordination | slowest |

---

## 8. Windows-specific tips

| Topic | Advice |
|-------|--------|
| **Guard** | `if __name__ == "__main__":` is mandatory (section 2) |
| **Frozen executables** | if you package a script with PyInstaller or similar into an `.exe`, add `mp.freeze_support()` as the first line under the guard |
| **Interactive use** | multi-process code defined in the interactive prompt or a notebook cell often fails under `spawn` because workers cannot import functions from there. Put workers in a `.py` file |
| **Start-up cost** | each Windows worker is a fresh interpreter and re-imports your modules: start few workers, and reuse them |
| **`-c` one-liners** | `python -c "..."` with multiprocessing generally does not work under `spawn`: use a script file |
| **Checking** | see worker processes with `tasklist /fi "imagename eq python.exe"` |

---

## 9. When processes do NOT pay off

- The tasks are tiny: the cost of pickling and scheduling exceeds the computation.
- The tasks need huge shared data: copying it to every worker may cost more than the computation.
- The work is I/O-bound: threads or `asyncio` are cheaper (Lesson 86).
- The machine has one core, or other programs are using the CPU.

A practical test is to time a small sample both ways before committing.

---

## ✅ Takeaways

- Each process has its own memory and its own GIL, so processes give **true parallelism** for CPU-bound Python.
- Always create processes under `if __name__ == "__main__":`, and write code that works under **`spawn`** (the Windows default), even if your Linux box uses `fork`.
- Under `spawn`, workers re-import your module: keep top-level code cheap; define workers at module top level.
- Everything crossing a process boundary is **pickled**: lambdas, nested functions, open files, sockets and generators cannot be sent; send plain data and recreate resources inside the worker.
- `Pool.map` / `starmap` / `imap` / `imap_unordered` / `apply_async` cover most needs; worker exceptions are re-raised in the parent; use `initializer` for per-worker setup.
- Share data by **returning it**, with `Queue`/`Pipe`, or (carefully) with `Value`/`Array` plus a `Lock`; plain globals are not shared.
- Exit codes: 0 success, positive = error, negative = killed by a signal; a child's exception never reaches the parent unless you use a pool/executor.
- Processes pay off only when each unit of work is large enough to outweigh start-up and pickling costs.

---

## 🎯 Checkpoint 88

**Q1**

```python
import multiprocessing as mp

data = []

def add():
    data.append(1)

if __name__ == "__main__":
    p = mp.Process(target=add)
    p.start(); p.join()
    print(data, p.exitcode)
```

**Q2**

```python
import multiprocessing as mp

def square(x): return x * x

if __name__ == "__main__":
    with mp.Pool(2) as pool:
        print(pool.map(square, [3, 1, 2]))
        print(sorted(pool.imap_unordered(square, [3, 1, 2])))
```

**Q3**

```python
import multiprocessing as mp

if __name__ == "__main__":
    with mp.Pool(1) as pool:
        pool.map(lambda x: x + 1, [1, 2])
```

What kind of error, and why? How do you fix it?

**Q4**

```python
import multiprocessing as mp

def boom(x):
    if x == 3:
        raise KeyError(x)
    return x

if __name__ == "__main__":
    with mp.Pool(2) as pool:
        try:
            pool.map(boom, [1, 2, 3, 4])
        except KeyError as e:
            print("caught", e)
```

**Q5 — explain in words:** A script uses `multiprocessing` and works on your Linux server but fails on a Windows laptop with a `RuntimeError` about the "bootstrapping phase". What is the cause and the fix?

**Q6 — explain in words:** Why can't you send a database connection or a lambda to a worker process? What do you do instead?

**Q7 — explain in words:** Two processes both do `value.value += 1` 20,000 times on a shared `mp.Value("i", 0, lock=False)`. Why is the final value usually less than 40,000? What fixes it?

**Q8 — explain in words:** You have to process 1,000,000 tiny numbers (`x * 2`). Would you use a process pool? Why or why not?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[] 0
```

The child appended to its own copy of `data`; the parent's list is unchanged. The child ended normally, so `exitcode` is 0.

**Q2**

```text
[9, 1, 4]
[1, 4, 9]
```

`map` returns results in input order. `imap_unordered` yields in completion order, so I sort it to get a predictable result.

**Q3**

A `PicklingError` (message starts "Can't pickle <function <lambda> ...>: attribute lookup <lambda> on __main__ failed"). Pool tasks are pickled by name, and a lambda has no importable name. Fix it by defining a normal top-level function (`def add_one(x): return x + 1`) and passing that.

**Q4**

```text
caught 3
```

The `KeyError` raised for input `3` is pickled in the worker and re-raised in the parent when `map` collects the results. The other inputs' results are lost, because `map` raises instead of returning a list. (If *several* inputs fail, which error you see is not guaranteed.)

**Q5**

On Windows, `multiprocessing` uses `spawn`: every child imports the script again. Without the `if __name__ == "__main__":` guard the import re-runs the code that creates processes, causing infinite recursion, which Python stops with that `RuntimeError`. Fix: put the process-creating code under the guard (function definitions stay at module level).

**Q6**

Arguments and the function are pickled to bytes to cross the process boundary; open connections, sockets, file handles and generators cannot be pickled, and a lambda has no importable name. Instead send plain data (connection parameters, ids, file names) and create the connection inside the worker (for example in an `initializer`), and use top-level `def` functions.

**Q7**

`value.value += 1` is read, add, write; with a shared value and no lock, both processes can read the same old number and overwrite each other's results, so updates are lost. Fix with a lock (`with lock: value.value += 1`), or avoid sharing: let each process count locally and combine the results at the end.

**Q8**

No. Doubling a number takes nanoseconds, while pickling and sending each number to a worker takes far longer, so a pool would be slower than a plain loop (or a NumPy array operation). Processes pay off only when each unit of work is large relative to the communication overhead; if you must use a pool, batch many items per task with a large `chunksize`.

</details>

**Next: Lesson 89 — `concurrent.futures`. One friendly interface over both thread pools and process pools, with proper error handling.**

---

# Lesson 89 — `concurrent.futures`

You now know two APIs: `threading.Thread` and `multiprocessing.Pool`. They are similar but not identical, and both leave you to handle results and errors by hand. `concurrent.futures` is the **modern, high-level interface** that wraps both behind **one** API:

- `ThreadPoolExecutor`: a pool of threads (for waiting work).
- `ProcessPoolExecutor`: a pool of processes (for CPU work).

You write the logic once, and switching between threads and processes is a one-word change. It also solves the two things raw threads do badly: **returning values** and **propagating exceptions**.

---

## 1. The first example

```python
from concurrent.futures import ThreadPoolExecutor
import time

def work(n, delay=0.1):
    time.sleep(delay)
    return n * n

with ThreadPoolExecutor(max_workers=3) as ex:
    f = ex.submit(work, 4, 0.2)
    print(f.done())               # False: still running
    print(f.result())             # blocks until finished, returns 16
    print(f.done(), f.exception(), f.cancelled())
```

```text
False
16
True None False
```

| Piece | Meaning |
|-------|---------|
| `ThreadPoolExecutor(max_workers=3)` | a pool of up to 3 threads |
| `with ... as ex:` | on leaving the block, `ex.shutdown(wait=True)` runs: it **waits for all submitted work to finish**, then frees the threads |
| `ex.submit(fn, *args, **kwargs)` | schedule `fn(*args, **kwargs)`; returns a **`Future`** immediately |
| `f.result()` | wait for the outcome and return the value (or **re-raise** the exception) |
| `f.done()` | has it finished (successfully, with an error, or cancelled)? |

---

## 2. What a `Future` is

A `Future` is a **receipt** for work that may not have happened yet. It is a placeholder for a result that will arrive later (you will meet the same idea as `asyncio` tasks in Lesson 93, and as promises in JavaScript).

```python
from concurrent.futures import ThreadPoolExecutor
import time

with ThreadPoolExecutor(1) as ex:
    f = ex.submit(time.sleep, 0.2)
    print(f)                      # state=running (or pending)
    f.result()
    print(f)                      # state=finished
```

```text
<Future at 0x7f0bd4f2a0d0 state=running>
<Future at 0x7f0bd4f2a0d0 state=finished returned NoneType>
```

(The address differs each run.) A future moves through these states:

```text
 PENDING ──► RUNNING ──► FINISHED  (result or exception stored)
    │
    └──► CANCELLED   (only possible while still PENDING)
```

| Method | Behaviour |
|--------|-----------|
| `result(timeout=None)` | the value; **blocks**; re-raises the worker's exception; raises `TimeoutError` if `timeout` expires |
| `exception(timeout=None)` | the exception object (or `None`), **without raising it** |
| `done()` | `True` if finished or cancelled |
| `running()` | `True` if currently executing |
| `cancel()` | try to cancel; `True` only if it had not started yet |
| `cancelled()` | was it cancelled? |
| `add_done_callback(fn)` | call `fn(future)` when it completes |

---

## 3. `map`: the simplest way to run many inputs

```python
from concurrent.futures import ThreadPoolExecutor
import time

def work(n, delay=0.1):
    time.sleep(delay)
    return n * n

with ThreadPoolExecutor(3) as ex:
    print(list(ex.map(work, [1, 2, 3])))
    # results come back in INPUT order, even though 3 finishes first:
    print(list(ex.map(work, [3, 1, 2], [0.3, 0.1, 0.2])))
```

```text
[1, 4, 9]
[9, 1, 4]
```

`ex.map(fn, iterable)` returns results **in the order of the inputs**, not the order of completion. The second call has three delays `0.3, 0.1, 0.2` for inputs `3, 1, 2`: the tasks finish in order 1, 2, 3, but the results are `[9, 1, 4]`, i.e. the order of inputs `3, 1, 2`. If you want results as they arrive, use `as_completed` (section 5).

`map` returns a lazy iterator; the work is already submitted, and each `next()` waits for the next result in order.

---

## 4. Errors travel back to the caller

This is the big improvement over raw threads.

```python
from concurrent.futures import ThreadPoolExecutor

def fail(n):
    if n == 2:
        raise ValueError(f"bad {n}")
    return n

with ThreadPoolExecutor(2) as ex:
    f = ex.submit(fail, 2)
    try:
        f.result()                                  # re-raises HERE, in the caller
    except ValueError as e:
        print("result() raised:", e)
    print(type(f.exception()).__name__, f.exception())   # inspect without raising
```

```text
result() raised: bad 2
ValueError bad 2
```

With `submit`, the exception is **stored in the future** and re-raised only when you ask for `result()`. If you never call `result()` or `exception()`, the error is silently swallowed (a "fire and forget" with no handler): **always collect your futures**.

With `map`, the exception is raised **when you reach that item during iteration**:

```python
from concurrent.futures import ThreadPoolExecutor

def fail(n):
    if n == 2:
        raise ValueError(f"bad {n}")
    return n

with ThreadPoolExecutor(2) as ex:
    it = ex.map(fail, [1, 2, 3])
    print(next(it))                       # 1 is fine
    try:
        next(it)
    except ValueError as e:
        print("map raised at iteration:", e)
```

```text
1
map raised at iteration: bad 2
```

Once one item fails you cannot continue iterating normally to get the later ones, so `map` suits "all must succeed" jobs. For "collect successes and failures separately", use `submit` + `as_completed`.

---

## 5. `as_completed`: results in completion order

```python
from concurrent.futures import ThreadPoolExecutor, as_completed
import time

def work(n, delay):
    time.sleep(delay)
    return n

with ThreadPoolExecutor(3) as ex:
    futs = {ex.submit(work, n, d): n for n, d in [(3, 0.3), (1, 0.1), (2, 0.2)]}
    order = [futs[f] for f in as_completed(futs)]
print(order)
```

```text
[1, 2, 3]
```

Two ideas to take from this snippet:

1. `as_completed(futures)` yields each future **the moment it finishes**: fastest first. Ideal for progress bars and for processing results as soon as they exist.
2. The **dictionary `{future: input}`** is the standard trick to remember *which input produced which future*. The future itself does not know its arguments.

### The standard collect-successes-and-failures pattern

```python
from concurrent.futures import ThreadPoolExecutor, as_completed

def fetch(item):
    if item == "bad":
        raise ConnectionError("no route")
    return item.upper()

items = ["a", "bad", "c"]
ok, failed = {}, {}

with ThreadPoolExecutor(3) as ex:
    futs = {ex.submit(fetch, it): it for it in items}
    for fut in as_completed(futs):
        item = futs[fut]
        try:
            ok[item] = fut.result()
        except Exception as e:
            failed[item] = f"{type(e).__name__}: {e}"

print("ok:    ", dict(sorted(ok.items())))
print("failed:", failed)
```

```text
ok:     {'a': 'A', 'c': 'C'}
failed: {'bad': 'ConnectionError: no route'}
```

Memorise this shape. It is the backbone of "call many things, report what worked and what did not", exactly what a batch of SAP calls needs.

---

## 6. Timeouts

```python
from concurrent.futures import ThreadPoolExecutor
import time

with ThreadPoolExecutor(1) as ex:
    f = ex.submit(time.sleep, 0.5)
    try:
        f.result(timeout=0.05)
    except TimeoutError as e:
        print("timeout:", type(e).__name__, repr(str(e)))
    print("still running?", not f.done())
```

```text
timeout: TimeoutError ''
still running? True
```

Important details:

- `concurrent.futures.TimeoutError` is the built-in `TimeoutError` (since Python 3.11; in older versions it was a separate class, so catch `concurrent.futures.TimeoutError` if you support them).
- The timeout only limits **how long you wait**. The work **keeps running in the background**; a thread cannot be interrupted. The `with` block will still wait for it when it exits.

---

## 7. `wait()` and the three return conditions

```python
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
import time

def work(n, delay):
    time.sleep(delay)
    return n

with ThreadPoolExecutor(2) as ex:
    fs = [ex.submit(work, 1, 0.05), ex.submit(work, 2, 0.4)]
    done, not_done = wait(fs, return_when=FIRST_COMPLETED)
    print(len(done), len(not_done))
    done, not_done = wait(fs)                          # default: ALL_COMPLETED
    print(len(done), len(not_done))
    done, not_done = wait([ex.submit(work, 3, 0.5)], timeout=0.05)
    print("with timeout:", len(done), len(not_done))
```

```text
1 1
2 0
with timeout: 0 1
```

`wait(fs, timeout=None, return_when=ALL_COMPLETED)` returns two sets, `(done, not_done)`:

| `return_when` | Returns when… |
|---------------|---------------|
| `ALL_COMPLETED` (default) | every future has finished |
| `FIRST_COMPLETED` | any one has finished |
| `FIRST_EXCEPTION` | any one has raised (or all finished) |

---

## 8. Cancelling

```python
from concurrent.futures import ThreadPoolExecutor, CancelledError
import time

def work(n, delay):
    time.sleep(delay)
    return n

with ThreadPoolExecutor(max_workers=1) as ex:
    a = ex.submit(work, 1, 0.3)            # starts immediately (the only worker)
    b = ex.submit(work, 2, 0.1)            # waits in the queue
    print("cancel b:", b.cancel(), "| cancel a (running):", a.cancel())
    try:
        b.result()
    except CancelledError as e:
        print("CancelledError", repr(str(e)))
```

```text
cancel b: True | cancel a (running): False
CancelledError ''
```

`cancel()` works only on a future that has **not started**. A running task cannot be interrupted. This is a general truth about threads and processes: cancellation is cooperative at best (contrast `asyncio` in Lesson 93, where cancellation is a built-in feature).

To drop *all* queued work during shutdown:

```python
from concurrent.futures import ThreadPoolExecutor
import time

ex = ThreadPoolExecutor(max_workers=1)
fs = [ex.submit(time.sleep, 0.1) for _ in range(5)]
ex.shutdown(wait=True, cancel_futures=True)       # cancel_futures needs Python 3.9+
print([f.cancelled() for f in fs])

try:
    ex.submit(time.sleep, 0)
except RuntimeError as e:
    print("after shutdown:", e)
```

```text
[False, True, True, True, True]
after shutdown: cannot schedule new futures after shutdown
```

The first task was already running (cannot be cancelled); the four queued ones were cancelled. After `shutdown`, the executor refuses new work.

---

## 9. Callbacks

```python
from concurrent.futures import ThreadPoolExecutor
import time

res = []
with ThreadPoolExecutor(1) as ex:
    f = ex.submit(lambda: 25)
    f.add_done_callback(lambda fut: res.append(fut.result()))
    f.result()
    time.sleep(0.05)
print("callback saw:", res)
```

```text
callback saw: [25]
```

A callback receives the finished future. It runs in the thread that completes the work (or immediately, in the caller, if the future is already done), so keep it short and thread-safe. Use callbacks sparingly: `as_completed` usually reads more clearly.

---

## 10. Choosing and sizing a pool

```python
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import os, threading

print("cpus:", os.cpu_count())
print("default thread workers:", ThreadPoolExecutor()._max_workers)
print("rule: min(32, cpu_count + 4) =", min(32, (os.cpu_count() or 1) + 4))

with ThreadPoolExecutor(max_workers=2, thread_name_prefix="pool") as ex:
    names = {ex.submit(lambda: threading.current_thread().name).result() for _ in range(4)}
print(sorted(names))
```

On the 2-core test machine:

```text
cpus: 2
default thread workers: 6
rule: min(32, cpu_count + 4) = 6
['pool_0']
```

| Pool | Default `max_workers` | Why |
|------|-----------------------|-----|
| `ThreadPoolExecutor` | `min(32, cpu_count + 4)` (Python 3.8+) | threads are for waiting, so more than the core count is fine |
| `ProcessPoolExecutor` | `os.cpu_count()` (on Windows capped at 61) | processes are for computing, so more than the core count adds nothing |

(`_max_workers` is a private attribute, shown only to confirm the rule.) Two details in the output:

- `thread_name_prefix` gives your threads readable names (`pool_0`, `pool_1`, ...), which helps in logs.
- Only `pool_0` appeared, even though the pool allows 2 threads: tasks that finish instantly are all handled by the first thread. Executors **create threads lazily**, only as needed.

For waiting work you often choose the number deliberately: it is the limit on **simultaneous requests** to the remote system. 10 workers = at most 10 requests in flight. That makes the pool size a politeness setting as well as a performance setting.

---

## 11. `ProcessPoolExecutor`: same API, different engine

```python
from concurrent.futures import ProcessPoolExecutor

def sq(n):
    return n * n

if __name__ == "__main__":                     # still mandatory on Windows
    with ProcessPoolExecutor(max_workers=2) as ex:
        print(list(ex.map(sq, range(5))))
        print(ex.submit(sq, 9).result())
```

```text
[0, 1, 4, 9, 16]
81
```

Everything from sections 1–9 works the same. The rules from Lesson 88 apply: the `__main__` guard, picklable functions and arguments, big results are copied back.

### Errors keep their type, and carry the remote traceback

```python
from concurrent.futures import ProcessPoolExecutor

def fail(n):
    if n == 2:
        raise ValueError(f"bad {n}")
    return n

if __name__ == "__main__":
    with ProcessPoolExecutor(1) as ex:
        f = ex.submit(fail, 2)
        try:
            f.result()
        except ValueError as e:
            print("proc error:", e, "| cause:", type(e.__cause__).__name__)
```

```text
proc error: bad 2 | cause: _RemoteTraceback
```

The `ValueError` is re-raised in the parent with the **original exception type**, and the child's traceback text is attached as its `__cause__` so you can see where it really happened.

### Not picklable: the same errors as Lesson 88

```python
from concurrent.futures import ProcessPoolExecutor

if __name__ == "__main__":
    with ProcessPoolExecutor(1) as ex:
        try:
            ex.submit(lambda: 1).result()
        except Exception as e:
            print(type(e).__name__)
```

```text
PicklingError
```

### ⚠️ `BrokenProcessPool`: a worker died

If a worker process is killed abruptly (out of memory, a crash in a C extension, `os._exit`), the whole pool becomes unusable:

```python
import os
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool

def die():
    os._exit(1)                 # simulate a hard crash: no cleanup, no exception

if __name__ == "__main__":
    with ProcessPoolExecutor(1) as ex:
        try:
            ex.submit(die).result()
        except BrokenProcessPool as e:
            print("BrokenProcessPool:", str(e)[:56])
```

```text
BrokenProcessPool: A process in the process pool was terminated abruptly wh
```

(The message continues: "...abruptly while the future was running or pending.") Once a pool is broken, every pending and later submission fails with the same error. Catch it, create a new executor, and decide whether to retry.

### The speed-up, again

```python
import time
from concurrent.futures import ProcessPoolExecutor

def cpu(n):
    s = 0
    for i in range(n):
        s += i * i
    return s

if __name__ == "__main__":
    t0 = time.perf_counter()
    [cpu(2_000_000) for _ in range(4)]
    seq = time.perf_counter() - t0

    t0 = time.perf_counter()
    with ProcessPoolExecutor(2) as ex:
        list(ex.map(cpu, [2_000_000] * 4))
    par = time.perf_counter() - t0
    print(f"sequential {seq:.2f}s, 2 processes {par:.2f}s")
```

```text
sequential 0.41s, 2 processes 0.22s
```

---

## 12. The one-word switch

Because both executors share an API, you can write code that does not care which one it gets:

```python
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

def run_all(executor_cls, fn, items, workers=2):
    with executor_cls(max_workers=workers) as ex:
        return list(ex.map(fn, items))

def double(x): return x * 2

if __name__ == "__main__":
    print(run_all(ThreadPoolExecutor, double, [1, 2, 3]))
    print(run_all(ProcessPoolExecutor, double, [1, 2, 3]))
```

```text
[2, 4, 6]
[2, 4, 6]
```

A good workflow: write it with `ThreadPoolExecutor` while developing (easier to debug, no pickling), then swap to `ProcessPoolExecutor` once you have shown the work is CPU-bound.

---

## 13. Putting it together: a retry-aware batch runner

Here is a pattern you could use on a batch of SAP/API calls: run them in a pool, and retry only the failures.

```python
from concurrent.futures import ThreadPoolExecutor, as_completed
import random

random.seed(1)
attempts = {}

def flaky_call(item):
    attempts[item] = attempts.get(item, 0) + 1
    if item == "B" and attempts[item] < 3:              # fails twice, then works
        raise ConnectionError("temporary")
    return item.lower()

def run_batch(items, retries=3, workers=3):
    results, pending = {}, list(items)
    for attempt in range(1, retries + 1):
        failed = []
        with ThreadPoolExecutor(max_workers=workers) as ex:
            futs = {ex.submit(flaky_call, it): it for it in pending}
            for fut in as_completed(futs):
                it = futs[fut]
                try:
                    results[it] = fut.result()
                except ConnectionError:
                    failed.append(it)
        print(f"attempt {attempt}: ok={len(results)} failed={sorted(failed)}")
        if not failed:
            break
        pending = failed
    return results

print(dict(sorted(run_batch(["A", "B", "C"]).items())))
```

```text
attempt 1: ok=2 failed=['B']
attempt 2: ok=2 failed=['B']
attempt 3: ok=3 failed=[]
{'A': 'a', 'B': 'b', 'C': 'c'}
```

Attempt 1 succeeds for A and C; B fails and is retried alone (twice) until it works. Real code would also add a delay (back-off) between attempts. This is the skeleton for Capstone Challenge 2.

---

## 14. Quick decision table

| You want… | Use |
|-----------|-----|
| Run one function in the background and get its result later | `ex.submit(...)` + `f.result()` |
| Run one function over many inputs, results in input order | `ex.map(...)` |
| Process results as soon as each completes | `as_completed(futs)` |
| Collect successes and failures separately | `submit` + `as_completed` + `try/except` |
| Wait for the first / all / first failure | `wait(..., return_when=...)` |
| Give up waiting | `f.result(timeout=...)` (the work still continues) |
| Waiting-bound work (API, SAP, DB) | `ThreadPoolExecutor` |
| CPU-bound pure-Python work | `ProcessPoolExecutor` |
| Thousands of concurrent waits | `asyncio` (the next lessons) |

---

## ✅ Takeaways

- `concurrent.futures` gives **one API** for thread pools and process pools. Always use it as `with Executor(...) as ex:`.
- `submit()` returns a **`Future`**: a receipt with `result()`, `exception()`, `done()`, `cancel()` and callbacks. `result()` re-raises the worker's exception in the caller.
- `map()` returns results in **input order**; `as_completed()` yields in **completion order**; `wait()` splits into done / not done.
- Use a `{future: input}` dictionary to know which input a future belongs to.
- A timeout limits how long you **wait**, not how long the work runs. Only queued (not running) futures can be cancelled.
- Default threads: `min(32, cpu_count + 4)`; default processes: `cpu_count`. Pool size is also your cap on simultaneous requests.
- `ProcessPoolExecutor` needs the `__main__` guard and picklable functions and data; a worker that dies abruptly causes `BrokenProcessPool`.
- Never forget to collect futures, or errors disappear silently.

---

## 🎯 Checkpoint 89

**Q1**

```python
from concurrent.futures import ThreadPoolExecutor
import time

def work(n, d):
    time.sleep(d)
    return n

with ThreadPoolExecutor(3) as ex:
    print(list(ex.map(work, [1, 2, 3], [0.3, 0.1, 0.2])))
```

**Q2**

```python
from concurrent.futures import ThreadPoolExecutor, as_completed
import time

def work(n, d):
    time.sleep(d)
    return n

with ThreadPoolExecutor(3) as ex:
    futs = [ex.submit(work, n, d) for n, d in [(1, 0.3), (2, 0.1), (3, 0.2)]]
    print([f.result() for f in as_completed(futs)])
```

**Q3**

```python
from concurrent.futures import ThreadPoolExecutor

def f(x):
    return 10 // x

with ThreadPoolExecutor(2) as ex:
    fut = ex.submit(f, 0)
    print("submitted")
    try:
        fut.result()
    except ZeroDivisionError:
        print("caught")
```

At which point does the `ZeroDivisionError` surface in the main thread?

**Q4**

```python
from concurrent.futures import ThreadPoolExecutor
import time

with ThreadPoolExecutor(1) as ex:
    f1 = ex.submit(time.sleep, 0.2)
    f2 = ex.submit(time.sleep, 0.2)
    print(f2.cancel(), f1.cancel())
```

**Q5 — explain in words:** Why do we usually build `{ex.submit(fn, x): x for x in items}` instead of just a list of futures?

**Q6 — explain in words:** A colleague wraps `f.result(timeout=2)` in a try/except and says "the slow call is now cancelled after 2 seconds". What is wrong with that?

**Q7 — explain in words:** You submit 100 tasks to a `ThreadPoolExecutor` and never call `result()` on any of them. One raises an exception. What happens?

**Q8 — explain in words:** You need to hash 200 large files in pure Python and the machine has 8 cores. Which executor, how many workers by default, and which line must your script contain?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[1, 2, 3]
```

`map` preserves the **input order**, even though the tasks finish in the order 2, 3, 1.

**Q2**

```text
[2, 3, 1]
```

`as_completed` yields futures in completion order: the 0.1 s task (`2`), then 0.2 s (`3`), then 0.3 s (`1`).

**Q3**

```text
submitted
caught
```

`submit` returns immediately and never raises; the exception is stored in the future and surfaces **only when `result()` (or `exception()`) is called**, in the line `fut.result()`.

**Q4**

```text
True False
```

With one worker, `f1` has started and cannot be cancelled (`False`); `f2` is still queued, so cancelling it works (`True`). The `print` evaluates `f2.cancel()` first and `f1.cancel()` second.

**Q5**

A future does not remember its arguments. The dictionary maps each future back to its input, so when futures complete out of order (via `as_completed`) you can report *which* input succeeded or failed.

**Q6**

`result(timeout=2)` only stops **waiting** after 2 seconds and raises `TimeoutError`; the task keeps running in its worker thread (threads cannot be interrupted), and the `with` block will still wait for it at exit. To genuinely bound a call you need a timeout in the call itself (for example a socket/HTTP timeout) or a cooperative stop flag.

**Q7**

Nothing visible: the exception is stored inside that future and, since no one asks for the result or exception, it is silently discarded. The failure goes unnoticed. Always collect results (for example with `as_completed` and `try/except`).

**Q8**

`ProcessPoolExecutor` (hashing in pure Python is CPU-bound). By default it uses `os.cpu_count()` workers, which is 8. The script must have the `if __name__ == "__main__":` guard around the code that creates the executor (mandatory on Windows), with the worker function defined at module top level.

</details>

**Next: Lesson 90 — `asyncio`. A completely different way to wait for many things at once, with a single thread and no locks.**

---

# Lesson 90 — `asyncio`

Threads solve "wait for many things at once" by giving each wait its own worker. `asyncio` solves the same problem with a completely different idea: **one thread, one loop, and tasks that politely take turns whenever they have to wait**.

It is the model behind Node.js, behind FastAPI (Phase 6), and behind most modern Python code that talks to networks: web servers, API clients, chat and LLM-streaming apps. Because you build agentic AI systems that spend nearly all their time waiting for models and tools, `asyncio` is probably the single most useful topic in this phase.

This lesson gives you the picture. Lesson 91 explains the syntax, 92 what is going on underneath, 93 how to run many things at once, and 94 the machinery that drives it all.

---

## 1. The picture: one waiter, many tables

Imagine a restaurant with **one waiter** and ten tables.

- A *thread-style* restaurant hires ten waiters, one per table. Each waiter stands at their table until the food arrives. Lots of staff, lots of standing around.
- An *asyncio-style* restaurant has **one very organised waiter**. He takes table 1's order, hands it to the kitchen, and **does not stand and wait**: he walks to table 2, takes that order, and so on. When the kitchen rings the bell for table 1, he goes back and serves it.

The waiter is the **event loop**. The orders are **tasks**. The kitchen ringing the bell is the I/O (network, disk) finishing. The moments where he says "this will take a while, let me go and do something else" are the **`await`** points.

```text
 ONE THREAD, ONE EVENT LOOP

 time ─►
 task A:  ██ (send request) ░░░░░░░░░░░░░░░░ (waiting) ██ (handle reply)
 task B:        ██ (send) ░░░░░░░░░░░░░░░░░░░░░░░ (waiting) ██ (handle)
 task C:              ██ (send) ░░░░░░░░░░░░░░░░ (waiting) ██ (handle)
          ▲ the single thread jumps to the next task whenever the current one awaits

 █ = running Python code (only one at a time)   ░ = waiting, costing nothing
```

There is no parallelism: at any instant exactly one task's Python code is running. The gain is that **waiting is free**: ten tasks waiting at once cost almost nothing, and no OS threads, no GIL contention and no locks are involved.

---

## 2. Your first `asyncio` program

```python
import asyncio

async def main():
    print("hello")
    await asyncio.sleep(1)       # "pause me for a second, run others meanwhile"
    print("world")

asyncio.run(main())
```

```text
hello
world
```

(With a one-second pause between the lines.) Four new things:

| Piece | Meaning |
|-------|---------|
| `async def main():` | defines a **coroutine function**: a function that can pause and resume |
| `await asyncio.sleep(1)` | pause *this* coroutine for 1 second and let the loop run something else. Compare `time.sleep`, which would freeze the whole thread |
| `main()` | **does not run the body.** It returns a *coroutine object* (Lesson 92) |
| `asyncio.run(main())` | creates an event loop, runs the coroutine to completion, then closes the loop. **The one entry point** from ordinary code into async code |

---

## 3. Take a moment and predict it

Three "downloads", each waits 0.2 s. First, awaited one after another; then started together with `asyncio.gather` (the async cousin of "start all, join all").

```python
import asyncio, time

async def fetch(name, delay):
    print(f"{name} start")
    await asyncio.sleep(delay)
    print(f"{name} end")
    return name

async def sequential():
    t0 = time.perf_counter()
    await fetch("A", 0.2)
    await fetch("B", 0.2)
    await fetch("C", 0.2)
    print("sequential:", round(time.perf_counter() - t0, 1), "s")

async def concurrent():
    t0 = time.perf_counter()
    results = await asyncio.gather(fetch("A", 0.2), fetch("B", 0.2), fetch("C", 0.2))
    print("gather:", results, round(time.perf_counter() - t0, 1), "s")

asyncio.run(sequential())
print("---")
asyncio.run(concurrent())
```

```text
A start
A end
B start
B end
C start
C end
sequential: 0.6 s
---
A start
B start
C start
A end
B end
C end
gather: ['A', 'B', 'C'] 0.2 s
```

Look at the interleaving in the second run: all three *start* before any *ends*. One thread is juggling all three. Total: 0.2 s, not 0.6 s.

```text
 sequential:   ──A(0.2)──B(0.2)──C(0.2)──            = 0.6 s
 gather:       ──A(0.2)──
               ──B(0.2)──                             = 0.2 s
               ──C(0.2)──            (overlapping waits)
```

`asyncio.sleep(0.2)` stands in for "an HTTP request that takes 0.2 s". Replace it with a real async HTTP call and the picture is identical.

---

## 4. The rule that makes or breaks everything

> **Every `await` is a place where other tasks may run. Everything *between* awaits runs without interruption, and blocks everyone else.**

So a coroutine must **never block** the thread. `time.sleep(0.2)` blocks. `await asyncio.sleep(0.2)` waits politely.

```python
import asyncio, time

async def bad(name):
    time.sleep(0.2)                  # ❌ blocks the entire loop (and every other task)
    return name

async def good(name):
    await asyncio.sleep(0.2)         # ✅ yields control while waiting
    return name

async def timed(factory, label):
    t0 = time.perf_counter()
    await asyncio.gather(factory("a"), factory("b"), factory("c"))
    print(f"{label}: {time.perf_counter() - t0:.1f} s")

asyncio.run(timed(bad, "time.sleep inside async"))
asyncio.run(timed(good, "asyncio.sleep inside async"))
```

```text
time.sleep inside async: 0.6 s
asyncio.sleep inside async: 0.2 s
```

`gather` ran all three "at once", but the `time.sleep` versions each froze the only thread, so they effectively ran one after the other. **Writing `async def` does not make code concurrent; only awaiting non-blocking operations does.** This is the #1 `asyncio` mistake (Lesson 97 collects them all).

The same applies to *any* blocking call: `requests.get(...)`, a synchronous database driver, heavy CPU work, reading a large file. To use `asyncio` for network work you need **async-aware libraries** (for HTTP, for example `aiohttp` or `httpx`'s async client; for databases, async drivers such as `asyncpg`; check each library's docs), or you must push the blocking call to a thread (Lesson 94).

---

## 5. If you know JavaScript

You already understand most of this from Node.js. The big differences are worth a table.

| Idea | JavaScript | Python `asyncio` |
|------|-----------|------------------|
| Define | `async function f() {}` | `async def f(): ...` |
| Wait | `await p` | `await x` |
| Calling `f()` | **starts running immediately** until its first `await`; returns a Promise | **runs nothing**; returns a *coroutine object* that must be awaited or scheduled (**lazy**) |
| Wait for all | `Promise.all([...])` | `asyncio.gather(...)` |
| First to finish | `Promise.race` | `asyncio.wait(..., return_when=FIRST_COMPLETED)` |
| Run later | `setTimeout(fn, ms)` | `loop.call_later(seconds, fn)` |
| Event loop | built in, always running | **you start it** with `asyncio.run(main())` |
| Top-level `await` | allowed in ES modules | `SyntaxError` in scripts (allowed in `python -m asyncio`) |
| Unhandled rejection | warning / crash | `Task exception was never retrieved` logged (Lesson 97) |
| Time unit | milliseconds | **seconds** (floats) |

The most important difference: **a JavaScript Promise is already running when you get it; a Python coroutine does nothing until you await it or wrap it in a task.** Python's closest equivalent of "start it now" is `asyncio.create_task(...)` (Lesson 93).

---

## 6. The parts of `asyncio`, in the order you will learn them

| Lesson | Concept | One-line description |
|:------:|---------|----------------------|
| 91 | `async` / `await` | the syntax |
| 92 | coroutines | what `async def` functions actually return |
| 93 | tasks | coroutines scheduled to run concurrently; `gather`, `TaskGroup`, timeouts, cancellation |
| 94 | event loop | the engine; `to_thread` for blocking code |
| 95 | async generators | `async for` over a stream of awaited values |
| 96 | async context managers | `async with` for connections and sessions |
| 97 | common mistakes | what goes wrong |
| 98 | when it actually helps | choosing `asyncio` honestly |

And a few supporting tools you will meet along the way: `asyncio.sleep`, `asyncio.Queue`, `asyncio.Lock`, `asyncio.Semaphore`, `asyncio.Event`, `asyncio.timeout`.

---

## 7. A first bridge from threads to async

If Lesson 87's thread version of the "parallel RFC calls" example was:

```text
 threads:   create 4 Thread objects → start → join        (OS manages switching)
```

then the async version is:

```text
 asyncio:   create 4 coroutines → await asyncio.gather(...)   (the loop manages switching)
```

Here it is end to end. Each call "takes" a different time, as before:

```python
import asyncio, time

async def fake_rfc(name, delay):
    await asyncio.sleep(delay)        # pretend: a non-blocking network call
    return f"{name}: done in {delay:.1f}s"

async def main():
    calls = [("BAPI_USER_GET_DETAIL", 0.3), ("BAPI_MATERIAL_GETLIST", 0.5),
             ("RFC_READ_TABLE", 0.4), ("BAPI_PO_GETDETAIL", 0.2)]
    t0 = time.perf_counter()
    results = await asyncio.gather(*(fake_rfc(n, d) for n, d in calls))
    print(f"total {time.perf_counter() - t0:.1f}s")
    for r in results: print(r)

asyncio.run(main())
```

```text
total 0.5s
BAPI_USER_GET_DETAIL: done in 0.3s
BAPI_MATERIAL_GETLIST: done in 0.5s
RFC_READ_TABLE: done in 0.4s
BAPI_PO_GETDETAIL: done in 0.2s
```

Two things stand out versus the thread version: **no locks** and **no threads**. The results come back from `gather` as a list in **input order** (the same order as `calls`), even though `BAPI_PO_GETDETAIL` finished first. The total is the slowest single call, 0.5 s, exactly as with threads.

---

## 8. When `asyncio` is *not* the answer

- **CPU-bound work.** One thread means one core. A busy coroutine freezes all the others (Lesson 86 again). Use processes, or hand the work to a process pool from async code (Lesson 94, Capstone 10).
- **Code that depends on blocking libraries** you cannot replace: wrap them with `asyncio.to_thread` (Lesson 94), or just use threads.
- **A small number of waits.** If you only have 5 SAP calls, `ThreadPoolExecutor` is simpler and just as fast (Lesson 98 discusses the honest trade-off).

---

## ✅ Takeaways

- `asyncio` runs many tasks **concurrently in one thread**: a single event loop switches between tasks whenever one **awaits**.
- It is for **waiting** (I/O-bound) work. It gives no parallelism and no speed-up for computing.
- `async def` defines a coroutine function; calling it returns a coroutine object and runs nothing; `await` pauses until the awaited thing is done; `asyncio.run(main())` is the entry point.
- Awaiting things one after another is sequential (0.6 s); `asyncio.gather` runs them together (0.2 s).
- Never block inside a coroutine (`time.sleep`, `requests.get`, heavy loops): it freezes every task. Use `await asyncio.sleep` and async libraries.
- Compared to JavaScript: Python coroutines are **lazy** (nothing runs until awaited or scheduled); you start the loop yourself with `asyncio.run`; time is in seconds.

---

## 🎯 Checkpoint 90

**Q1**

```python
import asyncio

async def f():
    print("running f")
    return 1

x = f()
print(type(x).__name__)
```

**Q2**

```python
import asyncio, time

async def work(n):
    await asyncio.sleep(0.1)
    return n

async def main():
    t0 = time.perf_counter()
    r = await asyncio.gather(work(1), work(2), work(3), work(4))
    print(r, round(time.perf_counter() - t0, 1))

asyncio.run(main())
```

**Q3**

```python
import asyncio, time

async def work(n):
    time.sleep(0.1)
    return n

async def main():
    t0 = time.perf_counter()
    r = await asyncio.gather(work(1), work(2), work(3), work(4))
    print(r, round(time.perf_counter() - t0, 1))

asyncio.run(main())
```

**Q4 — explain in words:** Why does one thread handling 1,000 waiting tasks work in `asyncio`, while 1,000 CPU-heavy tasks in `asyncio` would not be any faster than a plain loop?

**Q5 — explain in words:** What is the difference between how JavaScript and Python start an `async` function when you call it?

**Q6 — explain in words:** A teammate converts their script to `async def` everywhere but still uses `requests.get(...)` inside, and it is no faster. Why?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
coroutine
```

Nothing is printed by the function body: calling `f()` only creates a coroutine object. (Python also prints a `RuntimeWarning: coroutine 'f' was never awaited` when the unused object is discarded at exit.)

**Q2**

```text
[1, 2, 3, 4] 0.1
```

All four waits overlap, so the total is about 0.1 s, and the results are in input order.

**Q3**

```text
[1, 2, 3, 4] 0.4
```

`time.sleep` blocks the single thread, so each coroutine holds the loop for 0.1 s and they run one after another.

**Q4**

Waiting costs nothing: while one task waits for the network, the loop runs another, so many waits overlap on one thread. CPU work needs the thread to *compute*; there is only one thread (and one GIL), so tasks cannot compute at the same time and a busy coroutine even stops the others from progressing.

**Q5**

Calling a JavaScript `async function` starts running it immediately (up to its first `await`) and returns a Promise. Calling a Python `async def` function runs none of its body: it returns a coroutine object, and nothing happens until it is awaited or scheduled as a task.

**Q6**

`requests.get` is a blocking call: it holds the only thread until the response arrives, so the event loop cannot switch to other tasks. The calls still happen one after another. Use an async HTTP client (and `await` it) or run the blocking call in a thread with `asyncio.to_thread`.

</details>

**Next: Lesson 91 — `async` / `await`. The syntax rules, one by one, including what you can and cannot await.**

---

# Lesson 91 — `async` / `await`

Two keywords, a handful of rules. This lesson goes through the rules slowly, because nearly every `asyncio` error message you will ever see comes from breaking one of them.

---

## 1. `async def` makes a coroutine function

```python
import inspect

def normal():
    return 1

async def coro():
    return 1

print(type(normal), inspect.iscoroutinefunction(normal))
print(type(coro), inspect.iscoroutinefunction(coro))
print(type(normal()).__name__)
print(type(coro()).__name__)
```

```text
<class 'function'> False
<class 'function'> True
int
coroutine
```

(The last call creates a coroutine object that is never awaited, so Python adds a `RuntimeWarning` on stderr. That is the topic of section 4.)

- An `async def` function is still an ordinary function object. What differs is **what calling it does**: a normal function runs its body and returns the value; an `async def` function returns a **coroutine object** and runs *nothing yet*.
- Use `inspect.iscoroutinefunction(f)` to test (`asyncio.iscoroutinefunction` also exists but is deprecated in recent Python versions).

---

## 2. `await`: pause here until this is done

```python
import asyncio

async def get_price(item):
    await asyncio.sleep(0.1)           # pretend: a network call
    return {"apple": 3, "pear": 5}[item]

async def total(items):
    s = 0
    for item in items:
        s += await get_price(item)     # wait for each result
    return s

print(asyncio.run(total(["apple", "pear"])))
```

```text
8
```

Reading `await get_price(item)`:

1. `get_price(item)` creates a coroutine object.
2. `await` runs it, **suspending `total` right here** until it finishes. While suspended, the event loop is free to run other tasks.
3. When it finishes, `await` evaluates to its **return value**, and `total` continues.

So `await` does two jobs at once: it *waits for the result* and it *gives the loop a chance to run something else*. If the awaited coroutine itself finishes without ever suspending (no real waiting inside), the loop does not get a turn: a switch happens only when something **actually suspends**.

---

## 3. What can you `await`?

You can only await an **awaitable**. There are three kinds you meet in practice:

| Awaitable | Created by | Lesson |
|-----------|-----------|:------:|
| a **coroutine object** | calling an `async def` function | 92 |
| a **`Task`** | `asyncio.create_task(coro)` | 93 |
| a **`Future`** | low-level; also returned by `loop.run_in_executor` | 94 |

(Technically: any object with an `__await__` method.) Anything else fails:

```python
import asyncio

async def main():
    try:
        await 5
    except TypeError as e:
        print(e)

asyncio.run(main())
```

```text
object int can't be used in 'await' expression
```

You can check with `inspect.isawaitable(x)`.

---

## 4. ⚠️ Trap: forgetting `await`

```python
import asyncio

async def compute():
    await asyncio.sleep(0)
    return 41

async def main():
    x = compute()              # ❌ forgot await: x is a coroutine object, not 41
    print(type(x).__name__)
    try:
        print(x + 1)
    except TypeError as e:
        print(e)

asyncio.run(main())
```

```text
coroutine
unsupported operand type(s) for +: 'coroutine' and 'int'
```

And Python also prints this warning when the never-awaited coroutine is cleaned up:

```text
RuntimeWarning: coroutine 'compute' was never awaited
```

Your function silently did **nothing**: `compute` never ran. If you see this warning, you called an async function and threw away the result. Fix: `x = await compute()`.

---

## 5. `await` is only allowed inside `async def`

```python
import asyncio

try:
    compile("await asyncio.sleep(1)", "<test>", "exec")
except SyntaxError as e:
    print(e.msg)
```

```text
'await' outside function
```

At the top level of a script, or inside a normal `def`, `await` is a **`SyntaxError`**. (The interactive shell `python -m asyncio` is a special mode that allows top-level `await`, which is handy for experiments.) So how does ordinary code call async code? Through the one bridge:

```python
import asyncio

async def main():
    await asyncio.sleep(0)
    return "done"

result = asyncio.run(main())      # sync world → async world
print(result)
```

```text
done
```

`asyncio.run()` can be called repeatedly from synchronous code (each call starts and closes its own loop). But it **cannot be called from inside a running loop**:

```python
import asyncio

async def inner():
    return 1

async def main():
    try:
        asyncio.run(inner())          # ❌ already inside a running loop
    except RuntimeError as e:
        print(e)

asyncio.run(main())
```

```text
asyncio.run() cannot be called from a running event loop
```

(Python also warns that the `inner()` coroutine was never awaited.) Inside async code, just `await inner()`. The same rule is why `asyncio.run` fails in Jupyter notebooks, which already run a loop: there, use `await main()` directly.

---

## 6. Async is contagious: the "colour" of functions

```text
 async def a():  await b()         ← to await b, a must be async
 async def b():  await c()         ← to await c, b must be async
 def main():     asyncio.run(a())  ← one asyncio.run at the very top
```

If a function awaits anything, it must itself be `async def`, and so must everything that awaits **it**, all the way up to a single `asyncio.run(...)`. A normal `def` can call an `async def` only by bridging with `asyncio.run` (or by scheduling it on an existing loop, Lesson 94). The reverse is easy: an `async def` can freely call normal functions, but a slow normal function blocks the loop (section 8).

In practice: **in an async application, make the whole I/O path async**; do not sprinkle `asyncio.run` through the middle of the code.

---

## 7. Exceptions work as usual

Exceptions in awaited code surface at the `await`:

```python
import asyncio

async def risky():
    await asyncio.sleep(0)
    raise ValueError("boom")

async def main():
    try:
        await risky()
    except ValueError as e:
        print("caught", e)
    finally:
        print("cleanup")

asyncio.run(main())
```

```text
caught boom
cleanup
```

`try / except / finally`, chaining and tracebacks behave exactly like synchronous code. The extra twist (cancellation) is in Lesson 93.

---

## 8. `await` inside expressions and comprehensions

```python
import asyncio

async def sq(n):
    await asyncio.sleep(0.05)
    return n * n

async def main():
    a = await sq(2) + await sq(3)               # two awaits in one expression (sequential)
    b = [await sq(i) for i in range(3)]         # await in a comprehension (still sequential)
    c = await asyncio.gather(*(sq(i) for i in range(3)))   # concurrent
    print(a, b, c)

asyncio.run(main())
```

```text
13 [0, 1, 4] [0, 1, 4]
```

All three give correct values, but the first two take `n × 0.05 s` because each `await` waits for the previous one. **`await` in a loop or comprehension is sequential**; to overlap, create all the coroutines first and hand them to `gather` (or tasks, Lesson 93).

---

## 9. `async` does not mean "concurrent"

```python
import asyncio

async def pure(n):
    return n * 2            # no await inside: legal, but never suspends

async def main():
    print(await pure(21))

asyncio.run(main())
```

```text
42
```

An `async def` without any real waiting runs straight through, like a normal function. The loop never gets a turn inside it. Concurrency comes only from awaiting something that **really suspends** (`asyncio.sleep`, network I/O, another task, a queue, a lock).

> Rule of thumb: **no `await` in an `async def` usually means it should not be `async`.** (Exceptions: interface requirements, such as an async callback or an abstract method.)

---

## 10. A coroutine can only be awaited once

```python
import asyncio

async def one():
    return 1

async def main():
    c = one()
    print(await c)
    try:
        await c                     # ❌ a coroutine object is single-use
    except RuntimeError as e:
        print(e)

asyncio.run(main())
```

```text
1
cannot reuse already awaited coroutine
```

To run again, call the function again: `await one()`. A `Task` (Lesson 93) is different: awaiting a finished task again just returns its stored result.

---

## 11. Type hints for async code

```python
import asyncio
from collections.abc import Awaitable, Callable

async def double(n: int) -> int:          # annotate the RESULT type, not "Coroutine"
    await asyncio.sleep(0)
    return n * 2

async def apply(fn: Callable[[int], Awaitable[int]], x: int) -> int:
    return await fn(x)

print(asyncio.run(apply(double, 21)))
```

```text
42
```

- For `async def f() -> int`, the *call* `f()` has type `Coroutine[Any, Any, int]`, but the `-> int` annotation is correct: it describes what you get **after awaiting**.
- A parameter that accepts "any async function taking an int and returning an int" is `Callable[[int], Awaitable[int]]`.
- Async generators are `AsyncIterator[T]` / `AsyncGenerator[T, None]` (Lesson 95).

---

## 12. Previews: `async with` and `async for`

Two more forms exist, covered in detail in Lessons 95 and 96:

```python
async with connect() as conn:         # a context manager whose enter/exit can await
    ...

async for item in stream():           # a loop whose "next item" can await
    ...
```

Like `await`, both are only legal inside an `async def`.

---

## 13. Error message cheat sheet

| Message | Cause | Fix |
|---------|-------|-----|
| `SyntaxError: 'await' outside function` | `await` in a normal `def` or at module level | make the function `async def`, or use `asyncio.run` |
| `RuntimeWarning: coroutine 'x' was never awaited` | called an async function without `await` | add `await` (or schedule it as a task) |
| `TypeError: object int can't be used in 'await' expression` | awaited a non-awaitable | do not await plain values/functions |
| `RuntimeError: asyncio.run() cannot be called from a running event loop` | `asyncio.run` inside async code (or a notebook) | `await` the coroutine instead |
| `RuntimeError: cannot reuse already awaited coroutine` | awaited the same coroutine object twice | call the function again |
| `TypeError: object NoneType can't be used in 'await' expression` | awaited a function that returns `None` and is not async | check that the function is `async def` |

---

## ✅ Takeaways

- `async def` defines a coroutine function; calling it returns a **coroutine object** and runs nothing.
- `await x` suspends the current coroutine until `x` finishes, evaluates to its result, and lets the event loop run other tasks meanwhile.
- You can await coroutines, tasks and futures (anything with `__await__`); `await` is only legal inside `async def`.
- Forgetting `await` gives a coroutine object and a `never awaited` warning; the function did nothing.
- `asyncio.run(main())` is the single bridge from synchronous code; it cannot be nested in a running loop.
- `await` in a loop or comprehension is sequential; use `gather` or tasks to overlap.
- Exceptions propagate through `await` like normal; a coroutine object can be awaited only once.
- Annotate `async def f() -> T` with the awaited result type.

---

## 🎯 Checkpoint 91

**Q1**

```python
import asyncio

async def a():
    return "A"

async def main():
    x = a()
    y = await a()
    print(type(x).__name__, y)
    x.close()

asyncio.run(main())
```

**Q2**

```python
import asyncio

async def one():
    return 1

async def main():
    c = one()
    print(await c)
    print(await c)

asyncio.run(main())
```

What is printed, and what happens at the second `await`?

**Q3**

```python
import asyncio, time

async def tick(n):
    await asyncio.sleep(0.1)
    return n

async def main():
    t0 = time.perf_counter()
    r = [await tick(i) for i in range(3)]
    print(r, round(time.perf_counter() - t0, 1))

asyncio.run(main())
```

**Q4**

```python
def helper():
    result = await something()
    return result
```

What happens, and when?

**Q5 — explain in words:** You see `RuntimeWarning: coroutine 'save' was never awaited`. What did you do wrong, and how do you fix it?

**Q6 — explain in words:** Why do we say that `async` is "contagious"? What is the one place where the chain stops?

**Q7 — explain in words:** Is this function concurrent? Why or why not?

```python
async def calc(x):
    return x * x
```

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
coroutine A
```

`x` is the un-awaited coroutine object (we close it explicitly to avoid a `never awaited` warning); `y` is the awaited result `"A"`.

**Q2**

```text
1
```

and then the second `await c` raises `RuntimeError: cannot reuse already awaited coroutine`, which is not caught, so `asyncio.run` re-raises it and the program ends with a traceback.

**Q3**

```text
[0, 1, 2] 0.3
```

Each `await` in the comprehension finishes before the next starts, so the waits add up (3 × 0.1 s).

**Q4**

It is a `SyntaxError: 'await' outside async function`, raised when Python **compiles** the file, before any code runs. Fix: `async def helper():` and await it from async code.

**Q5**

You called the async function `save(...)` without `await`, so it created a coroutine object that was never run, and the save never happened. Fix: `await save(...)`, or wrap it with `asyncio.create_task(save(...))` if it should run in the background (and keep a reference to the task).

**Q6**

A function that uses `await` must itself be `async def`, so whatever calls it must either await it (and be async too) or bridge with `asyncio.run`. That pushes `async` up the call chain until the top-level entry point, where a single `asyncio.run(main())` in ordinary synchronous code ends the chain.

**Q7**

No. It has no `await`, so it never suspends: it runs straight through and does not let the event loop run anything else. `async def` only makes it a coroutine; concurrency requires awaiting something that really waits. (It should probably just be a normal function.)

</details>

**Next: Lesson 92 — Coroutines. What a coroutine object really is, and how an event loop is "just" a loop calling `send()`.**

---

# Lesson 92 — Coroutines

`async` and `await` felt a bit magical in the last two lessons. This lesson removes the magic. You already know the machinery: a coroutine is built from the same idea as a **generator** (Phase 3, Lessons 46–47). By the end, you will have written a working mini event loop yourself, in about fifteen lines.

---

## 1. A coroutine object is a paused function

```python
async def add(a, b):
    print("add is running")
    return a + b

c = add(1, 2)
print(type(c).__name__)
print(hasattr(c, "__await__"), hasattr(c, "send"), hasattr(c, "close"))
```

```text
coroutine
True True True
```

Calling `add(1, 2)` creates the object but **runs no code** (no `add is running`). The object holds the function's frame (its local variables and "where am I" pointer) in a paused state. It is created with `send`, `throw`, `close`, `__await__`: the same methods a generator has.

(This snippet leaves `c` unawaited, so Python prints a `RuntimeWarning` when the program ends. Harmless here.)

---

## 2. Driving a coroutine by hand

Normally the event loop drives coroutines. Here we do it ourselves:

```python
import inspect

async def add(a, b):
    return a + b

c = add(1, 2)
print(inspect.getcoroutinestate(c))
try:
    c.send(None)                      # start it: run until it finishes or suspends
except StopIteration as stop:
    print("finished, value =", stop.value)
print(inspect.getcoroutinestate(c))
```

```text
CORO_CREATED
finished, value = 3
CORO_CLOSED
```

What happened:

1. `CORO_CREATED`: built, not started.
2. `c.send(None)` ran the body. It had no suspension point, so it ran to the end.
3. A coroutine that **returns** signals completion by raising `StopIteration` whose `.value` is the return value. This is exactly how generators return values (Phase 3, Lesson 48 `yield from`).
4. `CORO_CLOSED`: finished; can't be used again (hence "cannot reuse already awaited coroutine").

```text
 states:   CORO_CREATED ──send(None)──► CORO_RUNNING ──► CORO_SUSPENDED ─┐
                                                              ▲         │ send(...)
                                                              └─────────┘
                                                       ... finally ──► CORO_CLOSED
```

---

## 3. What does `await` do underneath?

`await x` behaves like `yield from x.__await__()`: it runs the awaited thing and, **if that thing suspends, the suspension is passed all the way up** to whoever called `send`. That "whoever" is the event loop.

To see a suspension, we need something that actually suspends. Here is the smallest possible one, an awaitable whose `__await__` yields:

```python
import inspect

class Pause:
    def __await__(self):
        yield "token"                # suspend; hand "token" up to whoever is driving
        return "resumed"             # the value of `await Pause()`

async def demo():
    print("before pause")
    got = await Pause()
    print("after pause, got", got)
    return "demo result"

c = demo()
print(c.send(None))                  # runs to the suspension point
print(inspect.getcoroutinestate(c))
try:
    c.send(None)                     # resume
except StopIteration as stop:
    print("finished:", stop.value)
```

```text
before pause
token
CORO_SUSPENDED
after pause, got resumed
finished: demo result
```

Follow it:

- The first `send(None)` ran `demo` until `await Pause()`, which executed `yield "token"`. That **suspended the whole coroutine**, and `"token"` came out of `send` as its return value.
- The state is now `CORO_SUSPENDED`. Nothing is running. The frame sits there with `got` not yet assigned.
- The second `send(None)` resumed it: `__await__` returned `"resumed"`, `demo` printed, returned, and raised `StopIteration`.

So **an `await` that suspends is a `yield` in disguise.** The "token" is how the coroutine tells the loop *what it is waiting for*. In real `asyncio`, the thing yielded up is a `Future` meaning "wake me when this is done".

---

## 4. Build a mini event loop

An event loop does two jobs: keep a list of coroutines that are ready, and call `send` on them. Add timers, and you have a real event loop in miniature. We use a **virtual clock** (no real sleeping) so the output is exact.

```python
import heapq, itertools

class Sleep:
    def __init__(self, seconds):
        self.seconds = seconds
    def __await__(self):
        yield self.seconds           # tell the loop: "wake me after this many seconds"

def mini_run(*coros):
    clock = 0.0
    seq = itertools.count()          # tie-breaker so the heap never compares coroutines
    heap = [(0.0, next(seq), c) for c in coros]
    heapq.heapify(heap)
    while heap:
        wake, _, coro = heapq.heappop(heap)          # the task that is due earliest
        clock = max(clock, wake)
        try:
            delay = coro.send(None)                  # run it until its next await-suspension
        except StopIteration as stop:
            print(f"[t={clock:.1f}] finished with {stop.value!r}")
        else:
            heapq.heappush(heap, (clock + delay, next(seq), coro))   # re-schedule it

async def job(name, delay, steps):
    for i in range(steps):
        print(f"{name} step {i}")
        await Sleep(delay)
    return name

mini_run(job("A", 1.0, 2), job("B", 0.5, 3))
```

```text
A step 0
B step 0
B step 1
A step 1
B step 2
[t=1.5] finished with 'B'
[t=2.0] finished with 'A'
```

Walk through the virtual timeline:

| Virtual time | What happens |
|:------------:|--------------|
| 0.0 | both coroutines start: `A step 0`, `B step 0`; each hands the loop a sleep request (A: 1.0 s, B: 0.5 s) |
| 0.5 | B is due first: `B step 1` |
| 1.0 | A and B are both due; A was scheduled first: `A step 1`, then `B step 2` |
| 1.5 | B's last sleep ends; B returns, so the loop prints `finished with 'B'` |
| 2.0 | A's last sleep ends; `finished with 'A'` |

That is a complete (if tiny) event loop:

```text
 ┌──────────────────────────── the loop ─────────────────────────────┐
 │  pick the task whose wake-up time is earliest                      │
 │  coro.send(None)     ← run it until it hits an await that suspends │
 │      │                                                             │
 │      ├─ it yields a delay  → push it back on the heap, wake later  │
 │      └─ it raises StopIteration → it is finished, collect the value│
 │  repeat until nothing is left                                      │
 └────────────────────────────────────────────────────────────────────┘
```

The real `asyncio` loop has the same heart, plus two big additions: instead of a heap of sleep times it waits on the operating system's I/O notification mechanism (`select`/`epoll`/`kqueue`/IOCP) so it can wake when a **socket is ready**, and it works with `Future` objects instead of bare delays. Lesson 94 looks at the real thing.

> **Why this matters to you.** Everything strange about `asyncio` follows from this picture. Tasks only switch at `await`. A coroutine that never suspends monopolises the loop. A coroutine nobody `send`s to never runs. Cancellation is "throw an exception into the paused coroutine". Once you can see the `send` loop, none of these are surprising.

---

## 5. Suspension travels up through a chain of `await`s

What if the coroutine that suspends is three levels deep?

```python
class Pause:
    def __await__(self):
        yield "token"

async def inner():
    print("inner before")
    await Pause()
    print("inner after")
    return 1

async def middle():
    print("middle before")
    v = await inner()
    print("middle after")
    return v + 1

async def outer():
    return await middle() + 1

c = outer()
print("first send ->", c.send(None))
try:
    c.send(None)
except StopIteration as stop:
    print("finished:", stop.value)
```

```text
middle before
inner before
first send -> token
inner after
middle after
finished: 3
```

When `inner` suspends, **the entire stack of awaiting coroutines** (`outer` → `middle` → `inner`) is suspended with it, and the loop sees a single `"token"`. On resume, execution continues exactly where it stopped, deep inside `inner`. There is no thread stack to save: each coroutine keeps its own small frame in memory. This is why a suspended task is so cheap (about a kilobyte in the measurement in Lesson 98).

---

## 6. `throw` and `close`: how cancellation works

The loop can also interrupt a suspended coroutine by raising an exception **at its suspension point**.

```python
class Pause:
    def __await__(self):
        yield "token"

async def worker():
    try:
        print("start")
        await Pause()
        print("not reached")
    finally:
        print("cleanup runs")

c = worker()
c.send(None)          # runs to the pause
c.close()             # raises GeneratorExit at the pause; finally blocks run
```

```text
start
cleanup runs
```

```python
class Pause:
    def __await__(self):
        yield "token"

async def worker():
    try:
        await Pause()
    except ValueError as e:
        print("handled inside:", e)
        return "recovered"

c = worker()
c.send(None)
try:
    c.throw(ValueError("injected"))        # raise ValueError at the paused await
except StopIteration as stop:
    print("finished:", stop.value)
```

```text
handled inside: injected
finished: recovered
```

`asyncio` cancellation (Lesson 93) is exactly this: `task.cancel()` arranges for `CancelledError` to be **thrown into the coroutine at its current `await`**. The coroutine can run `finally` blocks, clean up, and even catch it (usually a bad idea). Because of this, `try/finally` and `async with` are the safe way to release resources in async code.

---

## 7. Coroutines vs generators vs functions

| | **Function** | **Generator** (`yield`) | **Coroutine** (`async def`) |
|---|---|---|---|
| Calling it | runs the body | returns a generator object | returns a coroutine object |
| Body starts when | at the call | at first `next()` / `send(None)` | at first `send(None)`, normally by `await` / the loop |
| Pauses with | (cannot) | `yield value` | `await awaitable` |
| Resumed by | n/a | `next()`, `send(x)` | the event loop (`send(x)`) |
| Returns a value via | `return` | `StopIteration.value` | `StopIteration.value` |
| Typical user | you | a `for` loop | `await`, `asyncio.run`, the loop |
| Iterable by `for`? | no | yes | **no** (not iterable) |

```python
import inspect

async def coro():
    return 1

c = coro()
print(inspect.iscoroutine(c), inspect.isawaitable(c), inspect.isgenerator(c))
try:
    for _ in c:
        pass
except TypeError as e:
    print(e)
c.close()
```

```text
True True False
'coroutine' object is not iterable
```

A coroutine is not a generator and cannot be looped over. It shares the *machinery* (frames that suspend and resume), but deliberately has a different interface so you cannot mix them up.

---

## 8. What real `asyncio` adds

Our toy loop used `yield seconds`. Real `asyncio` is the same idea with sturdier parts:

| Our toy | Real `asyncio` |
|---------|----------------|
| yields a number of seconds | yields a **`Future`**: "wake me when this future gets a result" |
| a heap of wake times | a heap of timers **plus** the OS I/O selector (is any socket readable or writable?) |
| `coro.send(None)` | a **`Task`** wraps each coroutine and calls its `send`/`throw` on every wake-up |
| no cancellation | `task.cancel()` throws `CancelledError` into the coroutine |
| no results/errors storage | `Task` stores the result or exception so other tasks can `await` it |
| no `await` of other tasks | `await task` registers "wake me when you finish" on that task's future |

Lesson 93 introduces `Task`, and Lesson 94 the real loop.

---

## 9. Old-style coroutines (just recognise them)

Before `async`/`await` existed (Python 3.4), people wrote coroutines as generators decorated with `@asyncio.coroutine` using `yield from`. You may meet them in very old code or blog posts.

```python
import inspect, types

@types.coroutine
def old_style():
    yield                      # a generator made awaitable

async def new_style():
    await old_style()          # works: the decorator makes the generator awaitable

print(inspect.iscoroutinefunction(old_style))
print(inspect.iscoroutinefunction(new_style))
```

```text
False
True
```

`@asyncio.coroutine` was removed in Python 3.11. Use `async def` for everything.

---

## ✅ Takeaways

- A **coroutine object** is a paused function frame, created by calling an `async def` function; nothing runs until something calls `send(None)` (normally the event loop via `await`/tasks).
- Coroutines finish by raising `StopIteration` with the return value, exactly like generators.
- `await x` is like `yield from x.__await__()`: if `x` really suspends, the **whole chain** of awaiting coroutines suspends and control returns to whoever called `send`: the loop.
- An event loop is, at heart, a loop that picks a ready task, calls `send`, and re-schedules or finishes it.
- `throw` / `close` raise exceptions at the suspension point; this is how **cancellation** and cleanup work.
- Coroutines are not generators and are not iterable; a coroutine object can only be run once.
- Suspended coroutines are tiny, which is why `asyncio` can hold thousands.

---

## 🎯 Checkpoint 92

**Q1**

```python
async def f():
    print("in f")
    return 7

c = f()
print("created")
try:
    c.send(None)
except StopIteration as e:
    print("value:", e.value)
```

**Q2**

```python
class Pause:
    def __await__(self):
        yield "wait"

async def g():
    print("a")
    await Pause()
    print("b")
    return "end"

c = g()
print(c.send(None))
print("main")
try:
    c.send(None)
except StopIteration as e:
    print(e.value)
```

**Q3**

```python
class Pause:
    def __await__(self):
        yield

async def h():
    try:
        await Pause()
    finally:
        print("finally ran")

c = h()
c.send(None)
c.close()
print("closed")
```

**Q4 — explain in words:** In the mini event loop, what do the three calls `heapq.heappop`, `coro.send(None)` and `heapq.heappush` correspond to in terms of tasks?

**Q5 — explain in words:** Why can `asyncio` support 10,000 tasks easily but 10,000 threads are a problem?

**Q6 — explain in words:** How does `task.cancel()` stop a coroutine, in terms of what you learned today? Why do `finally` blocks still run?

**Q7 — explain in words:** A coroutine has the same methods as a generator. Why is `for x in coro():` still an error?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
created
in f
value: 7
```

The body only runs on `send(None)`, after `created` has printed. It returns without suspending, so `StopIteration` carries the value 7.

**Q2**

```text
a
wait
main
b
end
```

The first `send` runs the body until the suspension and returns the yielded `"wait"`. The program prints `main`. The second `send` resumes after the pause, prints `b`, and the return value `"end"` arrives as `StopIteration.value`.

**Q3**

```text
finally ran
closed
```

`close()` raises `GeneratorExit` at the paused `await`, so the `finally` block runs before `close` returns.

**Q4**

`heappop` picks the next task that is due to run; `coro.send(None)` runs that task until it hits its next suspension (or finishes); `heappush` re-schedules the task to wake up after the delay it asked for (if it finished, nothing is pushed).

**Q5**

A suspended coroutine is just a small heap object (a frame holding its local variables, roughly a kilobyte), and switching is a Python function call within one thread. Each OS thread needs its own stack (typically megabytes of reserved address space), kernel resources and scheduler entries, so thousands of threads are heavy.

**Q6**

`cancel()` schedules the task so that, at its next wake-up, `CancelledError` is *thrown into* the coroutine at the `await` where it is suspended (like `coro.throw`). The exception propagates up through the code like any other, so `finally` blocks and `async with` exits run normally during unwinding.

**Q7**

Although coroutines have `send`, `throw` and `close`, they do not implement `__iter__`/`__next__`; Python deliberately makes `for` reject them (`'coroutine' object is not iterable`) so that you cannot mistake them for generators. You drive them with `await`, tasks, or `send` in an event loop.

</details>

**Next: Lesson 93 — Tasks. Running coroutines concurrently with `create_task`, `gather` and `TaskGroup`, and handling timeouts and cancellation.**

---

# Lesson 93 — Tasks

So far you have run *one* coroutine at a time, or used `gather` as a black box. A **`Task`** is the thing that makes concurrency real: it takes a coroutine and **schedules it on the event loop to run on its own**, while you carry on.

If threads have `Thread(...).start()`, then `asyncio` has `asyncio.create_task(...)`.

---

## 1. `create_task`: start it now, collect it later

```python
import asyncio

order = []

async def worker(name, delay):
    order.append(f"{name} start")
    await asyncio.sleep(delay)
    order.append(f"{name} end")
    return name

async def main():
    a = asyncio.create_task(worker("A", 0.2), name="task-A")
    b = asyncio.create_task(worker("B", 0.1), name="task-B")
    order.append("main before await")
    await asyncio.sleep(0)                  # give the loop a turn
    order.append("main after sleep(0)")
    print(await a, await b)                 # wait for both results
    print(order)

asyncio.run(main())
```

**Take a moment and predict `order`** before reading on.

```text
A B
['main before await', 'A start', 'B start', 'main after sleep(0)', 'B end', 'A end']
```

Read the list carefully, because it contains the most important fact about tasks:

1. `create_task` **does not start running the coroutine immediately.** It only registers it with the loop. `main` kept running and recorded `main before await` first.
2. The tasks `A` and `B` start **at the next suspension point of `main`**: here the `await asyncio.sleep(0)`. (`sleep(0)` means "yield to the loop for one turn, then continue".)
3. After both started and went to sleep, `main` resumed (`main after sleep(0)`), then awaited the results. `B` (0.1 s) finished before `A` (0.2 s).

```text
 main:    create A, create B, ... await ─────────────────────── await a, await b
                                  │ (yield)
 loop:                            ├─► A runs until its sleep
                                  └─► B runs until its sleep
```

> **Rule:** a task only makes progress when the code that created it **awaits something**. If `main` had run a long loop with no `await`, neither task would have moved.

### The `Task` object

```python
import asyncio

async def worker():
    await asyncio.sleep(0.05)
    return "A"

async def main():
    t = asyncio.create_task(worker(), name="task-A")
    print(t.get_name(), t.done(), t.cancelled())
    print(repr(t)[:30])                         # a running task looks different from...
    result = await t
    print(t.done(), t.result(), t.exception())
    print(repr(t)[:30])                         # ...a finished one

asyncio.run(main())
```

```text
task-A False False
<Task pending name='task-A' co
True A None
<Task finished name='task-A' c
```

| Method | Meaning |
|--------|---------|
| `await task` | wait for it and get the result (or its exception raised) |
| `task.done()` | finished (result, exception, or cancelled)? |
| `task.result()` | the result if finished, **re-raises** its exception, raises `CancelledError` if cancelled; error if not done yet |
| `task.exception()` | the exception (or `None`), without raising it |
| `task.cancel()` | request cancellation (section 7) |
| `task.cancelled()` | was it cancelled? |
| `task.add_done_callback(fn)` | call `fn(task)` when it finishes |
| `task.get_name()` / `set_name()` | label for debugging |

A task is an `awaitable` that **stores its result**, so, unlike a bare coroutine, you can await it more than once.

---

## 2. Sequential, tasks, and `gather`: three ways, same total

```python
import asyncio, time

async def f(n):
    await asyncio.sleep(0.2)
    return n

async def main():
    t0 = time.perf_counter()
    r1 = [await f(i) for i in range(3)]                       # sequential
    t1 = time.perf_counter()
    tasks = [asyncio.create_task(f(i)) for i in range(3)]     # create all first...
    r2 = [await t for t in tasks]                             # ...then await them
    t2 = time.perf_counter()
    r3 = await asyncio.gather(*(f(i) for i in range(3)))      # gather
    t3 = time.perf_counter()
    print(r1, round(t1 - t0, 1))
    print(r2, round(t2 - t1, 1))
    print(r3, round(t3 - t2, 1))

asyncio.run(main())
```

```text
[0, 1, 2] 0.6
[0, 1, 2] 0.2
[0, 1, 2] 0.2
```

The middle version shows the key: awaiting tasks in a loop is **fine**, because they were all *created* (and so already in flight) before the first `await`. The sequential version creates and awaits each coroutine one at a time. This is the pattern to remember:

```text
 ❌  for x in items: await work(x)                         (one at a time)
 ✅  tasks = [create_task(work(x)) for x in items]         (create all first)
     results = [await t for t in tasks]
 ✅  results = await asyncio.gather(*(work(x) for x in items))
```

---

## 3. `gather`: run many, get a list

`gather(*aws)` wraps each coroutine in a task, runs them concurrently, and returns the results **in input order** (not completion order). If you pass it a single iterable by mistake, note the `*` to unpack.

### What if one of them fails?

By default, the **first exception propagates out of `gather`** to whoever awaits it, but **the other tasks keep running** (they are not cancelled):

```python
import asyncio

async def ok(n):
    await asyncio.sleep(0.1)
    print("ok finished", n)
    return n

async def bad():
    await asyncio.sleep(0.05)
    raise ValueError("boom")

async def main():
    try:
        await asyncio.gather(ok(1), bad(), ok(2))
    except ValueError as e:
        print("gather raised:", e)
    await asyncio.sleep(0.2)               # the others still run in the background
    print("main done")

asyncio.run(main())
```

```text
gather raised: boom
ok finished 1
ok finished 2
main done
```

You got the error, but you lost the other results, and the survivors kept running unobserved. For "collect everything, never raise", pass `return_exceptions=True`: exceptions are **returned in the result list** as values.

```python
import asyncio

async def ok(n):
    await asyncio.sleep(0.01)
    return n

async def bad():
    await asyncio.sleep(0.01)
    raise ValueError("boom")

async def main():
    results = await asyncio.gather(ok(1), bad(), ok(2), return_exceptions=True)
    print(results)
    for r in results:
        print("FAILED" if isinstance(r, BaseException) else "ok", r)
    print(await asyncio.gather())            # no arguments: an empty list

asyncio.run(main())
```

```text
[1, ValueError('boom'), 2]
ok 1
FAILED boom
ok 2
[]
```

⚠️ With `return_exceptions=True` you **must** inspect the list: a failure is just another element, and ignoring it hides the error.

---

## 4. `TaskGroup`: structured concurrency (Python 3.11+)

`gather`'s failure behaviour (error out, but leave siblings running) is awkward. `asyncio.TaskGroup` fixes it with a simple promise: **the `async with` block does not exit until every task inside is finished, and if one fails, the others are cancelled.**

```python
import asyncio

async def job(name, delay):
    await asyncio.sleep(delay)
    return name

async def main():
    async with asyncio.TaskGroup() as tg:
        t1 = tg.create_task(job("a", 0.1))
        t2 = tg.create_task(job("b", 0.2))
    # reaching here means BOTH are finished
    print("both done:", t1.result(), t2.result())

asyncio.run(main())
```

```text
both done: a b
```

When something fails:

```python
import asyncio

async def slow():
    try:
        await asyncio.sleep(10)
    finally:
        print("slow cleaned up")

async def boom():
    await asyncio.sleep(0.05)
    raise ValueError("boom")

async def main():
    try:
        async with asyncio.TaskGroup() as tg:
            s = tg.create_task(slow())
            tg.create_task(boom())
    except* ValueError as eg:                       # note: except*, not except
        print("caught:", [str(e) for e in eg.exceptions])
    print("slow cancelled:", s.cancelled())

asyncio.run(main())
```

```text
slow cleaned up
caught: ['boom']
slow cancelled: True
```

What happened:

1. `boom` raised after 0.05 s.
2. The group **cancelled `slow`** (its `finally` ran).
3. The group waited for everything to finish, then raised an **`ExceptionGroup`** containing all the errors, since several tasks could fail at once.
4. `except* ValueError` catches the matching errors inside that group. (`except*` is covered with exception groups in Phase 4's modern-syntax material; here it is enough to know you use it, rather than plain `except`, to catch errors from a `TaskGroup`.)

| | `gather` | `TaskGroup` (3.11+) |
|---|---|---|
| One task fails | error raised; **others keep running** | **others cancelled**; error raised after all stop |
| Multiple errors | only the first | all, in an `ExceptionGroup` |
| Results | returned as a list | read from each task (`t.result()`) |
| Tasks can be added after start | no | yes (`tg.create_task` any time inside the block) |
| Best for | simple fixed fan-out, `return_exceptions=True` collection | most new code that needs reliable cleanup |

**Prefer `TaskGroup`** when available. It eliminates a whole class of "orphaned task" bugs.

---

## 5. Timeouts

```python
import asyncio

async def main():
    try:
        async with asyncio.timeout(0.1):               # Python 3.11+
            await asyncio.sleep(1)
    except TimeoutError:
        print("timed out (asyncio.timeout)")

    try:
        await asyncio.wait_for(asyncio.sleep(1), timeout=0.1)
    except TimeoutError:
        print("timed out (wait_for)")

    print(asyncio.TimeoutError is TimeoutError)

asyncio.run(main())
```

```text
timed out (asyncio.timeout)
timed out (wait_for)
True
```

| Tool | Use when |
|------|----------|
| `async with asyncio.timeout(s):` | limit a **whole block** of awaits; Python 3.11+ |
| `await asyncio.wait_for(aw, timeout=s)` | limit **one awaitable**; works on older versions too |

Unlike thread timeouts (Lesson 89), an `asyncio` timeout **really stops the work**: when it fires, the awaited task is *cancelled* (next section), so its `finally` blocks run and it stops. Since Python 3.11 the error is the built-in `TimeoutError` (`asyncio.TimeoutError` is an alias for it).

---

## 6. Cancellation

```python
import asyncio

async def worker():
    try:
        print("worker started")
        await asyncio.sleep(10)
    except asyncio.CancelledError:
        print("worker: cleaning up")
        raise                                       # ← always re-raise!
    finally:
        print("worker: finally")

async def main():
    t = asyncio.create_task(worker())
    await asyncio.sleep(0.1)
    print("cancel() returned", t.cancel())
    try:
        await t
    except asyncio.CancelledError:
        print("main saw CancelledError; task.cancelled() =", t.cancelled())

asyncio.run(main())
```

```text
worker started
cancel() returned True
worker: cleaning up
worker: finally
main saw CancelledError; task.cancelled() = True
```

How cancellation works (recall `throw` from Lesson 92):

1. `task.cancel()` does not kill anything. It schedules a `CancelledError` to be **thrown into the coroutine at its current `await`**.
2. The exception unwinds the coroutine normally: `except` and `finally` blocks run, `async with` blocks exit.
3. If the exception escapes the coroutine, the task ends in the *cancelled* state; awaiting it raises `CancelledError` in the waiter.

### ⚠️ `CancelledError` is special

```python
import asyncio

print(issubclass(asyncio.CancelledError, Exception))
print(issubclass(asyncio.CancelledError, BaseException))
```

```text
False
True
```

Since Python 3.8, `CancelledError` derives from `BaseException`, not `Exception`. That is deliberate: a blanket `except Exception:` will **not** swallow a cancellation. But a bare `except:` or `except BaseException:` will, and so will catching `CancelledError` and not re-raising:

```python
import asyncio

async def stubborn():
    try:
        await asyncio.sleep(10)
    except asyncio.CancelledError:
        print("ignoring cancel")                    # ❌ swallowed: no `raise`
    return "finished anyway"

async def main():
    t = asyncio.create_task(stubborn())
    await asyncio.sleep(0.05)
    t.cancel()
    print(await t, t.cancelled())

asyncio.run(main())
```

```text
ignoring cancel
finished anyway False
```

The task ignored the cancellation: it neither stopped nor reported itself as cancelled, which breaks `timeout`, `TaskGroup` and graceful shutdown. **Catch `CancelledError` only to clean up, then re-raise it.** Better still, use `try/finally` and do not catch it at all.

### `shield`: protect an inner task from cancellation

```python
import asyncio

async def job():
    await asyncio.sleep(0.2)
    print("inner finished")
    return "result"

async def main():
    inner = asyncio.create_task(job())
    try:
        await asyncio.wait_for(asyncio.shield(inner), timeout=0.05)
    except TimeoutError:
        print("outer timed out; inner done?", inner.done())
    print(await inner)

asyncio.run(main())
```

```text
outer timed out; inner done? False
inner finished
result
```

`shield` lets the *outer* wait be cancelled (here by the timeout) while the *inner* task carries on. Use it for work that must not be interrupted (finishing a database write), but sparingly, and make sure someone eventually awaits the inner task.

---

## 7. Results as they arrive: `as_completed` and `wait`

```python
import asyncio

async def fetch(name, delay):
    await asyncio.sleep(delay)
    return name

async def main():
    coros = [fetch("slow", 0.3), fetch("fast", 0.1), fetch("mid", 0.2)]
    for finished in asyncio.as_completed(coros):
        print(await finished, end=" ")
    print()

asyncio.run(main())
```

```text
fast mid slow 
```

`as_completed` gives you awaitables in **completion order** (the async version of Lesson 89's `as_completed`). Note that you `await` each one to get its value.

`asyncio.wait` gives you two sets and finer control over *when* to return. It needs **tasks**, not bare coroutines (since Python 3.11):

```python
import asyncio

async def work(n, delay):
    await asyncio.sleep(delay)
    return n

async def main():
    tasks = [asyncio.create_task(work(1, 0.05)), asyncio.create_task(work(2, 0.4))]
    done, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
    print(len(done), len(pending))
    for p in pending:
        p.cancel()                         # clean up what we no longer need
    await asyncio.gather(*pending, return_exceptions=True)

asyncio.run(main())
```

```text
1 1
```

| Tool | Returns | Use when |
|------|---------|----------|
| `await gather(*aws)` | list of results in **input order** | you need all results |
| `TaskGroup` | nothing (read each task) | you need all, with safe failure/cancellation |
| `as_completed(aws)` | awaitables in **completion order** | process each result as soon as it exists |
| `wait(tasks, return_when=...)` | `(done, pending)` sets | "first one wins", or "first failure" patterns |

---

## 8. ⚠️ Keep a reference to every task you create

The event loop holds only a **weak reference** to its tasks. If you call `create_task(...)` and do not keep the result, the garbage collector may destroy the task **before it finishes**, and the work silently vanishes. The documented, safe pattern keeps tasks in a set until they are done:

```python
import asyncio

background = set()

def spawn(coro):
    task = asyncio.create_task(coro)
    background.add(task)                          # strong reference keeps it alive
    task.add_done_callback(background.discard)    # forget it once finished
    return task

async def notify(n):
    await asyncio.sleep(0.05)
    print("notified", n)

async def main():
    for i in range(3):
        spawn(notify(i))
    print("tracked tasks:", len(background))
    await asyncio.sleep(0.2)
    print("tracked tasks after:", len(background))

asyncio.run(main())
```

```text
tracked tasks: 3
notified 0
notified 1
notified 2
tracked tasks after: 0
```

A `TaskGroup` does this bookkeeping for you, which is another reason to prefer it.

---

## 9. Which task am I?

```python
import asyncio

async def main():
    me = asyncio.current_task()
    print(me.get_name())
    t = asyncio.create_task(asyncio.sleep(0), name="helper")
    print(sorted(x.get_name() for x in asyncio.all_tasks()))
    await t

asyncio.run(main())
```

```text
Task-1
['Task-1', 'helper']
```

`asyncio.run` wraps your `main()` in a task called `Task-1`. Name your own tasks (`name="..."`): names appear in logs and tracebacks and make debugging far easier.

---

## ✅ Takeaways

- `asyncio.create_task(coro)` schedules a coroutine to run concurrently; it **starts only when the creator next awaits** (suspends).
- A `Task` stores its result or exception: `await task`, `task.result()`, `task.exception()`, `task.done()`, `task.cancel()`.
- To overlap work: create all tasks first, then await them, or use `gather`. Awaiting in a loop one coroutine at a time is sequential.
- `gather` returns results in input order; the first error propagates but **other tasks keep running**; `return_exceptions=True` returns errors as values (you must check them).
- `TaskGroup` (3.11+) cancels the siblings when one fails and raises an `ExceptionGroup` (catch with `except*`). Prefer it for new code.
- `asyncio.timeout()` / `wait_for()` really cancel the work. `TimeoutError` is the built-in one in 3.11+.
- Cancellation throws `CancelledError` (a `BaseException`) at the current `await`. Clean up in `finally`; if you catch it, **re-raise**.
- `shield` protects an inner task from the outer cancellation. `as_completed` / `wait` give completion-order control.
- Keep a reference to every background task (a set plus `add_done_callback(discard)`), or use a `TaskGroup`.

---

## 🎯 Checkpoint 93

**Q1**

```python
import asyncio

async def hello():
    print("hello")

async def main():
    t = asyncio.create_task(hello())
    print("after create_task")
    await t

asyncio.run(main())
```

**Q2**

```python
import asyncio, time

async def f():
    await asyncio.sleep(0.1)

async def main():
    t0 = time.perf_counter()
    tasks = [asyncio.create_task(f()) for _ in range(5)]
    for t in tasks:
        await t
    print(round(time.perf_counter() - t0, 1))

asyncio.run(main())
```

**Q3**

```python
import asyncio

async def bad():
    raise KeyError("k")

async def good():
    return "g"

async def main():
    r = await asyncio.gather(good(), bad(), good(), return_exceptions=True)
    print([type(x).__name__ for x in r])

asyncio.run(main())
```

**Q4**

```python
import asyncio

async def main():
    try:
        async with asyncio.timeout(0.05):
            await asyncio.sleep(1)
        print("finished")
    except TimeoutError:
        print("timeout")

asyncio.run(main())
```

**Q5**

```python
import asyncio

async def w():
    try:
        await asyncio.sleep(5)
    finally:
        print("cleanup")

async def main():
    t = asyncio.create_task(w())
    await asyncio.sleep(0)
    t.cancel()
    try:
        await t
    except asyncio.CancelledError:
        print("cancelled", t.cancelled())

asyncio.run(main())
```

**Q6 — explain in words:** You write `asyncio.create_task(send_email(x))` in a request handler and never store the task. What risks does that have, and how do you fix it?

**Q7 — explain in words:** When would you choose `TaskGroup` over `gather`? Name two concrete differences.

**Q8 — explain in words:** Why is `except Exception:` not enough to stop a cancelled task from being cancelled, and why is it risky to catch `CancelledError` without re-raising it?

**Q9 — explain in words:** What is the difference between `asyncio.wait_for(coro, 1)` and `future.result(timeout=1)` from `concurrent.futures`?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
after create_task
hello
```

`create_task` only schedules the task. `main` continues and prints first; the task runs when `main` awaits it.

**Q2**

```text
0.1
```

All five tasks were created before the first `await`, so their sleeps overlap; awaiting them in a loop afterwards just collects results.

**Q3**

```text
['str', 'KeyError', 'str']
```

With `return_exceptions=True`, the failure is returned as a value in the result list (a `KeyError` object); the successes are the strings `'g'`.

**Q4**

```text
timeout
```

The 0.05 s timeout cancels the `sleep(1)` and raises `TimeoutError` at the end of the block, so `finished` is never printed.

**Q5**

```text
cleanup
cancelled True
```

The task starts at `sleep(0)`, reaches its `await asyncio.sleep(5)`, then `cancel()` throws `CancelledError` into it. The `finally` prints `cleanup`, the error propagates, and the task is marked cancelled.

**Q6**

The event loop only keeps a weak reference to tasks, so an unreferenced task can be garbage-collected before it finishes (the email may never be sent), and if it fails, nobody sees the error ("Task exception was never retrieved"). Fix: keep a reference (a module-level set with `add_done_callback(discard)`), use a `TaskGroup`, or hand the work to a proper background queue/worker, and handle/log its exceptions.

**Q7**

When you need reliable cleanup and error handling. (1) If one task fails, `TaskGroup` cancels the siblings and waits for them, while `gather` raises but leaves the others running. (2) `TaskGroup` collects *all* errors in an `ExceptionGroup`, `gather` raises only the first. It also lets you add tasks dynamically and never leaves orphan tasks. (Requires Python 3.11+.)

**Q8**

Since Python 3.8 `CancelledError` inherits from `BaseException`, so `except Exception` does not catch it, which is good. But catching it (via `except CancelledError`, `except BaseException`, or bare `except:`) and not re-raising it makes the task ignore the cancellation: it keeps running or returns normally, so timeouts, `TaskGroup` shutdown and Ctrl+C handling stop working. Catch it only to clean up, then `raise`.

**Q9**

`wait_for` cancels the awaited task when the time is up, so the work genuinely stops and cleans up. `future.result(timeout=1)` just stops the *caller* from waiting; the thread/process keeps running the task to completion, because threads cannot be interrupted.

</details>

**Next: Lesson 94 — The event loop. What it is, how it schedules work, how to run blocking code safely, and the async synchronisation tools.**

---

# Lesson 94 — The Event Loop

Every `asyncio` program is a single event loop running tasks. In Lesson 92 you built a toy loop; in this lesson we look at the real one: how to get hold of it, how it schedules callbacks, what happens when you block it, how to run blocking and CPU-bound code *without* blocking it, and the tools (locks, queues, semaphores) for coordinating tasks.

---

## 1. Getting the loop

```python
import asyncio

async def main():
    loop = asyncio.get_running_loop()
    print(type(loop).__name__, loop.is_running())
    print(asyncio.current_task().get_name())

asyncio.run(main())

try:
    asyncio.get_running_loop()
except RuntimeError as e:
    print("outside a loop:", e)
```

```text
_UnixSelectorEventLoop True
Task-1
outside a loop: no running event loop
```

- On **Linux and macOS**, the loop class is a *selector* loop (the name shown is Linux's `_UnixSelectorEventLoop`).
- On **Windows**, the default is the `ProactorEventLoop`, built on I/O completion ports (IOCP). It supports subprocesses and pipes, and is the default since Python 3.8. You will normally never need to care.
- **`get_running_loop()`** returns the loop that is running *right now* and raises `RuntimeError` if there isn't one. Prefer it inside async code.
- `asyncio.get_event_loop()` is the older call, with confusing behaviour that has changed across versions (it may create a loop implicitly, warn, or raise `RuntimeError: There is no current event loop`). For new code, do not use it: use `asyncio.run(...)` at the top and `get_running_loop()` inside.
- `asyncio.run(main())` is the standard entry point: it creates a new loop, runs `main()`, **cancels any leftover tasks**, shuts down async generators, closes the loop.

The manual way, which you will see in older code and in some frameworks:

```python
import asyncio

loop = asyncio.new_event_loop()
print(loop.run_until_complete(asyncio.sleep(0.01, "done")))
loop.close()
print(loop.is_closed())
```

```text
done
True
```

---

## 2. What the loop does on each turn

```text
        ┌────────────────────────────────────────────────────────────────┐
        │                         ONE LOOP ITERATION                     │
        │                                                                │
        │ 1. Which timers are due? ──► move their callbacks to READY     │
        │ 2. Ask the OS (select/epoll/kqueue/IOCP): any sockets ready?   │
        │      (wait for up to the next timer's deadline if nothing)     │
        │      ──► move the matching callbacks to READY                  │
        │ 3. Run everything in READY, one after another, to completion   │
        │      (a task step = resume coroutine until its next suspend)   │
        └───────────────────────────────┬────────────────────────────────┘
                                        └───────────► repeat
```

Three consequences:

1. **Everything runs one at a time, to the next suspension.** There is never a moment when two tasks execute Python code simultaneously.
2. **Step 3 cannot be interrupted.** If a callback or a coroutine step takes 5 seconds without awaiting, nothing else happens for 5 seconds (section 5).
3. When nothing is ready, the loop **sleeps inside the OS call**, using no CPU, until a socket becomes ready or the next timer is due. This is how it can wait on thousands of connections at once.

---

## 3. Scheduling plain callbacks

Under every coroutine are plain callbacks. You rarely need them, but they show the machinery:

```python
import asyncio

async def main():
    loop = asyncio.get_running_loop()
    order = []
    loop.call_soon(order.append, "soon1")             # next loop iteration
    loop.call_later(0.05, order.append, "later")      # after 0.05 s
    loop.call_soon(order.append, "soon2")
    order.append("sync-after-scheduling")
    await asyncio.sleep(0.1)
    print(order)

asyncio.run(main())
```

```text
['sync-after-scheduling', 'soon1', 'soon2', 'later']
```

`sync-after-scheduling` comes first because the current code (`main`) keeps running until it awaits; scheduled callbacks run on later turns. `call_soon` callbacks run in the order scheduled; `call_later` waits for its delay.

A `Future` is the low-level "result placeholder" that `Task` builds on:

```python
import asyncio

async def main():
    loop = asyncio.get_running_loop()
    fut = loop.create_future()
    loop.call_later(0.02, fut.set_result, 42)         # someone will fill it in later
    print(await fut, fut.done())

asyncio.run(main())
```

```text
42 True
```

You will rarely create futures yourself (use tasks), but libraries use them to connect callback-style code to `await`.

---

## 4. Blocking the loop: the number one performance bug

We saw in Lesson 90 that `time.sleep` inside a coroutine freezes everything. Here is how it looks from another task's point of view. A `ticker` should tick every 0.1 s; meanwhile another task does a half-second job:

```python
import asyncio, time

async def ticker(log, t0):
    for _ in range(3):
        log.append(round(time.perf_counter() - t0, 1))
        await asyncio.sleep(0.1)

async def blocking_job():
    await asyncio.sleep(0.05)
    time.sleep(0.5)                          # ❌ blocks the whole loop

async def threaded_job():
    await asyncio.sleep(0.05)
    await asyncio.to_thread(time.sleep, 0.5) # ✅ runs in a worker thread

async def run(job):
    t0 = time.perf_counter()
    log = []
    await asyncio.gather(ticker(log, t0), job())
    return log

print("time.sleep :", asyncio.run(run(blocking_job)))
print("to_thread  :", asyncio.run(run(threaded_job)))
```

```text
time.sleep : [0.0, 0.6, 0.7]
to_thread  : [0.0, 0.1, 0.2]
```

With `time.sleep`, the ticker's second tick arrived at 0.6 s instead of 0.1 s: the loop was frozen for half a second. A web server in that state cannot answer **any** request, not just the one doing the slow work. With `to_thread`, the ticks stayed on schedule.

**How to spot it:** anything slow that is not an `await` on something async, such as `time.sleep`, `requests.get`, a sync DB driver, big JSON parsing, `open().read()` on large files, a heavy loop. In production, the symptom is "latency spikes for everybody".

---

## 5. Running blocking code safely: `to_thread` and `run_in_executor`

| Tool | Runs it in | Use for |
|------|-----------|---------|
| `await asyncio.to_thread(fn, *args)` | a worker thread (Python 3.9+) | blocking **I/O** (a sync library, a file read, `time.sleep`) |
| `await loop.run_in_executor(None, fn, *args)` | the loop's default thread pool | the same, the older spelling |
| `await loop.run_in_executor(process_pool, fn, *args)` | a **process** pool | **CPU-bound** work (Lesson 85/86) |

```python
import asyncio, threading, time

def blocking(n):
    time.sleep(0.1)                                       # a blocking call
    return n * 2, threading.current_thread().name != "MainThread"

async def main():
    loop = asyncio.get_running_loop()
    print(await loop.run_in_executor(None, blocking, 4))
    print(await asyncio.to_thread(blocking, 5))
    t0 = time.perf_counter()
    r = await asyncio.gather(*(asyncio.to_thread(blocking, i) for i in range(5)))
    print(len(r), f"{time.perf_counter() - t0:.1f}s")

asyncio.run(main())
```

```text
(8, True)
(10, True)
5 0.1s
```

The function ran **off** the main thread (`True`), and five 0.1 s blocking calls overlapped (0.1 s total). `to_thread` is the bridge from "async world" to "blocking library". (Remember Lesson 85: this works because sleeping and I/O release the GIL.)

For **CPU-bound** work the thread would not help (GIL), so use a process pool:

```python
import asyncio, time
from concurrent.futures import ProcessPoolExecutor

def cpu(n):
    s = 0
    for i in range(n):
        s += i * i
    return s

async def main():
    loop = asyncio.get_running_loop()
    with ProcessPoolExecutor(2) as pool:
        t0 = time.perf_counter()
        r = await asyncio.gather(*(loop.run_in_executor(pool, cpu, 1_000_000) for _ in range(4)))
        print(len(r), "results in", round(time.perf_counter() - t0, 1), "s")

if __name__ == "__main__":                 # mandatory for processes (Lesson 88)
    asyncio.run(main())
```

```text
4 results in 0.1 s
```

While the processes compute, the event loop stays free to serve other tasks. This is the standard recipe for an async service that also has heavy computation (see Capstone 10).

---

## 6. Calling into the loop from other threads

The loop is **not thread-safe**. If a normal thread wants to schedule work on it, use the thread-safe entry points:

```python
import asyncio, threading

async def main():
    loop = asyncio.get_running_loop()
    seen = []

    # 1. callback from another thread
    t = threading.Thread(target=lambda: loop.call_soon_threadsafe(seen.append, "from thread"))
    t.start(); t.join()
    await asyncio.sleep(0.01)
    print(seen)

    # 2. submit a coroutine from another thread and get a concurrent.futures.Future back
    async def double(x):
        return x * 2
    out = []
    def other_thread():
        fut = asyncio.run_coroutine_threadsafe(double(21), loop)
        out.append(fut.result(timeout=2))
    t = threading.Thread(target=other_thread)
    t.start()
    while t.is_alive():
        await asyncio.sleep(0.01)         # keep the loop running so it can serve the coroutine
    t.join()
    print(out)

asyncio.run(main())
```

```text
['from thread']
[42]
```

- `loop.call_soon_threadsafe(fn, *args)` schedules a plain function.
- `asyncio.run_coroutine_threadsafe(coro, loop)` schedules a coroutine and returns a `concurrent.futures.Future` the thread can wait on.

Never call `loop.call_soon`, `create_task` or `Future.set_result` directly from another thread.

---

## 7. Coordination tools: the async versions of Lesson 87

These mirror the `threading` classes but are **async-aware**: waiting suspends the task instead of blocking the thread.

| Thread version | Async version | Waiting uses |
|----------------|---------------|--------------|
| `threading.Lock` | `asyncio.Lock` | `async with lock:` |
| `threading.Semaphore` | `asyncio.Semaphore` | `async with sem:` |
| `threading.Event` | `asyncio.Event` | `await event.wait()` |
| `queue.Queue` | `asyncio.Queue` | `await q.put(x)` / `await q.get()` |
| `threading.Condition` | `asyncio.Condition` | `async with cond:` |
| `threading.Barrier` | `asyncio.Barrier` (3.11+) | `await barrier.wait()` |

⚠️ They are **not thread-safe** and cannot be used from other threads. Do not mix them with `threading` primitives.

### `Semaphore`: limit concurrency (the one you will use most)

```python
import asyncio

async def main():
    sem = asyncio.Semaphore(2)
    active = peak = 0

    async def worker(i):
        nonlocal active, peak
        async with sem:                     # at most 2 tasks inside at once
            active += 1
            peak = max(peak, active)
            await asyncio.sleep(0.05)
            active -= 1

    await asyncio.gather(*(worker(i) for i in range(6)))
    print("peak concurrency:", peak)

asyncio.run(main())
```

```text
peak concurrency: 2
```

Without it, `gather` over 10,000 items would open 10,000 simultaneous connections. A semaphore is the standard way to be polite to a server (and to avoid running out of file descriptors).

### `Lock`: needed only when an `await` sits inside a read-modify-write

Asyncio's switches happen **only at `await`**, so plain code between awaits is safe from races:

```python
import asyncio

async def main():
    n = 0
    async def inc_unsafe():
        nonlocal n
        v = n
        await asyncio.sleep(0)               # a switch point between read and write!
        n = v + 1

    await asyncio.gather(*(inc_unsafe() for _ in range(10)))
    print("no lock:", n)

    n = 0
    lock = asyncio.Lock()
    async def inc_safe():
        nonlocal n
        async with lock:
            v = n
            await asyncio.sleep(0)
            n = v + 1

    await asyncio.gather(*(inc_safe() for _ in range(10)))
    print("with lock:", n)

asyncio.run(main())
```

```text
no lock: 1
with lock: 10
```

Ten increments produced `1`: every task read `0`, yielded, then wrote `1`. The same lost update as threads, only deterministic. **An `await` between reading shared state and writing it back is a race.** If there is no `await` in between, no lock is needed, which is a real simplification over threads.

### `Event`

```python
import asyncio

async def main():
    ev = asyncio.Event()

    async def waiter():
        await ev.wait()
        return "released"

    w = asyncio.create_task(waiter())
    await asyncio.sleep(0.01)
    ev.set()                                 # wake all waiters
    print(await w)

asyncio.run(main())
```

```text
released
```

### `Queue`: producer/consumer without threads

```python
import asyncio

async def main():
    q = asyncio.Queue(maxsize=2)             # back-pressure: put() waits when full
    results = []

    async def producer():
        for i in range(5):
            await q.put(i)
        for _ in range(2):
            await q.put(None)                # one sentinel per consumer

    async def consumer(name):
        while (item := await q.get()) is not None:
            await asyncio.sleep(0.01)        # pretend work
            results.append(item)
            q.task_done()
        q.task_done()

    await asyncio.gather(producer(), consumer("c1"), consumer("c2"))
    print(sorted(results))

asyncio.run(main())
```

```text
[0, 1, 2, 3, 4]
```

This has the same shape as Lesson 87's threaded pipeline, except `put`/`get` are awaited and there is not a single lock. (The consumers run in an unpredictable order, hence `sorted`.) Python 3.13 added `Queue.shutdown()` (and `asyncio.QueueShutDown`) as a cleaner alternative to sentinels; sentinels work in every version.

```python
import asyncio

q = asyncio.Queue()
try:
    q.get_nowait()
except asyncio.QueueEmpty:
    print("QueueEmpty")
```

```text
QueueEmpty
```

---

## 8. Debug mode

Asyncio can warn you about slow callbacks, never-awaited coroutines and wrong-thread calls:

```text
python -X dev your_script.py            ← Python development mode (includes asyncio debug)
```

or in code, `asyncio.run(main(), debug=True)`. When a callback or task step runs longer than 100 ms, debug mode logs a "Executing ... took X seconds" message pointing at the culprit. Use it while developing: it is the quickest way to find an accidental blocking call.

On Windows CMD you can also enable it for a whole session with an environment variable:

```bat
set PYTHONASYNCIODEBUG=1
python your_script.py
```

---

## 9. Other loops (just so you have heard of them)

- **`uvloop`**: a third-party drop-in replacement loop based on libuv; often notably faster for network-heavy servers; works on Linux/macOS (not Windows). Frameworks and servers such as `uvicorn` can use it automatically when installed (check their docs).
- GUI toolkits and notebooks run their own loops; `asyncio` can integrate with them, which is why `asyncio.run` fails in Jupyter (a loop is already running).

You do not need either for this phase.

---

## ✅ Takeaways

- The **event loop** repeatedly: runs due timers, asks the OS which sockets are ready, then runs all ready callbacks/task steps, each to its next `await`.
- Inside async code use `asyncio.get_running_loop()`; start everything with `asyncio.run(main())`. Avoid `get_event_loop()` in new code.
- A step that does not `await` **blocks every task**. Typical culprits: `time.sleep`, `requests`, sync DB drivers, heavy loops, big file reads.
- Push blocking I/O to threads with `await asyncio.to_thread(...)` (or `run_in_executor(None, ...)`); push CPU work to a `ProcessPoolExecutor` via `run_in_executor(pool, ...)`.
- From other threads use `loop.call_soon_threadsafe` and `asyncio.run_coroutine_threadsafe`; the loop and the async primitives are not thread-safe.
- `asyncio.Semaphore` limits concurrency; `Lock` is needed only when an `await` sits between reading and writing shared state; `Event` and `Queue` coordinate tasks.
- Use debug mode (`-X dev`, `debug=True`, `PYTHONASYNCIODEBUG=1`) to find slow callbacks.

---

## 🎯 Checkpoint 94

**Q1**

```python
import asyncio

async def main():
    loop = asyncio.get_running_loop()
    out = []
    loop.call_soon(out.append, 1)
    out.append(0)
    await asyncio.sleep(0)
    out.append(2)
    print(out)

asyncio.run(main())
```

**Q2**

```python
import asyncio

n = 0

async def inc():
    global n
    v = n
    await asyncio.sleep(0)
    n = v + 1

async def main():
    await asyncio.gather(inc(), inc(), inc())
    print(n)

asyncio.run(main())
```

**Q3**

```python
import asyncio

async def main():
    sem = asyncio.Semaphore(3)
    print(sem.locked())
    async with sem:
        pass
    print(sem.locked())

asyncio.run(main())
```

**Q4 — explain in words:** Your async web service is fast, except that whenever one endpoint calls `requests.get(...)`, *every* endpoint becomes slow for a moment. Why, and what are two ways to fix it?

**Q5 — explain in words:** When do you need an `asyncio.Lock`, and why is it needed less often than a `threading.Lock`?

**Q6 — explain in words:** You must hash 50 large files from inside an async program. Which tool do you use, and why not `to_thread`?

**Q7 — explain in words:** Why does `asyncio.run()` fail in a Jupyter notebook cell, and what do you do instead?

**Q8 — explain in words:** A background thread (not async) finishes some work and must hand the result to the async part of the program. Which calls are safe?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[0, 1, 2]
```

`out.append(0)` runs immediately (the current code is still running); the `call_soon` callback runs when `main` yields at `await asyncio.sleep(0)`; then `main` resumes and appends 2.

**Q2**

```text
1
```

All three read `n = 0` before any writes (the `await` switches between tasks), then each writes `1`. Two updates are lost. With an `asyncio.Lock` around the read-modify-write the answer would be 3.

**Q3**

```text
False
False
```

A semaphore with 3 permits is "locked" only when no permits are left. Initially and after release there are permits available.

**Q4**

`requests.get` is a blocking call. While it runs, the single event loop thread is stuck inside it, so no other task or request handler can run until it returns. Fix: (1) use an async HTTP client and `await` it; (2) keep `requests` but run it in a worker thread with `await asyncio.to_thread(requests.get, ...)` (or `run_in_executor`).

**Q5**

You need an `asyncio.Lock` when a read-modify-write on shared state contains an `await` (a switch point) between the read and the write, or when a multi-step operation spanning awaits must not be interleaved. It is needed less often because tasks switch only at `await`; code between awaits cannot be interrupted, so simple updates are naturally atomic, unlike threads, which can be switched between any two bytecodes.

**Q6**

Hashing large files in a Python loop is CPU-bound, so use a process pool: `await loop.run_in_executor(process_pool, hash_file, path)` (with a `__main__` guard). `to_thread` would run it in a thread, but the GIL means threads would not run the Python computation in parallel (though it keeps the event loop responsive). Note: `hashlib` itself releases the GIL for large buffers, so threads can help there, but the general rule for pure-Python CPU work is processes.

**Q7**

Jupyter already runs an event loop in the notebook's kernel, and `asyncio.run` refuses to start a second loop inside a running one (`RuntimeError: asyncio.run() cannot be called from a running event loop`). In a notebook, write `await main()` directly in a cell (IPython supports top-level `await`).

**Q8**

Use `loop.call_soon_threadsafe(...)` (to run a plain callback, for example `fut.set_result`) or `asyncio.run_coroutine_threadsafe(coro, loop)` (to run a coroutine and get a `concurrent.futures.Future`). Calling `create_task`, `call_soon`, or `queue.put_nowait` directly from the other thread is not safe.

</details>

**Next: Lesson 95 — Async generators. `async for` and `yield` inside `async def`: streaming results as they arrive.**

---

# Lesson 95 — Async Generators

You know generators (Phase 3, Lessons 46–49): a function with `yield` that produces values **one at a time, on demand**. But what if producing each value requires *waiting*: the next page of an API, the next chunk of a download, the next token from a language model? A normal generator cannot `await`. An **async generator** can.

```text
 generator            def f():        ... yield x ...        consumed by   for x in f():
 async generator      async def f():  ... await ...; yield x  consumed by   async for x in f():
```

---

## 1. The smallest async generator

```python
import asyncio

async def countdown(n):
    for i in range(n, 0, -1):
        await asyncio.sleep(0.01)       # an await: producing each value takes "time"
        yield i                         # and a yield: hand one value to the consumer

async def main():
    async for x in countdown(3):
        print(x)

asyncio.run(main())
```

```text
3
2
1
```

An `async def` containing `yield` is an **async generator function**. Calling it does not run it; it returns an **async generator object**, which you drive with `async for` (only legal inside an `async def`).

```python
import asyncio

async def agen(n):
    for i in range(n):
        await asyncio.sleep(0.01)
        yield i

g = agen(2)
print(type(g).__name__)
print(hasattr(g, "__aiter__"), hasattr(g, "__anext__"))
```

```text
async_generator
True True
```

(Python creates the generator object lazily, so building it outside a loop is fine.) The two methods are the **async iterator protocol**: `__aiter__` returns the iterator itself; `__anext__` returns an *awaitable* that produces the next value or raises `StopAsyncIteration` when the stream ends. `async for` is the loop that calls them for you.

---

## 2. Async comprehensions

```python
import asyncio

async def agen(n):
    for i in range(n):
        await asyncio.sleep(0.01)
        yield i

async def main():
    print([x async for x in agen(3)])
    print([x async for x in agen(5) if x % 2 == 0])
    print({x: x * x async for x in agen(3)})

asyncio.run(main())
```

```text
[0, 1, 2]
[0, 2, 4]
{0: 0, 1: 1, 2: 4}
```

`async for` works in list, set, dict and generator-expression forms (again, only inside `async def`). Like `await` in a comprehension (Lesson 91), it consumes the stream **one item at a time**, sequentially.

---

## 3. A realistic example: paginated API

Many APIs return data in pages. An async generator hides the paging: the caller sees one flat stream of items and **pages are fetched only as needed**.

```python
import asyncio

calls = []

async def fetch_page(page):
    calls.append(page)
    await asyncio.sleep(0.02)                          # pretend: a network call
    data = {1: ["a", "b"], 2: ["c", "d"], 3: ["e"]}
    return data.get(page, [])

async def iter_items():
    page = 1
    while True:
        items = await fetch_page(page)
        if not items:
            return                                     # end of the stream
        for item in items:
            yield item
        page += 1

async def main():
    async for item in iter_items():
        print(item, end=" ")
        if item == "c":
            break                                      # stop early
    print()
    print("pages fetched:", calls)

asyncio.run(main())
```

```text
a b c 
pages fetched: [1, 2]
```

We stopped at item `c`, which lives on page 2, so **page 3 was never requested**. That laziness is the point: the consumer decides how much work gets done. (Compare with a function that returns a list: it would have downloaded everything first.)

Notice also that a bare `return` (no value) ends an async generator. **`return value` is a SyntaxError** inside one:

```python
try:
    compile("async def g():\n    yield 1\n    return 5\n", "<t>", "exec")
except SyntaxError as e:
    print(e.msg)
```

```text
'return' with value in async generator
```

---

## 4. Streaming tokens: the pattern behind LLM responses

When you call a language model with streaming enabled, you receive the answer in small pieces as it is generated. Many client libraries expose this as an **async iterator**; check the documentation of the one you use. The shape is always the same:

```python
import asyncio, time

async def stream_tokens(text):
    for token in text.split():
        await asyncio.sleep(0.05)               # the model "thinks" between tokens
        yield token + " "

async def main():
    t0 = time.perf_counter()
    first = None
    out = []
    async for tok in stream_tokens("Async generators make streaming simple"):
        if first is None:
            first = time.perf_counter() - t0
        out.append(tok)
        if tok.strip() == "streaming":          # stop early, e.g. a stop word or user abort
            break
    print("".join(out))
    print("first token after", round(first, 2), "s")

asyncio.run(main())
```

```text
Async generators make streaming 
first token after 0.05 s
```

Two advantages for an interactive app: the user sees the **first token almost immediately** (instead of waiting for the whole answer), and `break` lets you stop consuming (and, in real libraries, close the connection) the moment you have what you need. We will use this idea again in the capstone.

---

## 5. Pipelines: generators that consume generators

Async generators compose, just like normal ones:

```python
import asyncio

async def numbers(n):
    for i in range(n):
        await asyncio.sleep(0.01)
        yield i

async def evens(source):
    async for x in source:                      # consume another async generator
        if x % 2 == 0:
            yield x

async def squared(source):
    async for x in source:
        yield x * x

async def main():
    print([x async for x in squared(evens(numbers(8)))])

asyncio.run(main())
```

```text
[0, 4, 16, 36]
```

```text
 numbers() ──► evens() ──► squared() ──► consumer
   each value flows through the whole chain, one at a time, lazily
```

---

## 6. The protocol by hand: `__anext__`, `anext`, `aiter`

```python
import asyncio

async def agen(n):
    for i in range(n):
        await asyncio.sleep(0.01)
        yield i

async def main():
    g = agen(2)
    print(await g.__anext__())
    print(await g.__anext__())
    try:
        await g.__anext__()
    except StopAsyncIteration:
        print("StopAsyncIteration: stream finished")

    # the builtins aiter() / anext() (Python 3.10+)
    it = aiter(agen(3))
    print(await anext(it), await anext(it))
    print(await anext(aiter(agen(0)), "default"))    # default instead of StopAsyncIteration

asyncio.run(main())
```

```text
0
1
StopAsyncIteration: stream finished
0 1
default
```

`anext(it, default)` returns the default when the stream is exhausted, instead of raising. A convenient way to "peek at the first item".

---

## 7. Two-way streams: `asend`, `athrow`, `aclose`

Just as normal generators have `send`, `throw`, `close`, async generators have awaitable versions:

```python
import asyncio

async def echo():
    got = yield "ready"
    while True:
        got = yield f"echo {got}"

async def main():
    e = echo()
    print(await e.asend(None))         # start it, like next()
    print(await e.asend("hi"))         # send a value in, get the next yielded value out
    await e.aclose()                   # raise GeneratorExit at the yield: finally blocks run

asyncio.run(main())
```

```text
ready
echo hi
```

`asend` is rarely needed in practice. `aclose` matters a lot, as the next section shows.

---

## 8. ⚠️ Cleanup: `break` does not close the generator immediately

A normal generator is closed deterministically by CPython's reference counting. An *async* generator needs the **event loop** to run its `finally` blocks (they may `await`). So after an early `break`, cleanup is deferred:

```python
import asyncio

async def agen():
    try:
        for i in range(10):
            yield i
    finally:
        print("agen cleanup")

async def main():
    async for x in agen():
        if x == 1:
            break
    print("after break")
    await asyncio.sleep(0)
    print("after sleep(0)")

asyncio.run(main())
```

```text
after break
after sleep(0)
agen cleanup
```

The cleanup ran **after** the loop was over, at some later turn of the event loop (the exact moment is not guaranteed). If the generator holds a connection or a file, it stays open that much longer. When you need deterministic cleanup, use `contextlib.aclosing`:

```python
import asyncio
from contextlib import aclosing

async def agen():
    try:
        for i in range(10):
            yield i
    finally:
        print("agen closed")

async def main():
    async with aclosing(agen()) as g:
        async for x in g:
            if x == 2:
                break
    print("after block")

asyncio.run(main())
```

```text
agen closed
after block
```

`aclosing` calls `await g.aclose()` when the block exits, so the cleanup happens **before** the next statement. Use it whenever an async generator owns a resource and you might not exhaust it.

---

## 9. The mistakes to expect

```python
import asyncio

async def agen(n):
    for i in range(n):
        yield i

async def main():
    try:
        for x in agen(2):                       # ❌ plain for over an async generator
            pass
    except TypeError as ex:
        print("TypeError:", ex)
    try:
        async for x in [1, 2]:                  # ❌ async for over a plain list
            pass
    except TypeError as ex:
        print("TypeError:", ex)
    try:
        await agen(2)                           # ❌ an async generator is not awaitable
    except TypeError as ex:
        print("TypeError:", ex)

asyncio.run(main())
```

```text
TypeError: 'async_generator' object is not iterable
TypeError: 'async for' requires an object with __aiter__ method, got list
TypeError: object async_generator can't be used in 'await' expression
```

| You wrote | Problem | Fix |
|-----------|---------|-----|
| `for x in agen()` | needs the async protocol | `async for x in agen()` |
| `async for x in my_list` | a list has no `__aiter__` | `for x in my_list` |
| `await agen()` | a generator is a stream, not a single result | iterate it, or `anext(...)` for one item |
| `return value` inside | not allowed | `yield` the value, then bare `return` |
| `yield` inside `async with` / `try` across tasks | works, but cleanup is deferred (section 8) | `aclosing` |

---

## 10. Types

```python
from collections.abc import AsyncIterator, AsyncGenerator

async def numbers(n: int) -> AsyncIterator[int]:           # most common annotation
    for i in range(n):
        yield i

async def echo() -> AsyncGenerator[str, str]:              # yields str, accepts str via asend
    got = yield "ready"
    while True:
        got = yield f"echo {got}"
```

`AsyncIterator[T]` is enough unless you use `asend`.

---

## 11. When to choose an async generator

| You have… | Use |
|-----------|-----|
| a stream of items where each one needs `await` (pages, rows from a DB cursor, messages from a WebSocket, tokens from a model) | async generator + `async for` |
| a one-shot result | a plain `async def` returning a value |
| independent items you want fetched **concurrently** | tasks / `gather` / `TaskGroup` (an async generator yields sequentially) |
| producers and consumers running at different speeds | an `asyncio.Queue` (Lesson 94) |

---

## ✅ Takeaways

- An `async def` with `yield` is an **async generator**: produce values lazily when each one needs `await`.
- Consume with `async for` (or async comprehensions), which are only legal in `async def`. A normal `for` on an async generator is a `TypeError`, and vice versa.
- The protocol is `__aiter__` / `__anext__` (awaitable), ending with `StopAsyncIteration`; builtins `aiter()` and `anext(it, default)` exist from Python 3.10.
- Laziness means early `break` avoids unneeded work (the page-3 example).
- `asend`, `athrow`, `aclose` are the async equivalents of `send`, `throw`, `close`. `return value` is not allowed.
- Cleanup after `break` is deferred to the event loop; use `contextlib.aclosing(...)` for deterministic cleanup.
- Async generators compose into pipelines. Streaming tokens from a model is the same pattern.
- They produce items **sequentially**; use tasks for concurrency.

---

## 🎯 Checkpoint 95

**Q1**

```python
import asyncio

async def gen():
    yield 1
    yield 2

async def main():
    print([x async for x in gen()])
    print(type(gen()).__name__)

asyncio.run(main())
```

**Q2**

```python
import asyncio

async def gen():
    for i in range(5):
        print("producing", i)
        yield i

async def main():
    async for x in gen():
        if x == 1:
            break

asyncio.run(main())
```

How many `producing` lines are printed?

**Q3**

```python
import asyncio

async def gen():
    yield "a"

async def main():
    it = aiter(gen())
    print(await anext(it))
    print(await anext(it, "done"))

asyncio.run(main())
```

**Q4**

```python
async def f():
    for i in range(3):
        yield i

def g():
    for x in f():
        print(x)

g()
```

What happens?

**Q5 — explain in words:** Why can't a normal generator be used to stream pages from an API where each page needs an HTTP request?

**Q6 — explain in words:** When you `break` out of an `async for` over a generator that holds an open connection, why might the connection stay open longer than you expect, and what is the fix?

**Q7 — explain in words:** You need to download 20 pages from an API, in parallel, and process them as they arrive. Is an async generator the right tool? What would you use?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[1, 2]
async_generator
```

**Q2**

```text
producing 0
producing 1
```

Two lines. The generator is lazy: it produced 0 and 1, the loop broke at 1, and values 2–4 were never produced.

**Q3**

```text
a
done
```

The first `anext` returns `"a"`; the second finds the stream exhausted and returns the default `"done"` instead of raising `StopAsyncIteration`.

**Q4**

`TypeError: 'async_generator' object is not iterable`. A plain `for` calls `__iter__`, which async generators do not have (and `g` is not even `async`, so it could not `async for`). Make `g` an `async def` and use `async for`.

**Q5**

Fetching a page requires `await`ing the network, but a normal generator function cannot contain `await` (it is not a coroutine) and its consumer, a plain `for` loop, cannot wait. An async generator can `await` between yields, and `async for` lets the event loop run other tasks during those waits.

**Q6**

An async generator's `finally`/cleanup code may itself need `await`, so Python cannot run it synchronously at the `break`; the event loop schedules `aclose()` for some later turn (or when the generator is garbage collected). The connection stays open until then. Fix: wrap the generator in `contextlib.aclosing(...)` with `async with`, so `aclose()` is awaited as soon as the block ends.

**Q7**

Not directly: an async generator produces items sequentially, one page after another. For parallel downloads create tasks (for example with `asyncio.TaskGroup`, limited by a `Semaphore`) and process results as they arrive with `asyncio.as_completed` or via an `asyncio.Queue`. You could still *expose* the results as an async generator (draining a queue) if the consumer prefers `async for`.

</details>

**Next: Lesson 96 — Async context managers. `async with` for connections, sessions and transactions whose setup and cleanup need `await`.**

---

# Lesson 96 — Async Context Managers

You know the `with` statement (Phase 3, Lessons 50–52): guaranteed cleanup, even when an error happens. But opening a database connection, starting an HTTP session or committing a transaction often needs **network round-trips**, which means `await`. A normal `__enter__`/`__exit__` cannot await. The async equivalent is `async with`.

```text
 with open(f) as h:               __enter__  / __exit__            (synchronous)
 async with connect() as conn:    __aenter__ / __aexit__           (both can `await`)
```

---

## 1. The protocol: `__aenter__` and `__aexit__`

```python
import asyncio

class Conn:
    async def __aenter__(self):
        print("open")
        await asyncio.sleep(0.01)           # e.g. connect to the server
        return self                         # this becomes the `as` variable

    async def __aexit__(self, exc_type, exc, tb):
        await asyncio.sleep(0.01)           # e.g. close the connection politely
        print("close", exc_type.__name__ if exc_type else None)
        return False                        # False: do not suppress an exception

async def main():
    async with Conn() as c:
        print("using", type(c).__name__)

    try:
        async with Conn():
            raise KeyError("x")
    except KeyError:
        print("error propagated")

asyncio.run(main())
```

```text
open
using Conn
close None
open
close KeyError
error propagated
```

It is the same contract as `__enter__` / `__exit__` from Phase 3:

| Piece | Meaning |
|-------|---------|
| `async def __aenter__(self)` | runs on entering; its return value is bound by `as`; may `await` |
| `async def __aexit__(self, exc_type, exc, tb)` | **always runs** on leaving, normally or by exception; may `await` |
| the three arguments | `None, None, None` on success; otherwise the exception's type, value, traceback |
| return value of `__aexit__` | truthy = **suppress** the exception; falsy (usually `False`/`None`) = let it propagate |

Return `True` from `__aexit__` only when you deliberately want to swallow errors. In nearly all resource-cleanup managers, return `False`.

---

## 2. `__aexit__` runs even when the task is cancelled

This is why `async with` is the safe way to hold resources: cancellation (Lesson 93) throws `CancelledError` into the body, and your cleanup still runs.

```python
import asyncio

class Conn:
    async def __aenter__(self):
        print("enter")
        return self
    async def __aexit__(self, exc_type, exc, tb):
        print("exit", exc_type.__name__ if exc_type else None)
        return False

async def worker():
    async with Conn():
        await asyncio.sleep(5)

async def main():
    t = asyncio.create_task(worker())
    await asyncio.sleep(0.01)
    t.cancel()
    try:
        await t
    except asyncio.CancelledError:
        print("cancelled out")

asyncio.run(main())
```

```text
enter
exit CancelledError
cancelled out
```

Notice `__aexit__` received the `CancelledError`. Keep cleanup code short and robust: if cleanup itself awaits something slow, a second cancellation can interrupt it.

---

## 3. The easy way: `@asynccontextmanager`

Writing a class is verbose. `contextlib.asynccontextmanager` lets you write an **async generator** with exactly one `yield`, the async twin of `@contextmanager` from Phase 3:

```python
import asyncio, time
from contextlib import asynccontextmanager

@asynccontextmanager
async def timer(label):
    t0 = time.perf_counter()
    try:
        yield                                   # the body of the `async with` runs here
    finally:                                    # always runs, even on error or cancellation
        print(label, "took", round(time.perf_counter() - t0, 1), "s")

async def main():
    async with timer("block"):
        await asyncio.sleep(0.1)

asyncio.run(main())
```

```text
block took 0.1 s
```

The structure:

```text
 @asynccontextmanager
 async def name(...):
     <setup — may await>
     try:
         yield value         ← becomes `as value`; the with-body runs now
     finally:
         <cleanup — may await>   ← runs on exit, success or failure
```

⚠️ **Always wrap the `yield` in `try/finally`.** Without it, an exception in the body is thrown in at the `yield` and skips your cleanup.

### Example: a transaction

```python
import asyncio
from contextlib import asynccontextmanager

log = []

@asynccontextmanager
async def transaction(name):
    log.append(f"{name}: BEGIN")
    await asyncio.sleep(0)
    try:
        yield
    except Exception:
        log.append(f"{name}: ROLLBACK")
        raise                                  # re-raise: the caller must still see the error
    else:
        log.append(f"{name}: COMMIT")

async def main():
    async with transaction("t1"):
        log.append("t1: work")
    try:
        async with transaction("t2"):
            log.append("t2: work")
            raise ValueError("constraint violated")
    except ValueError:
        pass
    print("\n".join(log))

asyncio.run(main())
```

```text
t1: BEGIN
t1: work
t1: COMMIT
t2: BEGIN
t2: work
t2: ROLLBACK
```

Commit on success, roll back on error, and re-raise so the caller still knows. This is precisely how database libraries implement transactions.

---

## 4. Several managers at once

```python
import asyncio
from contextlib import asynccontextmanager

@asynccontextmanager
async def res(name):
    print("open", name)
    try:
        yield name
    finally:
        print("close", name)

async def main():
    async with res("a") as a, res("b") as b:
        print("using", a, b)
    async with (
        res("c") as c,
        res("d") as d,
    ):                                          # parenthesised form, Python 3.10+
        print("using", c, d)

asyncio.run(main())
```

```text
open a
open b
using a b
close b
close a
open c
open d
using c d
close d
close c
```

Managers are entered left to right and exited in the **reverse** order, like a stack of boxes.

---

## 5. `AsyncExitStack`: a dynamic number of managers

When you do not know in advance how many resources you will open (for example one connection per configured SAP system), use `AsyncExitStack`:

```python
import asyncio
from contextlib import asynccontextmanager, AsyncExitStack

@asynccontextmanager
async def res(name):
    print("open", name)
    try:
        yield name
    finally:
        print("close", name)

async def main():
    systems = ["DEV", "QAS", "PRD"]
    async with AsyncExitStack() as stack:
        conns = [await stack.enter_async_context(res(s)) for s in systems]
        stack.callback(print, "plain callback at exit")        # a sync function
        print("working with", conns)

asyncio.run(main())
```

```text
open DEV
open QAS
open PRD
working with ['DEV', 'QAS', 'PRD']
plain callback at exit
close PRD
close QAS
close DEV
```

Everything registered on the stack is cleaned up in reverse order when the block ends, **even if opening the third resource fails**: the first two are still closed. (`stack.push_async_callback(fn)` registers an async cleanup function.)

---

## 6. You have already been using async context managers

| Code | What it is |
|------|-----------|
| `async with asyncio.TaskGroup() as tg:` | waits for all tasks on exit; cancels siblings on error (Lesson 93) |
| `async with asyncio.timeout(1):` | cancels the block if it takes too long (Lesson 93) |
| `async with asyncio.Lock():` / `Semaphore` | acquire on entry, release on exit (Lesson 94) |
| `async with contextlib.aclosing(agen):` | closes an async generator (Lesson 95) |
| `async with client.session() as s:` | typical in async HTTP/database libraries (check each library's docs) |

---

## 7. ⚠️ Using the wrong statement

```python
import asyncio

class Conn:
    async def __aenter__(self):
        return self
    async def __aexit__(self, *exc):
        return False

try:
    with Conn():                      # ❌ plain `with` on an async-only manager
        pass
except Exception as e:
    print(type(e).__name__, e)
```

```text
TypeError 'Conn' object does not support the context manager protocol
```

The reverse mistake, `async with open("f.txt")`, fails the same way with an error about `__aenter__`. Match the statement to the protocol: `with` ↔ `__enter__`/`__exit__`, `async with` ↔ `__aenter__`/`__aexit__`.

Also remember that `async with` can only appear inside an `async def`.

---

## ✅ Takeaways

- `async with` is `with` for resources whose setup or cleanup must `await`: connections, sessions, transactions, locks.
- The protocol is `async def __aenter__` and `async def __aexit__(exc_type, exc, tb)`; `__aexit__` always runs, including on exceptions and cancellation. Return falsy to let errors propagate.
- `@asynccontextmanager` turns an async generator with one `yield` into a manager; **wrap the `yield` in `try/finally`**.
- Multiple managers: `async with a() as x, b() as y:` (or parenthesised in 3.10+); exit order is the reverse of entry.
- `AsyncExitStack` manages a dynamic number of resources and guarantees cleanup in reverse order.
- `TaskGroup`, `timeout`, `Lock`, `Semaphore` and `aclosing` are all async context managers you already use.
- Plain `with` on an async manager is a `TypeError`; the statement must match the protocol.

---

## 🎯 Checkpoint 96

**Q1**

```python
import asyncio
from contextlib import asynccontextmanager

@asynccontextmanager
async def cm():
    print("setup")
    try:
        yield "value"
    finally:
        print("cleanup")

async def main():
    async with cm() as v:
        print("body", v)
    print("after")

asyncio.run(main())
```

**Q2**

```python
import asyncio

class M:
    async def __aenter__(self):
        return self
    async def __aexit__(self, t, e, tb):
        print("exit", t.__name__)
        return True

async def main():
    async with M():
        raise ValueError("oops")
    print("continued")

asyncio.run(main())
```

**Q3**

```python
import asyncio
from contextlib import asynccontextmanager

@asynccontextmanager
async def r(n):
    print("open", n)
    try:
        yield
    finally:
        print("close", n)

async def main():
    async with r(1), r(2):
        print("body")

asyncio.run(main())
```

**Q4 — explain in words:** Why can't you use a normal `with` statement for an object whose cleanup must call `await conn.close()`?

**Q5 — explain in words:** What is wrong with this manager, and what will happen if the `async with` body raises?

```python
@asynccontextmanager
async def bad():
    print("open")
    yield
    print("close")
```

**Q6 — explain in words:** When would you reach for `AsyncExitStack` instead of nested `async with` statements?

**Q7 — explain in words:** A task is cancelled while inside an `async with` block. Does the manager's `__aexit__` still run? What does it receive?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
setup
body value
cleanup
after
```

**Q2**

```text
exit ValueError
continued
```

`__aexit__` returns `True`, which **suppresses** the `ValueError`, so execution continues after the `async with` block and prints `continued`. (Suppressing errors like this is rarely what you want.)

**Q3**

```text
open 1
open 2
body
close 2
close 1
```

Entered left to right, exited in reverse order.

**Q4**

A plain `with` calls the synchronous `__exit__`, which cannot `await`. The cleanup needs the event loop to wait for the network, so you need `async with` and an `async def __aexit__` (or an `@asynccontextmanager` whose cleanup after the `yield` can `await`).

**Q5**

The `yield` is not inside `try/finally`. If the body raises, the exception is thrown in at the `yield`, which propagates immediately, so `print("close")` is skipped and the resource is never cleaned up. Fix: `try: yield` / `finally: print("close")`.

**Q6**

When the number of resources is not known until run time (loop over configured systems, optional resources, conditional setup), or when you want to register arbitrary cleanup callbacks. Nested `async with` statements can only express a fixed structure written in the source.

**Q7**

Yes. Cancellation throws `CancelledError` into the body at its current `await`, and the `async with` statement unwinds normally, so `__aexit__` runs and receives `CancelledError` as `exc_type`/`exc`. It should clean up and return a falsy value so the cancellation continues.

</details>

**Next: Lesson 97 — Common async mistakes. A field guide to the bugs you will actually hit, with the symptom and the fix for each.**

---

# Lesson 97 — Common Async Mistakes

You now have all the pieces. This lesson is a **field guide**: the mistakes that occur again and again in real async code, each with its symptom, a demonstration, and the fix. Some you have met already; seeing them side by side makes them easier to spot.

---

## Mistake 1 — Forgetting `await`

**Symptom:** `RuntimeWarning: coroutine 'x' was never awaited`; the work silently did not happen; or `TypeError: unsupported operand type(s) for +: 'coroutine' and 'int'`.

```python
import asyncio

async def save(x):
    print("saving", x)

async def main():
    save(1)                  # ❌ creates a coroutine and throws it away
    await save(2)            # ✅

asyncio.run(main())
```

```text
saving 2
```

Python also prints `RuntimeWarning: coroutine 'save' was never awaited` (to stderr). **Fix:** add `await`. Make warnings impossible to miss in development with `python -X dev`.

---

## Mistake 2 — Blocking the event loop

**Symptom:** everything freezes or stutters; total time is the *sum* of the waits; latency spikes for all users.

```python
import asyncio, time

async def good(i):
    await asyncio.sleep(0.1)

async def bad(i):
    time.sleep(0.1)                       # ❌ blocks the loop

async def timed(fn):
    t0 = time.perf_counter()
    await asyncio.gather(*(fn(i) for i in range(5)))
    return round(time.perf_counter() - t0, 1)

print("async sleep:", asyncio.run(timed(good)))
print("time.sleep :", asyncio.run(timed(bad)))
```

```text
async sleep: 0.1
time.sleep : 0.5
```

**Fix:** use `await asyncio.sleep`, an async library, or `await asyncio.to_thread(blocking_fn, ...)` (Lesson 94). Turn on debug mode (`python -X dev`, or `asyncio.run(main(), debug=True)`) to get a log line for any step that blocks for more than 0.1 s:

```python
import asyncio, time

async def slow_step():
    time.sleep(0.2)

asyncio.run(slow_step(), debug=True)
```

```text
Executing <Task finished name='Task-1' coro=<slow_step() done, defined at ...> result=None created at ...> took 0.200 seconds
```

(The text above is shown as the log line the asyncio logger emits to stderr; the file path and timing vary.)

---

## Mistake 3 — `await` in a loop when you wanted concurrency

**Symptom:** it works, but it is no faster than the synchronous version.

```python
import asyncio, time

async def job(i):
    await asyncio.sleep(0.1)
    return i

async def main():
    t0 = time.perf_counter()
    for i in range(3):
        await job(i)                                  # ❌ one at a time
    print("loop of awaits:", round(time.perf_counter() - t0, 1))

    t0 = time.perf_counter()
    await asyncio.gather(*(job(i) for i in range(3)))   # ✅ together
    print("gather:        ", round(time.perf_counter() - t0, 1))

asyncio.run(main())
```

```text
loop of awaits: 0.3
gather:         0.1
```

**Fix:** create the coroutines first and run them with `gather` or a `TaskGroup` (Lesson 93).

---

## Mistake 4 — Fire-and-forget tasks that vanish or fail silently

**Symptom A:** background work sometimes never completes (the task was garbage collected).
**Symptom B:** log line `Task exception was never retrieved` long after the real failure.

```python
import asyncio, gc, logging, sys

logging.basicConfig(level=logging.ERROR, stream=sys.stdout,
                    format="LOG %(name)s: %(message).34s")

async def boom():
    await asyncio.sleep(0.01)
    raise ValueError("lost error")

async def main():
    asyncio.create_task(boom())          # ❌ no reference, nobody awaits it
    await asyncio.sleep(0.05)
    gc.collect()                         # force the cleanup that reports the problem

asyncio.run(main())
```

```text
LOG asyncio: Task exception was never retrieved
```

The error happened, but nobody was told until the task object was destroyed, and in real programs that may be much later. **Fix:** keep references and observe results. Use a `TaskGroup`, or the `set` + `add_done_callback(discard)` pattern with a done-callback that logs exceptions:

```python
import asyncio

background = set()

def log_result(task):
    background.discard(task)
    if not task.cancelled() and task.exception():
        print("background task failed:", repr(task.exception()))

def spawn(coro):
    t = asyncio.create_task(coro)
    background.add(t)
    t.add_done_callback(log_result)
    return t

async def boom():
    await asyncio.sleep(0.01)
    raise ValueError("lost error")

async def main():
    spawn(boom())
    await asyncio.sleep(0.05)

asyncio.run(main())
```

```text
background task failed: ValueError('lost error')
```

---

## Mistake 5 — Swallowing `CancelledError`

**Symptom:** timeouts do not work; shutdown hangs; `task.cancelled()` is `False` after `cancel()`.

```python
import asyncio

async def stubborn():
    while True:
        try:
            await asyncio.sleep(0.01)
        except asyncio.CancelledError:
            print("ignored cancel")
            break                          # ❌ leaves the loop and returns normally

async def main():
    task = asyncio.create_task(stubborn())
    await asyncio.sleep(0.03)
    task.cancel()
    result = await task
    print("task.cancelled():", task.cancelled(), "| result:", result)

asyncio.run(main())
```

```text
ignored cancel
task.cancelled(): False | result: None
```

**Fix:** catch `CancelledError` only to clean up, then `raise` it again (Lesson 93). Also avoid bare `except:` and `except BaseException:`.

A related point: `except Exception:` does **not** catch it, and that is good:

```python
import asyncio

async def w():
    try:
        await asyncio.sleep(1)
    except Exception:
        print("caught by except Exception")

async def main():
    task = asyncio.create_task(w())
    await asyncio.sleep(0.01)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print("cancellation propagated")

asyncio.run(main())
```

```text
cancellation propagated
```

---

## Mistake 6 — Unbounded concurrency

**Symptom:** thousands of simultaneous connections; "too many open files"; the remote service returns 429 or bans you; memory spikes.

```python
import asyncio

async def limited(sem, stats):
    async with sem:
        stats["now"] += 1
        stats["peak"] = max(stats["peak"], stats["now"])
        await asyncio.sleep(0.01)
        stats["now"] -= 1

async def run(limit):
    stats = {"now": 0, "peak": 0}
    sem = asyncio.Semaphore(limit)
    await asyncio.gather(*(limited(sem, stats) for _ in range(200)))
    return stats["peak"]

async def main():
    print("no real limit  :", await run(10_000))
    print("Semaphore(10)  :", await run(10))

asyncio.run(main())
```

```text
no real limit  : 200
Semaphore(10)  : 10
```

**Fix:** a `Semaphore` (or a fixed pool of worker tasks reading from a queue) to cap concurrency (Lesson 94).

---

## Mistake 7 — A threading lock held across an `await`

**Symptom:** the whole program freezes or deadlocks.

```python
import asyncio, threading, time

lock = threading.Lock()                 # ❌ a THREADING lock inside async code

async def holder():
    with lock:
        await asyncio.sleep(0.2)        # holds the lock while suspended

async def contender():
    await asyncio.sleep(0.05)
    t0 = time.perf_counter()
    got = lock.acquire(timeout=0.1)     # blocks the ENTIRE loop (we used a timeout to survive)
    print("got lock?", got, "| loop blocked for", round(time.perf_counter() - t0, 1), "s")

async def main():
    await asyncio.gather(holder(), contender())

asyncio.run(main())
```

```text
got lock? False | loop blocked for 0.1 s
```

The contender blocked the single thread waiting for a lock that only `holder` could release, but `holder` could not run because the thread was blocked. Without the timeout it would hang forever. **Fix:** use `asyncio.Lock` with `async with` in async code; reserve `threading.Lock` for code that runs in real threads.

---

## Mistake 8 — Nesting `asyncio.run` or calling it from a running loop

**Symptom:** `RuntimeError: asyncio.run() cannot be called from a running event loop` (Lesson 91).
**Fix:** inside async code just `await`. In a notebook, use top-level `await`. Call `asyncio.run` once, at the program's entry point. (Calling it several times in sequence from synchronous code is fine, as each call creates a fresh loop.)

---

## Mistake 9 — Creating tasks without a running loop

```python
import asyncio

async def job():
    return 1

try:
    asyncio.create_task(job())          # ❌ no loop is running
except RuntimeError as e:
    print(e)
```

```text
no running event loop
```

(Python also warns that the `job()` coroutine was never awaited.) **Fix:** call it from inside a coroutine, or start a loop with `asyncio.run`.

---

## Mistake 10 — Reusing a coroutine object

```python
import asyncio

async def job():
    return 1

async def main():
    c = job()
    await c
    try:
        await c
    except RuntimeError as e:
        print(e)

asyncio.run(main())
```

```text
cannot reuse already awaited coroutine
```

**Fix:** call the function again (`await job()`), or wrap it in a `Task`, which can be awaited many times.

---

## Mistake 11 — CPU-bound work inside a coroutine

**Symptom:** async code is no faster than sync, and everything else stalls while the calculation runs. Measured on the 2-core test machine, with two 2-million-iteration jobs:

```text
to_thread     0.13 s    (GIL: no better than running it directly)
direct        0.12 s
process pool  0.08 s    (real parallelism)
```

`to_thread` keeps the loop **responsive** but does not make pure-Python CPU work faster. **Fix:** a `ProcessPoolExecutor` through `run_in_executor` (Lesson 94).

---

## Mistake 12 — Not closing async generators and resources

**Symptom:** connections left open after an early `break`; warnings about unclosed resources at shutdown.
**Fix:** `async with contextlib.aclosing(gen())` (Lesson 95) and `async with` for every resource (Lesson 96).

---

## Mistake 13 — Mixing threads and the loop

**Symptom:** random crashes, "attached to a different loop", callbacks that never run.
**Fix:** other threads must use `loop.call_soon_threadsafe` or `asyncio.run_coroutine_threadsafe`; never touch the loop, tasks, futures or `asyncio` queues directly from another thread (Lesson 94).

---

## Mistake 14 — Shared state mutated across an `await`

```python
import asyncio

async def main():
    balance = 100

    async def withdraw(amount):
        nonlocal balance
        if balance >= amount:             # check...
            await asyncio.sleep(0)        # ...a switch point...
            balance -= amount             # ...then act on stale information

    await asyncio.gather(withdraw(80), withdraw(80))
    print("balance:", balance)

asyncio.run(main())
```

```text
balance: -60
```

Both tasks checked `balance >= 80` before either withdrew. **Fix:** hold an `asyncio.Lock` around the check-and-update, or make the update atomic by not awaiting between check and act (Lesson 94).

---

## A debugging checklist

When something async misbehaves:

1. **Run with `python -X dev`** (CMD: `python -X dev script.py`). Warnings about unawaited coroutines, unretrieved exceptions and slow callbacks appear.
2. **Name your tasks** (`create_task(..., name="...")`) so logs and tracebacks are readable.
3. **Search for blocking calls**: `time.sleep`, `requests`, sync DB calls, big file or CPU work inside `async def`.
4. **Search for `create_task` without a stored reference** and for `gather` without error handling.
5. **Check every `except`** around awaits for swallowed `CancelledError`.
6. **Add a `Semaphore`** if the remote side complains or file descriptors run out.
7. **Log timings** around awaits (`time.perf_counter()`) to see which `await` is slow.

---

## ✅ Takeaways

- The big three: forgot `await`, blocked the loop, awaited sequentially when you wanted `gather`.
- Background tasks need a stored reference **and** an error path (done-callback, `TaskGroup`).
- Never swallow `CancelledError`; clean up and re-raise.
- Bound concurrency with a `Semaphore` or a worker pool.
- Use `asyncio.Lock`, not `threading.Lock`, in async code; an `await` between check and update is a race.
- CPU-bound work needs a process pool, not `to_thread` and not a bare coroutine.
- Close async generators and resources deterministically (`aclosing`, `async with`).
- `python -X dev` and debug mode find most of these for you.

---

## 🎯 Checkpoint 97

**Q1**

```python
import asyncio

async def work(log, n):
    log.append(f"start {n}")
    await asyncio.sleep(0.01)
    log.append(f"end {n}")

async def main():
    log = []
    work(log, 1)
    await work(log, 2)
    print(log)

asyncio.run(main())
```

**Q2**

```python
import asyncio

async def main():
    sem = asyncio.Semaphore(2)
    running = 0
    peak = 0

    async def w():
        nonlocal running, peak
        async with sem:
            running += 1
            peak = max(peak, running)
            await asyncio.sleep(0.01)
            running -= 1

    await asyncio.gather(*(w() for _ in range(8)))
    print(peak)

asyncio.run(main())
```

**Q3**

```python
import asyncio

async def main():
    results = []

    async def add(n):
        v = len(results)
        await asyncio.sleep(0)
        results.append(v)

    await asyncio.gather(add(1), add(2), add(3))
    print(results)

asyncio.run(main())
```

**Q4 — explain in words:** List three symptoms that suggest the event loop is being blocked, and the first thing you would try to find the cause.

**Q5 — explain in words:** A coworker writes `asyncio.create_task(sync_to_sap(order))` for "fire and forget" in a request handler, and every so often an order is never synced and no error is logged. Give two possible causes and the fix.

**Q6 — explain in words:** Why is `threading.Lock` a bad choice inside `async def` code?

**Q7 — explain in words:** Explain why wrapping a CPU-heavy pure-Python function in `asyncio.to_thread` keeps the server responsive but does not make the computation itself faster.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
['start 2', 'end 2']
```

`work(log, 1)` just creates a coroutine and discards it (it never runs; Python warns "never awaited"). Only the awaited call runs.

**Q2**

```text
2
```

**Q3**

```text
[0, 0, 0]
```

Each task reads `len(results)` (0) before any of them appends (the `await asyncio.sleep(0)` lets all three read first), then each appends `0`. A race, produced by an `await` between read and write.

**Q4**

Symptoms: timings are the sum of the waits instead of the maximum; other requests/timers stall or tick late while one operation runs; latency spikes for everyone; CPU at 100 % in a mostly-I/O app. First step: run with debug mode (`python -X dev` or `asyncio.run(..., debug=True)`) to get "Executing ... took X seconds" for slow steps, then search the code for `time.sleep`, `requests`, synchronous DB/driver calls and heavy loops inside coroutines.

**Q5**

(1) The task has no stored reference, so it can be garbage-collected before it finishes and silently disappear. (2) If it raised an exception, nobody awaited it, so the error is only reported (as "Task exception was never retrieved") when the task is destroyed, if at all. Also `sync_to_sap` is a plain (blocking) call name, so the call itself may block the loop or fail. Fix: store the task in a set with `add_done_callback` that discards it and logs exceptions (or use a `TaskGroup` or a proper queue and worker), and make the SAP call non-blocking (async client or `to_thread`).

**Q6**

Acquiring a `threading.Lock` blocks the whole thread, which is the event loop's thread: no other task can run, including the one that would release the lock, so it can deadlock or at least freeze everything. `asyncio.Lock` suspends only the waiting task and lets the loop run others. Also, a threading lock held across an `await` keeps other tasks out for as long as the awaited operation takes.

**Q7**

The computation still runs as Python bytecode under the GIL, so it takes the same time. `to_thread` just moves it off the event-loop thread, so the loop can continue serving other tasks (switching between threads every few milliseconds). To make the computation actually faster you must use several processes (or a C-backed library or a better algorithm).

</details>

**Next: Lesson 98 — When async actually helps. An honest comparison of threads, `asyncio` and processes, with measurements, and what it means for agent-style programs.**

---

# Lesson 98 — When Async Actually Helps

`asyncio` is powerful, popular, and sometimes the wrong choice. This lesson is about judgement: when it genuinely wins, when threads are better, when neither helps, and how the pieces combine in a real system. It also connects everything to the kind of programs you build: SAP integrations and agentic AI.

---

## 1. What `asyncio` is really good at: very many concurrent waits

Compare 1,000 simultaneous half-second waits done with `asyncio` and with 1,000 threads:

```python
import asyncio, threading, time

N = 1000

async def async_wait():
    await asyncio.sleep(0.5)

async def run_async(n):
    await asyncio.gather(*(async_wait() for _ in range(n)))

def thread_wait():
    time.sleep(0.5)

t0 = time.perf_counter()
asyncio.run(run_async(N))
print(f"asyncio:  {N} waits of 0.5 s in {time.perf_counter() - t0:.2f} s")

t0 = time.perf_counter()
threads = [threading.Thread(target=thread_wait) for _ in range(N)]
for t in threads: t.start()
for t in threads: t.join()
print(f"threads:  {N} waits of 0.5 s in {time.perf_counter() - t0:.2f} s")

t0 = time.perf_counter()
asyncio.run(run_async(10_000))
print(f"asyncio: 10000 waits of 0.5 s in {time.perf_counter() - t0:.2f} s")
```

On the test machine:

```text
asyncio:  1000 waits of 0.5 s in 0.51 s
threads:  1000 waits of 0.5 s in 0.57 s
asyncio: 10000 waits of 0.5 s in 0.58 s
```

(The sequential version would take 500 seconds.) What to take from this:

- Both models handle **1,000** concurrent waits fine. Threads are not "slow" at this scale; the extra cost was about 60 ms for creating them.
- `asyncio` kept going to **10,000** concurrent waits in barely more time. Creating 10,000 OS threads is a different story: each thread reserves its own stack (often megabytes of address space, depending on the OS) and operating-system limits apply, so thread counts in the tens of thousands are impractical.

How big is a waiting task?

```python
import asyncio, tracemalloc

async def main():
    tracemalloc.start()
    base, _ = tracemalloc.get_traced_memory()
    tasks = [asyncio.create_task(asyncio.sleep(1)) for _ in range(10_000)]
    await asyncio.sleep(0)                      # let them all start and suspend
    now, _ = tracemalloc.get_traced_memory()
    print(f"{(now - base) / 10_000:.0f} bytes per pending task")
    for t in tasks:
        t.cancel()
    await asyncio.gather(*tasks, return_exceptions=True)

asyncio.run(main())
```

```text
1178 bytes per pending task
```

About a kilobyte each (the figure varies with Python version and with what the task holds), so 10,000 pending tasks cost only a dozen megabytes. This is why servers that hold **tens of thousands of idle connections** (WebSockets, streaming responses, chat sessions) are built on `asyncio`-style loops.

---

## 2. Threads vs `asyncio` vs processes: an honest table

| Question | Threads | `asyncio` | Processes |
|----------|---------|-----------|-----------|
| Best for | a **moderate** number of waits (dozens to a few hundred), especially with **blocking libraries** | **huge** numbers of waits; servers; streaming; libraries that are already async | **CPU-bound** work |
| Concurrent waits practical | hundreds–low thousands | tens of thousands+ | a handful (cores) |
| Uses several cores for Python code | no (GIL) | no | **yes** |
| Switching decided by | OS, any moment (**preemptive**) | you, at `await` (**cooperative**) | OS |
| Shared-state bugs | frequent: need locks everywhere | rare: only across `await` | none (no sharing), but data must be sent |
| Works with a plain blocking library (`requests`, `pyrfc`, sync DB driver) | **yes**, directly | only via `to_thread` | yes (picklable) |
| Cancellation / timeouts | **weak**: cannot interrupt a thread | **strong**: real cancellation | `terminate()` (crude) |
| Learning and code complexity | low | **higher**: new syntax, colouring, new mistakes (Lesson 97) | medium (pickling, guard) |
| Debugging | familiar tracebacks, races are hard to reproduce | await-aware tracebacks; blocking is the main trap | harder across processes |
| Ecosystem fit | any code | needs async-aware libraries | any picklable code |

The honest summary: **`asyncio` does not make individual waits faster; it lets you hold far more of them cheaply and cancel them reliably.** If you only have 20 API calls to make, a `ThreadPoolExecutor` is simpler and just as quick.

---

## 3. A decision flow

```text
 Is the slow part COMPUTING (CPU)?
   └─ yes ─► processes (ProcessPoolExecutor), or a better algorithm/library (Lesson 99)
   └─ no, it is WAITING
        │
        ├─ Do you have an async library for what you are calling?
        │     ├─ yes, and you have MANY concurrent waits, or are writing a server
        │     │         ─► asyncio
        │     └─ no, only a blocking library
        │             ├─ a few dozen/hundred calls ─► ThreadPoolExecutor
        │             └─ inside an asyncio app      ─► asyncio.to_thread(...)
        │
        └─ Is it a one-off script with a handful of calls?
                  ─► ThreadPoolExecutor, or just run it sequentially
```

---

## 4. A real system mixes all three

A typical production service that fronts a legacy SAP system and does some heavy processing:

```text
                    ┌──────────────────── one Python process ───────────────────┐
  many clients ───► │  asyncio event loop (web server, WebSockets, LLM streaming) │
  (thousands)       │      │                    │                      │         │
                    │      │ await              │ await to_thread()    │ await   │
                    │      ▼                    ▼                      ▼ run_in_executor
                    │  async HTTP/DB     blocking SAP client    ┌───────────────┐
                    │  libraries         (thread pool)          │ process pool  │
                    │  (non-blocking)                           │ (CPU-heavy)   │
                    └───────────────────────────────────────────┴───────────────┘
```

- The **event loop** handles the thousands of cheap, mostly idle connections.
- A **thread pool** (via `to_thread`) wraps any blocking library, such as a synchronous SAP RFC client (many are synchronous; check the library you use).
- A **process pool** handles genuinely CPU-bound steps (parsing a huge file, a local model).

Each tool does what it is best at; the event loop never blocks.

---

## 5. What this means for agentic AI programs

An agent loop is *almost entirely waiting*: for the model, for tools, for the user. That is the ideal `asyncio` workload.

| Agent concern | `asyncio` feature (lesson) |
|---------------|----------------------------|
| Call several tools in parallel in one step | `TaskGroup` / `gather` (93) |
| A slow tool must not stall the step | `asyncio.timeout` per tool (93) |
| Respect an API's rate limit | `Semaphore` (94) |
| Stream the model's answer to the user as it is generated | async generator + `async for` (95) |
| User closes the chat: stop everything | task cancellation (93) |
| Call a blocking SAP/RFC client | `to_thread` (94) |
| Hold many conversations at once | thousands of cheap tasks (this lesson) |
| Hand work between stages | `asyncio.Queue` (94) |

Here is one agent "step" that fans out four tool calls with a deadline each, tolerating failures and timeouts:

```python
import asyncio, time

async def call_tool(name, delay, fail=False):
    await asyncio.sleep(delay)
    if fail:
        raise ConnectionError(f"{name} unavailable")
    return f"{name}: ok"

async def agent_step():
    t0 = time.perf_counter()
    results = {}

    async def guarded(name, delay, fail=False):
        try:
            async with asyncio.timeout(0.3):                 # per-tool deadline
                results[name] = await call_tool(name, delay, fail)
        except TimeoutError:
            results[name] = f"{name}: TIMEOUT"
        except ConnectionError as e:
            results[name] = f"{name}: ERROR {e}"

    async with asyncio.TaskGroup() as tg:
        tg.create_task(guarded("sap_order_lookup", 0.2))
        tg.create_task(guarded("vector_search", 0.1))
        tg.create_task(guarded("web_search", 1.0))           # too slow
        tg.create_task(guarded("crm_lookup", 0.05, fail=True))

    for k in sorted(results):
        print(results[k])
    print(f"step took {time.perf_counter() - t0:.1f} s")

asyncio.run(agent_step())
```

```text
crm_lookup: ERROR crm_lookup unavailable
sap_order_lookup: ok
vector_search: ok
web_search: TIMEOUT
step took 0.3 s
```

Four tools, one of which fails and one of which is too slow, finished in 0.3 s (the deadline), not 1.35 s (the sum), and the step produced a **complete report** instead of crashing. Each `guarded` wrapper turns exceptions into data, so the `TaskGroup` itself never sees a failure. This is exactly the structure you will use again in the capstone and in Phase 6 (FastAPI handlers are `async def` functions).

---

## 6. When *not* to use `asyncio`

- **CPU-bound code.** Use processes (Lessons 85, 86, 88).
- **A script with a few blocking calls.** Threads or even sequential code are simpler.
- **Your key libraries are synchronous.** You would spend the whole time in `to_thread`, adding complexity without the benefit.
- **A team new to async** on a small project: the extra failure modes (Lesson 97) have a real cost. Choose it when the scale or architecture needs it.
- **You need a single call to be faster.** Concurrency overlaps many waits; it does not shorten one wait.

---

## 7. How to decide with evidence

Before reworking code, measure (Lesson 86): is it really waiting? Then prototype both models on a realistic workload. For example, using the same `fetch` function with both `ThreadPoolExecutor` and `asyncio`:

```python
import asyncio, time
from concurrent.futures import ThreadPoolExecutor

def blocking_call(i):
    time.sleep(0.1)
    return i

async def async_call(i):
    await asyncio.sleep(0.1)
    return i

N = 100

t0 = time.perf_counter()
with ThreadPoolExecutor(max_workers=N) as ex:
    list(ex.map(blocking_call, range(N)))
print(f"thread pool: {time.perf_counter() - t0:.2f} s")

async def main():
    await asyncio.gather(*(async_call(i) for i in range(N)))

t0 = time.perf_counter()
asyncio.run(main())
print(f"asyncio:     {time.perf_counter() - t0:.2f} s")
```

```text
thread pool: 0.12 s
asyncio:     0.10 s
```

At 100 concurrent waits the two are indistinguishable. The decision then rests on the other rows of the table in section 2: the libraries you have, the cancellation you need, the number of connections you expect to scale to, and how comfortable your team is with each model.

---

## ✅ Takeaways

- `asyncio` shines with **very many** concurrent waits (tens of thousands of tasks at about a kilobyte each), servers, WebSockets, streaming, and anything needing **reliable cancellation and timeouts**.
- At modest scale (dozens to hundreds of waits) threads perform the same and are simpler, and work directly with blocking libraries.
- Neither helps CPU-bound Python: use processes, a better algorithm, or a C-backed library.
- Concurrency overlaps waits; it never shortens one wait.
- Real systems combine the three: an event loop for connections, a thread pool (`to_thread`) for blocking libraries, a process pool for CPU work.
- Agent-style programs are mostly waiting, so `asyncio` fits well: parallel tool calls with `TaskGroup`, per-tool timeouts, `Semaphore` rate limits, streaming via async generators, cancellation when the user leaves.
- Decide with measurements and with the ecosystem you have, not by fashion.

---

## 🎯 Checkpoint 98

**Q1 — choose a tool and say why**

a) Download 40 files from an HTTP API from a one-off script, using the blocking `requests` library.  
b) A chat server that keeps 20,000 mostly idle WebSocket connections open.  
c) Compute a checksum of 300 huge files with a pure-Python algorithm.  
d) An async web app must call a vendor's synchronous SAP client library.  
e) A tool that must cancel a slow remote lookup reliably after 2 seconds.

**Q2**

```python
import asyncio, time

async def main():
    t0 = time.perf_counter()
    await asyncio.gather(*(asyncio.sleep(0.2) for _ in range(500)))
    print(round(time.perf_counter() - t0, 1))

asyncio.run(main())
```

**Q3 — explain in words:** Someone proposes rewriting a script that makes 15 API calls with `asyncio` "to make it faster". What do you say?

**Q4 — explain in words:** In the mixed architecture diagram, why is the process pool needed in addition to the thread pool? Why not just use `to_thread` for everything blocking?

**Q5 — explain in words:** Why does the `guarded` wrapper in the agent example catch the exceptions instead of letting the `TaskGroup` handle them?

**Q6 — explain in words:** An agent makes three model calls in sequence: each takes 2 s, each depends on the previous answer. Can `asyncio` make it faster than 6 s? What could it make faster?

<details>
<summary><b>Show answers</b></summary>

**Q1**

a) `ThreadPoolExecutor`: 40 waits with a blocking library; threads are simple and sufficient. b) `asyncio`: 20,000 idle connections are cheap as tasks and impractical as threads. c) `ProcessPoolExecutor`: pure-Python CPU-bound work needs separate processes (one per core). d) `asyncio.to_thread(...)`/`run_in_executor` around the synchronous client, so the event loop is not blocked. e) `asyncio` (`asyncio.timeout` / `wait_for`), because it can truly cancel the awaiting task; a thread cannot be interrupted.

**Q2**

```text
0.2
```

500 overlapping 0.2 s waits finish in about 0.2 s.

**Q3**

Probably not worth it. Fifteen calls can be overlapped just as well with a `ThreadPoolExecutor` (a few lines, works with the existing blocking library). `asyncio` would help with scale, cancellation or if the surrounding application is async already; it would not make each call faster, and it adds complexity.

**Q4**

Threads cannot run Python code in parallel (the GIL), so `to_thread` is good for blocking *I/O* but gives no speed-up for CPU-heavy Python. CPU-bound steps need processes, which have their own interpreters and GILs and so use several cores.

**Q5**

In a `TaskGroup`, any unhandled exception in one task cancels all the others, so one failing tool would throw away the other tools' results. The wrapper converts failures and timeouts into data (`"TIMEOUT"`, `"ERROR ..."`), so every tool gets its chance and the step returns a complete report. (Whether you want that, or fail-fast, is a design choice; here the agent can continue with partial information.)

**Q6**

No. Each call needs the previous answer, so the three waits cannot overlap: the total stays about 6 s. `asyncio` helps where there is independent work: running other conversations or tools at the same time, streaming the tokens to the user as they arrive (so the *perceived* wait is shorter), and prefetching or parallelising independent steps.

</details>

**Next: Lesson 99 — Python performance fundamentals. When the problem really is computing, how to find out where the time goes and make it faster.**

---

# Lesson 99 — Python Performance Fundamentals

Everything so far in this phase answered *"how do I wait for many things at once?"* This lesson answers the other question: **"my code is slow because it is computing. What now?"**

The honest answer is a method, not a list of tricks:

```text
 1. MAKE IT CORRECT      (with tests, so you can change things safely)
 2. MEASURE              (is it really slow? how slow? where?)
 3. FIX THE BIGGEST COST (usually an algorithm or data structure, not a micro-trick)
 4. MEASURE AGAIN        (did it help? by how much?)
 5. STOP when it is fast enough
```

Programmers are famously bad at guessing where time goes. The rule that follows: **never optimise without measuring.** A change that makes the code harder to read and does not move the stopwatch is a pure loss.

> Timings below were measured on one small Linux machine. **The ratios matter, not the absolute numbers.** Your machine will differ, and so will other Python versions.

---

## 1. Measuring a whole run: `perf_counter`

You met this already (Lesson 86). It is the simplest tool for "how long did this take?":

```python
import time

t0 = time.perf_counter()
total = sum(i * i for i in range(1_000_000))
print(f"{time.perf_counter() - t0:.3f} s")
```

One measurement is noisy: the OS interrupts, caches warm up, other programs run. For small snippets use `timeit`.

---

## 2. Measuring snippets: `timeit`

`timeit` runs a snippet many times and reports the total; the standard practice is **repeat several times and take the minimum**, because noise only ever makes things slower.

```python
import timeit

def best(stmt, setup="pass", number=1000, repeat=5, g=None):
    """Seconds per single run of stmt, best of `repeat` measurements."""
    return min(timeit.repeat(stmt, setup, number=number, repeat=repeat, globals=g)) / number

per_run = best("sum(range(1000))")
print(f"sum(range(1000)): about {per_run * 1e6:.1f} microseconds")
```

On the test machine:

```text
sum(range(1000)): about 9.1 microseconds
```

(`best` is a small helper we will reuse in this lesson. `globals=g` lets the snippet see your variables.)

The same measurement from the command line. On **Windows CMD**, put the whole statement in **double quotes** and use single quotes inside:

```bat
python -m timeit "sum(range(1000))"
```

```text
50000 loops, best of 5: 9.12 usec per loop
```

Useful flags: `-s "setup code"` runs once before timing; `-n N` sets loops per measurement; `-r R` sets the number of repeats.

```bat
python -m timeit -n 1000 -r 3 -s "d = dict.fromkeys(range(1000))" "999 in d"
```

Two warnings about micro-benchmarks:

1. They measure a tiny slice. A 20 % win on a line that accounts for 1 % of the runtime is a 0.2 % win overall.
2. Always put **setup** (building test data) outside the timed statement, or you time the setup.

---

## 3. Finding the hot spot: profiling with `cProfile`

`timeit` tells you how fast a snippet is. A **profiler** tells you **which function in your program** is eating the time. Python's built-in one is `cProfile`.

```python
# prof_demo.py
import math

def slow():
    return sum(math.sqrt(i) for i in range(100000))

def fast():
    return sum(range(1000))

def main():
    slow()
    fast()

main()
```

Run it under the profiler (works the same in CMD):

```bat
python -m cProfile -s cumtime prof_demo.py
```

The top of the report (yours will list a number of import-machinery lines too; they are noise here):

```text
         200089 function calls in 0.051 seconds

   Ordered by: cumulative time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000    0.051    0.051 {built-in method builtins.exec}
        1    0.000    0.000    0.051    0.051 prof_demo.py:1(<module>)
        1    0.000    0.000    0.050    0.050 prof_demo.py:6(main)
        2    0.014    0.007    0.050    0.025 {built-in method builtins.sum}
        1    0.000    0.000    0.050    0.050 prof_demo.py:2(slow)
   100001    0.025    0.000    0.036    0.000 prof_demo.py:3(<genexpr>)
   100000    0.012    0.000    0.012    0.000 {built-in method math.sqrt}
```

How to read the columns:

| Column | Meaning |
|--------|---------|
| `ncalls` | how many times the function was called |
| `tottime` | time spent **inside the function itself**, excluding what it called |
| `percall` (first) | `tottime / ncalls` |
| `cumtime` | **cumulative** time: the function **plus everything it called** |
| `percall` (second) | `cumtime / ncalls` |
| last column | the function (file:line) |

Reading the report: `main` took 0.050 s in total, and nearly all of it is `slow()`'s generator expression (100,001 calls, 0.036 s) and `sqrt`. `fast()` appears nowhere near the top: **do not touch it.** That is the whole value of profiling: it tells you where *not* to waste time.

Sort options: `-s cumtime` (find the expensive call tree), `-s tottime` (find the function whose own code is slow), `-s ncalls` (find things called too often).

Profile a piece of code from inside a program:

```python
import cProfile, pstats, io, math

def slow_fn():
    s = 0
    for i in range(200_000):
        s += math.sqrt(i)
    return s

pr = cProfile.Profile()
pr.enable()
slow_fn()
pr.disable()

out = io.StringIO()
pstats.Stats(pr, stream=out).sort_stats("cumulative").print_stats(3)
print("\n".join(out.getvalue().splitlines()[:8]))
```

```text
         200002 function calls in 0.058 seconds

   Ordered by: cumulative time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.034    0.034    0.058    0.058 demo.py:3(slow_fn)
   200000    0.024    0.000    0.024    0.000 {built-in method math.sqrt}
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
```

(Your exact times will differ. `cProfile` itself adds overhead, so use it to compare **relative** costs.) Third-party tools such as `snakeviz` (a graphical viewer for `cProfile` output) and `line_profiler` (per-line timings) exist if you need more detail.

---

## 4. The biggest lever: the right data structure and algorithm

Almost every large Python speed-up comes from here. The numbers below are measured. Run them yourself.

### 4.1 Membership test: list vs set vs dict

```python
import timeit

def best(stmt, setup="pass", number=1000, repeat=5, g=None):
    return min(timeit.repeat(stmt, setup, number=number, repeat=repeat, globals=g)) / number

N = 100_000
g = {"lst": list(range(N)), "st": set(range(N)), "dct": dict.fromkeys(range(N)), "N": N}
tl = best("N - 1 in lst", number=100, g=g)
ts = best("N - 1 in st", number=10000, g=g)
td = best("N - 1 in dct", number=10000, g=g)
print(f"list {tl * 1e6:.1f} us | set {ts * 1e6:.3f} us | dict {td * 1e6:.3f} us | list/set = {tl / ts:,.0f}x")
```

```text
list 525.2 us | set 0.036 us | dict 0.039 us | list/set = 14,734x
```

For 100,000 items, testing membership in a `set` was about **fourteen thousand times faster** than in a `list`. Why:

```text
 list:  "is X in here?"  → compare with item 1, item 2, item 3, ... item N      O(n)
 set:   "is X in here?"  → hash(X) → jump straight to its slot                 O(1) on average
```

The danger is subtle, because a `list` membership test inside a loop looks innocent:

```python
import timeit

def common_slow(a, b):
    return [x for x in a if x in b]           # `x in b` scans the whole list b each time

def common_fast(a, b):
    sb = set(b)                                # convert ONCE
    return [x for x in a if x in sb]

a = list(range(0, 4000, 2))
b = list(range(0, 4000, 3))
assert common_slow(a, b) == common_fast(a, b)

t_slow = min(timeit.repeat(lambda: common_slow(a, b), number=5, repeat=3)) / 5
t_fast = min(timeit.repeat(lambda: common_fast(a, b), number=5, repeat=3)) / 5
print(f"slow {t_slow * 1e3:.2f} ms | fast {t_fast * 1e3:.3f} ms | {t_slow / t_fast:.0f}x faster")
```

```text
slow 11.55 ms | fast 0.103 ms | 112x faster
```

That is an **O(n × m)** loop turned into **O(n + m)** by adding one `set(...)`. Doubling the input would make the slow version about four times slower, and the fast version about twice. This is the single most valuable habit in this lesson: **when a loop does `x in some_list`, ask whether `some_list` should be a set.**

### 4.2 Both ends of a sequence: list vs `deque`

```python
import timeit, collections

def best(stmt, setup="pass", number=3, repeat=5, g=None):
    return min(timeit.repeat(stmt, setup, number=number, repeat=repeat, globals=g)) / number

a = best("l = list(range(20000))\nwhile l: l.pop(0)")
b = best("d = collections.deque(range(20000))\nwhile d: d.popleft()", g={"collections": collections})
print(f"list.pop(0): {a * 1e3:.1f} ms | deque.popleft(): {b * 1e3:.2f} ms")

a = best("l = []\nfor i in range(20000): l.insert(0, i)")
b = best("l = []\nfor i in range(20000): l.append(i)")
print(f"insert(0, x): {a * 1e3:.1f} ms | append(x): {b * 1e3:.2f} ms")
```

```text
list.pop(0): 34.1 ms | deque.popleft(): 0.72 ms
insert(0, x): 42.6 ms | append(x): 0.34 ms
```

Removing from, or inserting at, the **front** of a `list` shifts every other element: O(n) each time. A `collections.deque` (Phase 4, Lesson 79) is built for both ends. If you use a list as a queue (first in, first out), switch to a `deque`.

### 4.3 Searching sorted data: `bisect`

```python
import timeit, bisect, random

data = sorted(random.sample(range(10**6), 100_000))
x = data[-1]
g = {"data": data, "x": x, "bisect": bisect}
lin = min(timeit.repeat("x in data", number=100, repeat=5, globals=g)) / 100
bis = min(timeit.repeat("i = bisect.bisect_left(data, x); i < len(data) and data[i] == x",
                        number=10000, repeat=5, globals=g)) / 10000
print(f"linear search {lin * 1e6:.0f} us | bisect {bis * 1e6:.2f} us")
```

```text
linear search 789 us | bisect 0.20 us
```

Binary search (`bisect`) is O(log n): about 17 steps for 100,000 items instead of up to 100,000. It needs the list to stay sorted.

### The complexity cheat sheet

| Operation | `list` | `dict` / `set` | `deque` |
|-----------|:------:|:--------------:|:-------:|
| `x in container` | O(n) | **O(1)** avg | O(n) |
| `container[i]` / lookup by key | O(1) | O(1) avg | O(n) in the middle |
| `append` (to the end) | O(1) | O(1) avg (add) | O(1) |
| insert/remove at the **front** | **O(n)** | n/a | **O(1)** |
| insert/remove in the **middle** | O(n) | n/a | O(n) |
| `sort()` | O(n log n) | n/a | n/a |
| iterate all | O(n) | O(n) | O(n) |

(Big-O describes how cost *grows* with size, not the actual speed at one size. For 10 items nothing matters; for a million items the difference is the difference between a second and a day.)

---

## 5. Let built-ins and comprehensions do the looping

Built-in functions (`sum`, `min`, `max`, `any`, `all`, `sorted`, `len`) run their loops in compiled C. A Python-level loop pays interpreter overhead on every step.

```python
import timeit

def best(stmt, setup="pass", number=1000, repeat=5, g=None):
    return min(timeit.repeat(stmt, setup, number=number, repeat=repeat, globals=g)) / number

a = best("t = 0\nfor i in range(100000): t += i", number=20)
b = best("sum(range(100000))", number=20)
print(f"explicit loop {a * 1e3:.2f} ms | sum() {b * 1e3:.3f} ms | {a / b:.0f}x")

a = best("r = []\nfor i in range(1000): r.append(i * 2)")
b = best("[i * 2 for i in range(1000)]")
c = best("list(map(lambda i: i * 2, range(1000)))")
print(f"for+append {a * 1e6:.0f} us | comprehension {b * 1e6:.0f} us | map(lambda) {c * 1e6:.0f} us")
```

```text
explicit loop 2.93 ms | sum() 1.053 ms | 3x
for+append 31 us | comprehension 27 us | map(lambda) 47 us
```

Takeaways:

- `sum(range(n))` beats the hand-written loop (about 3× here).
- A **list comprehension** is a little faster than `for` + `append` and usually clearer.
- `map` with a `lambda` is **not** faster than a comprehension (it calls a Python function per item). `map` pays off only with a C-level function such as `map(str, items)`.

### Short-circuiting helpers

```python
import timeit

short = min(timeit.repeat("any(x == 5 for x in range(100000))", number=1000, repeat=5)) / 1000
full = min(timeit.repeat("5 in list(range(100000))", number=20, repeat=5)) / 20
print(f"any() stops at the first match: {short * 1e6:.1f} us | build a whole list first: {full * 1e6:.0f} us")
```

```text
any() stops at the first match: 0.3 us | build a whole list first: 1644 us
```

`any`, `all` and `next(...)` over a **generator** stop at the first answer. Building a full list first throws that advantage away.

### `sorted` with a `key`

```python
import timeit, random

random.seed(0)
words = [str(random.random()) for _ in range(50000)]
g = {"words": words}
print(f"{min(timeit.repeat('sorted(words)', number=3, repeat=3, globals=g)) / 3 * 1e3:.1f} ms plain sorted")
print(f"{min(timeit.repeat('sorted(words, key=len)', number=3, repeat=3, globals=g)) / 3 * 1e3:.1f} ms sorted by len")
```

```text
12.0 ms plain sorted
3.4 ms sorted by len
```

`key=` computes the sort key **once per item** (not once per comparison), and comparing small ints is cheaper than comparing long strings. Prefer `key=` to old-style comparison functions.

---

## 6. Strings: build with `join`

```python
import timeit

def best(stmt, number=100, repeat=5):
    return min(timeit.repeat(stmt, number=number, repeat=repeat)) / number

a = best("s = ''\nfor i in range(2000): s += str(i)")
b = best("''.join([str(i) for i in range(2000)])")
print(f"+= in a loop {a * 1e6:.0f} us | join {b * 1e6:.0f} us")
```

```text
+= in a loop 149 us | join 106 us
```

An honest note: CPython has an optimisation that often makes `s += piece` in a loop nearly as fast as `join`, so on this machine the gap is small. **Do not rely on it.** Other interpreters, other contexts (for example when `s` is referenced elsewhere) and other versions do not guarantee it, and in the general case repeated concatenation copies the growing string every time (O(n²)). `"".join(pieces)` is the portable, predictable idiom. It is also usually easier to read.

---

## 7. Do not repeat work: caching

If a pure function is called repeatedly with the same arguments, remember the answers (`functools.cache` / `lru_cache`, Phase 4, Lesson 77):

```python
import functools, timeit

def fib_plain(n):
    return n if n < 2 else fib_plain(n - 1) + fib_plain(n - 2)

@functools.lru_cache(maxsize=None)
def fib_cached(n):
    return n if n < 2 else fib_cached(n - 1) + fib_cached(n - 2)

print(fib_plain(20) == fib_cached(20))
plain = min(timeit.repeat(lambda: fib_plain(20), number=3, repeat=3)) / 3
fib_cached(25)                                            # warm the cache once
cached = min(timeit.repeat(lambda: fib_cached(25), number=1000, repeat=3)) / 1000
print(f"fib(20) uncached: {plain * 1e3:.1f} ms | fib(25) from cache: {cached * 1e6:.2f} us")
print(fib_cached.cache_info())
```

```text
True
fib(20) uncached: 0.9 ms | fib(25) from cache: 0.05 us
CacheInfo(hits=3024, misses=26, maxsize=None, currsize=26)
```

The uncached version recomputes the same sub-problems thousands of times (exponential); the cached version computes each once (linear), and then answers from a dictionary lookup.

⚠️ Cache with care:

- The function must be **pure** (the result depends only on the arguments, no side effects).
- Arguments must be **hashable** (no lists or dicts).
- An unbounded cache grows without limit: give long-lived services a `maxsize`.
- Never cache anything that can become stale (database rows, current time) without an expiry.

---

## 8. Local names are slightly faster than global lookups

```python
import timeit

setup = """
import math
def g():
    s = 0
    for i in range(1000):
        s += math.sqrt(i)          # looks up `math`, then `.sqrt`, every iteration
    return s
def l():
    sq = math.sqrt                 # look it up once
    s = 0
    for i in range(1000):
        s += sq(i)
    return s
"""
a = min(timeit.repeat("g()", setup, number=1000, repeat=5)) / 1000
b = min(timeit.repeat("l()", setup, number=1000, repeat=5)) / 1000
print(f"attribute lookup each time {a * 1e6:.0f} us | local alias {b * 1e6:.0f} us")
```

```text
attribute lookup each time 41 us | local alias 36 us
```

About 10 % here. That is real but small, so it matters only inside the hottest loop, as shown by the profiler. Do it there if you must; do not do it everywhere "just in case".

---

## 9. Memory matters too

Time is not the only resource. Large memory use also slows programs (swapping, cache misses) and can crash them.

```python
import sys

print("int:", sys.getsizeof(1), "| 'a':", sys.getsizeof("a"), "| []:", sys.getsizeof([]),
      "| [1,2,3]:", sys.getsizeof([1, 2, 3]), "| {}:", sys.getsizeof({}),
      "| ():", sys.getsizeof(()), "| set():", sys.getsizeof(set()))
print("list of a million:", sys.getsizeof(list(range(1_000_000))), "bytes")
print("range(a million): ", sys.getsizeof(range(1_000_000)), "bytes")
print("generator:        ", sys.getsizeof(x for x in range(1_000_000)), "bytes")
```

```text
int: 28 | 'a': 42 | []: 56 | [1,2,3]: 88 | {}: 64 | (): 40 | set(): 216
list of a million: 8000056 bytes
range(a million):  48 bytes
generator:         192 bytes
```

(Sizes are for 64-bit CPython 3.13 and differ between versions.) Notice:

- `getsizeof` reports the container's **own** size, not the objects inside it (a list stores references; the 1,000,000 integers it points to cost extra).
- A `range` or a generator stores almost nothing, because it produces values **on demand**. If you only iterate once, don't build the list (Phase 3, Lessons 46 and 49).

### `__slots__`: smaller objects

By default every instance carries a `__dict__` for its attributes. Declaring `__slots__` removes that dictionary:

```python
import tracemalloc

class A:
    def __init__(self):
        self.x = 1
        self.y = 2

class B:
    __slots__ = ("x", "y")
    def __init__(self):
        self.x = 1
        self.y = 2

tracemalloc.start()
objs = [A() for _ in range(10_000)]
a = tracemalloc.get_traced_memory()[0]
tracemalloc.stop()

tracemalloc.start()
objs2 = [B() for _ in range(10_000)]
b = tracemalloc.get_traced_memory()[0]
tracemalloc.stop()

print(f"10,000 normal objects: {a / 1e6:.2f} MB | with __slots__: {b / 1e6:.2f} MB")
```

```text
10,000 normal objects: 0.97 MB | with __slots__: 0.57 MB
```

About 40 % less memory. The trade-off: you can no longer add arbitrary attributes, and inheritance needs care. Use it when you create **huge numbers** of small objects, not as a default. (`@dataclass(slots=True)`, Python 3.10+, does it for you.)

### Finding who uses the memory: `tracemalloc`

```python
import tracemalloc

tracemalloc.start()
data = [str(i) * 10 for i in range(50_000)]
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(f"{current / 1e6:.1f} MB currently allocated, peak is at least that: {peak >= current}")
```

```text
4.9 MB currently allocated, peak is at least that: True
```

`tracemalloc.take_snapshot()` can additionally list the *lines of code* that allocated the most. (`tracemalloc` slows the program down, so use it for investigation only.)

---

## 10. Peek at the bytecode: `dis`

When you wonder *why* one form is slower, `dis` shows what the interpreter will execute:

```python
import dis

dis.dis(lambda x: x * 2 + 1)
```

```text
  3           RESUME                   0
              LOAD_FAST                0 (x)
              LOAD_CONST               1 (2)
              BINARY_OP                5 (*)
              LOAD_CONST               2 (1)
              BINARY_OP                0 (+)
              RETURN_VALUE
```

(The line-number column and exact instruction names depend on the Python version.) Each line is a step the interpreter performs; fewer steps in the hot loop usually means faster code. You rarely need `dis`; Lesson 85 used it to prove that `counter += 1` is several steps.

---

## 11. Start-up and import time

A script that runs in 50 ms but takes a second to start is also "slow". Python can report how long each import takes:

```bat
python -X importtime -c "import json"
```

It prints one line per imported module with `self` and `cumulative` times in microseconds, written to **stderr**. Heavy imports (large frameworks) can dominate a short-lived command-line tool; for those, import lazily inside the function that needs the module.

---

## 12. When pure Python is not enough

Once the algorithm is right and the profile shows a hot numeric loop, you have options, roughly in the order to try them:

| Option | Idea | Note |
|--------|------|------|
| **Upgrade Python** | each release tends to be faster than the last | free; test first |
| **NumPy / pandas** | do whole-array operations in compiled code instead of Python loops | usually the biggest win for number crunching |
| **Processes** | split independent chunks across cores (Lesson 88) | start-up/pickling costs |
| **PyPy** | an alternative interpreter with a JIT that can speed up long-running pure-Python code | compatibility with some C extensions varies |
| **Cython / Numba / Rust or C extensions** | compile the hot function | extra tooling |
| **Experimental JIT in CPython 3.13+** | an optional, off-by-default build feature | experimental; do not depend on it yet |

Mention of these is only a map. In real projects, the first four steps in this lesson (measure, profile, right data structure, fewer operations) fix the vast majority of problems without leaving Python.

---

## 13. Two small limits you may hit

```python
import sys, gc

print("recursion limit:", sys.getrecursionlimit())
print("gc thresholds:", gc.get_threshold())
```

```text
recursion limit: 1000
gc thresholds: (2000, 10, 10)
```

- **Recursion limit** (default 1000): deep recursion raises `RecursionError`. Prefer a loop or an explicit stack for deep structures. Raising the limit with `sys.setrecursionlimit` risks crashing the interpreter.
- **Garbage collector thresholds**: the cyclic GC (Phase 2, Lesson 28) runs periodically. Tuning or disabling it (`gc.disable()`, `gc.freeze()`) is an advanced optimisation for very specific workloads, and the thresholds differ between versions. Measure before touching.

---

## 14. A worked example: the whole workflow

A function counts how many words from a list also appear in a big "dictionary" list.

```python
import time, cProfile, pstats, io

def build_data():
    dictionary = [f"word{i}" for i in range(3000)]
    queries = [f"word{i}" for i in range(0, 6000, 2)]
    return dictionary, queries

def count_known(queries, dictionary):
    count = 0
    for q in queries:
        if q in dictionary:                  # list membership: O(n) per query
            count += 1
    return count

dictionary, queries = build_data()

t0 = time.perf_counter()
result = count_known(queries, dictionary)
print(f"result {result} in {(time.perf_counter() - t0) * 1e3:.1f} ms")

pr = cProfile.Profile(); pr.enable(); count_known(queries, dictionary); pr.disable()
out = io.StringIO(); pstats.Stats(pr, stream=out).sort_stats("tottime").print_stats(2)
print("\n".join(l for l in out.getvalue().splitlines() if "count_known" in l or "ncalls" in l))
```

```text
result 1500 in 49.2 ms
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.046    0.046    0.046    0.046 demo.py:8(count_known)
```

The profile says the time is in `count_known` itself, and the line `q in dictionary` is the only suspect. The fix is one line:

```python
def count_known_fast(queries, dictionary):
    known = set(dictionary)                  # convert once
    return sum(1 for q in queries if q in known)
```

```python
import time

def build_data():
    dictionary = [f"word{i}" for i in range(3000)]
    queries = [f"word{i}" for i in range(0, 6000, 2)]
    return dictionary, queries

def count_known(queries, dictionary):
    count = 0
    for q in queries:
        if q in dictionary:
            count += 1
    return count

def count_known_fast(queries, dictionary):
    known = set(dictionary)
    return sum(1 for q in queries if q in known)

dictionary, queries = build_data()
t0 = time.perf_counter(); r1 = count_known(queries, dictionary); t1 = time.perf_counter() - t0
t0 = time.perf_counter(); r2 = count_known_fast(queries, dictionary); t2 = time.perf_counter() - t0
print("same result:", r1 == r2, "|", f"{t1 * 1e3:.1f} ms -> {t2 * 1e3:.2f} ms ({t1 / t2:.0f}x faster)")
```

```text
same result: True | 50.3 ms -> 0.45 ms (111x faster)
```

That is the whole method in miniature: **correctness check** (`same result`), **measure**, **profile**, **fix the biggest cost**, **measure again**.

---

## 15. How performance fits with the rest of this phase

```text
 Slow program
     │
     ├─ mostly WAITING (cpu/wall ratio near 0)  ──► concurrency: threads / asyncio (Lessons 87–98)
     │
     └─ mostly COMPUTING (ratio near 1)
            1. better algorithm / data structure (this lesson)
            2. built-ins, comprehensions, caching, generators
            3. a C-backed library (NumPy ...)
            4. only then: processes (Lesson 88)
```

Processes multiply your hardware; a good algorithm often multiplies your speed by 100× for free. Reach for parallelism **after** the single-core version is sensible.

---

## ✅ Takeaways

- Work in this order: correct → **measure** → find the biggest cost → fix it → measure again → stop when fast enough.
- `time.perf_counter()` for whole runs, `timeit` (best of repeats) for snippets, `cProfile` to find the hot function (`tottime` vs `cumtime`), `tracemalloc` for memory.
- The biggest wins are algorithmic: **`set`/`dict` for membership** (about 14,000× faster than a list at 100k items), `deque` for queues, `bisect` for sorted data, convert once outside loops.
- Built-ins (`sum`, `any`, `sorted`), comprehensions, `join` and generators beat hand-written loops; `map(lambda ...)` is not faster than a comprehension.
- Cache pure functions with `lru_cache`/`cache` (hashable arguments, bounded size, no stale data).
- Memory counts: iterate lazily (`range`, generators), use `__slots__` only for huge numbers of small objects.
- Micro-optimisations (local aliases) give small gains; apply them only to the profiler's hottest loop.
- If it is still not fast: NumPy, processes, a newer Python, PyPy, or compiled extensions, after the algorithm is sound.

---

## 🎯 Checkpoint 99

**Q1**

```python
import sys
print(sys.getsizeof(range(10**9)) == sys.getsizeof(range(10)))
```

**Q2**

```python
names = ["a", "b", "c"]
lookup = set(names)
print("b" in names, "b" in lookup, "z" in lookup)
```

**Q3**

```python
import functools

calls = 0

@functools.lru_cache(maxsize=None)
def f(x):
    global calls
    calls += 1
    return x * 2

f(1); f(2); f(1); f(1)
print(calls, f.cache_info().hits)
```

**Q4**

```python
from collections import deque

d = deque([1, 2, 3])
d.appendleft(0)
print(d.popleft(), d.pop(), list(d))
```

**Q5 — explain in words:** A loop checks `if item in big_list` for 100,000 items against a list of 100,000 elements. What is the cost, and what is the one-line fix?

**Q6 — explain in words:** In a `cProfile` report, what is the difference between `tottime` and `cumtime`? Which would you sort by to find a function whose own code is slow, and which to find an expensive call tree?

**Q7 — explain in words:** Why take the *minimum* of several `timeit` repeats rather than the average?

**Q8 — explain in words:** Your colleague spends a day replacing `math.sqrt` calls with local aliases to save 10 % in a function the profiler says accounts for 2 % of the run time. What do you tell them?

**Q9 — explain in words:** When would you reach for a process pool for a slow computation, and what should you have tried first?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
True
```

A `range` stores only start, stop and step, so its size does not depend on its length.

**Q2**

```text
True True False
```

**Q3**

```text
2 2
```

`f` ran for `x=1` and `x=2` only (2 real calls); the two later calls with `1` were cache hits (2 hits).

**Q4**

```text
0 3 [1, 2]
```

`appendleft(0)` gives `[0, 1, 2, 3]`; `popleft()` returns `0`, `pop()` returns `3`, leaving `[1, 2]`.

**Q5**

Each `in` scans the list: up to 100,000 comparisons × 100,000 items = about 10 billion operations (O(n × m)). Fix: build a set once before the loop (`known = set(big_list)`) and test `item in known`, which is O(1) on average, so the whole loop becomes roughly O(n + m).

**Q6**

`tottime` is time spent inside the function's own code, excluding calls to other functions; `cumtime` includes the time of everything it called. Sort by `tottime` to find a function whose own code is slow; sort by `cumtime` to find which top-level call (and its subtree) is expensive.

**Q7**

Noise from the operating system, other processes and caches can only make a measurement slower, never faster than the true cost. The minimum is therefore the best estimate of the code's real speed; an average is dragged upward by interruptions.

**Q8**

Optimising a function that is 2 % of the run time can improve the total by at most 2 % (and 10 % of that is 0.2 %), which is nothing, and it made the code harder to read. Profile first and work on the function that actually dominates the time; apply micro-optimisations only to the profiler's hottest loop and only if they measurably help.

**Q9**

When the work is CPU-bound, splittable into independent chunks that are each large enough to outweigh process start-up and pickling costs, and there are several cores available. First try: confirming it really is CPU-bound (cpu/wall ratio), a better algorithm or data structure, built-ins/comprehensions, caching, and a C-backed library such as NumPy.

</details>

**Next: The Phase 5 Capstone Challenges. Eleven exercises that combine threads, processes, `asyncio` and profiling. Write, run and verify each one.**

---

# 🏁 Phase 5 Capstone Challenges

These combine ideas from several lessons. Try each one **before** opening the hints. Run your code, don't just read it. Concurrency bugs only show up when you run things, and several of these deliberately make a bug appear so you can see it. Exact timings will differ on your machine, so every solution below prints **yes/no checks** (such as "same answer: True") rather than relying on a particular number of seconds. Where a solution uses processes, remember the `if __name__ == "__main__":` guard.

### Challenge 1 — A race-condition lab (Lessons 84, 85, 87)

Start 4 threads that each add 1 to a counter 500 times, in three versions: **(a)** a shared counter with a read-modify-write that has `time.sleep(0)` between the read and the write; **(b)** the same with a `threading.Lock`; **(c)** no shared state at all: each thread counts locally and *returns* its count, and you sum them. Show that (a) loses updates and (b) and (c) do not.

### Challenge 2 — Parallel SAP calls with retries (Lessons 87, 89)

Simulate `call_rfc(name, delay)` so that some functions fail on their first attempts with `ConnectionError` and one function **never** works. Run a batch of five calls in a `ThreadPoolExecutor` with 3 workers. Collect successes and failures with `as_completed`; retry **only the failures**, for up to 3 rounds, with a small back-off between rounds. Report what succeeded, what was abandoned, and how many attempts each function needed.

### Challenge 3 — A queue pipeline (Lesson 87)

A producer thread pushes 12 text documents into a **bounded** `queue.Queue`. Three worker threads upper-case each document and count its words, putting results on a second queue. Stop the workers with sentinels, call `task_done()` in a `finally`, and print the (sorted) results. Prove that every thread has ended.

### Challenge 4 — Counting primes with processes (Lessons 86, 88, 89)

Split the range `0 … 200 000` into chunks and count primes with plain pure-Python code, first sequentially and then with a `ProcessPoolExecutor`. Check that both give the same answer and print the timings. Make sure the script is safe on Windows.

### Challenge 5 — Is it CPU-bound or I/O-bound? (Lesson 86)

Write `classify(fn)` that runs `fn` once, measures wall time (`perf_counter`) and CPU time (`process_time`), and returns `"I/O-bound"`, `"CPU-bound"`, `"mixed"` or `"too short to tell"`. Test it on four functions: one that sleeps, one that computes, one that does both, and a trivial one.

### Challenge 6 — An async fetch simulator (Lessons 90, 93, 94)

Simulate seven URLs: most succeed after different delays, one is too slow, one returns an error. Write `async def fetch_all(urls, limit=3, timeout=0.4)` that runs them concurrently with a **`Semaphore`** limiting concurrency, a **per-URL timeout**, and a `TaskGroup`, recording each outcome as data (`ok`, `timeout` or `error`) instead of raising. Show that the peak concurrency never exceeds the limit and that the whole batch is quicker than sequential.

### Challenge 7 — `TaskGroup` cancellation (Lesson 93)

Start four tasks in a `TaskGroup`: one quick, two that would run for five seconds, and one that raises `ValueError` after 50 ms. Each task logs when it starts, finishes, is cancelled, and leaves its `finally`. Catch the failure with `except*`, then show which tasks were cancelled and print the (sorted) log.

### Challenge 8 — An async queue with graceful shutdown (Lesson 94)

Write a producer that puts 12 numbers on a bounded `asyncio.Queue` and three consumer tasks that square them. When the producer is done, wait for `queue.join()`, then **cancel** the idle consumers. Each consumer must print a message when it is stopped and **re-raise** `CancelledError`. Verify that all items were processed and that the work was shared.

### Challenge 9 — An async generator inside an async context manager (Lessons 95, 96)

Write a `Session` class with `__aenter__`/`__aexit__` that records opening and closing. Write an async generator `paged_items(session)` that fetches pages (`[a,b,c]`, `[d,e,f]`, `[g]`) lazily and yields one flat stream of items. Write `first_n(session, n)` that takes only the first `n` items and uses `contextlib.aclosing`. Prove that the generator is lazy (page 3 is never fetched for `first_n(…, 4)`) and that the session is closed.

### Challenge 10 — Keep the event loop responsive (Lessons 88, 94)

Run a heartbeat task that ticks every 50 ms. In one scenario call a blocking function (0.3 s) **directly** inside a coroutine; in the other use `asyncio.to_thread`. In both, also run a CPU-heavy function in a **process pool** via `run_in_executor`. Measure the **longest gap between heartbeat ticks** in each case and show that the direct call freezes the loop while the offloaded version does not.

### Challenge 11 — Profile, then optimise (Lesson 99)

Given `find_duplicates_slow(records)` (a function that finds repeated e-mail addresses using `list.count` inside a loop), use `cProfile` to find where the time goes, rewrite it with `collections.Counter`, and prove: same duplicates, at least 10× faster.

<details>
<summary><b>Show hints and answers</b></summary>

**Challenge 1**

```python
import threading
import time

THREADS, PER_THREAD = 4, 500
EXPECTED = THREADS * PER_THREAD


def run(worker):
    """Start THREADS threads running worker(n); return the list of their return slots."""
    results = [None] * THREADS
    def target(i):
        results[i] = worker(PER_THREAD)
    ts = [threading.Thread(target=target, args=(i,)) for i in range(THREADS)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    return results


# 1. Unsafe: shared counter, read-modify-write with a forced switch point
unsafe_counter = 0

def unsafe(n):
    global unsafe_counter
    for _ in range(n):
        tmp = unsafe_counter
        time.sleep(0)                 # give another thread a chance to run
        unsafe_counter = tmp + 1


# 2. Fixed with a lock
safe_counter = 0
lock = threading.Lock()

def locked(n):
    global safe_counter
    for _ in range(n):
        with lock:
            tmp = safe_counter
            time.sleep(0)
            safe_counter = tmp + 1


# 3. No shared state: each thread counts locally and RETURNS its count
def local_count(n):
    count = 0
    for _ in range(n):
        count += 1
    return count


if __name__ == "__main__":
    run(unsafe)
    print("unsafe version lost updates:", unsafe_counter < EXPECTED)

    run(locked)
    print("with lock:", safe_counter, "| correct:", safe_counter == EXPECTED)

    partials = run(local_count)
    print("no shared state:", sum(partials), "| correct:", sum(partials) == EXPECTED, "| partials:", partials)
```

```text
unsafe version lost updates: True
with lock: 2000 | correct: True
no shared state: 2000 | correct: True | partials: [500, 500, 500, 500]
```

The forced `time.sleep(0)` guarantees a thread switch between the read and the write, so threads overwrite each other's updates (the plain `+= 1` version often survives on recent Python versions by luck, Lesson 85, so we make the race visible on purpose). The lock turns the read-modify-write into one indivisible step. The third version is usually the best design: **no shared mutable state**, each worker returns a result, and the main thread combines them.

**Challenge 2**

```python
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

# Which calls fail on which attempt (so the demo is deterministic)
FAILS_UNTIL = {"RFC_READ_TABLE": 2, "BAPI_MATERIAL_GETLIST": 1, "BAPI_PO_GETDETAIL": 99}   # name -> attempts that fail
attempts: dict[str, int] = {}

def call_rfc(name: str, delay: float) -> str:
    """Pretend SAP call: sleeps, and fails the first few attempts for some functions."""
    attempts[name] = attempts.get(name, 0) + 1
    time.sleep(delay)
    if attempts[name] <= FAILS_UNTIL.get(name, 0):
        raise ConnectionError(f"{name}: connection reset (attempt {attempts[name]})")
    return f"{name} ok"

CALLS = {
    "BAPI_USER_GET_DETAIL": 0.10,
    "BAPI_MATERIAL_GETLIST": 0.15,
    "RFC_READ_TABLE": 0.12,
    "BAPI_PO_GETDETAIL": 0.08,
    "BAPI_CUSTOMER_GETLIST": 0.10,
}

def run_batch(calls: dict[str, float], max_attempts: int = 3, workers: int = 3):
    results: dict[str, str] = {}
    pending = dict(calls)
    failed: dict[str, float] = {}
    for round_no in range(1, max_attempts + 1):
        failed = {}
        with ThreadPoolExecutor(max_workers=workers) as ex:
            futures = {ex.submit(call_rfc, name, delay): name for name, delay in pending.items()}
            for fut in as_completed(futures):
                name = futures[fut]
                try:
                    results[name] = fut.result()
                except ConnectionError:
                    failed[name] = pending[name]
        print(f"round {round_no}: ok so far={len(results)}, failed={sorted(failed)}")
        if not failed:
            break
        pending = failed
        time.sleep(0.05 * round_no)           # simple back-off between rounds
    return results, failed                     # failed = still failing after every attempt

if __name__ == "__main__":
    t0 = time.perf_counter()
    results, gave_up = run_batch(CALLS)
    elapsed = time.perf_counter() - t0
    print("results:", sorted(results.values()))
    print("gave up on:", sorted(gave_up))
    print("attempts:", dict(sorted(attempts.items())))
    print("faster than doing everything one by one once:", elapsed < sum(CALLS.values()) * 3)
```

```text
round 1: ok so far=2, failed=['BAPI_MATERIAL_GETLIST', 'BAPI_PO_GETDETAIL', 'RFC_READ_TABLE']
round 2: ok so far=3, failed=['BAPI_PO_GETDETAIL', 'RFC_READ_TABLE']
round 3: ok so far=4, failed=['BAPI_PO_GETDETAIL']
results: ['BAPI_CUSTOMER_GETLIST ok', 'BAPI_MATERIAL_GETLIST ok', 'BAPI_USER_GET_DETAIL ok', 'RFC_READ_TABLE ok']
gave up on: ['BAPI_PO_GETDETAIL']
attempts: {'BAPI_CUSTOMER_GETLIST': 1, 'BAPI_MATERIAL_GETLIST': 2, 'BAPI_PO_GETDETAIL': 3, 'BAPI_USER_GET_DETAIL': 1, 'RFC_READ_TABLE': 3}
faster than doing everything one by one once: True
```

Each round builds a new executor for only the still-failing calls; `BAPI_MATERIAL_GETLIST` needed 2 attempts, `RFC_READ_TABLE` 3, and `BAPI_PO_GETDETAIL` never worked, so it is reported as abandoned instead of crashing the batch. The `{future: name}` dictionary tells us which call each future belongs to. In real code, catch the specific exceptions you consider retryable (like `ConnectionError`), not everything. The shared `attempts` dictionary is updated from several threads; for the simulation that is harmless because each name is touched by only one task per round, but a real counter would need a lock.

**Challenge 3**

```python
import queue
import threading

NUM_WORKERS = 3
docs = [f"document number {i} " + "word " * (i % 5) for i in range(12)]

tasks: queue.Queue = queue.Queue(maxsize=4)     # bounded: producer waits if workers fall behind
results: queue.Queue = queue.Queue()
STOP = None                                      # sentinel: one per worker

def producer():
    for i, text in enumerate(docs):
        tasks.put((i, text))                     # blocks when the queue is full
    for _ in range(NUM_WORKERS):
        tasks.put(STOP)

def worker():
    while True:
        item = tasks.get()
        try:
            if item is STOP:
                return
            i, text = item
            results.put((i, text.upper().strip(), len(text.split())))
        finally:
            tasks.task_done()                    # ALWAYS, even for the sentinel and on errors

if __name__ == "__main__":
    workers = [threading.Thread(target=worker, name=f"w{i}") for i in range(NUM_WORKERS)]
    prod = threading.Thread(target=producer, name="producer")
    for t in workers + [prod]:
        t.start()
    prod.join()
    tasks.join()                                 # every item and sentinel has been processed
    for t in workers:
        t.join()

    collected = []
    while not results.empty():
        collected.append(results.get())
    collected.sort()                             # arrival order is not guaranteed
    print("processed:", len(collected), "documents")
    for i, text, n in collected[:4]:
        print(i, repr(text), n)
    print("all workers stopped:", not any(t.is_alive() for t in workers))
```

```text
processed: 12 documents
0 'DOCUMENT NUMBER 0' 3
1 'DOCUMENT NUMBER 1 WORD' 4
2 'DOCUMENT NUMBER 2 WORD WORD' 5
3 'DOCUMENT NUMBER 3 WORD WORD WORD' 6
all workers stopped: True
```

Three details matter: the queue is **bounded** (`maxsize=4`), so the producer waits if the workers fall behind; there is **one sentinel per worker**; and `task_done()` is in `finally`, so `tasks.join()` can never hang because of a worker that raised. Results arrive in arbitrary order, hence `collected.sort()`.

**Challenge 4**

```python
import time
from concurrent.futures import ProcessPoolExecutor


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def count_primes(bounds: tuple[int, int]) -> int:
    lo, hi = bounds
    return sum(1 for n in range(lo, hi) if is_prime(n))


def make_chunks(limit: int, size: int) -> list[tuple[int, int]]:
    return [(lo, min(lo + size, limit)) for lo in range(0, limit, size)]


if __name__ == "__main__":                       # mandatory on Windows
    LIMIT, SIZE = 200_000, 25_000
    chunks = make_chunks(LIMIT, SIZE)
    print("chunks:", len(chunks), "first:", chunks[0], "last:", chunks[-1])

    t0 = time.perf_counter()
    sequential = sum(count_primes(c) for c in chunks)
    t_seq = time.perf_counter() - t0

    t0 = time.perf_counter()
    with ProcessPoolExecutor() as ex:            # default: one worker per core
        parallel = sum(ex.map(count_primes, chunks))
    t_par = time.perf_counter() - t0

    print("primes below", LIMIT, ":", parallel)
    print("same as sequential:", parallel == sequential)
    print(f"sequential {t_seq:.2f}s, processes {t_par:.2f}s")
```

```text
chunks: 8 first: (0, 25000) last: (175000, 200000)
primes below 200000 : 17984
same as sequential: True
sequential 0.49s, processes 0.28s
```

The answer 17,984 is the number of primes below 200,000. The work is cut into 8 chunks of 25,000 numbers: big enough that the cost of sending a chunk to a worker is small compared with the computation. Your speed-up depends on your core count; on a single-core machine it may even be slower. `is_prime` and `count_primes` are top-level functions so they can be pickled, and the executor is created under the `__main__` guard.

**Challenge 5**

```python
import time


def measure(fn, *args):
    """Return (wall_seconds, cpu_seconds) for one call of fn."""
    w0, c0 = time.perf_counter(), time.process_time()
    fn(*args)
    return time.perf_counter() - w0, time.process_time() - c0


def classify(fn, *args, io_below: float = 0.2, cpu_above: float = 0.8) -> str:
    wall, cpu = measure(fn, *args)
    if wall < 0.01:
        return "too short to tell"
    ratio = cpu / wall
    if ratio < io_below:
        return "I/O-bound"
    if ratio > cpu_above:
        return "CPU-bound"
    return "mixed"


def waits():
    time.sleep(0.3)

def computes():
    sum(i * i for i in range(1_500_000))

def mixed():
    time.sleep(0.15)
    t_end = time.perf_counter() + 0.15       # busy for 0.15 s of wall time
    while time.perf_counter() < t_end:
        pass

def tiny():
    return 1 + 1


if __name__ == "__main__":
    for fn in (waits, computes, mixed, tiny):
        print(f"{fn.__name__:9} -> {classify(fn)}")
```

```text
waits     -> I/O-bound
computes  -> CPU-bound
mixed     -> mixed
tiny      -> too short to tell
```

`cpu / wall` near 0 means waiting, near 1 means computing, in between is mixed (Lesson 86). The "too short to tell" guard avoids dividing by a tiny, noisy number for functions that finish in microseconds.

**Challenge 6**

```python
import asyncio
import time

# Simulated remote services: url -> (delay, behaviour)
SITE = {
    "https://a.example/1": (0.10, "ok"),
    "https://a.example/2": (0.20, "ok"),
    "https://a.example/3": (1.00, "ok"),          # too slow: will time out
    "https://a.example/4": (0.05, "error"),
    "https://a.example/5": (0.15, "ok"),
    "https://a.example/6": (0.10, "ok"),
    "https://a.example/7": (0.25, "ok"),
}

stats = {"now": 0, "peak": 0}

async def fetch(url: str) -> str:
    delay, behaviour = SITE[url]
    stats["now"] += 1
    stats["peak"] = max(stats["peak"], stats["now"])
    try:
        await asyncio.sleep(delay)
        if behaviour == "error":
            raise ConnectionError("server returned 500")
        return f"body of {url[-1]}"
    finally:
        stats["now"] -= 1


async def fetch_all(urls, limit: int = 3, timeout: float = 0.4) -> dict[str, tuple[str, str]]:
    sem = asyncio.Semaphore(limit)
    results: dict[str, tuple[str, str]] = {}

    async def guarded(url: str) -> None:
        async with sem:
            try:
                async with asyncio.timeout(timeout):
                    results[url] = ("ok", await fetch(url))
            except TimeoutError:
                results[url] = ("timeout", f"no answer within {timeout}s")
            except ConnectionError as e:
                results[url] = ("error", str(e))

    async with asyncio.TaskGroup() as tg:
        for url in urls:
            tg.create_task(guarded(url))
    return results


async def main():
    t0 = time.perf_counter()
    results = await fetch_all(list(SITE))
    elapsed = time.perf_counter() - t0
    for url in sorted(results):
        status, detail = results[url]
        print(f"{url[-1]} {status:8} {detail}")
    print("peak concurrency:", stats["peak"], "(limit 3)")
    print("quicker than sequential:", elapsed < sum(min(d, 0.4) for d, _ in SITE.values()))

asyncio.run(main())
```

```text
1 ok       body of 1
2 ok       body of 2
3 timeout  no answer within 0.4s
4 error    server returned 500
5 ok       body of 5
6 ok       body of 6
7 ok       body of 7
peak concurrency: 3 (limit 3)
quicker than sequential: True
```

The semaphore is acquired **outside** the timeout, so a task's 0.4 s only counts once it is actually running (not while it waits for a free slot). `asyncio.timeout` cancels the slow URL for real. Each `guarded` call converts failures into data, so the `TaskGroup` never sees an exception and every URL gets its result. `peak concurrency: 3` proves the limit works. (`stats` is touched only between awaits, so no lock is needed.)

**Challenge 7**

```python
import asyncio

log: list[str] = []

async def worker(name: str, seconds: float, fail: bool = False) -> str:
    log.append(f"{name}: start")
    try:
        await asyncio.sleep(seconds)
        if fail:
            raise ValueError(f"{name} failed")
        log.append(f"{name}: finished normally")
        return name
    except asyncio.CancelledError:
        log.append(f"{name}: cancelled, cleaning up")
        raise                                     # always re-raise
    finally:
        log.append(f"{name}: finally")


async def main():
    tasks = []
    try:
        async with asyncio.TaskGroup() as tg:
            tasks.append(tg.create_task(worker("quick", 0.01), name="quick"))
            tasks.append(tg.create_task(worker("slow-1", 5), name="slow-1"))
            tasks.append(tg.create_task(worker("slow-2", 5), name="slow-2"))
            tasks.append(tg.create_task(worker("bad", 0.05, fail=True), name="bad"))
    except* ValueError as eg:
        print("caught:", [str(e) for e in eg.exceptions])

    print("cancelled:", {t.get_name(): t.cancelled() for t in tasks})
    print("quick result:", tasks[0].result())
    for line in sorted(log):
        print(" ", line)

asyncio.run(main())
```

```text
caught: ['bad failed']
cancelled: {'quick': False, 'slow-1': True, 'slow-2': True, 'bad': False}
quick result: quick
  bad: finally
  bad: start
  quick: finally
  quick: finished normally
  quick: start
  slow-1: cancelled, cleaning up
  slow-1: finally
  slow-1: start
  slow-2: cancelled, cleaning up
  slow-2: finally
  slow-2: start
```

When `bad` raised, the group cancelled both `slow` tasks; their `except CancelledError` and `finally` blocks ran, they re-raised, and the group then raised an `ExceptionGroup` containing only the real error, caught with `except*`. `quick` had already finished normally and keeps its result. The log is sorted so the output is stable; in real time the order is `quick` finishing, `bad` failing, then the cancellations.

**Challenge 8**

```python
import asyncio

NUM_WORKERS = 3
processed: list[tuple[str, int]] = []

async def producer(q: asyncio.Queue, n: int):
    for i in range(n):
        await q.put(i)                         # waits when the queue is full (back-pressure)
        await asyncio.sleep(0.005)

async def consumer(name: str, q: asyncio.Queue):
    try:
        while True:
            item = await q.get()
            try:
                await asyncio.sleep(0.02)       # pretend work
                processed.append((name, item * item))
            finally:
                q.task_done()
    except asyncio.CancelledError:
        print(f"{name}: stopping cleanly")       # cleanup here, then re-raise
        raise

async def main():
    q: asyncio.Queue = asyncio.Queue(maxsize=5)
    workers = [asyncio.create_task(consumer(f"w{i}", q), name=f"w{i}") for i in range(NUM_WORKERS)]
    await producer(q, 12)
    await q.join()                              # wait until every item has been processed
    for w in workers:
        w.cancel()                              # now stop the (idle) workers
    results = await asyncio.gather(*workers, return_exceptions=True)
    print("workers ended with:", sorted(type(r).__name__ for r in results))
    print("items processed:", len(processed))
    print("results:", sorted(v for _, v in processed))
    print("work was shared:", len({name for name, _ in processed}) > 1)

asyncio.run(main())
```

```text
w0: stopping cleanly
w1: stopping cleanly
w2: stopping cleanly
workers ended with: ['CancelledError', 'CancelledError', 'CancelledError']
items processed: 12
results: [0, 1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121]
work was shared: True
```

`queue.join()` returns when every item has had `task_done()` called, which proves the work is finished; only then are the idle consumers cancelled. `task_done()` sits in a `finally` so a failing item cannot leave `join()` hanging. Each consumer cleans up and **re-raises** `CancelledError`, so `gather(..., return_exceptions=True)` reports `CancelledError` for all three. (Python 3.13 also offers `Queue.shutdown()`, but cancelling after `join()` works on every version.)

**Challenge 9**

```python
import asyncio
from contextlib import aclosing, asynccontextmanager

events: list[str] = []
DATA = {1: ["a", "b", "c"], 2: ["d", "e", "f"], 3: ["g"]}

class Session:
    """Async context manager that records when it opens and closes."""
    def __init__(self, name: str):
        self.name = name
        self.pages_fetched: list[int] = []
        self.closed = False

    async def __aenter__(self):
        await asyncio.sleep(0.01)
        events.append(f"open {self.name}")
        return self

    async def __aexit__(self, exc_type, exc, tb):
        await asyncio.sleep(0.01)
        self.closed = True
        events.append(f"close {self.name}")
        return False

    async def get_page(self, page: int) -> list[str]:
        self.pages_fetched.append(page)
        await asyncio.sleep(0.01)
        return DATA.get(page, [])


async def paged_items(session: Session):
    """Async generator: one flat stream of items, fetching pages lazily."""
    page = 1
    while True:
        items = await session.get_page(page)
        if not items:
            return
        for item in items:
            yield item
        page += 1


async def first_n(session: Session, n: int) -> list[str]:
    out = []
    async with aclosing(paged_items(session)) as stream:    # deterministic cleanup
        async for item in stream:
            out.append(item)
            if len(out) == n:
                break
    return out


async def main():
    async with Session("s1") as s:
        print("first 4:", await first_n(s, 4))
        print("pages fetched:", s.pages_fetched)
    print("session closed:", s.closed)

    async with Session("s2") as s2:
        everything = [x async for x in paged_items(s2)]
    print("all items:", everything, "| pages fetched:", s2.pages_fetched)
    print("events:", events)

asyncio.run(main())
```

```text
first 4: ['a', 'b', 'c', 'd']
pages fetched: [1, 2]
session closed: True
all items: ['a', 'b', 'c', 'd', 'e', 'f', 'g'] | pages fetched: [1, 2, 3, 4]
events: ['open s1', 'close s1', 'open s2', 'close s2']
```

Asking for 4 items touched pages 1 and 2 only: the generator is lazy. `aclosing` guarantees the generator is closed when the block ends, even though we broke out early, and the `async with Session(...)` guarantees `close` runs afterwards (the events list shows the order). The second part drains the whole stream, so page 4 (an empty page) is fetched to discover the end.

**Challenge 10**

```python
import asyncio
import time
from concurrent.futures import ProcessPoolExecutor


def blocking_sap_call(seconds: float) -> str:
    time.sleep(seconds)                  # a blocking client library would sit here
    return "sap reply"


def cpu_heavy(n: int) -> int:
    total = 0
    for i in range(n):
        total += i * i
    return total


async def heartbeat(ticks: list[float], stop: asyncio.Event, interval: float = 0.05):
    while not stop.is_set():
        ticks.append(time.perf_counter())
        try:
            await asyncio.wait_for(stop.wait(), timeout=interval)
        except TimeoutError:
            pass


async def scenario(blocking: bool, pool: ProcessPoolExecutor) -> float:
    """Return the longest gap (seconds) between two heartbeat ticks."""
    ticks: list[float] = []
    stop = asyncio.Event()
    hb = asyncio.create_task(heartbeat(ticks, stop))
    await asyncio.sleep(0)                           # let the heartbeat start

    loop = asyncio.get_running_loop()
    if blocking:
        blocking_sap_call(0.3)                       # ❌ called directly: freezes the loop
        reply = "sap reply"
    else:
        reply = await asyncio.to_thread(blocking_sap_call, 0.3)       # ✅ off the loop
    cpu = await loop.run_in_executor(pool, cpu_heavy, 300_000)        # ✅ in another process

    stop.set()
    await hb
    assert reply == "sap reply" and cpu == sum(i * i for i in range(300_000))
    return max(b - a for a, b in zip(ticks, ticks[1:]))


async def main():
    with ProcessPoolExecutor(max_workers=1) as pool:
        await asyncio.get_running_loop().run_in_executor(pool, abs, -1)    # warm up the worker process
        bad = await scenario(True, pool)
        good = await scenario(False, pool)
    print("longest freeze when the loop was blocked: ", "at least 0.25 s" if bad >= 0.25 else f"{bad:.2f} s")
    print("longest freeze when work was offloaded:   ", "under 0.15 s" if good < 0.15 else f"{good:.2f} s")

if __name__ == "__main__":                       # mandatory: a process pool is used
    asyncio.run(main())
```

```text
longest freeze when the loop was blocked:  at least 0.25 s
longest freeze when work was offloaded:    under 0.15 s
```

Calling the blocking function directly froze the loop for the full 0.3 s: the heartbeat could not tick during that time, so its longest gap was at least 0.25 s. With `to_thread` the loop stayed free and the ticks continued every ~50 ms. The CPU-heavy function went to a **process pool**; we warm the pool up first so process start-up does not distort the measurement. We compare the *longest gap* instead of counting ticks because gaps are robust across start methods and machines.

**Challenge 11**

```python
import cProfile
import io
import pstats
import random
import time
from collections import Counter


def make_records(n: int) -> list[str]:
    random.seed(7)
    return [f"user{random.randrange(n // 3)}@example.com" for _ in range(n)]


# --- the slow version -------------------------------------------------------
def normalise(email: str) -> str:
    return email.strip().lower()

def find_duplicates_slow(records: list[str]) -> list[str]:
    cleaned = [normalise(r) for r in records]
    dups = []
    for item in cleaned:
        if cleaned.count(item) > 1 and item not in dups:      # O(n) twice per item
            dups.append(item)
    return dups


# --- the fix: one pass with a Counter ---------------------------------------
def find_duplicates_fast(records: list[str]) -> list[str]:
    counts = Counter(normalise(r) for r in records)
    return [item for item, c in counts.items() if c > 1]


if __name__ == "__main__":
    records = make_records(3000)

    pr = cProfile.Profile()
    pr.enable()
    slow_result = find_duplicates_slow(records)
    pr.disable()
    stats = pstats.Stats(pr, stream=io.StringIO()).sort_stats("tottime")
    hottest = stats.fcn_list[0]                  # (file, line, name) of the biggest own-time function
    print("hottest function:", hottest[2])

    t0 = time.perf_counter(); find_duplicates_slow(records); t_slow = time.perf_counter() - t0
    t0 = time.perf_counter(); fast_result = find_duplicates_fast(records); t_fast = time.perf_counter() - t0

    print("same duplicates:", sorted(slow_result) == sorted(fast_result), f"({len(fast_result)} of them)")
    print("at least 10x faster:", t_slow / t_fast >= 10)
    print(f"slow {t_slow * 1e3:.1f} ms -> fast {t_fast * 1e3:.2f} ms")
```

```text
hottest function: <method 'count' of 'list' objects>
same duplicates: True (781 of them)
at least 10x faster: True
slow 97.9 ms -> fast 0.56 ms
```

The profiler shows that nearly all the time is inside `list.count`, called once per element: O(n²) work hidden in an innocent-looking line. One pass with `Counter` makes it O(n). The check "same duplicates" comes first: a faster function that returns different results is just a bug. (Your millisecond figures will differ; the ratio is what matters. Notice that `if cleaned.count(item) > 1 and item not in dups` was *two* hidden linear scans per item.)

</details>

---

# ✅ Phase 5 Exit Checklist

Tick each item only when you can **explain it aloud** and **write a small example without looking**.

**Part 1 — The mental model**
- [ ] 84. I can explain processes vs threads (memory, start-up cost, communication), concurrency vs parallelism, and preemptive vs cooperative multitasking, and I can prove with a tiny example that a child process works on a copy of the data.
- [ ] 85. I can explain what the GIL is and why it exists, what releases it (waiting) and what does not (pure-Python computation), why `counter += 1` is not atomic (I can show it with `dis`), and that free-threaded builds still need locks.
- [ ] 86. I can tell CPU-bound from I/O-bound work using the cpu/wall ratio (`process_time` vs `perf_counter`), name the right tool for each, and explain why parallel speed-up is limited (Amdahl, overhead).

**Part 2 — Classic concurrency**
- [ ] 87. I can start, join and name threads, pass arguments correctly (not `target=fn()`), capture thread exceptions, protect shared data with `Lock`/`RLock`, avoid deadlock, stop a thread with an `Event`, and build a producer/consumer with `queue.Queue`, `Semaphore`, and `task_done`.
- [ ] 88. I can use `Process` and `Pool` correctly on Windows (the `__main__` guard, `spawn` semantics), explain pickling limits, share data with return values, `Queue`, `Pipe`, `Value`/`Array` and `Manager`, and say when processes are *not* worth it.
- [ ] 89. I can use `ThreadPoolExecutor` and `ProcessPoolExecutor` with `submit`, `map`, `as_completed`, `wait`, timeouts, `cancel`, callbacks and `shutdown`, collect successes and failures separately, and recognise `BrokenProcessPool`.

**Part 3 — `asyncio`**
- [ ] 90. I can explain the single-thread event-loop model, run a program with `asyncio.run`, show that `gather` overlaps waits while sequential awaits do not, and explain why blocking calls (`time.sleep`, `requests`) break everything.
- [ ] 91. I know the `async`/`await` rules: calling an `async def` returns a coroutine, `await` only works in `async def`, forgetting `await` gives a `never awaited` warning, `await` in a loop is sequential, and `asyncio.run` cannot be nested.
- [ ] 92. I can explain what a coroutine object is, how `send`/`StopIteration` drive it, how a suspended `await` travels up to the loop, and I can read the mini event loop.
- [ ] 93. I can use `create_task`, `gather` (including `return_exceptions`), `TaskGroup` with `except*`, `timeout`/`wait_for`, `cancel` (and re-raise `CancelledError`), `shield`, `as_completed`/`wait`, and I keep references to background tasks.
- [ ] 94. I can explain one turn of the event loop, use `to_thread`/`run_in_executor` for blocking and CPU work, call into the loop from other threads safely, and use `Semaphore`, `Lock`, `Event` and `Queue` from `asyncio`.
- [ ] 95. I can write and consume async generators (`async for`, async comprehensions, `anext`/`aiter`), explain why cleanup after `break` is deferred, and use `aclosing`.
- [ ] 96. I can write async context managers (`__aenter__`/`__aexit__`, `@asynccontextmanager` with `try/finally`), stack them, use `AsyncExitStack`, and explain that cleanup runs on cancellation.
- [ ] 97. I can recognise and fix the common async mistakes: missing `await`, blocking the loop, sequential awaits, orphaned tasks, swallowed `CancelledError`, unbounded concurrency, threading locks in async code, races across `await`.
- [ ] 98. I can choose between threads, `asyncio` and processes with evidence, design a mixed system (event loop + thread pool + process pool), and explain what async does and does not speed up.

**Part 4 — Performance**
- [ ] 99. I can follow *correct → measure → profile → fix → measure*, use `timeit`, `cProfile`, `tracemalloc` and `dis`, choose the right data structure (`set` for membership, `deque` for queues, `bisect`), use built-ins, comprehensions, `join`, `lru_cache`, generators and `__slots__` sensibly, and explain why micro-optimisations rarely matter.

**Phase 5 is complete when every box is ticked and Capstone Challenges 1–11 run correctly.**

---

# 📌 Phase 5 Quick Reference

### Which tool?

| The slow part is… | Few waits (dozens) | Very many waits / server | Computing (pure Python) |
|-------------------|--------------------|--------------------------|--------------------------|
| Use | `ThreadPoolExecutor` | `asyncio` | `ProcessPoolExecutor` (after fixing the algorithm) |
| Why | simple, works with blocking libraries | tasks are tiny; real cancellation and timeouts | each process has its own GIL |
| Blocking library inside | fine | `await asyncio.to_thread(fn, ...)` | fine (picklable) |

```text
 measure first:   cpu_time / wall_time  ≈ 0 → waiting     ≈ 1 → computing
```

### Threads

```python
import threading, queue

t = threading.Thread(target=fn, args=(1, 2), name="worker", daemon=False)
t.start(); t.join(timeout=5)          # create all, start all, THEN join all

lock = threading.Lock()
with lock:                            # protect read-modify-write on shared data
    shared["n"] += 1

stop = threading.Event()              # ask a thread to stop; use stop.wait(t) not sleep(t)
while not stop.is_set():
    stop.wait(0.5)

q = queue.Queue(maxsize=100)          # thread-safe; put() blocks when full
q.put(item); item = q.get(); q.task_done(); q.join()

sem = threading.Semaphore(5)          # at most 5 threads inside
with sem:
    ...
```

### `concurrent.futures`

```python
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed, wait

with ThreadPoolExecutor(max_workers=8) as ex:
    futs = {ex.submit(fetch, item): item for item in items}      # {future: input}
    for fut in as_completed(futs):
        item = futs[fut]
        try:
            results[item] = fut.result()                          # re-raises worker errors
        except Exception as e:
            errors[item] = e

    results = list(ex.map(fn, items))                             # input order; raises at iteration

if __name__ == "__main__":                                        # needed for processes on Windows
    with ProcessPoolExecutor() as ex:                             # default: one worker per core
        total = sum(ex.map(cpu_task, chunks))
```

### `multiprocessing`

```python
import multiprocessing as mp

def work(x): ...                      # top-level function (picklable)

if __name__ == "__main__":            # mandatory on Windows (spawn)
    mp.freeze_support()               # only for frozen .exe builds
    with mp.Pool() as pool:
        out = pool.map(work, items, chunksize=100)
```

| Share between processes | Use |
|-------------------------|-----|
| a result | return value / `pool.map` |
| a stream of messages | `mp.Queue` |
| two endpoints | `mp.Pipe` |
| a few numbers | `mp.Value` / `mp.Array` **+ `mp.Lock`** |
| a small shared dict/list | `mp.Manager` (slow) |

### `asyncio`

```python
import asyncio

async def main():
    # 1. run many at once, collect results in input order
    results = await asyncio.gather(*(fetch(u) for u in urls), return_exceptions=True)

    # 2. structured concurrency (3.11+): errors cancel siblings
    async with asyncio.TaskGroup() as tg:
        t1 = tg.create_task(job1(), name="job1")
        t2 = tg.create_task(job2(), name="job2")

    # 3. timeout (3.11+) and limits
    async with asyncio.timeout(5):
        data = await fetch(url)
    sem = asyncio.Semaphore(10)
    async with sem:
        ...

    # 4. blocking and CPU work off the loop
    data = await asyncio.to_thread(blocking_fn, arg)
    loop = asyncio.get_running_loop()
    out = await loop.run_in_executor(process_pool, cpu_fn, arg)

asyncio.run(main())                   # the ONE entry point
```

| Need | Tool |
|------|------|
| results in input order | `await asyncio.gather(*aws)` |
| all-or-cancel, safe cleanup | `async with asyncio.TaskGroup()` |
| process results as they finish | `for f in asyncio.as_completed(aws): await f` |
| first finished / first failure | `asyncio.wait(tasks, return_when=...)` |
| limit time | `asyncio.timeout(s)` / `asyncio.wait_for(aw, s)` |
| protect from cancellation | `asyncio.shield(task)` |
| limit concurrency | `asyncio.Semaphore(n)` |
| protect state across an `await` | `asyncio.Lock()` |
| pass work between tasks | `asyncio.Queue(maxsize=n)` |
| stream of awaited values | `async def` + `yield` → `async for` |
| async setup/cleanup | `async with` (`__aenter__`/`__aexit__`, `@asynccontextmanager`) |

### Cancellation pattern

```python
async def worker():
    try:
        await do_work()
    except asyncio.CancelledError:
        await cleanup()               # keep it short
        raise                         # ALWAYS re-raise
    finally:
        release_resources()
```

### Thread vs async primitives

| Threads | `asyncio` |
|---------|-----------|
| `threading.Lock` | `asyncio.Lock` |
| `threading.Semaphore` | `asyncio.Semaphore` |
| `threading.Event` | `asyncio.Event` |
| `queue.Queue` | `asyncio.Queue` |
| `time.sleep` | `await asyncio.sleep` |
| `ThreadPoolExecutor.submit` | `asyncio.create_task` / `to_thread` |

### Performance in one screen

```python
import timeit, cProfile

timeit.repeat("stmt", setup, number=1000, repeat=5)    # take min() / number
cProfile.run("main()", sort="cumtime")                 # who is slow?

known = set(big_list)            # membership: O(1) instead of O(n)
from collections import deque    # popleft / appendleft in O(1)
import bisect                    # binary search in sorted lists
"".join(pieces)                  # build strings with join
sum(...), any(...), sorted(..., key=...)               # let C do the loop
import functools; functools.lru_cache(maxsize=1024)    # cache pure functions
```

| Pattern | Better |
|---------|--------|
| `x in some_list` inside a loop | `set(some_list)` once, outside the loop |
| `list.pop(0)` / `insert(0, x)` | `collections.deque` |
| `s += piece` in a loop | `"".join(pieces)` |
| hand-written sum/min/max loop | the built-in |
| building a big list you iterate once | a generator / `range` |
| recomputing the same pure call | `lru_cache` |
| millions of tiny objects | `__slots__` / `@dataclass(slots=True)` |

### Commands (Windows CMD)

```bat
echo %NUMBER_OF_PROCESSORS%
tasklist /fi "imagename eq python.exe"
python -X dev script.py
set PYTHONASYNCIODEBUG=1
python script.py
python -m timeit "sum(range(1000))"
python -m timeit -n 1000 -r 3 -s "d = dict.fromkeys(range(1000))" "999 in d"
python -m cProfile -s cumtime script.py
python -X importtime -c "import json"
```

### The top mistakes

| Mistake | Symptom | Fix |
|---------|---------|-----|
| `Thread(target=fn())` | function runs now, thread does nothing | `target=fn, args=(...)` |
| shared counter without a lock | lost updates | `with lock:` or no shared state |
| two locks in opposite order | deadlock | one global lock order, timeouts |
| process code without the `__main__` guard (Windows) | `RuntimeError` about bootstrapping | put it under `if __name__ == "__main__":` |
| lambda / open file / connection sent to a process | `PicklingError` / `TypeError` | top-level function, plain data |
| forgetting `await` | `coroutine ... was never awaited` | add `await` |
| `time.sleep` / `requests` in `async def` | everything freezes | `asyncio.sleep`, async client, `to_thread` |
| `await` in a loop | no speed-up | `gather` / `TaskGroup` |
| `create_task` without keeping it | task vanishes; unretrieved errors | keep a reference; `TaskGroup` |
| swallowing `CancelledError` | timeouts/shutdown ignored | re-raise |
| unbounded `gather` over thousands of items | too many connections | `Semaphore` |
| `threading.Lock` held across `await` | freeze / deadlock | `asyncio.Lock` |
| threads for CPU-bound work | no speed-up | processes / better algorithm |
| optimising without measuring | wasted effort | `timeit`, `cProfile` first |

---

# 🌉 Bridge to Phase 6

Phase 5 taught you how Python **waits** and **works**: how to overlap many slow operations, how to use all your cores, and how to find and fix a slow piece of code. That gives you the engine room. Phase 6 (**Production Python**, Lessons 100–116) is about the layers you build on top of it to ship real services:

- **Pydantic, models and validation, Pydantic v2 concepts, serialization, settings** (#100–104): the *runtime* counterpart of Phase 4's type hints. Where `mypy` only checks types before the program runs, Pydantic reads the same annotations (and `dataclass`-like model classes) and **enforces them on real incoming data**: JSON from an API, environment variables, configuration files. It is the validation layer of almost every modern Python API and of most agentic-AI tool schemas.
- **FastAPI, routing, request/response models, dependency injection, middleware, exception handlers** (#105–110): FastAPI is built directly on what you just learned. Its handlers are `async def` functions running on the event loop (so *never block the loop*, Lesson 97), its request and response bodies are Pydantic models, and it uses Phase 3's decorators and context managers throughout.
- **Async endpoints, background tasks** (#111–112): Lessons 90–98 become practical: when to write `async def` vs `def` handlers, how FastAPI runs a plain `def` handler in a thread pool for you (the `to_thread` idea), how to run work after a response is sent, and why background tasks still need an error path (Lesson 97, mistake 4).
- **Authentication concepts, API design, testing, project structure** (#113–116): the engineering practices that make a service maintainable, including how to test async code.

The skills from this phase you will use immediately: telling waiting from computing, bounding concurrency with a `Semaphore`, per-call timeouts, cancellation-safe cleanup with `async with`, streaming responses with async generators, and keeping blocking SAP/RFC clients off the event loop with `to_thread`.

> **Next:** Lesson 100 — Pydantic, once you have ticked every box in the checklist above.

---
*End of Phase 5.*

